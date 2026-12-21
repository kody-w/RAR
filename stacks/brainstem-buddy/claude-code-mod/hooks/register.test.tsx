import { expect, test } from 'claude-code/testing'

const ABOVE = {
  plugin: 'brainstem-buddy',
  component: 'AbovePrompt',
  props: {
    hasSurvey: false, isCollapsed: false, isWorking: false, maxRows: 3, bodyColumns: 80,
    scroll: { offset: 0, bodyRows: 3 }, view: {},
  },
} as const

declare const setTimeout: (f: () => void, ms: number) => unknown

// Lets the mod's background work (it does not hold the hooks) finish.
const settle = () => new Promise<void>(r => setTimeout(r, 60))

// Stands for buddy.py: `line` gives the face, `say` a sprite with a bubble, `card` the card.
function fakeBuddy(on: any, face: string, voice = 'canned') {
  on('clock.now', () => ({ value: Date.now() }))
  on('process.hookEnv', () => ({ value: { CLAUDE_PLUGIN_ROOT: '/mod' } }))
  on('process.run', (_: unknown, e: any) => {
    const cmd = e.argv?.[2] ?? e[0]?.[2]
    const stdout =
      cmd === 'line' ? face + '\n'
      : cmd === 'say' ? "  .-----.     .----.\n / x   x \\   < boo. |\n"
      : cmd === 'card' ? 'CARD\n'
      : cmd === 'persona' ? JSON.stringify({ voice, prompt: 'You are Ghost.' })
      : cmd === 'recall' ? '2026-12-13 04:11  assistant  vault init\n'
      : ''
    return { value: { exitCode: 0, stdout, stderr: '' } }
  })
  on('command.register', () => ({ value: { command: 'brainstem-buddy' } }))
  on('session.start', (_: unknown, e: any) => ({ cwd: e.cwd }))
  on('tool.call', () => ({ result: {}, text: 'Traceback: boom', isError: true }))
}

test('the face sits above the prompt, then the line after a tool call', async ($, on) => {
  fakeBuddy(on, '(✦ ✦) Ghost')
  await $.session.start({ cwd: '/', surface: 'terminal', isInteractive: true })
  await settle()

  let ui = await $.ui.mount({ ...ABOVE, surface: 'terminal' })
  expect((await ui.find({ type: 'Text', text: /Ghost/ }))?.text).toBe('(✦ ✦) Ghost')
  await ui.unmount()

  await $.tool.call({ tool: 'Bash', command: 'python3 x.py' })
  await settle()
  ui = await $.ui.mount({ ...ABOVE, surface: 'terminal' })
  expect((await ui.find({ type: 'Text', text: /boo/ }))?.text).toBe('boo.')
  await ui.unmount()
})

test('nothing is drawn when the buddy is off', async ($, on) => {
  fakeBuddy(on, '')
  on('ui.render', ($, e) => {
    const { Text } = $.ui.resolve(e)
    return <Text>engine</Text>
  })
  await $.session.start({ cwd: '/', surface: 'terminal', isInteractive: true })
  await settle()
  const ui = await $.ui.mount({ ...ABOVE, surface: 'terminal' })
  expect((await ui.find({ type: 'Text' }))?.text).toBe('engine')
  await ui.unmount()
})

test('recall searches what the buddy carried home', async ($, on) => {
  fakeBuddy(on, '(✦ ✦) Ghost')
  await $.session.start({ cwd: '/', surface: 'terminal', isInteractive: true })
  const r = await $.command.run({
    command: 'brainstem-buddy', args: 'recall vault init',
    origin: { kind: 'composer' }, presentation: { isFullscreen: false, columns: 100 },
  })
  expect(JSON.stringify(r)).toContain('vault init')
})

test('with the model voice, the buddy says its own line', async ($, on) => {
  fakeBuddy(on, '(✦ ✦) Ghost', 'model')
  const reply = { isAnswered: true, text: 'ooh, a fresh traceback' + String.fromCharCode(10) + 'more', model: 'haiku', usage: { input_tokens: 1, output_tokens: 5 } }
  on('model.complete', () => ({ value: reply as never }))
  await $.session.start({ cwd: '/', surface: 'terminal', isInteractive: true })
  await $.tool.call({ tool: 'Bash', command: 'python3 x.py' })
  await settle()
  const ui = await $.ui.mount({ ...ABOVE, surface: 'terminal' })
  expect((await ui.find({ type: 'Text', text: /traceback/ }))?.text).toBe('ooh, a fresh traceback')
  await ui.unmount()
})

