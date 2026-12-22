import { expect, test } from 'claude-code/testing'

const BAND = {
  plugin: 'pocket-herd',
  component: 'AbovePrompt',
  props: { hasSurvey: false, isCollapsed: false, isWorking: false, maxRows: 6, bodyColumns: 100, scroll: { offset: 0, bodyRows: 6 }, view: {} },
} as const
const WISP = { name: 'Wisp', rarity: 'rare', stats: { chaos: 90 }, born: true, rappid: 'rappid:@local/ghost:00', turns: ['you: hello', 'Wisp: boo'], said: 'Wisp the ghost, born in this chat, rare.' }

test('the chat hatches its own buddy, shows it, and a pet reaches it', async ($, on) => {
  const toasts: string[] = []
  const asked: { chat: string; do: string; words?: string }[] = []
  on('command.register', () => ({ value: { command: 'hatchling' } }))
  on('tool.register', () => ({ value: { tool: 'mcp__pocket-herd__chat_buddy' } }))
  on('session.start', (_, e) => ({ cwd: e.cwd }))
  const opened: string[] = []
  on('session.surfaces', () => ({ value: ['terminal', 'mobile'] }))
  on('ui.open', (_, e) => {
    opened.push(e.id)
    return { value: { isPlaced: true } }
  })
  on('session.id', () => ({ value: 'chat-aaaa-1111' }))
  on('ui.toast', (_, e) => {
    toasts.push(e.text)
    return { value: undefined }
  })
  on('process.run', (_, e) => {
    const given = JSON.parse(e.init?.stdin ?? '{}')
    asked.push(given)
    const said = given.do === 'ask' ? 'Wisp: *wiggles wildly*' : WISP.said
    return { value: { exitCode: 0, stdout: JSON.stringify({ ...WISP, born: asked.length === 1, said }), stderr: '', isStdoutTruncated: false, isStderrTruncated: false } }
  })

  await $.session.start({ cwd: '/', surface: 'terminal', isInteractive: true })
  expect(toasts).toEqual(['Wisp the rare ghost just hatched in this chat'])
  for (const surface of ['terminal', 'desktop'] as const) {
    const ui = await $.ui.mount({ ...BAND, surface })
    expect((await ui.find({ type: 'Text', text: /Wisp/ }))?.text).toBe('(◉ ◉)~ Wisp')
    await ui.press({ key: 'pet' })
    expect((await ui.find({ type: 'Text', text: /wiggles/ }))?.text).toBe('*wiggles wildly*')
    await ui.unmount()
  }
  expect(asked[0]).toEqual({ chat: 'chat-aaaa-1111', do: 'look' })
  expect(asked[1]?.words).toBe('pet my buddy')

  expect(opened).toEqual(['hatchling'])
  const pane = await $.ui.mount({
    plugin: 'pocket-herd',
    component: 'Pane',
    requestId: 'hatchling',
    surface: 'mobile',
    props: { title: 'Your buddy', isFocused: false, bodyColumns: 40, placement: 'dock', scroll: { offset: 0, bodyRows: 20 }, view: {} },
  })
  expect((await pane.find({ type: 'Text', text: /rare ghost/ }))?.text).toBe('(◉ ◉)~ Wisp, a rare ghost')
  expect((await pane.find({ type: 'Text', text: /you: hello/ }))?.text).toBe('you: hello')
  await pane.press({ key: 'pet' })
  expect(asked.at(-1)?.words).toBe('pet my buddy')
  await pane.unmount()
})
