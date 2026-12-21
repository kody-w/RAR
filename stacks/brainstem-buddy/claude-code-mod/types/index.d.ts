export type Said = { face: string; bubble: string | null; at: number; queue?: string }

declare module 'claude-code' {
  interface PluginState {
    'brainstem-buddy': { said: Said | null }
  }
}
