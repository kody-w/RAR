---
name: "rar-howardh-prompt-to-video"
description: "Renders videos from structured scene descriptions using Remotion \u2014 title, content, quote, and list scenes with style presets."
metadata: {"projection": "rar-scout/1.0", "rar_agent": "@howardh/prompt_to_video_agent", "rar_sha256": "ed75b1d6e1bedafee181b2eefc0a1e98a64533df1c7067383cc10450bea4c83f", "source_kind": "rar-agent", "source_commit": "bc0f16918fee9b223608e0f3967fa6e32ed8000b", "version": "1.1.0", "author": "RAPP Contributor", "tags": ["video", "remotion", "render", "mp4", "scenes", "presentation", "prompt_to_video"]}
---

PromptToVideo Agent — Renders videos from structured scene descriptions using Remotion.

Assimilated from:
- remotion-dev/remotion (React video framework — programmatic rendering)
- remotion-dev/template-prompt-to-video (story-to-video pipeline & timeline model)
- jhartquist/claude-remotion-kickstart (component patterns & composition factory)

The LLM breaks a user's prompt into scenes; this agent writes them into a
Remotion workspace and renders to MP4.  First run creates the workspace and
installs dependencies (~30s).  Subsequent renders reuse the workspace.

Scene types: title, content, quote, list
Style presets: bold (dark+red), minimal (light+blue), neon (dark+green), warm (dark+orange)

<!-- toaster:generated:begin -->

## Parameters

The typed contract this capability answers to (JSON Schema — the deterministic layer):

```json
{
  "properties": {
    "resolution": {
      "description": "Video resolution (default: 1080p)",
      "enum": [
        "1080p",
        "720p",
        "vertical",
        "square"
      ],
      "type": "string"
    },
    "scenes": {
      "description": "Ordered array of scene objects forming the video",
      "items": {
        "properties": {
          "accent_color": {
            "description": "Hex accent color",
            "type": "string"
          },
          "background_color": {
            "description": "Hex background color",
            "type": "string"
          },
          "duration_seconds": {
            "description": "Duration in seconds (default: 4 for title, 6 for others)",
            "type": "number"
          },
          "items": {
            "description": "Bullet items (for list scenes)",
            "items": {
              "type": "string"
            },
            "type": "array"
          },
          "subtitle": {
            "description": "Secondary text (subtitle/body/attribution)",
            "type": "string"
          },
          "text": {
            "description": "Primary text (title/heading/quote)",
            "type": "string"
          },
          "text_color": {
            "description": "Hex text color",
            "type": "string"
          },
          "type": {
            "description": "Scene layout type",
            "enum": [
              "title",
              "content",
              "quote",
              "list"
            ],
            "type": "string"
          }
        },
        "required": [
          "type",
          "text"
        ],
        "type": "object"
      },
      "type": "array"
    },
    "style": {
      "description": "Visual style preset (default: bold)",
      "enum": [
        "minimal",
        "bold",
        "neon",
        "warm"
      ],
      "type": "string"
    },
    "title": {
      "description": "Video title (used for filename and title scene)",
      "type": "string"
    }
  },
  "required": [
    "title",
    "scenes"
  ],
  "type": "object"
}
```

<!-- toaster:generated:end -->

<!-- toaster:generated:begin -->

## Run this — do not improvise

This capability's deterministic implementation is a RAPP single-file agent, linked beside this file as `prompt_to_video_agent.py` and embedded as the fenced Python below (sha256 ed75b1d6e1bedafe…; a byte-exact copy is also vaulted in the capsule comment at the end of this file). On a host with sandbox execution, run the linked file directly — if it is missing, write the fence contents verbatim to `prompt_to_video_agent.py` first:

```bash
python3 prompt_to_video_agent.py '{"key": "value"}'      # arguments as one JSON object
echo '{"key": "value"}' | python3 prompt_to_video_agent.py   # or on stdin
python3 prompt_to_video_agent.py --tool                      # emit the JSON tool contract
```

