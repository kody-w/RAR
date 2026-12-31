"""
comfyui_agent.py — generate images (SDXL) and short videos (Wan 2.2) on a ComfyUI server.

Single file, stdlib only. The workflow graphs are embedded below, so any brainstem
with a reachable ComfyUI server and the models installed can use it.

Actions
  status   server, GPU, VRAM, queue
  presets  list image presets and video modes
  image    render an image and save the PNG (waits; ~30-90 s on a mid-range GPU)
  video    queue a Wan 2.2 TI2V-5B clip from text, or animate a still (input_path);
           returns a prompt_id at once because clips take minutes
  check    collect a queued video by prompt_id (or list recent jobs)
  free     unload models and free VRAM

Environment (all optional)
  COMFYUI_URL              server URL, default http://127.0.0.1:8188
  COMFYUI_OUTPUT_DIR       where PNG/MP4 files land, default ~/comfyui_outputs
                           (or <COMFY_WORKFLOWS_DIR>/outputs when that pack exists)
  COMFYUI_SDXL_CHECKPOINT  default sd_xl_base_1.0.safetensors
  COMFYUI_WAN_UNET         default wan2.2_ti2v_5B_fp16.safetensors
  COMFYUI_WAN_TEXT_ENCODER default umt5_xxl_fp8_e4m3fn_scaled.safetensors
  COMFYUI_WAN_VAE          default wan2.2_vae.safetensors
  COMFY_WORKFLOWS_DIR      optional local preset pack with a comfy_agent.py client
                           (default ~/comfy-workflows if it exists); adds its presets

GPU swap (optional, for a GPU shared with a local LLM such as Ollama)
  COMFYUI_UNLOAD_OLLAMA    Ollama URL (e.g. http://127.0.0.1:11434); loaded models are
                           unloaded before each render so ComfyUI gets the whole GPU.
                           The LLM reloads on its next request.
  COMFYUI_START_CMD        command that starts ComfyUI; run when the server is down
  COMFYUI_STOP_WHEN_IDLE   1 = stop a ComfyUI this agent started once its queue is empty

Models are never downloaded by this agent; install them in ComfyUI first.
"""

import json
import os
import random
import subprocess
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
import uuid
from pathlib import Path

try:
    from agents.basic_agent import BasicAgent
except ImportError:  # standalone run
    class BasicAgent:
        def __init__(self, name=None, metadata=None):
            self.name, self.metadata = name, metadata or {}


__manifest__ = {
    "schema": "rapp-agent/1.0",
    "name": "@kody-w/comfyui_agent",
    "version": "1.1.0",
    "display_name": "ComfyUI",
    "description": "Renders SDXL images and queues Wan 2.2 text-to-video or image-to-video clips on a local or LAN ComfyUI server.",
    "author": "Kody Wildfeuer",
    "tags": ["comfyui", "image", "video", "sdxl", "wan", "local", "generative"],
    "category": "integrations",
    "quality_tier": "community",
    "requires_env": [],
    "dependencies": ["@rapp/basic_agent"],
    "example_call": "Make a wide banner image of a mountain range at dawn, then animate it into a 3 second clip.",
}


def _env(name, default):
    return (os.environ.get(name) or "").strip() or default


NEGATIVE_IMAGE = "low quality, blurry, artifacts, watermark, text"
NEGATIVE_VIDEO = ("blurry, low quality, distorted, deformed, static, watermark, text, "
                  "oversaturated, jpeg artifacts, extra limbs")

IMAGE_SIZES = {"square": (1024, 1024), "banner": (1344, 768), "portrait": (768, 1344)}
VIDEO_SIZES = {"720p": (1280, 704), "480p": (832, 480)}


