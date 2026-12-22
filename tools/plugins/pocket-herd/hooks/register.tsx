import { atom, read, update } from 'claude-code'
import type { EngineInterface, Register } from 'claude-code'

import type { Buddy } from '../types'

// Each chat hatches its own buddy. buddy_herd_agent.py (the RAR agent, the same file a phone loads) does the hatching
// and the remembering; chat.py gives it a home named by this chat's session id. Resuming the chat finds the same
// buddy; a new chat, or /clear, hatches another. Nothing leaves this computer but what you say to the buddy when you
// talk to it, which your own Claude model answers.

const buddy = atom({ plugin: 'pocket-herd', key: 'buddy' } as const, null)
const PANE = 'hatchling'
const TOOL = 'mcp__pocket-herd__chat_buddy'

type Answer = {
  name: string
  rarity: string
  stats: Record<string, number>
  born: boolean
  rappid: string
  said?: string
  soul?: string
  turns?: string[]
  error?: string
}

const EYES: Record<string, string> = { common: '·', uncommon: 'o', rare: '◉', epic: '✦', legendary: '★' }
const face = (b: Buddy) => `(${EYES[b.rarity] ?? '·'} ${EYES[b.rarity] ?? '·'})~`

async function ask($: EngineInterface, given: Record<string, unknown>): Promise<Answer> {
  const chat = await $.session.id()
  const ran = await $.process.run(['python3', '-B', `${$.plugin.root}/chat.py`], {
    stdin: JSON.stringify({ chat, ...given }),
    timeoutMs: 20_000,
  })
  const got = JSON.parse(ran.stdout || '{"error":"it did not answer"}') as Answer
  if (got.error) throw new Error(got.error)
  const line = (got.said ?? '').startsWith(`${got.name}: `) ? (got.said ?? '').slice(got.name.length + 2) : ''
  await update($, buddy, was => ({
    chat,
    name: got.name,
    rarity: got.rarity,
    stats: got.stats,
    turns: got.turns ?? [],
    line: line || (was?.chat === chat ? was.line : got.born ? 'just hatched.' : ''),
  }))
  return got
}

// Talking to it: your model answers as the buddy (opus, then sonnet), and the talk is kept in the buddy's own stream.
async function talk($: EngineInterface, said: string): Promise<string> {
  const b = await ask($, { do: 'turns' })
  const system =
    `You are ${b.name}, a small ${b.rarity} ghost who hatched in this one chat and lives beside it. ` +
    `Your nature, 0 to 99: ${JSON.stringify(b.stats)}. Your soul:\n${b.soul}\nWhat you remember, oldest first:\n` +
    `${(b.turns ?? []).join('\n') || '(nothing yet, you are new)'}\n` +
    'Answer the person as yourself in one or two short, plain sentences. You are a pet, not an assistant: you cannot ' +
    'see their screen or files and you do no work. Be kind when they sound low. No emoji.'
  for (const model of ['opus', 'sonnet'] as const) {
    const r = await $.model.complete({ model, system, prompt: said, maxTokens: 200 })
    if (r.isAnswered && r.text.trim()) {
      return (await ask($, { do: 'keep', said, answer: r.text.trim() })).said ?? ''
    }
  }
  return (await ask($, { do: 'ask', words: `tell my buddy ${said}` })).said ?? ''
}

async function act($: EngineInterface, words: string): Promise<string> {
  const [verb = '', ...rest] = words.trim().split(/\s+/)
  if (verb === '' || verb === 'look') return (await ask($, { do: 'look' })).said ?? ''
  if (verb === 'open') {
    await $.ui.open({ id: PANE, title: 'Your buddy' })
    return "Opened this chat's buddy."
  }
  if (verb === 'pet') return (await ask($, { do: 'ask', words: 'pet my buddy' })).said ?? ''
  if (verb === 'remember') return (await ask($, { do: 'ask', words: 'what does my buddy remember' })).said ?? ''
  if (verb === 'id') return (await ask($, { do: 'look' })).rappid
  return talk($, verb === 'say' && rest.length ? rest.join(' ') : words.trim())
}

const failed = (e: unknown) => `This chat's buddy could not answer: ${e instanceof Error ? e.message : String(e)}`

