"""Lay RAR's sample card egg (CARDS.md §8.14): the pilot card's own agent, a live face (sample/ui.html, an aurora that
reads window.RAR_CARD) and a 3D model (a faceted shard on a gold band, written here as two self-contained GLBs, a full
cut and a lite one). It is a sample: unsigned, under a rappid whose key is public (below), so it proves nothing.

A real card's model comes from Blender: File > Export > glTF 2.0, "glTF Binary (.glb)", images packed in. Then:
    python cards/rar_card.py egg <card> <ui.html> <your rappid> <by> <license> model.glb --lite model.lite.glb --size 12

    python cards/press/make_sample.py
"""
import hashlib, json, math, struct, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
CARDS = HERE.parent
SAMPLE_CARD = "@aibast-library/account_intelligence"
SAMPLE_KEY = 0x5241522073616d706c652066616365   # "RAR sample face": public on purpose; it never signs
CREATED = "2026-12-12T00:00:00.000Z"


def tri_mesh(rings, sides, twist):
    """Flat-shaded triangles between rings [(y, r)], each ring a polygon of `sides`, turned by twist per ring."""
    pos, nor = [], []
    def pt(i, k):
        y, r = rings[i]; a = 2 * math.pi * k / sides + twist * i
        return (r * math.cos(a), y, r * math.sin(a))
    def face(a, b, c):
        u = [b[j] - a[j] for j in range(3)]; v = [c[j] - a[j] for j in range(3)]
        n = (u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0])
        l = math.sqrt(sum(x * x for x in n)) or 1
        for p in (a, b, c):
            pos.append(p); nor.append(tuple(x / l for x in n))
    for i in range(len(rings) - 1):
        for k in range(sides):
            a, b, c, d = pt(i, k), pt(i, k + 1), pt(i + 1, k), pt(i + 1, k + 1)
            if rings[i][1] > 0:
                face(a, c, b)
            if rings[i + 1][1] > 0:
                face(b, c, d)
    return pos, nor


def glb(meshes):
    """meshes: [(positions, normals, material)] -> GLB bytes, every buffer inside."""
    bin_, views, accs, prims, mats = b"", [], [], [], []
    for pos, nor, mat in meshes:
        for arr, target in ((pos, "POSITION"), (nor, "NORMAL")):
            data = b"".join(struct.pack("<3f", *p) for p in arr)
            views.append({"buffer": 0, "byteOffset": len(bin_), "byteLength": len(data), "target": 34962})
            acc = {"bufferView": len(views) - 1, "componentType": 5126, "count": len(arr), "type": "VEC3"}
            if target == "POSITION":
                acc["min"] = [min(p[j] for p in arr) for j in range(3)]; acc["max"] = [max(p[j] for p in arr) for j in range(3)]
            accs.append(acc); bin_ += data
        mats.append(mat)
        prims.append({"attributes": {"POSITION": len(accs) - 2, "NORMAL": len(accs) - 1}, "material": len(mats) - 1})
    g = {"asset": {"version": "2.0", "generator": "RAR make_model.py"}, "scene": 0, "scenes": [{"nodes": [0]}],
         "nodes": [{"mesh": 0, "name": "shard"}], "meshes": [{"primitives": prims}], "materials": mats,
         "accessors": accs, "bufferViews": views, "buffers": [{"byteLength": len(bin_)}]}
    js = json.dumps(g, separators=(",", ":")).encode()
    js += b" " * (-len(js) % 4); bin_ += b"\0" * (-len(bin_) % 4)
    body = struct.pack("<II", len(js), 0x4E4F534A) + js + struct.pack("<II", len(bin_), 0x004E4942) + bin_
    return b"glTF" + struct.pack("<II", 2, 12 + len(body)) + body


CRYSTAL = {"name": "crystal", "pbrMetallicRoughness": {"baseColorFactor": [0.45, 0.78, 1.0, 1.0], "metallicFactor": 0.05, "roughnessFactor": 0.08},
           "emissiveFactor": [0.04, 0.12, 0.28]}
GOLD = {"name": "gold", "pbrMetallicRoughness": {"baseColorFactor": [1.0, 0.77, 0.34, 1.0], "metallicFactor": 1.0, "roughnessFactor": 0.28}}


def main():
    sys.path.insert(0, str(CARDS))
    import rar_card as rc
    from cryptography.hazmat.primitives.asymmetric import ec
    from cryptography.hazmat.primitives import serialization
    rapp, _ = rc._reference()
    shard = [(0.0, 0.0), (0.18, 0.2), (0.32, 0.34), (0.7, 0.3), (0.88, 0.16), (1.0, 0.0)]
    band = [(0.29, 0.355), (0.35, 0.365), (0.37, 0.345)]
    full = glb([tri_mesh(shard, 24, 0.13) + (CRYSTAL,), tri_mesh(band, 48, 0) + (GOLD,)])
    lite = glb([tri_mesh([shard[0], shard[2], shard[3], shard[5]], 6, 0) + (CRYSTAL,)])
    spki = ec.derive_private_key(SAMPLE_KEY, ec.SECP256R1()).public_key().public_bytes(
        serialization.Encoding.DER, serialization.PublicFormat.SubjectPublicKeyInfo)
    rid = rapp.mint_rappid("rar", "sample-face", spki)
    cat = {c["name"]: c for c in json.loads((CARDS.parent / "api" / "v1" / "cards.json").read_text())["cards"]}
    models = {"shard.glb": full, "shard.lite.glb": lite}
    # record: the card as it was when the eggs were laid. The agent moves on; an egg holds the bytes of its own version.
    out = {"card": SAMPLE_CARD, "record": cat[SAMPLE_CARD], "about": "RAR's sample card eggs: unsigned, under a rappid whose key is public. A real card's egg is "
                                         "pinned in its signed face. 'egg' is a live face (an aurora); 'egg3d' draws the card's model offline."}
    for key, name, ui, extra in (("egg", "sample.egg", "ui.html", None), ("egg3d", "sample-3d.egg", "ui3d.html", rc.three_files())):
        blob = rc.card_egg(cat[SAMPLE_CARD], (HERE / "sample" / ui).read_bytes(), rid, CREATED, models, extra=extra)
        (CARDS / "eggs" / name).write_bytes(blob)
        out[key] = {"file": "eggs/" + name, "egg_hash": rapp.egg_address(rapp.read_egg(blob)[0]), "by": "RAR", "license": "CC0-1.0", "size_cm": "12"}
        print("wrote", "cards/eggs/" + name, len(blob), "bytes,", out[key]["egg_hash"])
    (CARDS / "eggs" / "sample.json").write_text(json.dumps(out, indent=1) + "\n")
    print(rid)


if __name__ == "__main__":
    main()
