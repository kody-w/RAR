"""Stage 1 of the official run: paint one sheet per public RAR card with the local Brainstem's Copilot sign-in.
Resumable: a card whose sheet exists is skipped. Run with the Brainstem's Python. Sheets go to ~/.rar/sheets/."""
import base64, importlib.util, json, os, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
RAR = sys.argv[1]; LIMIT = int(sys.argv[2]) if len(sys.argv) > 2 else 10**9; WORKERS = int(sys.argv[3]) if len(sys.argv) > 3 else 3
sys.path.insert(0, os.path.join(RAR, "cards"))
import rar_card as rc
spec = importlib.util.spec_from_file_location("all_models", os.path.join(RAR, "cards", "press", "all_models_agent.py"))
am = importlib.util.module_from_spec(spec); spec.loader.exec_module(am)
OUT = os.path.expanduser("~/.rar/sheets"); os.makedirs(OUT, mode=0o700, exist_ok=True)
cards = [c for c in json.load(open(os.path.join(RAR, "api/v1/cards.json")))["cards"] if c.get("verified")]
holo = json.load(open(os.path.join(RAR, "cards/holo_cards.json")))
todo = [c for c in cards if not os.path.exists(os.path.join(OUT, rc.card_id(c) + ".png"))][:LIMIT]
print(f"{len(cards)} official cards; {len(todo)} to paint", flush=True)
lock = threading.Lock(); done = [0]
import ast, re
reg = {a["name"]: a for a in json.load(open(os.path.join(RAR, "registry.json")))["agents"]}
aud = json.load(open(os.path.join(RAR, "api/v1/audience/map.json")))["map"]
SERIES = json.load(open(os.path.join(RAR, "cards/faces/first-edition/pack.json")))["prompt"]
G = rc.genres(); WX = {"at": 0, "words": "unknown"}
def weather():   # read at most every ten minutes, from this Mac's own setting (rar_card.weather_here)
    with lock:
        if time.time() - WX["at"] > 600: WX.update(at=time.time(), words=rc.weather_here())
        return WX["words"]
def card_words(c):   # the card's own layer: from its agent.py (name, description, docstring), or a stack's record
    e = reg.get(c["name"]); h = holo.get(c["name"], {})
    bits = [c["title"] + ".", c.get("what", "")]
    for p in c.get("files", {}):
        if p.endswith(".py") and e:
            try:
                doc = ast.get_docstring(ast.parse(open(os.path.join(RAR, p), encoding="utf-8").read())) or ""
                for para in doc.split("\n\n"):   # the first paragraph that adds something of its own
                    para = " ".join(para.split())
                    if para and c.get("what", "")[:40] not in para and not re.search(r"AGGREGATED|upstream|manifest|RAPP ticket", para):
                        bits.append(para[:300]); break
            except Exception: pass
            break
    if h.get("flavor_text"): bits.append("Mood: " + h["flavor_text"])
    return " ".join(b for b in bits if b)[:700]
def layers_for(c):
    e = reg.get(c["name"]) or {"name": c["name"], "title": c["title"], "tags": c.get("what", "").lower().split()}
    return rc.prompt_layers(SERIES, rc.genre_of(e, aud.get(c["name"], "x"), G), card_words(c), weather=weather(), g=G)
def paint(c):
    path = os.path.join(OUT, rc.card_id(c) + ".png")
    for attempt in range(3):
        try:
            L = layers_for(c)   # the moment is the moment of this call
            d = am._post("/images/generations", {"model": "gpt-image-2.5-flare", "prompt": rc.compose_prompt(L), "size": rc.STAMP["ask"], "n": 1}, timeout=240)
            png = base64.b64decode(d["data"][0]["b64_json"])
            open(path[:-4] + ".layers.json", "w").write(json.dumps({"model": "gpt-image-2.5-flare", "layers": L}, indent=1))
            tmp = path + ".part"; open(tmp, "wb").write(png); os.replace(tmp, path)
            with lock:
                done[0] += 1; print(f"[{done[0]}/{len(todo)}] {c['name']} {len(png)//1024} KB", flush=True)
            return
        except Exception as e:
            msg = str(e)[:160]
            with lock: print(f"retry {attempt+1} {c['name']}: {msg}", flush=True)
            time.sleep(10 * (attempt + 1) * (6 if "429" in msg else 1))
    with lock: print(f"FAILED {c['name']}", flush=True)
with ThreadPoolExecutor(WORKERS) as ex:
    list(ex.map(paint, todo))
print("painted", done[0], flush=True)