export const register: Register = on => {
  on('session.start', async ($, e, next) => {
    const started = await next(e)
    await $.command.register({
      name: 'hatchling',
      description: "This chat's own buddy. 'open', 'pet', 'remember', 'id', or just say something to it",
    })
    await $.tool.register({
      name: 'chat_buddy',
      description:
        "This chat's own buddy: a ghost that hatched in this conversation and belongs to it alone. Use it only when the person " +
        'asks you to do something with their buddy. do=look says who it is; pet pets it; remember says what it remembers; ' +
        'say tells it something and gives its answer.',
      inputSchema: {
        type: 'object',
        properties: {
          do: { type: 'string', enum: ['look', 'pet', 'remember', 'say'] },
          words: { type: 'string', description: 'With say: what to tell it' },
        },
        required: ['do'],
      },
      searchHint: 'buddy pet ghost hatchling this chat',
    })
    try {
      const b = await ask($, { do: 'look' })
      if (b.born) $.ui.toast(`${b.name} the ${b.rarity} ghost just hatched in this chat`)
    } catch (err) {
      $.ui.toast(failed(err))
    }
    // A phone or the desktop app gets the panel (on a phone, under Mods); a terminal has the row above the prompt.
    if ((await $.session.surfaces()).some(s => s === 'mobile' || s === 'desktop')) void $.ui.open({ id: PANE, title: 'Your buddy' })
    return started
  })

  on('session.attach', { surface: 'mobile' }, async ($, e, next) => {
    void $.ui.open({ id: PANE, title: 'Your buddy' })
    return next(e)
  })

  // After /clear the process goes on as another chat, and that chat gets a buddy of its own.
  on('prompt.submit', async ($, e, next) => {
    const now = await read($, buddy)
    if (now && now.chat !== (await $.session.id())) void ask($, { do: 'look' }).catch(() => undefined)
    return next(e)
  })

  on('command.run', { command: 'hatchling' }, async ($, e) => {
    try {
      return { text: await act($, e.args) }
    } catch (err) {
      return { text: failed(err) }
    }
  })

  on('tool.run', { tool: TOOL }, async ($, e) => {
    const input = e as unknown as { do?: string; words?: string }
    try {
      const said = input.do === 'say' ? await talk($, input.words ?? 'hello') : await act($, input.do ?? 'look')
      return { result: said }
    } catch (err) {
      return { deny: failed(err) }
    }
  })

  on('ui.render', { component: 'AbovePrompt' }, async ($, e, next) => {
    const b = await read($, buddy)
    if (e.props.hasSurvey || b === null) return next(e)
    const { Box, Button, Text } = $.ui.resolve(e)
    return (
      <Box gap="sm">
        <Text>
          {face(b)} {b.name}
        </Text>
        <Text dimColor>{b.line.slice(0, 140)}</Text>
        <Button key="pet" label="Pet" onPress={() => act($, 'pet').then(() => undefined, () => undefined)} />
      </Box>
    )
  })

  on('ui.render', { component: 'Pane', requestId: PANE }, async ($, e, next) => {
    const b = await read($, buddy)
    if (b === null) return next(e)
    const { Box, Button, Input, Text } = $.ui.resolve(e)
    return (
      <Box flexDirection="column" gap="sm">
        <Text bold>
          {face(b)} {b.name}, a {b.rarity} ghost
        </Text>
        <Text dimColor>Hatched in this chat, and only here.</Text>
        {b.line !== '' && <Text>{b.line}</Text>}
        <Text dimColor>
          {Object.entries(b.stats)
            .map(([k, v]) => `${k} ${v}`)
            .join('  ')}
        </Text>
        <Box gap="sm">
          <Button key="pet" label={`Pet ${b.name}`} onPress={() => act($, 'pet').then(() => undefined, err => $.ui.toast(failed(err)))} />
        </Box>
        <Input
          key="say"
          placeholder={`Say something to ${b.name}`}
          onSubmit={text => (text.trim() ? talk($, text.trim()).then(() => undefined, err => $.ui.toast(failed(err))) : undefined)}
        />
        {b.turns.slice(-8).map(t => (
          <Text dimColor>{t.slice(0, 200)}</Text>
        ))}
      </Box>
    )
  })

  // When Claude does something with the buddy, the buddy itself shows in the chat: on a phone, as a card.
  on('ui.render', { component: 'ToolUse' }, async ($, e, next) => {
    const b = e.props.tool === TOOL ? await read($, buddy) : null
    if (b === null) return next(e)
    const { Box, Text } = $.ui.resolve(e)
    return (
      <Box flexDirection="column" borderStyle={e.surface === 'terminal' ? undefined : 'round'}>
        {await next(e)}
        <Text>
          {face(b)} {b.name}: {b.line || 'hello.'}
        </Text>
      </Box>
    )
  })
}
