"""Turn the raw renders into the Home Assistant floor plan: one base image (upper floor above the ground floor),
one cropped overlay per element, and the dashboard config.

    uv run --with pillow python render/compose.py

Writes render/out/final/{base,<element>}.jpg and render/out/final/dashboard.json.
"""
import hashlib
import json
import pathlib

from PIL import Image, ImageChops, ImageFilter

ROOT = pathlib.Path(__file__).resolve().parent
RAW, FINAL = ROOT / "out" / "raw", ROOT / "out" / "final"
ELEMENTS = json.loads((ROOT / "elements.json").read_text())["elements"]
POINTS = json.loads((ROOT / "out" / "points.json").read_text())
URL = "/local/floorplan"
ORDER = [1, 0]                       # upper floor on top
BLUR, THRESHOLD, PAD, QUALITY = 4, 8, 40, 88  # overlay crop: noise blur (px), min change, margin (px), JPEG quality

ON_STATES = {
    "light": ["on"], "switch": ["on"],
    "climate": ["cool", "heat", "heat_cool", "auto", "dry", "fan_only"],
    "media_player": ["on", "playing", "paused", "idle", "buffering"],
}
ICONS = {"ceiling": "mdi:ceiling-light", "pendant": "mdi:ceiling-light-multiple", "sconce": "mdi:wall-sconce-flat",
         "strip": "mdi:led-strip-variant", "tv": "mdi:television", "ac": "mdi:air-conditioner"}


def stack(layer):
    imgs = [Image.open(RAW / f"f{f}_{layer}.png" if (RAW / f"f{f}_{layer}.png").exists() else RAW / f"f{f}_base.png")
            .convert("RGB") for f in ORDER]
    out = Image.new("RGB", (imgs[0].width, sum(i.height for i in imgs)))
    y = 0
    for img in imgs:
        out.paste(img, (0, y))
        y += img.height
    return out


def save(img, name):
    path = FINAL / f"{name}.jpg"
    img.save(path, quality=QUALITY, optimize=True, progressive=True)
    return f"{URL}/{name}.jpg?v={hashlib.sha1(path.read_bytes()).hexdigest()[:8]}"


def pct(v, total):
    return f"{100 * v / total:.3f}%"


def main():
    FINAL.mkdir(parents=True, exist_ok=True)
    base = stack("base")
    W, H = base.size
    offset = {}
    y = 0
    for f in ORDER:
        offset[f] = y
        y += POINTS["floors"][str(f)]["size"][1]
    elements = []
    hotspots = []
    for e in ELEMENTS:
        domain = e["entity"].split(".")[0]
        lit = stack(e["id"])
        # blur first: two renders differ a little everywhere (sampling noise), the light itself is a smooth blob
        diff = ImageChops.difference(lit, base).convert("L").filter(ImageFilter.GaussianBlur(BLUR))
        changed = diff.point(lambda v: 255 if v > THRESHOLD else 0).getbbox()
        if changed:
            x0, y0, x1, y1 = changed
            x0, y0, x1, y1 = max(0, x0 - PAD), max(0, y0 - PAD), min(W, x1 + PAD), min(H, y1 + PAD)
            lit_url = save(lit.crop((x0, y0, x1, y1)), e["id"])
            # fully transparent image of the same size, shown in every other state
            Image.new("RGBA", (x1 - x0, y1 - y0), (0, 0, 0, 0)).save(FINAL / f"{e['id']}_off.png", optimize=True)
            blank = f"{URL}/{e['id']}_off.png"
            # state_image, not filter: HA appends state_filter to filter, so "opacity(0)" + "opacity(1)" stays hidden
            elements.append({
                "type": "image", "entity": e["entity"], "image": blank,
                "state_image": {s: lit_url for s in ON_STATES[domain]},
                "tap_action": {"action": "none"}, "hold_action": {"action": "none"},
                "style": {"left": pct(x0, W), "top": pct(y0, H), "width": pct(x1 - x0, W), "transform": "none",
                          "mix-blend-mode": "lighten", "pointer-events": "none"},
            })
        px, py = POINTS["elements"][e["id"]]["xy"]
        py += offset[e["floor"]]
        icon_style = {"left": pct(px, W), "top": pct(py, H), "--mdc-icon-size": "20px", "padding": "1px",
                      "border-radius": "50%", "background": "rgba(16, 18, 24, 0.55)"}
        tap = ({"action": "perform-action", "perform_action": "switch.toggle", "target": {"entity_id": e["power"]}}
               if "power" in e else {"action": "toggle"})
        actions = {"tap_action": tap, "hold_action": {"action": "more-info"}}
        if domain == "climate":
            # the LG ACs keep one icon in every mode, so swap it ourselves: grey AC when off, blue snowflake when on
            on = ON_STATES[domain]
            for cond, icon, color, bg in (({"state_not": on}, "mdi:air-conditioner", "rgba(255, 255, 255, 0.6)", "rgba(16, 18, 24, 0.55)"),
                                          ({"state": on}, "mdi:snowflake", "#8fd3ff", "rgba(30, 110, 220, 0.7)")):
                hotspots.append({
                    "type": "conditional", "conditions": [{"condition": "state", "entity": e["entity"], **cond}],
                    "elements": [{"type": "icon", "icon": icon, "entity": e["entity"], "title": e["name"], **actions,
                                  "style": {**icon_style, "color": color, "background": bg}}],
                })
        else:
            hotspots.append({"type": "state-icon", "entity": e["entity"], "icon": ICONS[e["fixtures"][0]["type"]],
                             "title": e["name"], **actions, "style": icon_style})
        if domain == "climate":
            hotspots.append({
                "type": "state-label", "entity": e["entity"], "attribute": "current_temperature", "suffix": "°",
                "tap_action": {"action": "more-info"},
                "style": {"left": pct(px, W), "top": pct(py + 0.045 * H, H), "color": "white", "font-size": "12px",
                          "padding": "0 6px", "border-radius": "8px", "background": "rgba(16, 18, 24, 0.55)"},
            })
    card = {"type": "picture-elements", "image": save(base, "base"), "elements": elements + hotspots}
    dashboard = {"title": "Casa", "views": [{"title": "Casa", "path": "casa", "icon": "mdi:home", "panel": True,
                                              "cards": [card]}]}
    (FINAL / "dashboard.json").write_text(json.dumps(dashboard, indent=1, ensure_ascii=False))
    print(f"{W}x{H}, {len(elements)} overlays, {len(hotspots)} tap targets")


main()