def _sdxl_graph(prompt, width, height, seed, steps, ckpt):
    return {
        "1": {"class_type": "CheckpointLoaderSimple", "inputs": {"ckpt_name": ckpt}},
        "2": {"class_type": "CLIPTextEncode", "inputs": {"text": prompt, "clip": ["1", 1]}},
        "3": {"class_type": "CLIPTextEncode", "inputs": {"text": NEGATIVE_IMAGE, "clip": ["1", 1]}},
        "4": {"class_type": "EmptyLatentImage", "inputs": {"width": width, "height": height, "batch_size": 1}},
        "5": {"class_type": "KSampler", "inputs": {
            "seed": seed, "steps": steps, "cfg": 7.0, "sampler_name": "dpmpp_2m", "scheduler": "karras",
            "denoise": 1.0, "model": ["1", 0], "positive": ["2", 0], "negative": ["3", 0],
            "latent_image": ["4", 0]}},
        "6": {"class_type": "VAEDecode", "inputs": {"samples": ["5", 0], "vae": ["1", 2]}},
        "7": {"class_type": "SaveImage", "inputs": {"images": ["6", 0], "filename_prefix": "comfyui_agent"}},
    }


def _wan_graph(prompt, width, height, frames, seed, steps, unet, clip, vae, start_image=None):
    """Wan 2.2 TI2V-5B: text-to-video, or image-to-video when start_image is set."""
    graph = {
        "1": {"class_type": "UNETLoader", "inputs": {"unet_name": unet, "weight_dtype": "default"}},
        "2": {"class_type": "CLIPLoader", "inputs": {"clip_name": clip, "type": "wan"}},
        "3": {"class_type": "VAELoader", "inputs": {"vae_name": vae}},
        "4": {"class_type": "ModelSamplingSD3", "inputs": {"model": ["1", 0], "shift": 8.0}},
        "5": {"class_type": "CLIPTextEncode", "inputs": {"text": prompt, "clip": ["2", 0]}},
        "6": {"class_type": "CLIPTextEncode", "inputs": {"text": NEGATIVE_VIDEO, "clip": ["2", 0]}},
        "7": {"class_type": "Wan22ImageToVideoLatent", "inputs": {
            "vae": ["3", 0], "width": width, "height": height, "length": frames, "batch_size": 1}},
        "8": {"class_type": "KSampler", "inputs": {
            "model": ["4", 0], "seed": seed, "steps": steps, "cfg": 5.0, "sampler_name": "uni_pc",
            "scheduler": "simple", "positive": ["5", 0], "negative": ["6", 0], "latent_image": ["7", 0],
            "denoise": 1.0}},
        "9": {"class_type": "VAEDecode", "inputs": {"samples": ["8", 0], "vae": ["3", 0]}},
        "10": {"class_type": "CreateVideo", "inputs": {"images": ["9", 0], "fps": 24}},
        "11": {"class_type": "SaveVideo", "inputs": {
            "video": ["10", 0], "filename_prefix": "video/comfyui_agent", "format": "auto", "codec": "auto"}},
    }
    if start_image:
        graph["12"] = {"class_type": "LoadImage", "inputs": {"image": start_image}}
        graph["7"]["inputs"]["start_image"] = ["12", 0]
    return graph