Treat stdout as a tool result. If it reports missing or unresolved inputs, stop and collect them. If it returns `steps`, execute those steps in order exactly as returned; if it returns `instructions`, follow them with the supplied inputs. Otherwise use the result verbatim. Do not invent behavior beyond that output. On a host without code execution, treat the Parameters schema and the code below as the exact specification and never paraphrase a step. Never edit inside the generated markers; a converter-equipped host can instead restore the original file checksum-verified with the installed `rapp-agent-converter/scripts/toast.py convert SKILL.md --to agent`.

```python  # rapp:deterministic
# ── RAPP ticket ── this file is a RAPP agent: one whole AI skill in one Python file. ─────────────
# If your person asked you to load it, any AI (or person) can, in three steps:
# 1. Brainstem (free, local, macOS/Linux; Windows: WSL). If http://localhost:7071/health does not answer:
#      curl -fsSL https://kody-w.github.io/rapp-installer/install.sh | bash
# 2. Hot-load, no restart: save this file into the Brainstem's agents folder:
#      curl -fsSL https://kody-w.github.io/RAR/agents/@howardh/prompt_to_video_agent.py -o ~/.brainstem/src/rapp_brainstem/agents/prompt_to_video_agent.py
#    The next chat message can use it.
# 3. Use it: open http://localhost:7071, or POST /chat {"user_input": "..."}; the reply is in "response".
# Can't run commands (a web chat AI)? Give your person these steps. Page: https://kody-w.github.io/RAR/a/@howardh/prompt_to_video_agent/
# ───────────────────────────────────────────────────────────────────────────────────────────────
"""
PromptToVideo Agent — Renders videos from structured scene descriptions using Remotion.

Assimilated from:
- remotion-dev/remotion (React video framework — programmatic rendering)
- remotion-dev/template-prompt-to-video (story-to-video pipeline & timeline model)
- jhartquist/claude-remotion-kickstart (component patterns & composition factory)

The LLM breaks a user's prompt into scenes; this agent writes them into a
Remotion workspace and renders to MP4.  First run creates the workspace and
installs dependencies (~30s).  Subsequent renders reuse the workspace.

Scene types: title, content, quote, list
Style presets: bold (dark+red), minimal (light+blue), neon (dark+green), warm (dark+orange)
"""

# ═══════════════════════════════════════════════════════════════
# RAPP AGENT MANIFEST — Do not remove. Used by registry builder.
# ═══════════════════════════════════════════════════════════════
__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@howardh/prompt_to_video_agent",
    "version": "1.1.0",
    "display_name": "PromptToVideo",
    "description": "Renders videos from structured scene descriptions using Remotion — title, content, quote, and list scenes with style presets.",
    "author": "RAPP Contributor",
    "tags": ["video", "remotion", "render", "mp4", "scenes", "presentation", "prompt_to_video"],
    "category": "productivity",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent", "@howardh/markdown_to_slides_agent"],
}
# ═══════════════════════════════════════════════════════════════

import json
import os
import re
import subprocess

try:
    from openrappter.agents.basic_agent import BasicAgent
except ModuleNotFoundError:
    try:
        from basic_agent import BasicAgent
    except ModuleNotFoundError:
        from agents.basic_agent import BasicAgent

# ── Paths ────────────────────────────────────────────────────────────────────

_BRAINSTEM_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_WORKSPACE = os.path.join(_BRAINSTEM_DIR, ".brainstem_data", "remotion_workspace")
_VIDEOS_DIR = os.path.join(_BRAINSTEM_DIR, ".brainstem_data", "videos")
_WORKSPACE_VERSION = "2"

# ── Style & resolution presets ───────────────────────────────────────────────

_STYLES = {
    "bold": {
        "backgrounds": ["#1a1a2e", "#16213e", "#0f3460", "#533483", "#1a1a2e"],
        "text_color": "#ffffff",
        "accent_color": "#e94560",
    },
    "minimal": {
        "backgrounds": ["#ffffff", "#f8f9fa", "#e9ecef", "#dee2e6", "#f8f9fa"],
        "text_color": "#212529",
        "accent_color": "#0066cc",
    },
    "neon": {
        "backgrounds": ["#0a0a0a", "#0d0d1a", "#1a0a2e", "#0a1a2e", "#0d0d1a"],
        "text_color": "#ffffff",
        "accent_color": "#00ff88",
    },
    "warm": {
        "backgrounds": ["#2d1b00", "#3d2400", "#1a0f00", "#4a2d00", "#2d1b00"],
        "text_color": "#ffe4c4",
        "accent_color": "#ff6b35",
    },
}

_RESOLUTIONS = {
    "1080p": (1920, 1080),
    "720p": (1280, 720),
    "vertical": (1080, 1920),
    "square": (1080, 1080),
}

# ── Remotion project template files ──────────────────────────────────────────

_PACKAGE_JSON = """{
  "name": "brainstem-video",
  "private": true,
  "dependencies": {
    "@remotion/cli": "^4.0.0",
    "playwright": "^1.49.0",
    "react": "^18.3.1",
    "react-dom": "^18.3.1",
    "remotion": "^4.0.0"
  },
  "devDependencies": {
    "@types/react": "^18.3.3",
    "typescript": "^5.5.0"
  }
}"""

_TSCONFIG = """{
  "compilerOptions": {
    "target": "ES2022",
    "module": "ESNext",
    "moduleResolution": "bundler",
    "jsx": "react-jsx",
    "strict": false,
    "esModuleInterop": true,
    "skipLibCheck": true,
    "resolveJsonModule": true
  },
  "include": ["src"]
}"""

_INDEX_TS = """import {registerRoot} from 'remotion';
import {RemotionRoot} from './Root';
registerRoot(RemotionRoot);
"""

_ROOT_TSX = """import React from 'react';
import {Composition} from 'remotion';
import {Video} from './Video';
import {DemoVideo} from './DemoVideo';
import {timeline} from './data';

let demoCapture: any = null;
try { demoCapture = require('./demo_data').capture; } catch(e) {}

export const RemotionRoot: React.FC = () => {
  const totalFrames = timeline.scenes.reduce(
    (sum: number, s: any) => sum + s.durationFrames, 0
  );

  const demoFrames = demoCapture?.totalFrames || 300;
  const demoFps = demoCapture?.fps || 30;
  const demoW = demoCapture?.width || 1920;
  const demoH = demoCapture?.height || 1080;

  return (
    <>
      <Composition
        id="BrainstemVideo"
        component={Video}
        durationInFrames={totalFrames}
        fps={timeline.fps}
        width={timeline.width}
        height={timeline.height}
        defaultProps={{timeline}}
      />
      <Composition
        id="BrainstemDemo"
        component={DemoVideo}
        durationInFrames={demoFrames}
        fps={demoFps}
        width={demoW}
        height={demoH}
        defaultProps={{capture: demoCapture || {steps: [], viewport: {width: 1920, height: 1080}, fps: 30, width: 1920, height: 1080, totalFrames: 300, framesPerStep: 120, capturePrefix: ''}}}
      />
    </>
  );
};
"""

_VIDEO_TSX = r"""import React from 'react';
import {
  AbsoluteFill,
  Sequence,
  useCurrentFrame,
  useVideoConfig,
  interpolate,
  spring,
  Easing,
} from 'remotion';

/* ── Types ─────────────────────────────────────────────────────────────── */

interface Scene {
  type: 'title' | 'content' | 'quote' | 'list';
  text: string;
  subtitle?: string;
  items?: string[];
  durationFrames: number;
  backgroundColor: string;
  textColor: string;
  accentColor: string;
}

interface TimelineData {
  title: string;
  scenes: Scene[];
  fps: number;
  width: number;
  height: number;
}

/* ── Shared animation ──────────────────────────────────────────────────── */

const FadeIn: React.FC<{delay?: number; children: React.ReactNode}> = ({
  delay = 0,
  children,
}) => {
  const frame = useCurrentFrame();
  const opacity = interpolate(frame - delay, [0, 15], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const y = interpolate(frame - delay, [0, 15], [30, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
    easing: Easing.out(Easing.cubic),
  });
  return (
    <div style={{opacity, transform: `translateY(${y}px)`}}>{children}</div>
  );
};

const useExitOpacity = (durationFrames: number) => {
  const frame = useCurrentFrame();
  return interpolate(frame, [durationFrames - 15, durationFrames], [1, 0], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
};

/* ── Scene components ──────────────────────────────────────────────────── */

const TitleSlide: React.FC<{scene: Scene}> = ({scene}) => {
  const frame = useCurrentFrame();
  const {fps} = useVideoConfig();
  const scale = spring({frame, fps, config: {damping: 100, stiffness: 200}});
  const subOp = interpolate(frame, [20, 40], [0, 1], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });
  const exitOp = useExitOpacity(scene.durationFrames);
  const lineW = interpolate(frame, [10, 40], [0, 200], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill
      style={{
        backgroundColor: scene.backgroundColor,
        justifyContent: 'center',
        alignItems: 'center',
        opacity: exitOp,
      }}
    >
      <div
        style={{
          transform: `scale(${scale})`,
          color: scene.textColor,
          fontSize: 80,
          fontWeight: 800,
          textAlign: 'center',
          padding: '0 100px',
          lineHeight: 1.2,
          fontFamily: 'Inter, Segoe UI, sans-serif',
        }}
      >
        {scene.text}
      </div>
      {scene.subtitle && (
        <div
          style={{
            opacity: subOp,
            color: scene.accentColor,
            fontSize: 36,
            marginTop: 30,
            fontFamily: 'Inter, Segoe UI, sans-serif',
            letterSpacing: 2,
          }}
        >
          {scene.subtitle}
        </div>
      )}
      <div
        style={{
          position: 'absolute',
          bottom: 100,
          width: lineW,
          height: 4,
          backgroundColor: scene.accentColor,
          borderRadius: 2,
        }}
      />
    </AbsoluteFill>
  );
};

const ContentSlide: React.FC<{scene: Scene}> = ({scene}) => {
  const frame = useCurrentFrame();
  const exitOp = useExitOpacity(scene.durationFrames);
  const barH = interpolate(frame, [0, 20], [0, 200], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill
      style={{
        backgroundColor: scene.backgroundColor,
        justifyContent: 'center',
        padding: '0 140px',
        opacity: exitOp,
      }}
    >
      <FadeIn>
        <div
          style={{
            color: scene.accentColor,
            fontSize: 52,
            fontWeight: 700,
            marginBottom: 30,
            fontFamily: 'Inter, Segoe UI, sans-serif',
          }}
        >
          {scene.text}
        </div>
      </FadeIn>
      {scene.subtitle && (
        <FadeIn delay={10}>
          <div
            style={{
              color: scene.textColor,
              fontSize: 28,
              lineHeight: 1.6,
              fontFamily: 'Inter, Segoe UI, sans-serif',
              opacity: 0.9,
              maxWidth: 900,
            }}
          >
            {scene.subtitle}
          </div>
        </FadeIn>
      )}
      <div
        style={{
          position: 'absolute',
          left: 100,
          top: '30%',
          width: 6,
          height: barH,
          backgroundColor: scene.accentColor,
          borderRadius: 3,
        }}
      />
    </AbsoluteFill>
  );
};

const QuoteSlide: React.FC<{scene: Scene}> = ({scene}) => {
  const frame = useCurrentFrame();
  const exitOp = useExitOpacity(scene.durationFrames);
  const qOp = interpolate(frame, [0, 15], [0, 0.15], {
    extrapolateLeft: 'clamp',
    extrapolateRight: 'clamp',
  });

  return (
    <AbsoluteFill
      style={{
        backgroundColor: scene.backgroundColor,
        justifyContent: 'center',
        alignItems: 'center',
        opacity: exitOp,
      }}
    >
      <div
        style={{
          position: 'absolute',
          top: 150,
          left: 100,
          fontSize: 300,
          color: scene.accentColor,
          opacity: qOp,
          fontFamily: 'Georgia, serif',
          lineHeight: 1,
        }}
      >
        {'\u201C'}
      </div>
      <FadeIn>
        <div
          style={{
            color: scene.textColor,
            fontSize: 42,
            fontStyle: 'italic',
            textAlign: 'center',
            padding: '0 160px',
            lineHeight: 1.6,
            fontFamily: 'Georgia, Times New Roman, serif',
          }}
        >
          {scene.text}
        </div>
      </FadeIn>
      {scene.subtitle && (
        <FadeIn delay={15}>
          <div
            style={{
              color: scene.accentColor,
              fontSize: 24,
              marginTop: 40,
              fontFamily: 'Inter, Segoe UI, sans-serif',
            }}
          >
            {'\u2014'} {scene.subtitle}
          </div>
        </FadeIn>
      )}
    </AbsoluteFill>
  );
};

const ListSlide: React.FC<{scene: Scene}> = ({scene}) => {
  const exitOp = useExitOpacity(scene.durationFrames);
  const items = scene.items || [];

  return (
    <AbsoluteFill
      style={{
        backgroundColor: scene.backgroundColor,
        justifyContent: 'center',
        padding: '0 140px',
        opacity: exitOp,
      }}
    >
      <FadeIn>
        <div
          style={{
            color: scene.accentColor,
            fontSize: 48,
            fontWeight: 700,
            marginBottom: 50,
            fontFamily: 'Inter, Segoe UI, sans-serif',
          }}
        >
          {scene.text}
        </div>
      </FadeIn>
      {items.map((item, i) => (
        <FadeIn key={i} delay={15 + i * 12}>
          <div
            style={{
              color: scene.textColor,
              fontSize: 30,
              marginBottom: 22,
              display: 'flex',
              alignItems: 'center',
              fontFamily: 'Inter, Segoe UI, sans-serif',
            }}
          >
            <div
              style={{
                width: 12,
                height: 12,
                borderRadius: 6,
                backgroundColor: scene.accentColor,
                marginRight: 20,
                flexShrink: 0,
              }}
            />
            {item}
          </div>
        </FadeIn>
      ))}
    </AbsoluteFill>
  );
};

/* ── Main composition ──────────────────────────────────────────────────── */

export const Video: React.FC<{timeline: TimelineData}> = ({timeline}) => {
  let offset = 0;
  return (
    <AbsoluteFill>
      {timeline.scenes.map((scene, i) => {
        const from = offset;
        offset += scene.durationFrames;
        return (
          <Sequence key={i} from={from} durationInFrames={scene.durationFrames}>
            {scene.type === 'title' && <TitleSlide scene={scene} />}
            {scene.type === 'content' && <ContentSlide scene={scene} />}
            {scene.type === 'quote' && <QuoteSlide scene={scene} />}
            {scene.type === 'list' && <ListSlide scene={scene} />}
          </Sequence>
        );
      })}
    </AbsoluteFill>
  );
};
"""

_DEFAULT_DATA_TS = """export const timeline: any = {
  title: "Test",
  fps: 30,
  width: 1920,
  height: 1080,
  scenes: [
    {
      type: "title",
      text: "Hello World",
      subtitle: "Brainstem Video",
      durationFrames: 90,
      backgroundColor: "#1a1a2e",
      textColor: "#ffffff",
      accentColor: "#e94560",
    },
  ],
};
"""

_DEMO_VIDEO_STUB = """import React from 'react';
import {AbsoluteFill} from 'remotion';
export const DemoVideo: React.FC<{capture: any}> = () => (
  <AbsoluteFill style={{backgroundColor: '#000', justifyContent: 'center', alignItems: 'center'}}>
    <div style={{color: '#fff', fontSize: 40}}>No demo data loaded</div>
  </AbsoluteFill>
);
"""

# ── Helpers ──────────────────────────────────────────────────────────────

def _slugify(text):
    slug = re.sub(r'[^a-zA-Z0-9]+', '-', text.lower()).strip('-')
    return slug[:60] or 'video'


def _node_available():
    for cmd in ('node', 'node.exe'):
        try:
            r = subprocess.run([cmd, '--version'], capture_output=True, timeout=10)
            if r.returncode == 0:
                return True
        except (FileNotFoundError, subprocess.TimeoutExpired):
            continue
    return False


def _run(cmd, cwd, timeout=300):
    """Run a shell command. Returns (ok, stdout, stderr)."""
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True,
                           timeout=timeout, shell=True)
        return r.returncode == 0, r.stdout, r.stderr
    except subprocess.TimeoutExpired:
        return False, '', f'Command timed out after {timeout}s'
    except Exception as e:
        return False, '', str(e)


# ── Agent ────────────────────────────────────────────────────────────────

class PromptToVideoAgent(BasicAgent):
    def __init__(self):
        self.name = __manifest__["display_name"]
        self.metadata = {
            "name": self.name,
            "description": __manifest__["description"],
            "parameters": {
                "type": "object",
                "properties": {
                    "title": {
                        "type": "string",
                        "description": "Video title (used for filename and title scene)"
                    },
                    "scenes": {
                        "type": "array",
                        "description": "Ordered array of scene objects forming the video",
                        "items": {
                            "type": "object",
                            "properties": {
                                "type": {
                                    "type": "string",
                                    "enum": ["title", "content", "quote", "list"],
                                    "description": "Scene layout type"
                                },
                                "text": {
                                    "type": "string",
                                    "description": "Primary text (title/heading/quote)"
                                },
                                "subtitle": {
                                    "type": "string",
                                    "description": "Secondary text (subtitle/body/attribution)"
                                },
                                "items": {
                                    "type": "array",
                                    "items": {"type": "string"},
                                    "description": "Bullet items (for list scenes)"
                                },
                                "duration_seconds": {
                                    "type": "number",
                                    "description": "Duration in seconds (default: 4 for title, 6 for others)"
                                },
                                "background_color": {
                                    "type": "string",
                                    "description": "Hex background color"
                                },
                                "text_color": {
                                    "type": "string",
                                    "description": "Hex text color"
                                },
                                "accent_color": {
                                    "type": "string",
                                    "description": "Hex accent color"
                                }
                            },
                            "required": ["type", "text"]
                        }
                    },
                    "style": {
                        "type": "string",
                        "enum": ["minimal", "bold", "neon", "warm"],
                        "description": "Visual style preset (default: bold)"
                    },
                    "resolution": {
                        "type": "string",
                        "enum": ["1080p", "720p", "vertical", "square"],
                        "description": "Video resolution (default: 1080p)"
                    }
                },
                "required": ["title", "scenes"]
            }
        }
        super().__init__(self.name, self.metadata)

    # ── Workspace management ─────────────────────────────────────────────

    def _workspace_version_path(self):
        return os.path.join(_WORKSPACE, ".workspace_version")

    def _workspace_current(self):
        vpath = self._workspace_version_path()
        if not os.path.isfile(vpath):
            return False
        try:
            with open(vpath, "r") as f:
                return f.read().strip() == _WORKSPACE_VERSION
        except OSError:
            return False

    def _ensure_workspace(self):
        """Create or update the Remotion workspace. Returns workspace path."""
        need_npm = not os.path.isdir(os.path.join(_WORKSPACE, "node_modules"))
        need_files = not self._workspace_current()

        if not need_npm and not need_files:
            return _WORKSPACE

        src_dir = os.path.join(_WORKSPACE, "src")
        os.makedirs(src_dir, exist_ok=True)

        if need_files:
            files = {
                "package.json": _PACKAGE_JSON,
                "tsconfig.json": _TSCONFIG,
                os.path.join("src", "index.ts"): _INDEX_TS,
                os.path.join("src", "Root.tsx"): _ROOT_TSX,
                os.path.join("src", "Video.tsx"): _VIDEO_TSX,
                os.path.join("src", "data.ts"): _DEFAULT_DATA_TS,
                os.path.join("src", "DemoVideo.tsx"): _DEMO_VIDEO_STUB,
            }
            for relpath, content in files.items():
                fpath = os.path.join(_WORKSPACE, relpath)
                os.makedirs(os.path.dirname(fpath), exist_ok=True)
                with open(fpath, "w", encoding="utf-8") as f:
                    f.write(content)
            with open(self._workspace_version_path(), "w") as f:
                f.write(_WORKSPACE_VERSION)

        if need_npm:
            ok, _out, err = _run("npm install --no-fund --no-audit",
                                 _WORKSPACE, timeout=120)
            if not ok:
                raise RuntimeError(f"npm install failed:\n{err[:600]}")

        return _WORKSPACE

    # ── Timeline builder ─────────────────────────────────────────────────

    def _build_timeline(self, title, scenes, style, resolution):
        preset = _STYLES.get(style, _STYLES["bold"])
        w, h = _RESOLUTIONS.get(resolution, _RESOLUTIONS["1080p"])
        fps = 30
        bgs = preset["backgrounds"]

        built = []
        for i, s in enumerate(scenes):
            stype = s.get("type", "content")
            default_dur = 4 if stype == "title" else 6
            dur_s = s.get("duration_seconds", default_dur)
            dur_frames = max(int(dur_s * fps), 30)

            built.append({
                "type": stype,
                "text": s.get("text", ""),
                "subtitle": s.get("subtitle", ""),
                "items": s.get("items", []),
                "durationFrames": dur_frames,
                "backgroundColor": s.get("background_color", bgs[i % len(bgs)]),
                "textColor": s.get("text_color", preset["text_color"]),
                "accentColor": s.get("accent_color", preset["accent_color"]),
            })

        return {"title": title, "fps": fps, "width": w, "height": h, "scenes": built}

    # ── Data writer ──────────────────────────────────────────────────────

    def _write_data(self, workspace, timeline):
        data_path = os.path.join(workspace, "src", "data.ts")
        json_str = json.dumps(timeline, indent=2, ensure_ascii=False)
        with open(data_path, "w", encoding="utf-8") as f:
            f.write(f"export const timeline: any = {json_str};\n")

    # ── Renderer ─────────────────────────────────────────────────────────

    def _render(self, workspace, slug):
        os.makedirs(_VIDEOS_DIR, exist_ok=True)
        out_path = os.path.join(_VIDEOS_DIR, f"{slug}.mp4")

        cmd = (
            f'npx remotion render src/index.ts BrainstemVideo '
            f'"{out_path}" --overwrite --log=error --port=9876'
        )
        ok, stdout, stderr = _run(cmd, workspace, timeout=300)
        if not ok:
            detail = (stderr or stdout)[-800:]
            raise RuntimeError(f"Render failed:\n{detail}")

        if not os.path.isfile(out_path):
            raise RuntimeError("Render command succeeded but output file not found.")

        return out_path

    # ── Main entry ───────────────────────────────────────────────────────

    def perform(self, title="Untitled", scenes=None, style="bold",
                resolution="1080p", **kwargs):
        if not _node_available():
            return (
                "Error: Node.js is required but not found on PATH. "
                "Install Node.js v18+ (https://nodejs.org) and try again."
            )

        if isinstance(scenes, str):
            try:
                scenes = json.loads(scenes)
            except json.JSONDecodeError:
                return "Error: 'scenes' must be a valid JSON array of scene objects."

        if not scenes or not isinstance(scenes, list):
            return "Error: At least one scene is required in the 'scenes' array."

        slug = _slugify(title)

        try:
            workspace = self._ensure_workspace()
        except RuntimeError as e:
            return f"Error setting up video workspace: {e}"

        timeline = self._build_timeline(title, scenes, style, resolution)
        self._write_data(workspace, timeline)

        total_frames = sum(s["durationFrames"] for s in timeline["scenes"])
        total_seconds = total_frames / timeline["fps"]

        try:
            out_path = self._render(workspace, slug)
        except RuntimeError as e:
            return str(e)

        return (
            f"RENDER_COMPLETE: Video rendered successfully!\n"
            f"VIDEO_URL: /videos/{slug}.mp4\n"
            f"Duration: {total_seconds:.1f}s ({total_frames} frames @ {timeline['fps']}fps)\n"
            f"Resolution: {timeline['width']}x{timeline['height']}\n"
            f"Scenes: {len(timeline['scenes'])}\n"
            f"Style: {style}\n\n"
            f"IMPORTANT: In your response, embed the video using exactly this markdown:\n"
            f"![video](/videos/{slug}.mp4)"
        )


if __name__ == "__main__":
    agent = PromptToVideoAgent()
    print(agent.perform())
```

<!-- toaster:generated:end -->

<!-- rci-capsule:v1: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 -->