test('it swallows each turn and, every six, digests them into the Brainstem', async ($, on) => {
  const calls: { cmd: string; stdin?: string; args: string[] }[] = []
  on('clock.now', () => ({ value: Date.now() }))
  on('process.hookEnv', () => ({ value: { CLAUDE_PLUGIN_ROOT: '/mod', CLAUDE_CODE_SESSION_ID: 's1' } }))
  on('process.run', (_: unknown, e: any) => {
    const cmd = e.argv?.[2] ?? ''
    calls.push({ cmd, stdin: e.init?.stdin, args: e.argv ?? [] })
    const stdout =
      cmd === 'line' ? '(✦ ✦) Ghost\n'
      : cmd === 'undigested' ? JSON.stringify({ turns: [{ prompt: 'p' }], upto: { 'd.jsonl': 6 }, digest: true, prompt: 'digest these' })
      : cmd === 'absorb' ? JSON.stringify({ absorbed: ['The dial is now the tuner.'] })
      : ''
    return { value: { exitCode: 0, stdout, stderr: '', isStdoutTruncated: false, isStderrTruncated: false } }
  })
  on('command.register', () => ({ value: { command: 'brainstem-buddy' } }))
  on('session.start', (_: unknown, e: any) => ({ cwd: e.cwd }))
  on('prompt.submit', (_: unknown, e: any) => ({ text: e.text }) as never)
  on('turn.complete', () => ({ text: '' }))
  const reply = { isAnswered: true, text: '{"facts":[{"fact":"The dial is now the tuner.","kind":"decision","importance":4}]}', model: 'haiku', usage: { input_tokens: 1, output_tokens: 5 } }
  on('model.complete', () => ({ value: reply as never }))

  await $.session.start({ cwd: '/work', surface: 'terminal', isInteractive: true })
  for (let i = 0; i < 6; i++) {
    await $.prompt.submit({ text: `rename the dial, part ${i}` } as never)
    await $.turn.complete({ reason: 'answer', answer: `done ${i}`, durationMs: 1, isAborted: false, turnId: `t${i}` } as never)
    await settle()
  }
  const swallowed = calls.filter(c => c.cmd === 'swallow')
  expect(swallowed.length).toBe(6)
  expect(JSON.parse(swallowed[0]!.stdin!)).toMatchObject({ session: 's1', prompt: 'rename the dial, part 0', answer: 'done 0', cwd: '/work' })
  const absorbed = calls.find(c => c.cmd === 'absorb')
  expect(JSON.parse(absorbed!.stdin!)).toMatchObject({ upto: { 'd.jsonl': 6 }, facts: [{ fact: 'The dial is now the tuner.' }] })
  const ui = await $.ui.mount({ ...ABOVE, surface: 'terminal' })
  expect((await ui.find({ type: 'Text', text: /digested/ }))?.text).toBe('digested 1 thing into your brainstem.')
  await ui.unmount()
})

function rig(on: any, extra: (cmd: string) => string | undefined) {
  const calls: { cmd: string; stdin?: string; args: string[] }[] = []
  on('clock.now', () => ({ value: Date.now() }))
  on('process.hookEnv', () => ({ value: { CLAUDE_PLUGIN_ROOT: '/mod', CLAUDE_CODE_SESSION_ID: 'now' } }))
  on('process.run', (_: unknown, e: any) => {
    const cmd = e.argv?.[2] ?? ''
    calls.push({ cmd, stdin: e.init?.stdin, args: e.argv ?? [] })
    const stdout = extra(cmd) ?? (cmd === 'line' ? '(✦ ✦) Ghost\n' : '')
    return { value: { exitCode: 0, stdout, stderr: '', isStdoutTruncated: false, isStderrTruncated: false } }
  })
  on('command.register', () => ({ value: { command: 'brainstem-buddy' } }))
  on('session.start', (_: unknown, e: any) => ({ cwd: e.cwd }))
  return calls
}

test('an error met before is pointed out', async ($, on) => {
  rig(on, cmd => (cmd === 'seen' ? JSON.stringify({ when: '2026-12-13', snippet: 'the PATH in serve.sh was the fix' }) : undefined))
  on('tool.call', () => ({ result: {}, text: 'fatal: repository not found', isError: true }))
  await $.session.start({ cwd: '/', surface: 'terminal', isInteractive: true })
  await $.tool.call({ tool: 'Bash', command: 'git fetch' })
  await settle()
  const ui = await $.ui.mount({ ...ABOVE, surface: 'terminal' })
  expect((await ui.find({ type: 'Text', text: /seen this/ }))?.text).toBe('seen this on 2026-12-13: the PATH in serve.sh was the fix')
  await ui.unmount()
})

