"""Download the CC0 Poly Haven textures, HDRI and models the render uses into render/assets/ (gitignored).

Run once: python3 render/fetch_assets.py
"""
import json
import pathlib
import urllib.request

ASSETS = pathlib.Path(__file__).parent / "assets"
TEXTURES = ["grey_cartago_01", "laminate_floor_02", "interior_tiles", "concrete_pavers", "concrete_tiles",
            "asphalt_02", "concrete_pavement", "rough_linen", "oak_veneer_01", "aerial_grass_rock", "terrazzo_tiles"]
TEXTURE_MAPS = {"Diffuse": "diff", "Rough": "rough", "nor_gl": "nor"}
MODELS = ["potted_plant_01", "potted_plant_02", "potted_plant_04", "shrub_01", "shrub_02", "shrub_04",
          "dining_chair_02", "outdoor_table_chair_set_01", "modern_arm_chair_01", "throw_pillows_01"]
HDRI = "kloppenheim_02_puresky"
UA = {"User-Agent": "alabama-render/1.0"}  # Poly Haven refuses urllib's default agent


def files(asset):
    with urllib.request.urlopen(urllib.request.Request(f"https://api.polyhaven.com/files/{asset}", headers=UA)) as r:
        return json.load(r)


def get(url, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    if not dest.exists():
        with urllib.request.urlopen(urllib.request.Request(url, headers=UA)) as r:
            dest.write_bytes(r.read())


for t in TEXTURES:
    f = files(t)
    for key, short in TEXTURE_MAPS.items():
        get(f[key]["1k"]["jpg"]["url"], ASSETS / "textures" / t / f"{short}.jpg")

for m in MODELS:
    g = files(m)["gltf"]["1k"]["gltf"]
    get(g["url"], ASSETS / "models" / m / f"{m}.gltf")
    for rel, inc in g["include"].items():
        get(inc["url"], ASSETS / "models" / m / rel)

get(files(HDRI)["hdri"]["2k"]["hdr"]["url"], ASSETS / "hdri" / f"{HDRI}.hdr")
print("assets ready in", ASSETS)