class ComfyUIAgent(BasicAgent):
    def __init__(self):
        self.name = "ComfyUI"
        self.metadata = {
            "name": self.name,
            "description": (
                "Generates pictures and short video clips on the user's ComfyUI server. "
                "Actions: 'status' (server, GPU, queue); 'presets' (list image presets); "
                "'image' (render a picture, waits ~1 min, returns the PNG path); "
                "'video' (queue a Wan 2.2 clip from a text prompt, or animate a still image when "
                "input_path is given; takes 4-10 minutes so it returns a prompt_id immediately); "
                "'check' (collect a queued video by prompt_id, or list recent jobs); "
                "'free' (unload models from VRAM). If the server is down, image and video may start "
                "it themselves; just call them. Use whenever the user asks to make, render, "
                "draw, generate or animate an image or video locally. To animate a picture you "
                "just made, pass its output_path as input_path."
            ),
            "parameters": {
                "type": "object",
                "properties": {
                    "action": {"type": "string",
                               "enum": ["status", "presets", "image", "video", "check", "free"]},
                    "prompt": {"type": "string", "description": "Vivid visual description of what to generate."},
                    "preset": {"type": "string",
                               "description": "Image preset for action=image (see action=presets). Default 'square'."},
                    "input_path": {"type": "string",
                                   "description": "Local image path: first frame for video, or source image for edit-style presets."},
                    "seed": {"type": "integer", "description": "Optional seed; random if omitted."},
                    "steps": {"type": "integer", "description": "Sampler steps (image default 25, video default 20)."},
                    "seconds": {"type": "integer", "description": "Video length, 1-5 seconds at 24 fps. Default 3."},
                    "resolution": {"type": "string", "enum": list(VIDEO_SIZES),
                                   "description": "Video resolution: 720p (default) or 480p (faster)."},
                    "prompt_id": {"type": "string", "description": "Video job id for action=check."},
                },
                "required": ["action"],
            },
        }
        super().__init__(name=self.name, metadata=self.metadata)

    # ── plumbing ─────────────────────────────────────────────────────────────
    @property
    def _url(self):
        return _env("COMFYUI_URL", "http://127.0.0.1:8188").rstrip("/")

    @property
    def _out(self):
        default = self._pack / "outputs" if self._pack else Path.home() / "comfyui_outputs"
        return Path(_env("COMFYUI_OUTPUT_DIR", str(default)))

    @property
    def _pack(self):
        """Optional local preset pack (a dir with comfy_agent.py + workflows/pack.json)."""
        d = Path(_env("COMFY_WORKFLOWS_DIR", str(Path.home() / "comfy-workflows")))
        return d if (d / "comfy_agent.py").is_file() and (d / "workflows" / "pack.json").is_file() else None

    def _open(self, req, timeout):
        # No proxies: a local/LAN ComfyUI must not be routed through a system proxy.
        return urllib.request.build_opener(urllib.request.ProxyHandler({})).open(req, timeout=timeout)

    def _get(self, path, timeout=15):
        with self._open(self._url + path, timeout) as r:
            return r.read()

    def _get_json(self, path, timeout=15):
        return json.loads(self._get(path, timeout).decode())

    def _post_json(self, path, payload, timeout=30):
        req = urllib.request.Request(self._url + path, data=json.dumps(payload).encode(),
                                     headers={"Content-Type": "application/json"})
        with self._open(req, timeout) as r:
            body = r.read().decode()
        return json.loads(body) if body.strip() else {}

    def _require_models(self, folder, names):
        have = set(self._get_json(f"/models/{folder}"))
        missing = [n for n in names if n not in have]
        if missing:
            raise ValueError(f"ComfyUI is missing {folder} model(s): {', '.join(missing)}. "
                             f"Install them in ComfyUI/models/{folder} or set the COMFYUI_* env var.")

    def _upload(self, path):
        p = Path(path).expanduser()
        if not p.is_file():
            raise ValueError(f"input_path not found: {p}")
        boundary = uuid.uuid4().hex
        head = (f"--{boundary}\r\nContent-Disposition: form-data; name=\"image\"; filename=\"{p.name}\"\r\n"
                f"Content-Type: application/octet-stream\r\n\r\n").encode()
        tail = (f"\r\n--{boundary}\r\nContent-Disposition: form-data; name=\"overwrite\"\r\n\r\ntrue"
                f"\r\n--{boundary}--\r\n").encode()
        req = urllib.request.Request(self._url + "/upload/image", data=head + p.read_bytes() + tail,
                                     headers={"Content-Type": f"multipart/form-data; boundary={boundary}"})
        with self._open(req, 60) as r:
            info = json.loads(r.read().decode())
        return f"{info['subfolder']}/{info['name']}" if info.get("subfolder") else info["name"]

    def _queue(self, graph):
        resp = self._post_json("/prompt", {"prompt": graph, "client_id": str(uuid.uuid4())})
        if resp.get("node_errors"):
            raise ValueError(f"ComfyUI rejected the workflow: {json.dumps(resp['node_errors'])[:800]}")
        return resp["prompt_id"]

    def _download(self, item, subdir):
        q = urllib.parse.urlencode({"filename": item["filename"], "subfolder": item.get("subfolder", ""),
                                    "type": item.get("type", "output")})
        dest = self._out / subdir / item["filename"]
        if not dest.exists():
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(self._get(f"/view?{q}", timeout=120))
        return str(dest)

    def _jobs_file(self):
        return self._out / "video" / "jobs.json"

    def _load_jobs(self):
        try:
            return json.loads(self._jobs_file().read_text(encoding="utf-8"))
        except (OSError, ValueError):
            return {}

    def _save_jobs(self, jobs):
        self._jobs_file().parent.mkdir(parents=True, exist_ok=True)
        self._jobs_file().write_text(json.dumps(jobs, indent=2), encoding="utf-8")

    # ── GPU swap ─────────────────────────────────────────────────────────────
    def _started_file(self):
        return self._out / ".comfyui_agent_started.json"

    def _prepare_gpu(self):
        """Free the GPU from a local LLM and make sure ComfyUI is up. Returns notes."""
        notes = []
        ollama = _env("COMFYUI_UNLOAD_OLLAMA", "").rstrip("/")
        if ollama:
            try:
                with self._open(ollama + "/api/ps", 5) as r:
                    loaded = json.loads(r.read().decode()).get("models", [])
                for m in loaded:
                    req = urllib.request.Request(ollama + "/api/generate",
                                                 data=json.dumps({"model": m["name"], "keep_alive": 0}).encode(),
                                                 headers={"Content-Type": "application/json"})
                    with self._open(req, 60) as r:
                        r.read()
                    notes.append(f"unloaded {m['name']} from Ollama")
            except Exception as e:
                notes.append(f"could not unload Ollama models: {e}")
        try:
            self._get("/system_stats", 5)
            return notes
        except urllib.error.URLError:
            cmd = _env("COMFYUI_START_CMD", "")
            if not cmd:
                raise
        flags = 0x00000008 | 0x00000200 | 0x08000000 if os.name == "nt" else 0  # detached, new group, no window
        proc = subprocess.Popen(cmd, shell=True, stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                stderr=subprocess.DEVNULL, creationflags=flags,
                                start_new_session=(os.name != "nt"))
        self._started_file().parent.mkdir(parents=True, exist_ok=True)
        self._started_file().write_text(json.dumps({"pid": proc.pid}), encoding="utf-8")
        deadline = time.time() + 240
        while time.time() < deadline:
            try:
                self._get("/system_stats", 5)
                notes.append("started ComfyUI")
                return notes
            except urllib.error.URLError:
                if proc.poll() is not None:
                    raise RuntimeError("COMFYUI_START_CMD exited before ComfyUI came up")
                time.sleep(3)
        raise RuntimeError("ComfyUI did not come up within 4 minutes of COMFYUI_START_CMD")

    def _stop_if_idle(self):
        """Stop a ComfyUI this agent started, once nothing is queued. Returns a note or None."""
        if _env("COMFYUI_STOP_WHEN_IDLE", "").lower() not in ("1", "true", "yes"):
            return None
        try:
            pid = json.loads(self._started_file().read_text(encoding="utf-8"))["pid"]
        except (OSError, ValueError, KeyError):
            return None  # not ours to stop
        try:
            queue = self._get_json("/queue", 5)
            if queue.get("queue_running") or queue.get("queue_pending"):
                return None
        except urllib.error.URLError:
            pass
        if os.name == "nt":
            subprocess.run(["taskkill", "/T", "/F", "/PID", str(pid)], capture_output=True)
        else:
            import signal
            try:
                os.killpg(pid, signal.SIGTERM)
            except OSError:
                pass
        self._started_file().unlink(missing_ok=True)
        return "stopped ComfyUI to free the GPU"

    # ── dispatch ─────────────────────────────────────────────────────────────
    def perform(self, **kwargs):
        action = str(kwargs.get("action") or "status").lower()
        handler = getattr(self, f"_do_{action}", None)
        if handler is None:
            return json.dumps({"status": "error", "message": f"unknown action '{action}'"})
        try:
            return json.dumps(handler(**kwargs))
        except urllib.error.URLError as e:
            return json.dumps({"status": "error",
                               "message": f"ComfyUI is not reachable at {self._url} ({e.reason if hasattr(e, 'reason') else e}). "
                                          "Start ComfyUI or set COMFYUI_URL."})
        except Exception as e:
            return json.dumps({"status": "error", "message": f"{type(e).__name__}: {e}"})

    # ── actions ──────────────────────────────────────────────────────────────
    def _do_status(self, **_):
        stats = self._get_json("/system_stats")
        queue = self._get_json("/queue")
        dev = (stats.get("devices") or [{}])[0]
        return {"status": "ok", "url": self._url,
                "comfyui_version": stats.get("system", {}).get("comfyui_version"),
                "gpu": dev.get("name"), "vram_free_gb": round(dev.get("vram_free", 0) / 2**30, 1),
                "running": len(queue.get("queue_running", [])), "pending": len(queue.get("queue_pending", [])),
                "local_preset_pack": str(self._pack) if self._pack else None}

    def _do_presets(self, **_):
        presets = [{"id": k, "width": w, "height": h, "source": "built-in"} for k, (w, h) in IMAGE_SIZES.items()]
        if self._pack:
            pack = json.loads((self._pack / "workflows" / "pack.json").read_text(encoding="utf-8"))
            items = pack.get("presets", pack) if isinstance(pack, dict) else pack
            presets = [{"id": p.get("id"), "title": p.get("title"), "description": p.get("description"),
                        **(p.get("dimensions") or {}), "needs_input": p.get("requires_input", False),
                        "source": "local pack"} for p in items if isinstance(p, dict)]
        return {"status": "ok", "image_presets": presets,
                "video_modes": ["text-to-video (prompt only)", "image-to-video (prompt + input_path)"]}

    def _do_image(self, **kwargs):
        if not kwargs.get("prompt"):
            return {"status": "error", "message": "image needs a prompt"}
        notes = self._prepare_gpu()
        try:
            result = self._render_image(**kwargs)
        finally:
            stopped = self._stop_if_idle()
        notes += [stopped] if stopped else []
        if notes:
            result["gpu"] = notes
        return result

    def _render_image(self, prompt=None, preset=None, input_path=None, seed=None, steps=None, **_):
        preset = preset or "square"
        seed = int(seed) if seed is not None else random.randrange(2**32)
        if self._pack:  # richer local presets with validation and receipts
            args = [sys.executable, str(self._pack / "comfy_agent.py"), "--base-url", self._url, "generate",
                    "--preset", preset, "--prompt", prompt, "--seed", str(seed),
                    "--out", str(self._out), "--json"]
            if steps:
                args += ["--steps", str(int(steps))]
            if input_path:
                args += ["--input", str(Path(input_path).expanduser())]
            proc = subprocess.run(args, cwd=str(self._pack), capture_output=True, text=True, timeout=1200)
            out = (proc.stdout or proc.stderr).strip()
            try:
                return json.loads(out)
            except ValueError:
                return {"status": "error", "exit_code": proc.returncode, "output": out[-1500:]}
        if preset not in IMAGE_SIZES:
            return {"status": "error", "message": f"preset must be one of {list(IMAGE_SIZES)}"}
        ckpt = _env("COMFYUI_SDXL_CHECKPOINT", "sd_xl_base_1.0.safetensors")
        self._require_models("checkpoints", [ckpt])
        w, h = IMAGE_SIZES[preset]
        steps = max(1, min(40, int(steps or 25)))
        pid = self._queue(_sdxl_graph(prompt, w, h, seed, steps, ckpt))
        deadline = time.time() + 900
        while time.time() < deadline:
            hist = self._get_json(f"/history/{pid}").get(pid)
            st = (hist or {}).get("status", {})
            if st.get("completed") or st.get("status_str") == "error":
                if st.get("status_str") != "success":
                    return {"status": "error", "prompt_id": pid,
                            "errors": [m[1] for m in st.get("messages", []) if m[0] == "execution_error"]}
                files = [self._download(i, "images") for n in hist["outputs"].values() for i in n.get("images", [])]
                return {"status": "success", "prompt_id": pid, "preset": preset, "seed": seed,
                        "width": w, "height": h, "output_path": files[0] if files else None}
            time.sleep(2)
        return {"status": "timeout", "prompt_id": pid, "message": "still rendering after 15 minutes"}

    def _do_video(self, prompt=None, input_path=None, seed=None, steps=None, seconds=3, resolution=None, **_):
        if not prompt:
            return {"status": "error", "message": "video needs a prompt"}
        notes = self._prepare_gpu()
        unet =_env("COMFYUI_WAN_UNET", "wan2.2_ti2v_5B_fp16.safetensors")
        clip = _env("COMFYUI_WAN_TEXT_ENCODER", "umt5_xxl_fp8_e4m3fn_scaled.safetensors")
        vae = _env("COMFYUI_WAN_VAE", "wan2.2_vae.safetensors")
        self._require_models("diffusion_models", [unet])
        self._require_models("text_encoders", [clip])
        self._require_models("vae", [vae])
        w, h = VIDEO_SIZES.get(resolution or "720p", VIDEO_SIZES["720p"])
        seconds = max(1, min(5, int(seconds or 3)))
        seed = int(seed) if seed is not None else random.randrange(2**32)
        steps = max(4, min(40, int(steps or 20)))
        start = self._upload(input_path) if input_path else None
        pid = self._queue(_wan_graph(prompt, w, h, 24 * seconds + 1, seed, steps, unet, clip, vae, start))
        mode = "image-to-video" if start else "text-to-video"
        jobs = self._load_jobs()
        jobs[pid] = {"mode": mode, "prompt": prompt, "seed": seed, "seconds": seconds,
                     "resolution": f"{w}x{h}", "input_path": input_path, "file": None,
                     "queued_at": time.strftime("%Y-%m-%dT%H:%M:%S")}
        self._save_jobs(jobs)
        result = {"status": "queued", "prompt_id": pid, "mode": mode, "seed": seed,
                  "note": f"Wan 2.2 {seconds}s at {w}x{h}; expect several minutes. "
                          "Call action=check with this prompt_id to collect the MP4."}
        if notes:
            result["gpu"] = notes
        return result

    def _do_check(self, prompt_id=None, **_):
        jobs = self._load_jobs()
        if not prompt_id:
            return {"status": "ok", "jobs": [dict(v, prompt_id=k) for k, v in list(jobs.items())[-10:]]}
        hist = self._get_json(f"/history/{prompt_id}").get(prompt_id)
        if not hist:
            queue = self._get_json("/queue")
            running = [q[1] for q in queue.get("queue_running", [])]
            pending = [q[1] for q in queue.get("queue_pending", [])]
            state = "running" if prompt_id in running else "pending" if prompt_id in pending else "unknown"
            return {"status": state, "prompt_id": prompt_id,
                    "queue_position": pending.index(prompt_id) + 1 if state == "pending" else None}
        st = hist.get("status", {})
        if st.get("status_str") != "success":
            return {"status": st.get("status_str", "running"), "prompt_id": prompt_id,
                    "errors": [m[1] for m in st.get("messages", []) if m[0] == "execution_error"]}
        for node in hist.get("outputs", {}).values():
            for item in node.get("images", []):
                if item["filename"].lower().endswith((".mp4", ".webm", ".mkv")):
                    path = self._download(item, "video")
                    if prompt_id in jobs:
                        jobs[prompt_id]["file"] = path
                        self._save_jobs(jobs)
                    result = {"status": "success", "prompt_id": prompt_id, "output_path": path,
                              "metadata": item.get("metadata")}
                    stopped = self._stop_if_idle()
                    if stopped:
                        result["gpu"] = [stopped]
                    return result
        return {"status": "error", "prompt_id": prompt_id, "message": "job finished without a video file"}

    def _do_free(self, **_):
        queue = self._get_json("/queue")
        if queue.get("queue_running") or queue.get("queue_pending"):
            return {"status": "busy", "message": "queue not empty; not unloading models mid-job"}
        self._post_json("/free", {"unload_models": True, "free_memory": True})
        return {"status": "ok", "message": "models unloaded and memory freed"}


if __name__ == "__main__":
    agent = ComfyUIAgent()
    print(json.dumps(agent.metadata["name"]))
    print(agent.perform(action=sys.argv[1] if len(sys.argv) > 1 else "status"))