test('backfill digests old sessions piece by piece until none are left', async ($, on) => {
  let left = 2
  const calls = rig(on, cmd => {
    if (cmd === 'backlog') return left-- > 0 ? JSON.stringify({ session: 'old' + left, part: 0, parts_left: left + 1, turns: [{ role: 'user', text: 'x' }], prompt: 'digest' }) : '{}'
    if (cmd === 'absorb') return JSON.stringify({ absorbed: ['a fact'] })
    return undefined
  })
  const reply = { isAnswered: true, text: '{"facts":[{"fact":"a fact"}]}', model: 'haiku', usage: { input_tokens: 1, output_tokens: 5 } }
  on('model.complete', () => ({ value: reply as never }))
  on('ui.toast', () => ({ value: undefined as never }))
  await $.session.start({ cwd: '/', surface: 'terminal', isInteractive: true })
  await $.command.run({ command: 'brainstem-buddy', args: 'backfill', origin: { kind: 'composer' }, presentation: { isFullscreen: false, columns: 100 } })
  await settle()
  const absorbs = calls.filter(c => c.cmd === 'absorb').map(c => JSON.parse(c.stdin!))
  expect(absorbs.length).toBe(2)
  expect(absorbs[0]).toMatchObject({ backfill: { session: 'old1', part: 0 } })
})

test('jobs waiting for the person\'s hands show in the row', async ($, on) => {
  rig(on, cmd => (cmd === 'queue' ? '1 job waits for your hands at MacBook Pro\n' : undefined))
  await $.session.start({ cwd: '/', surface: 'terminal', isInteractive: true })
  await settle()
  const ui = await $.ui.mount({ ...ABOVE, surface: 'terminal' })
  expect((await ui.find({ type: 'Text', text: /hands/ }))?.text).toBe('1 job waits for your hands at MacBook Pro · /brainstem-buddy queue')
  await ui.unmount()
})

test('the backfill starts by itself on load, unless the diet says no', async ($, on) => {
  const calls = rig(on, cmd => (cmd === 'diet' ? '{"backfill": true}' : cmd === 'backlog' ? '{}' : undefined))
  await $.session.start({ cwd: '/w', surface: 'terminal', isInteractive: true })
  await settle()
  expect(calls.filter(c => c.cmd === 'backlog').length).toBe(1)
})

test('the backfill stays off when the diet says no', async ($, on) => {
  const calls = rig(on, cmd => (cmd === 'diet' ? '{"backfill": false}' : undefined))
  await $.session.start({ cwd: '/w', surface: 'terminal', isInteractive: true })
  await settle()
  expect(calls.filter(c => c.cmd === 'backlog').length).toBe(0)
})

test('facts come from opus, falling back to sonnet, never haiku', async ($, on) => {
  const asked: string[] = []
  let left = 1
  rig(on, cmd => {
    if (cmd === 'diet') return '{"backfill": true}'
    if (cmd === 'backlog') return left-- > 0 ? JSON.stringify({ session: 's', project: 'p', part: 0, parts_left: 1, turns: [], prompt: 'digest' }) : '{}'
    if (cmd === 'absorb') return JSON.stringify({ absorbed: ['f'] })
    return undefined
  })
  on('model.complete', (_: unknown, e: any) => {
    asked.push(e.model)
    const ok = e.model === 'sonnet'
    const value = ok
      ? { isAnswered: true, text: '{"facts":[{"fact":"f"}]}', model: 'sonnet', usage: { input_tokens: 1, output_tokens: 1 } }
      : { isAnswered: false, reason: 'api-error', status: 529, error: 'overloaded' }
    return { value: value as never }
  })
  on('ui.toast', () => ({ value: undefined as never }))
  await $.session.start({ cwd: '/w', surface: 'terminal', isInteractive: true })
  await settle()
  expect(asked).toEqual(['opus', 'sonnet'])
})

test('the row shows the buddy of the session folder\'s world', async ($, on) => {
  const calls = rig(on, cmd => (cmd === 'line' ? '(o o) Mote · venture\n' : undefined))
  await $.session.start({ cwd: '/Users/me/src/shop', surface: 'terminal', isInteractive: true })
  await settle()
  const line = calls.find(c => c.cmd === 'line')
  expect(line?.args.slice(-2)).toEqual(['--cwd', '/Users/me/src/shop'])
  const ui = await $.ui.mount({ ...ABOVE, surface: 'terminal' })
  expect((await ui.find({ type: 'Text', text: /Mote/ }))?.text).toBe('(o o) Mote · venture')
  await ui.unmount()
})

test('recall searches only the session folder\'s world', async ($, on) => {
  const calls = rig(on, cmd => (cmd === 'recall' ? 'a venture fact\n' : undefined))
  await $.session.start({ cwd: '/Users/me/src/shop', surface: 'terminal', isInteractive: true })
  await settle()
  await $.command.run({
    command: 'brainstem-buddy', args: 'recall launch plan',
    origin: { kind: 'composer' }, presentation: { isFullscreen: false, columns: 100 },
  })
  const r = calls.find(c => c.cmd === 'recall')
  expect(r?.args.slice(-2)).toEqual(['--cwd', '/Users/me/src/shop'])
})
