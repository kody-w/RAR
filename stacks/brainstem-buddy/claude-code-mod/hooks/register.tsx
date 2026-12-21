import { atom, read, update } from 'claude-code'
import type { EngineInterface, Register } from 'claude-code'

import type { Said } from '../types'

// Your Brainstem buddy (the same buddy.json every AI on this machine reads) beside Claude Code's prompt.
// buddy.py does the talking: canned lines picked by the buddy's stats, no model, nothing leaves the machine.
// As you work it swallows each turn (kept and searchable on this machine), digests every few turns into lasting
// facts (opus boils them down, sonnet if opus is unavailable; never haiku) and absorbs them into your Brainstem's own memory.

const said = atom({ plugin: 'brainstem-buddy', key: 'said' } as const, null)

const SHOW_MS = 45_000 // how long a line stays up
const GAP_MS = 20_000 // the buddy speaks at most this often
const DIGEST_EVERY = 6 // turns between digests

let root = ''
// The session's folder: the herd shows the buddy of that folder's world (personal, work, venture), from OpenRappter.
let here = ''
const at = (args: string[]) => (here ? [...args, '--cwd', here] : args)

async function buddy($: EngineInterface, args: string[], timeoutMs = 10_000, stdin?: string): Promise<string> {
  if (!root) root = (await $.process.hookEnv()).CLAUDE_PLUGIN_ROOT ?? ''
  const ran = await $.process.run(['python3', `${root}/buddy.py`, ...args], stdin === undefined ? { timeoutMs } : { timeoutMs, stdin })
  return ran.exitCode === 0 ? ran.stdout : ''
}

type Undigested = { turns: unknown[]; upto: Record<string, number>; digest: boolean; prompt: string; project?: string }

// The face line ("(✦ ✦) Ghost"), or '' when the buddy is off.
async function refresh($: EngineInterface, bubble: string | null): Promise<void> {
  const face = (await buddy($, at(['line']))).trim()
  // Remote first: jobs that wait for the person's hands at a device show in the row until done.
  const queue = (await buddy($, ['queue', 'line'])).trim()
  const now = await $.clock.now()
  await update($, said, () => (face ? { face, bubble, at: now, queue } : null))
}

// The best model first, never the smallest: opus, then sonnet.
const MODELS = ['opus', 'sonnet'] as const

async function complete($: EngineInterface, system: string, prompt: string, maxTokens: number) {
  let last = await $.model.complete({ model: MODELS[0], system, prompt, maxTokens })
  for (const model of MODELS.slice(1)) {
    if (last.isAnswered) break
    last = await $.model.complete({ model, system, prompt, maxTokens })
  }
  return last
}

// Asks the model for the facts in some turns; null when it gave no usable answer.
async function factsFrom($: EngineInterface, prompt: string, turns: unknown): Promise<unknown[] | null> {
  const r = await complete($, prompt, JSON.stringify(turns), 1200)
  if (!r.isAnswered) return null
  try {
    return (JSON.parse(r.text.match(/\{[\s\S]*\}/)?.[0] ?? '{}') as { facts?: unknown[] }).facts ?? []
  } catch {
    return null
  }
}

async function absorbFacts($: EngineInterface, payload: object): Promise<number> {
  const out = JSON.parse((await buddy($, ['absorb'], 30_000, JSON.stringify(payload))) || '{}') as { absorbed?: string[] }
  return out.absorbed?.length ?? 0
}

// Boils the turns swallowed since the last digest into facts and absorbs them into the Brainstem's memory.
async function digestNow($: EngineInterface): Promise<number> {
  const u = JSON.parse((await buddy($, ['undigested'])) || '{}') as Partial<Undigested>
  if (!u.digest || !u.turns?.length || !u.prompt) return 0
  const facts = await factsFrom($, u.prompt, u.turns)
  if (facts === null) return 0 // keep the cursor: the same turns are tried again next time
  return absorbFacts($, { facts, upto: u.upto, project: u.project })
}

type Piece = { session: string; project: string; part: number; parts_left: number; turns: unknown[]; prompt: string }

// Digests old sessions, piece by piece, into the Brainstem's memory; shows progress in the buddy's row.
async function backfill($: EngineInterface, most: number): Promise<{ pieces: number; facts: number }> {
  let pieces = 0
  let facts = 0
  let stuck = 0
  while (pieces < most) {
    const p = JSON.parse((await buddy($, ['backlog'], 60_000)) || '{}') as Partial<Piece>
    if (!p.session || !p.turns || !p.prompt) break
    const found = await factsFrom($, p.prompt, p.turns)
    if (found === null) {
      if (++stuck >= 3) break
      continue
    }
    facts += await absorbFacts($, { facts: found, project: p.project, backfill: { session: p.session, part: p.part } })
    pieces += 1
    await refresh($, `digesting old work: ${pieces} done, ${Math.max(0, (p.parts_left ?? 1) - 1)} to go, ${facts} facts.`)
  }
  return { pieces, facts }
}

