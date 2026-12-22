export type Buddy = { chat: string; name: string; rarity: string; line: string; stats: Record<string, number>; turns: string[] }

declare module 'claude-code' {
  interface PluginState {
    'pocket-herd': { buddy: Buddy | null }
  }
}