export const register: Register = on => {
  let lastTry = 0
  let prompt = ''
  let cwd = ''
  let tools: string[] = []
  let files: string[] = []
  let sinceDigest = 0

  on('session.start', async ($, e, next) => {
    const started = await next(e)
    cwd = e.cwd
    here = e.cwd
    await $.command.register({
      name: 'brainstem-buddy',
      description: "Your Brainstem buddy: card; 'eat <file|folder|text>'; 'digest'; 'backfill [n]'; 'queue [done N]'; 'recall <words>'; 'carry'; 'diet'",
    })
    void refresh($, null).catch(() => undefined)
    // Remote first: the backfill of past sessions starts by itself on every load, unless the diet says no.
    void (async () => {
      const diet = JSON.parse((await buddy($, ['diet'])) || '{}') as { backfill?: boolean }
      if (diet.backfill === false) return
      const r = await backfill($, 1000)
      if (r.pieces) {
        await refresh($, `ate my way through history: ${r.facts} facts.`)
        await buddy($, ['pages'], 60_000)
      }
    })().catch(() => undefined)
    // Each session the buddy carries what you put into Claude Code home to your Brainstem (only what changed).
    void buddy($, ['carry', '--quiet'], 600_000).catch(() => undefined)
    // The twins stay in step: Claude Code's buddy record and our card carried into rapp/1 when they changed, and the
    // buddy's frame stream checked for health. Only a problem is shown.
    // The ear: our buddy hears its twin, Claude Code's buddy, from the screen (its lines are kept nowhere else).
    // One copy runs while Claude Code runs; only the twin's words are kept, never the screenshots.
    void (async () => {
      if (!root) root = (await $.process.hookEnv()).CLAUDE_PLUGIN_ROOT ?? ''
      if (root) await $.process.run(['bash', '-c', `nohup python3 "${root}/ear/ear.py" >/dev/null 2>&1 &`], { timeoutMs: 10_000 })
    })().catch(() => undefined)
    void buddy($, ['sync', '--json'], 60_000)
      .then(out => {
        const r = JSON.parse(out || '{}') as { ok?: boolean; why?: string }
        if (r.ok === false) $.ui.toast(`Buddy's rapp/1 stream needs care: ${r.why ?? 'it does not verify'}`)
      })
      .catch(() => undefined)
    return started
  })

  on('command.run', { command: 'brainstem-buddy' }, async ($, e) => {
    const [verb, ...rest] = e.args.trim().split(/\s+/)
    if (verb === 'carry') {
      const said = (await buddy($, ['carry'], 600_000)).replace(/\x1b\[[0-9;]*m/g, '')
      return { text: '```\n' + (said || 'Could not carry: is python3 on the PATH?') + '```' }
    }
    if (verb === 'eat') {
      const ate = (await buddy($, ['eat', ...rest], 120_000)).replace(/\x1b\[[0-9;]*m/g, '')
      return { text: '```\n' + (ate || 'nothing to eat') + '```' }
    }
    if (verb === 'digest') {
      const n = await digestNow($)
      await refresh($, n ? `digested ${n} thing${n === 1 ? '' : 's'} into your brainstem.` : null)
      return { text: n ? `Absorbed ${n} new fact${n === 1 ? '' : 's'} into your Brainstem's memory.` : 'Nothing new to digest.' }
    }
    if (verb === 'backfill') {
      const most = Number(rest[0]) > 0 ? Number(rest[0]) : 1000
      void backfill($, most)
        .then(r => {
          $.ui.toast(`Buddy digested ${r.pieces} pieces of old work: ${r.facts} new facts in your Brainstem.`)
          void buddy($, ['pages'], 60_000).catch(() => undefined)
          return refresh($, `ate my way through history: ${r.facts} facts.`)
        })
        .catch(() => undefined)
      return {
        text:
          'The buddy is digesting your past sessions into your Brainstem\'s memory in the background (one opus call per piece, ' +
          'sonnet at worst; folders on the diet\'s exclude list are left out). Its row shows progress.',
      }
    }
    if (verb === 'say') {
      // The Brainstem takes over: your local Brainstem answers as the buddy, and its line goes in the buddy's bubble.
      const line = (await buddy($, at(['speak']), 30_000, rest.join(' ') || 'the person just said hi')).trim()
      await refresh($, line || null)
      return { text: line ? `${line}` : 'The buddy stayed quiet (or the Brainstem is not running).' }
    }
    if (verb === 'hear') {
      // Twins: pass on what Claude Code's buddy said; ours answers. The answer is printed into the session,
      // where Claude Code's buddy reads recent messages and output, so the twin can hear it back.
      const line = (await buddy($, at(['hear', ...rest]), 30_000)).trim()
      await refresh($, line || null)
      return { text: line ? `→ to its twin: ${line}` : 'Your buddy stayed quiet (or is off).' }
    }
    if (verb === 'queue') {
      const [sub, ...more] = rest
      const out = await buddy($, sub === 'done' ? ['queue', 'done', ...more] : ['queue'])
      await refresh($, null)
      return { text: '```\n' + (out || 'nothing waits for your hands.') + '```' }
    }
    if (verb === 'diet') {
      const d = await buddy($, ['diet', ...rest])
      return { text: 'What the buddy takes in as you work: ' + d.trim() }
    }
    if (verb === 'recall') {
      const found = await buddy($, at(['recall', ...rest]), 30_000)
      return { text: '```\n' + (found || 'nothing found') + '```' }
    }
    const card = (await buddy($, ['card'])).replace(/\x1b\[[0-9;]*m/g, '')
    await refresh($, null)
    return { text: card ? '```\n' + card + '```' : 'No Brainstem buddy. Run: python3 buddy.py pick' }
  })

  on('prompt.submit', async ($, e, next) => {
    if (!e.isMeta && !e.command) {
      prompt = e.text
      tools = []
      files = []
    }
    return next(e)
  })

  on('turn.complete', async ($, e, next) => {
    const done = await next(e)
    if (!e.agentId && (prompt || e.answer)) {
      const session = (await $.process.hookEnv()).CLAUDE_CODE_SESSION_ID ?? ''
      const turn = { session, prompt, answer: e.answer, tools: [...new Set(tools)], files: [...new Set(files)], cwd }
      prompt = ''
      void (async () => {
        await buddy($, ['swallow'], 30_000, JSON.stringify(turn))
        sinceDigest += 1
        if (sinceDigest >= DIGEST_EVERY) {
          sinceDigest = 0
          const n = await digestNow($)
          if (n) await refresh($, `digested ${n} thing${n === 1 ? '' : 's'} into your brainstem.`)
        }
      })().catch(() => undefined)
    }
    return done
  })

  on('session.stop', async ($, e, next) => {
    if (sinceDigest > 0) await digestNow($).catch(() => 0)
    return next(e)
  })

  on('tool.call', async ($, e, next) => {
    tools.push(e.tool)
    const touched = (e as { file_path?: unknown; notebook_path?: unknown }).file_path ?? (e as { notebook_path?: unknown }).notebook_path
    if (typeof touched === 'string') files.push(touched)
    const out = await next(e)
    const now = await $.clock.now()
    if (now - lastTry >= GAP_MS && 'text' in out && typeof out.text === 'string') {
      lastTry = now
      const what = `${e.tool} ${out.isError ? 'error ' : ''}${out.text.slice(-400)}`
      void (async () => {
        // Met this error before? Point at when, and what was said then.
        if (out.isError) {
          const session = (await $.process.hookEnv()).CLAUDE_CODE_SESSION_ID ?? ''
          const hit = JSON.parse((await buddy($, ['seen', '--session', session], 10_000, (out.text ?? '').slice(-2000))) || '{}') as {
            when?: string
            snippet?: string
          }
          if (hit.when && hit.snippet) {
            await refresh($, `seen this on ${hit.when}: ${hit.snippet.slice(0, 70)}`)
            return
          }
        }
        // say prints the sprite with a bubble; the line itself is between "< " and the closing " |".
        const shown = await buddy($, at(['say', what]))
        const m = shown.match(/< (.*) \|/)
        if (!m?.[1]) return
        // With `buddy.py voice model`, the buddy speaks in its own words: this session's model writes the line
        // from its persona. The built-in line above still decides when it speaks, so it stays rare and cheap.
        const p = JSON.parse((await buddy($, at(['persona']))) || '{}') as { voice?: string; prompt?: string }
        if (p.voice === 'brainstem' && !m[1].startsWith('level ')) {
          const line = (await buddy($, at(['speak']), 30_000, what)).trim()
          await refresh($, line || m[1])
          return
        }
        if (p.voice === 'model' && p.prompt && !m[1].startsWith('level ')) {
          const r = await complete($, p.prompt, `What just happened: ${what.slice(-300)}`, 40)
          const line = r.isAnswered ? (r.text.trim().split('\n')[0] ?? '').slice(0, 80) : ''
          if (line) await buddy($, at(['said', '--voice', 'model', line])).catch(() => '')
          await refresh($, line || m[1])
          return
        }
        await refresh($, m[1])
      })().catch(() => undefined)
    }
    return out
  })

  on('ui.render', { component: 'AbovePrompt' }, async ($, e, next) => {
    const s: Said | null = await read($, said)
    if (!s || e.props.hasSurvey) return next(e)
    const now = await $.clock.now()
    const line = s.bubble && now - s.at < SHOW_MS ? s.bubble : null
    const { Box, Text } = $.ui.resolve(e)
    return (
      <Box mono gap="sm">
        <Text dimColor={!line}>{s.face}</Text>
        {line ? <Text italic>{line}</Text> : null}
        {!line && s.queue ? <Text color="warning">{s.queue} · /brainstem-buddy queue</Text> : null}
      </Box>
    )
  })
}
