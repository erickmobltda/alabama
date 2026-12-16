"""Build a realistic cutaway of the house from house.json in Blender and render the Home Assistant floor plan layers.

    blender -b -P render/scene.py -- [--preview] [--floors 0,1] [--only base,kitchen_ceiling]

For each floor it renders `base` (every light off) and one image per element in elements.json with only that
element on, into render/out/raw/f<floor>_<layer>.png, plus render/out/points.json with each element's tap point
in pixels. Run render/fetch_assets.py once first.
"""
import json
import math
import pathlib
import sys

import bmesh
import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector

ROOT = pathlib.Path(__file__).resolve().parent
HOUSE = json.loads((ROOT.parent / "house.json").read_text())
ELEMENTS = json.loads((ROOT / "elements.json").read_text())["elements"]
ASSETS = ROOT / "assets"
OUT = ROOT / "out"

ARGS = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []


def arg(name, default=None):
    return ARGS[ARGS.index(name) + 1] if name in ARGS else default


PREVIEW = "--preview" in ARGS
FLOORS = [int(f) for f in arg("--floors", "0,1").split(",")]
ONLY = arg("--only", "").split(",") if arg("--only") else None

CM = 0.01
# house.json is left-handed: facing the house from the street, +x is to your right. Blender is right-handed, so the
# whole build is mirrored on x at the end (see main); camera framing and tap points use MIRROR_X too.
MIRROR_X = -1
F_H = [f["height"] for f in HOUSE["floors"]]           # 290, 280
F_BASE = [0, F_H[0] + HOUSE["slab"]]                    # 0, 302
CUT = 160                                               # visible wall height (cm above each floor)
CUT_NEAR = 30                                           # the party wall between the camera and the rooms
WIDTH = 1000 if PREVIEW else 2400
SAMPLES = 48 if PREVIEW else 160
CAM_ELEVATION, CAM_AZIMUTH, CAM_LENS = 50, 0, 50        # degrees, degrees (0 = from the right party wall), mm

WARM = (1.0, 0.55, 0.25)    # ~2700 K, a touch warmer so AgX keeps it amber instead of white
COOL = (0.25, 0.55, 1.0)   # AC on: clearly cold blue, not a white light
DIRS = {"+x": (1, 0, 0), "-x": (-1, 0, 0), "+y": (0, 1, 0), "-y": (0, -1, 0), "up": (0, 0, 1), "down": (0, 0, -1)}

scene = bpy.context.scene
OBJS = []       # every object we create, tagged with ob["floor"] and ob["role"]
LAMPS = {}      # element id -> [light objects]
EMIT = {}       # element id -> [(material, strength when on)]


# ---------------------------------------------------------------- materials

def principled(mat):
    nt = mat.node_tree
    bsdf = next((n for n in nt.nodes if n.type == "BSDF_PRINCIPLED"), None) or nt.nodes.new("ShaderNodeBsdfPrincipled")
    out = next((n for n in nt.nodes if n.type == "OUTPUT_MATERIAL"), None) or nt.nodes.new("ShaderNodeOutputMaterial")
    if not out.inputs["Surface"].is_linked:
        nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])
    return bsdf


def new_mat(name):
    m = bpy.data.materials.new(name)
    try:
        m.use_nodes = True
    except AttributeError:
        pass
    return m


def mat(name, color, rough=0.5, metal=0.0, coat=0.0):
    m = new_mat(name)
    b = principled(m)
    b.inputs["Base Color"].default_value = (*color, 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    b.inputs["Coat Weight"].default_value = coat
    return m


def tex_mat(name, tex, tile_m, tint=(1, 1, 1), rough_scale=1.0, bump=0.4):
    """Image-textured material, box-projected in world space (all meshes are built in world coordinates)."""
    m = new_mat(name)
    nt = m.node_tree
    b = principled(m)
    coord = nt.nodes.new("ShaderNodeTexCoord")
    mapping = nt.nodes.new("ShaderNodeMapping")
    mapping.inputs["Scale"].default_value = (1 / tile_m,) * 3
    nt.links.new(coord.outputs["Object"], mapping.inputs["Vector"])

    def img(kind, non_color):
        n = nt.nodes.new("ShaderNodeTexImage")
        n.image = bpy.data.images.load(str(ASSETS / "textures" / tex / f"{kind}.jpg"), check_existing=True)
        if non_color:
            n.image.colorspace_settings.name = "Non-Color"
        n.projection = "BOX"
        n.projection_blend = 0.25
        nt.links.new(mapping.outputs["Vector"], n.inputs["Vector"])
        return n

    diff = img("diff", False)
    tint_node = nt.nodes.new("ShaderNodeVectorMath")
    tint_node.operation = "MULTIPLY"
    nt.links.new(diff.outputs["Color"], tint_node.inputs[0])
    tint_node.inputs[1].default_value = tint
    nt.links.new(tint_node.outputs["Vector"], b.inputs["Base Color"])
    rough = img("rough", True)
    rmul = nt.nodes.new("ShaderNodeMath")
    rmul.operation = "MULTIPLY"
    rmul.inputs[1].default_value = rough_scale
    nt.links.new(rough.outputs["Color"], rmul.inputs[0])
    nt.links.new(rmul.outputs[0], b.inputs["Roughness"])
    nor = img("nor", True)
    nmap = nt.nodes.new("ShaderNodeNormalMap")
    nmap.inputs["Strength"].default_value = bump
    nt.links.new(nor.outputs["Color"], nmap.inputs["Color"])
    nt.links.new(nmap.outputs["Normal"], b.inputs["Normal"])
    return m


def tile_mat(name, color, tile_cm, grout=(0.55, 0.54, 0.52), rough=0.25, var=0.06):
    """Large-format tiles: a brick-texture grid with a thin grout line and a little per-tile colour variation."""
    m = new_mat(name)
    nt = m.node_tree
    b = principled(m)
    coord = nt.nodes.new("ShaderNodeTexCoord")
    brick = nt.nodes.new("ShaderNodeTexBrick")
    brick.offset = 0.0
    brick.inputs["Scale"].default_value = 100 / tile_cm
    brick.inputs["Mortar Size"].default_value = 0.004
    brick.inputs["Brick Width"].default_value = 1.0
    brick.inputs["Row Height"].default_value = 1.0
    brick.inputs["Color1"].default_value = (*color, 1)
    brick.inputs["Color2"].default_value = (*(c * (1 - var) for c in color), 1)
    brick.inputs["Mortar"].default_value = (*grout, 1)
    nt.links.new(coord.outputs["Object"], brick.inputs["Vector"])
    nt.links.new(brick.outputs["Color"], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = rough
    b.inputs["Coat Weight"].default_value = 0.2
    return m


def fabric_mat(name, color):
    m = mat(name, color, 0.95)
    b = principled(m)
    b.inputs["Sheen Weight"].default_value = 0.4
    nt = m.node_tree
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 400
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.15
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], b.inputs["Normal"])
    return m


def glass_mat(name, tint=(0.95, 0.97, 0.97), ior=1.45):
    """Clear glass (or water): full transmission, no roughness."""
    m = mat(name, tint, 0.0)
    b = principled(m)
    b.inputs["Transmission Weight"].default_value = 1.0
    b.inputs["IOR"].default_value = ior
    return m


def emit_mat(eid, name, color, on_strength, base=(0.9, 0.9, 0.88), rough=0.4):
    m = mat(name, base, rough)
    b = principled(m)
    b.inputs["Emission Color"].default_value = (*color, 1)
    b.inputs["Emission Strength"].default_value = 0.0
    EMIT.setdefault(eid, []).append((m, on_strength))
    return m


M = {}


def build_materials():
    M["paint"] = mat("paint", (0.80, 0.78, 0.74), 0.85)
    M["cap"] = mat("wall_cap", (0.10, 0.10, 0.11), 0.9)
    M["concrete"] = mat("concrete", (0.55, 0.54, 0.52), 0.9)
    M["glass"] = glass_mat("glass")
    M["porcelain"] = tile_mat("porcelain", (0.74, 0.72, 0.68), 90)
    M["wood_floor"] = tex_mat("wood_floor", "laminate_floor_02", 2.0, (1.0, 0.95, 0.9), 1.0, 0.3)
    M["bath_tile"] = tex_mat("bath_tile", "interior_tiles", 1.0, (1.1, 1.1, 1.1), 0.6, 0.3)
    M["pavers"] = tex_mat("pavers", "concrete_pavers", 1.6, (1.0, 1.0, 1.0), 1.0, 0.5)
    M["outdoor_tile"] = tile_mat("outdoor_tile", (0.62, 0.57, 0.50), 60, rough=0.6)
    M["laundry_tile"] = tex_mat("laundry_tile", "concrete_tiles", 1.2, (1.1, 1.1, 1.1), 0.8, 0.3)
    M["grass"] = tex_mat("grass", "aerial_grass_rock", 4.0, (0.75, 0.9, 0.6), 1.0, 0.6)
    M["asphalt"] = tex_mat("asphalt", "asphalt_02", 4.0, (0.8, 0.8, 0.8), 1.0, 0.5)
    M["sidewalk"] = tex_mat("sidewalk", "concrete_pavement", 2.0, (1.0, 1.0, 1.0), 1.0, 0.5)
    M["oak"] = tex_mat("oak", "oak_veneer_01", 1.0, (1.0, 0.95, 0.9), 0.8, 0.1)
    M["linen"] = fabric_mat("linen", (0.46, 0.42, 0.37))
    M["linen_white"] = fabric_mat("linen_white", (0.85, 0.84, 0.81))
    M["linen_pink"] = fabric_mat("linen_pink", (0.75, 0.50, 0.52))
    M["linen_blue"] = fabric_mat("linen_blue", (0.22, 0.28, 0.36))
    M["rug"] = fabric_mat("rug", (0.70, 0.66, 0.60))
    M["lacquer"] = mat("lacquer", (0.88, 0.88, 0.86), 0.3, coat=0.3)
    M["granite"] = mat("granite", (0.05, 0.05, 0.055), 0.2, coat=0.5)
    M["steel"] = mat("steel", (0.75, 0.75, 0.74), 0.3, metal=1.0)
    M["black"] = mat("black", (0.02, 0.02, 0.02), 0.15, coat=1.0)
    M["dark_metal"] = mat("dark_metal", (0.05, 0.05, 0.05), 0.4, metal=1.0)
    M["ceramic"] = mat("ceramic", (0.92, 0.92, 0.91), 0.08, coat=1.0)
    M["acrylic"] = mat("acrylic", (0.9, 0.9, 0.9), 0.15, coat=1.0)
    M["water"] = mat("water", (0.05, 0.32, 0.36), 0.03, coat=1.0)   # opaque: seen from above, refraction only darkens it
    M["shade"] = mat("lampshade", (0.85, 0.80, 0.70), 0.8)
    M["cord"] = mat("cord", (0.03, 0.03, 0.03), 0.5)


# ---------------------------------------------------------------- geometry helpers

def tag(ob, floor, role):
    ob["floor"], ob["role"] = floor, role
    OBJS.append(ob)
    return ob


def link(ob):
    scene.collection.objects.link(ob)
    return ob


def prism(name, pts, z0, z1, material, floor=0, role="furn", cap=None, bevel=0.0):
    """Vertical prism over a 2D polygon (cm), from z0 to z1 above the floor. cap = material for the top face."""
    bm = bmesh.new()
    zb, zt = (F_BASE[floor] + z0) * CM, (F_BASE[floor] + z1) * CM
    bot = [bm.verts.new((x * CM, y * CM, zb)) for x, y in pts]
    top = [bm.verts.new((x * CM, y * CM, zt)) for x, y in pts]
    bm.faces.new(bot)
    ft = bm.faces.new(top)
    for i in range(len(pts)):
        j = (i + 1) % len(pts)
        bm.faces.new([bot[i], bot[j], top[j], top[i]])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if cap:
        ft.material_index = 1
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    me.materials.append(material)
    if cap:
        me.materials.append(cap)
    ob = link(bpy.data.objects.new(name, me))
    if bevel:
        mod = ob.modifiers.new("bevel", "BEVEL")
        mod.width = bevel * CM
        mod.segments = 3
        mod.limit_method = "ANGLE"
    return tag(ob, floor, role)


def rect(x0, y0, x1, y1):
    return [(x0, y0), (x1, y0), (x1, y1), (x0, y1)]


def box(name, x0, y0, x1, y1, z0, z1, material, floor=0, bevel=0.8, role="furn"):
    return prism(name, rect(x0, y0, x1, y1), z0, z1, material, floor, role, bevel=bevel)


def tall(name, pts, z0, z1, material, floor, role_low="wall_low", cut=CUT, cap="cap"):
    """Something taller than the cut (walls, wardrobes): the part above `cut` is invisible to the camera."""
    if z0 < cut:
        prism(name, pts, z0, min(z1, cut), material, floor, role_low, cap=M[cap] if z1 > cut and cap else None)
    if z1 > cut:
        prism(name + "_top", pts, max(z0, cut), z1, material, floor, "hidden")


def sphere(name, x, y, z, r, material, floor):
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=16, radius=r * CM)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = True
    me.materials.append(material)
    ob = link(bpy.data.objects.new(name, me))
    ob.location = (x * CM, y * CM, (F_BASE[floor] + z) * CM)
    return tag(ob, floor, "furn")


def cylinder(name, x, y, z0, z1, r, material, floor, segments=32, role="furn"):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=segments, radius1=r * CM, radius2=r * CM, depth=(z1 - z0) * CM)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    for p in me.polygons:
        p.use_smooth = len(p.vertices) == 4
    me.materials.append(material)
    ob = link(bpy.data.objects.new(name, me))
    ob.location = (x * CM, y * CM, (F_BASE[floor] + (z0 + z1) / 2) * CM)
    return tag(ob, floor, role)


def model(name, x, y, floor=0, z=0, rot=0, scale=1.0):
    """Import a Poly Haven glTF model (real-world scale) and place it."""
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(ASSETS / "models" / name / f"{name}.gltf"))
    new = [o for o in bpy.data.objects if o not in before]
    root = link(bpy.data.objects.new(name + "_root", None))
    for o in new:
        if o.parent is None:
            o.parent = root
        if o.type == "MESH":
            tag(o, floor, "furn")
    root.location = (x * CM, y * CM, (F_BASE[floor] + z) * CM)
    root.rotation_euler = (0, 0, math.radians(rot))
    root.scale = (scale,) * 3
    return root


def aim(ob, direction):
    ob.rotation_euler = Vector((0, 0, -1)).rotation_difference(Vector(direction)).to_euler()


def lamp(eid, kind, x, y, z, floor, energy, color=WARM, direction=(0, 0, -1), size=0.2, size_y=None,
         spot=None, shape="DISK"):
    ld = bpy.data.lights.new(f"{eid}_{kind}", kind)
    ld.energy = energy
    ld.color = color
    if kind == "AREA":
        ld.shape = shape
        ld.size = size
        if size_y is not None:
            ld.size_y = size_y
    else:
        ld.shadow_soft_size = size
    if kind == "SPOT":
        ld.spot_size = math.radians(spot or 90)
        ld.spot_blend = 0.6
    ob = link(bpy.data.objects.new(ld.name, ld))
    ob.location = (x * CM, y * CM, (F_BASE[floor] + z) * CM)
    aim(ob, direction)
    ob["floor"], ob["role"], ob["element"] = floor, "lamp", eid
    LAMPS.setdefault(eid, []).append(ob)
    return ob


# ---------------------------------------------------------------- house

FLOOR_FINISH = {"r1": "laundry_tile", "r2": "bath_tile", "r3": "outdoor_tile", "r4": "porcelain", "r5": "porcelain",
                "r6": "pavers", "r7": "wood_floor", "r8": "bath_tile", "r9": "bath_tile", "r10": "wood_floor",
                "r11": "wood_floor", "r12": "wood_floor", "r13": "outdoor_tile"}


def build_walls():
    for w in HOUSE["walls"]:
        f = w["floor"]
        h = w["h"] or F_H[f]
        t = w["t"]
        sx, sy, ex, ey = w["x1"], w["y1"], w["x2"], w["y2"]
        length = math.hypot(ex - sx, ey - sy)
        ux, uy = (ex - sx) / length, (ey - sy) / length
        nx, ny = -uy, ux
        cut = CUT_NEAR if w["exterior"] and max(sx, ex) <= 20 else CUT   # left party wall faces the camera

        def quad(a0, a1, th):
            return [(sx + ux * a0 + nx * th / 2, sy + uy * a0 + ny * th / 2),
                    (sx + ux * a1 + nx * th / 2, sy + uy * a1 + ny * th / 2),
                    (sx + ux * a1 - nx * th / 2, sy + uy * a1 - ny * th / 2),
                    (sx + ux * a0 - nx * th / 2, sy + uy * a0 - ny * th / 2)]

        if w["type"] == "glass":
            tall(w["id"], quad(0, length, min(t, 2)), 0, h, M["glass"], f, cut=cut)
            continue
        cursor, n = 0.0, 0
        for o in sorted(w["openings"], key=lambda o: o["offset"]):
            a0, a1 = max(0.0, o["offset"] - o["width"] / 2), min(length, o["offset"] + o["width"] / 2)
            sill = (o.get("sill") or 0) if o["kind"] == "window" else 0
            top = sill + o["height"]
            if a0 > cursor:
                tall(f"{w['id']}_{n}", quad(cursor, a0, t), 0, h, M["paint"], f, cut=cut)
                n += 1
            if sill > 0:
                tall(f"{w['id']}_{n}", quad(a0, a1, t), 0, sill, M["paint"], f, cut=cut)
                n += 1
            if top < h:
                tall(f"{w['id']}_{n}", quad(a0, a1, t), top, h, M["paint"], f, cut=cut)
                n += 1
            if o["kind"] == "window":
                tall(f"{w['id']}_win{n}", quad(a0, a1, 1.0), sill, top, M["glass"], f, cut=cut)
            cursor = a1
        if cursor < length:
            tall(f"{w['id']}_{n}", quad(cursor, length, t), 0, h, M["paint"], f, cut=cut)


def slab(name, outer, holes, z0, z1, material, floor, role):
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions = "2D"
    cu.fill_mode = "BOTH"
    cu.extrude = (z1 - z0) / 2 * CM
    for poly in [outer] + holes:
        sp = cu.splines.new("POLY")
        sp.points.add(len(poly) - 1)
        for i, (x, y) in enumerate(poly):
            sp.points[i].co = (x * CM, y * CM, 0, 1)
        sp.use_cyclic_u = True
    cu.materials.append(material)
    ob = link(bpy.data.objects.new(name, cu))
    ob.location.z = (z0 + z1) / 2 * CM
    return tag(ob, floor, role)


def build_slabs():
    s = HOUSE["slabs"]
    slab("slab_upper", s["upper"]["outer"], s["upper"]["holes"], F_H[0], F_BASE[1], M["concrete"], 1, "slab")
    slab("slab_roof", s["roof"]["outer"], s["roof"]["holes"], F_BASE[1] + F_H[1], F_BASE[1] + F_H[1] + 12,
         M["concrete"], 1, "roof")
    slab("slab_ground", s["ground"]["outer"], [], -4, 0, M["porcelain"], 0, "furn")
    # room finishes: larger rooms first, each slightly higher so overlapping bounding boxes don't flicker
    rooms = sorted((r for r in HOUSE["rooms"] if r["id"] in FLOOR_FINISH),
                   key=lambda r: -(r["bounds"][2] - r["bounds"][0]) * (r["bounds"][3] - r["bounds"][1]))
    for i, r in enumerate(rooms):
        x0, y0, x1, y1 = r["bounds"]
        prism(f"floor_{r['id']}", rect(x0, y0, x1, y1), 0, 0.4 + 0.05 * i, M[FLOOR_FINISH[r["id"]]], r["floor"])


def build_stair():
    st = HOUSE["stair"]
    rise = (F_BASE[1]) / st["risers"]
    f1, land, f2 = st["flight1"], st["landing"], st["flight2"]
    for i in range(f1["treads"]):
        y1 = f1["yStart"] - st["tread"] * i
        tall(f"stair1_{i}", rect(f1["x0"], y1 - st["tread"], f1["x1"], y1), 0, rise * (i + 1), M["oak"], 0, "furn", cap=None)
    h_land = rise * (f1["treads"] + 1)
    tall("landing", rect(land["x0"], land["y0"], land["x1"], land["y1"]), 0, h_land, M["oak"], 0, "furn", cap=None)
    for j in range(f2["treads"]):
        x1 = f2["xStart"] - st["tread"] * j
        tall(f"stair2_{j}", rect(x1 - st["tread"], f2["y0"], x1, f2["y1"]), 0, h_land + rise * (j + 1), M["oak"], 0, "furn", cap=None)


def build_context():
    """Ground around the lot: lawn, back yard, front garden, sidewalk and street."""
    prism("lawn", rect(-1500, -900, 2000, 1695), -3, -1, M["grass"], 0, "context")
    prism("sidewalk", rect(-1500, 1695, 2000, 1895), -3, 0, M["sidewalk"], 0, "context")
    prism("street", rect(-1500, 1895, 2000, 2800), -5, -3, M["asphalt"], 0, "context")
    prism("backyard", rect(0, -150, 496, 0), 0, 0.5, M["grass"], 0)
    prism("front_path", rect(300, 1488, 476, 1695), 0, 0.5, M["pavers"], 0)
    prism("garage_apron", rect(20, 1690, 295, 1695), 0, 0.5, M["pavers"], 0)


# ---------------------------------------------------------------- furniture (positions in cm, see house.md)

def chair(name, x, y, facing, floor=0, material=None):
    """Simple upholstered dining chair centred on (x, y), seat facing `facing` ('+x', '-x', '+y', '-y')."""
    material = material or M["linen"]
    s = 22
    box(name + "_seat", x - s, y - s, x + s, y + s, 0, 46, material, floor, bevel=2)
    dx, dy = DIRS[facing][:2]
    bx, by = x - dx * (s - 3), y - dy * (s - 3)
    if dx:
        box(name + "_back", bx - 3, y - s, bx + 3, y + s, 46, 88, material, floor, bevel=1.5)
    else:
        box(name + "_back", x - s, by - 3, x + s, by + 3, 46, 88, material, floor, bevel=1.5)


def toilet(name, x, y, facing, floor):
    """Bowl 36 wide x 58 deep x 40 high and a 16 deep tank, against the wall at (x, y), facing into the room."""
    dx, dy = DIRS[facing][:2]
    if dy:
        y0, y1, ty1 = (y, y + 58, y + 16) if dy > 0 else (y - 58, y, y - 16)
        box(name + "_bowl", x - 18, min(y0, y1), x + 18, max(y0, y1), 0, 40, M["ceramic"], floor, bevel=7)
        box(name + "_tank", x - 18, min(y, ty1), x + 18, max(y, ty1), 0, 75, M["ceramic"], floor, bevel=3)
    else:
        x0, x1, tx1 = (x, x + 58, x + 16) if dx > 0 else (x - 58, x, x - 16)
        box(name + "_bowl", min(x0, x1), y - 18, max(x0, x1), y + 18, 0, 40, M["ceramic"], floor, bevel=7)
        box(name + "_tank", min(x, tx1), y - 18, max(x, tx1), y + 18, 0, 75, M["ceramic"], floor, bevel=3)


def vanity(name, x0, y0, x1, y1, floor):
    box(name, x0, y0, x1, y1, 0, 80, M["oak"], floor, bevel=0.5)
    box(name + "_top", x0, y0, x1, y1, 80, 84, M["ceramic"], floor, bevel=0.5)
    cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
    box(name + "_basin", cx - 15, cy - 18, cx + 15, cy + 18, 82, 85, M["steel"], floor, bevel=1)


def shower(name, x0, y0, x1, y1, glass_y, floor):
    prism(name + "_floor", rect(x0, y0, x1, y1), 0.5, 1.2, M["granite"], floor)
    tall(name + "_glass", rect(x0, glass_y - 0.5, x1 - 5, glass_y + 0.5), 0, 200, M["glass"], floor)


def build_furniture():
    # Estar (living): sofa backing onto the dining area, TV on the back wall
    prism("rug_living", rect(50, 640, 235, 800), 0.6, 1.6, M["rug"], 0)
    box("sofa_base", 40, 800, 240, 885, 0, 42, M["linen"], bevel=4)
    box("sofa_back", 40, 862, 240, 885, 42, 82, M["linen"], bevel=5)
    box("sofa_arm_l", 40, 800, 60, 885, 42, 62, M["linen"], bevel=5)
    box("sofa_arm_r", 220, 800, 240, 885, 42, 62, M["linen"], bevel=5)
    for i, x in enumerate((62, 115, 168)):
        box(f"sofa_cushion_{i}", x, 805, x + 52, 860, 42, 52, M["linen"], bevel=5)
    box("coffee_table", 95, 690, 185, 750, 30, 36, M["oak"], bevel=1)
    box("coffee_table_base", 115, 705, 165, 735, 0, 30, M["black"], bevel=1)
    box("tv_rack", 40, 576, 205, 618, 0, 42, M["oak"], bevel=0.8)
    model("potted_plant_02", 262, 612)
    # Jantar (dining) under light k
    box("dining_top", 65, 960, 155, 1120, 72, 76, M["oak"], bevel=0.8)
    for i, (x, y) in enumerate(((72, 967), (148, 967), (72, 1113), (148, 1113))):
        box(f"dining_leg_{i}", x - 3, y - 3, x + 3, y + 3, 0, 72, M["black"], bevel=0)
    for i, y in enumerate((985, 1040, 1095)):
        chair(f"dchair_l{i}", 45, y, "+x")
        chair(f"dchair_r{i}", 175, y, "-x")
    # Cozinha: L-shaped counter (sink on the right party wall), fridge by the front wall
    box("kcounter_r", 416, 578, 476, 800, 0, 88, M["lacquer"], bevel=0.5)
    box("kcounter_r_top", 414, 576, 476, 802, 88, 91, M["granite"], bevel=0.3)
    box("kcounter_b", 276, 576, 414, 636, 0, 88, M["lacquer"], bevel=0.5)
    box("kcounter_b_top", 274, 576, 414, 638, 88, 91, M["granite"], bevel=0.3)
    box("ksink", 425, 690, 465, 735, 88.5, 91.5, M["steel"], bevel=1)
    box("cooktop", 300, 584, 360, 628, 91, 91.6, M["black"], bevel=0.3)
    tall("fridge", rect(410, 806, 476, 874), 0, 185, M["steel"], 0, role_low="furn")
    # Lavanderia: washer and tanque on the left party wall
    box("washer", 22, 66, 82, 126, 0, 85, M["lacquer"], bevel=3)
    cylinder("washer_door", 82.5, 96, 30, 31, 16, M["black"], 0)
    bpy.data.objects["washer_door"].rotation_euler = (0, math.radians(90), 0)
    bpy.data.objects["washer_door"].location.z = 50 * CM
    box("tanque", 22, 135, 77, 190, 0, 85, M["ceramic"], bevel=2)
    # Lavabo
    toilet("lav_wc", 41, 276, "+y", 0)
    vanity("lav_vanity", 20, 358, 62, 414, 0)
    # Churrasqueira: counter with sink by the grill, jacuzzi under the light well, table
    box("bbq_counter", 416, 84, 476, 300, 0, 90, M["oak"], bevel=0.5)
    box("bbq_counter_top", 414, 84, 476, 302, 90, 93, M["granite"], bevel=0.3)
    box("bbq_sink", 425, 135, 465, 170, 91, 93.5, M["steel"], bevel=1)
    for i, (x0, y0, x1, y1) in enumerate(((296, 400, 470, 414), (296, 546, 470, 560), (296, 414, 310, 546), (456, 414, 470, 546))):
        box(f"jacuzzi_rim{i}", x0, y0, x1, y1, 0, 58, M["acrylic"], bevel=3)
    box("jacuzzi_shell", 310, 414, 456, 546, 0, 12, M["acrylic"], bevel=0)
    prism("jacuzzi_water", rect(310, 414, 456, 546), 12, 50, M["water"], 0)
    box("bbq_table_top", 220, 205, 360, 295, 72, 76, M["oak"], bevel=0.8)
    box("bbq_table_base", 280, 240, 300, 260, 0, 72, M["dark_metal"], bevel=0)
    for i, x in enumerate((245, 290, 335)):
        chair(f"bchair_b{i}", x, 182, "+y", material=M["linen_white"])
        chair(f"bchair_f{i}", x, 318, "-y", material=M["linen_white"])
    model("shrub_01", 75, 500)
    model("potted_plant_01", 280, 545)
    # back yard and front garden
    model("shrub_02", 90, -95)
    model("shrub_04", 420, -100)
    model("potted_plant_04", 250, -110)
    model("shrub_01", 450, 1650)
    model("potted_plant_02", 330, 1530)

    # ---- Superior
    # Escritório (back bedroom)
    prism("rug_office", rect(230, 90, 420, 260), 0.6, 1.6, M["rug"], 1)
    box("desk_top", 235, 14, 415, 80, 72, 75, M["oak"], 1, bevel=0.5)
    for i, x in enumerate((240, 410)):
        box(f"desk_leg_{i}", x - 2, 16, x + 2, 78, 0, 72, M["dark_metal"], 1, bevel=0)
    box("monitor", 290, 30, 350, 33, 90, 125, M["black"], 1, bevel=0.3)
    box("monitor_stand", 316, 28, 324, 40, 75, 92, M["dark_metal"], 1, bevel=0)
    chair("office_chair", 320, 115, "-y", 1, M["linen_blue"])
    box("sideboard", 158, 40, 198, 260, 0, 78, M["lacquer"], 1, bevel=0.8)
    model("potted_plant_04", 450, 290, floor=1)
    # Banheiro (back)
    shower("bwc_shower", 20, 176, 145, 258, 258, 1)
    toilet("bwc_wc", 21, 268, "+x", 1)
    vanity("bwc_vanity", 20, 345, 70, 410, 1)
    # Quarto da Maeva (Dormitório 2)
    box("maeva_bed", 380, 610, 474, 810, 0, 30, M["oak"], 1, bevel=1)
    box("maeva_mattress", 383, 613, 471, 807, 30, 50, M["linen_white"], 1, bevel=4)
    box("maeva_blanket", 382, 680, 472, 808, 48, 53, M["linen_pink"], 1, bevel=3)
    box("maeva_pillow", 395, 620, 460, 655, 50, 60, M["linen_white"], 1, bevel=5)
    prism("rug_maeva", rect(290, 640, 375, 800), 0.6, 1.6, M["linen_pink"], 1)
    box("maeva_dresser", 262, 700, 312, 840, 0, 80, M["lacquer"], 1, bevel=0.8)   # low: this wall faces the camera
    # Suíte BWC
    shower("suite_shower", 20, 578, 145, 655, 655, 1)
    toilet("suite_wc", 21, 702, "+x", 1)
    vanity("suite_vanity", 20, 760, 70, 822, 1)
    # Suíte
    prism("rug_suite", rect(60, 1120, 265, 1340), 0.6, 1.6, M["rug"], 1)
    box("bed_frame", 30, 1150, 230, 1310, 0, 30, M["oak"], 1, bevel=1)
    box("bed_mattress", 32, 1152, 228, 1308, 30, 55, M["linen_white"], 1, bevel=5)
    box("bed_blanket", 110, 1150, 232, 1310, 52, 58, M["linen"], 1, bevel=4)
    box("bed_headboard", 20, 1140, 30, 1320, 0, 110, M["linen"], 1, bevel=2)
    for i, y in enumerate((1170, 1250)):
        box(f"bed_pillow_{i}", 35, y, 75, y + 70, 55, 67, M["linen_white"], 1, bevel=5)
    for i, y in enumerate((1095, 1325)):
        box(f"nightstand_{i}", 22, y, 67, y + 42, 0, 50, M["oak"], 1, bevel=0.8)
    box("suite_dresser", 22, 980, 72, 1160, 0, 80, M["lacquer"], 1, bevel=0.8)   # low: this wall faces the camera
    model("modern_arm_chair_01", 240, 1480, floor=1, rot=200)
    # Sacada
    model("modern_arm_chair_01", 90, 1640, floor=1, rot=-10)
    model("potted_plant_01", 260, 1655, floor=1)


# ---------------------------------------------------------------- Home Assistant elements (lights, ACs, TV)

def build_elements():
    for e in ELEMENTS:
        eid, f = e["id"], e["floor"]
        for i, fx in enumerate(e["fixtures"]):
            t = fx["type"]
            if t == "ceiling":
                x, y = fx["at"]
                lamp(eid, "AREA", x, y, F_H[f] - 4, f, 90, size=0.3)
                cylinder(f"{eid}_down{i}", x, y, F_H[f] - 2, F_H[f], 8, emit_mat(eid, f"{eid}_e{i}", WARM, 30), f, role="hidden")
            elif t == "pendant":
                x, y = fx["at"]
                z = fx["z"]
                cylinder(f"{eid}_cord{i}", x, y, z, (F_H[0] + F_H[1] + HOUSE["slab"]) if z > F_H[f] else F_H[f], 0.4, M["cord"], f)
                if fx.get("style") == "globe":
                    sphere(f"{eid}_globe{i}", x, y, z, 16, emit_mat(eid, f"{eid}_e{i}", WARM, 12, (0.95, 0.93, 0.9), 0.3), f)
                    lamp(eid, "POINT", x, y, z, f, 40, size=0.12)
                else:
                    cylinder(f"{eid}_drum{i}", x, y, z, z + 20, 24, M["shade"], f)
                    cylinder(f"{eid}_diff{i}", x, y, z - 0.5, z + 0.5, 22, emit_mat(eid, f"{eid}_e{i}", WARM, 18), f)
                    lamp(eid, "AREA", x, y, z - 2, f, 45, size=0.4)
                    lamp(eid, "POINT", x, y, z + 10, f, 8, size=0.1)
            elif t == "sconce":
                x, y = fx["at"]
                z = fx["z"]
                dx, dy, _ = DIRS[fx["facing"]]
                cx, cy = x + dx * 5, y + dy * 5
                role = "hidden" if z > CUT else "furn"
                box(f"{eid}_body{i}", cx - 5, cy - 5, cx + 5, cy + 5, z - 11, z + 11, M["dark_metal"], f, bevel=1, role=role)
                box(f"{eid}_glow{i}", cx - 4, cy - 4, cx + 4, cy + 4, z - 12, z - 11, emit_mat(eid, f"{eid}_e{i}", WARM, 40), f,
                    bevel=0, role=role)
                lamp(eid, "SPOT", cx + dx * 4, cy + dy * 4, z + 12, f, 30, direction=(dx * 0.2, dy * 0.2, 1), size=0.03, spot=70)
                lamp(eid, "SPOT", cx + dx * 4, cy + dy * 4, z - 12, f, 30, direction=(dx * 0.2, dy * 0.2, -1), size=0.03, spot=70)
            elif t == "strip":
                (x0, y0, z0), (x1, y1, z1) = fx["from"], fx["to"]
                length = math.hypot(x1 - x0, y1 - y0)
                cx, cy, cz = (x0 + x1) / 2, (y0 + y1) / 2, (z0 + z1) / 2
                along_x = abs(x1 - x0) > abs(y1 - y0)
                hx, hy = (length / 2, 1.5) if along_x else (1.5, length / 2)
                box(f"{eid}_led{i}", cx - hx, cy - hy, cx + hx, cy + hy, cz - 0.5, cz + 0.5,
                    emit_mat(eid, f"{eid}_e{i}", WARM, 25), f, bevel=0, role="hidden" if cz > CUT else "furn")
                lamp(eid, "AREA", cx, cy, cz + (-1 if fx["facing"] == "down" else 1), f, 30 * length / 100,
                          direction=DIRS[fx["facing"]], size=(length if along_x else 4) * CM,
                          size_y=(4 if along_x else length) * CM, shape="RECTANGLE")
            elif t == "tv":
                x, y = fx["at"]
                z, w = fx["z"], fx["width"]
                hgt = w * 0.5625
                dx, dy, _ = DIRS[fx["facing"]]
                if dy:
                    box(f"{eid}_body", x - w / 2, min(y, y + 3 * dy), x + w / 2, max(y, y + 3 * dy), z - hgt / 2, z + hgt / 2, M["black"], f, bevel=0.3)
                    box(f"{eid}_screen", x - w / 2 + 1, min(y + 3 * dy, y + 3.3 * dy), x + w / 2 - 1, max(y + 3 * dy, y + 3.3 * dy), z - hgt / 2 + 1, z + hgt / 2 - 1,
                        emit_mat(eid, f"{eid}_screen", (0.45, 0.6, 1.0), 3.5, (0.01, 0.01, 0.01), 0.05), f, bevel=0)
                lamp(eid, "AREA", x, y + 6 * dy, z, f, 40, color=(0.6, 0.72, 1.0), direction=(dx, dy, 0),
                     size=w * CM, size_y=hgt * CM, shape="RECTANGLE")
            elif t == "ac":
                x, y = fx["at"]
                z = fx["z"]
                dx, dy, _ = DIRS[fx["facing"]]
                x0, x1 = sorted((x - 42, x + 42) if dy else (x, x + 22 * dx))
                y0, y1 = sorted((y, y + 22 * dy) if dy else (y - 42, y + 42))
                box(f"{eid}_unit", x0, y0, x1, y1, z - 14, z + 14, M["lacquer"], f, bevel=4, role="hidden")
                lamp(eid, "AREA", x + dx * 60, y + dy * 60, z - 30, f, 70, color=COOL, direction=(dx * 0.6, dy * 0.6, -1), size=1.4)


def sky_fill():
    """Soft blue-hour light from above. Ceilings and upper floors don't block it, so the cutaway reads even with all
    lamps off (they still block the lamps, which keeps each lamp's light inside its room)."""
    ld = bpy.data.lights.new("sky_fill", "AREA")
    ld.shape = "SQUARE"
    ld.size = 30
    ld.energy = 2800
    ld.color = (0.60, 0.70, 1.0)
    ob = link(bpy.data.objects.new("sky_fill", ld))
    ob.location = (MIRROR_X * 2.5, 8.5, 25)
    blockers = bpy.data.collections.new("sky_blockers")
    ob.light_linking.blocker_collection = blockers
    return ob, blockers


def world():
    w = bpy.data.worlds.new("dusk")
    try:
        w.use_nodes = True
    except AttributeError:
        pass
    nt = w.node_tree
    bg = next(n for n in nt.nodes if n.type == "BACKGROUND")
    env = nt.nodes.new("ShaderNodeTexEnvironment")
    env.image = bpy.data.images.load(str(ASSETS / "hdri" / "kloppenheim_02_puresky.hdr"))
    nt.links.new(env.outputs["Color"], bg.inputs["Color"])
    bg.inputs["Strength"].default_value = 0.3
    scene.world = w


# ---------------------------------------------------------------- render

def configure(floor, blockers):
    """Show what the camera should see for one floor's render.

    Floor 0: the upper floor is gone except its slab, which stays as an invisible ceiling. Floor 1: the ground floor
    stays whole (seen through the voids), the roof is an invisible ceiling. On the rendered floor, everything above
    the cut ("hidden") is invisible to the camera but still holds the lamps' light in each room.
    """
    for ob in list(blockers.objects):
        blockers.objects.unlink(ob)
    for ob in OBJS:
        fl, role = ob["floor"], ob["role"]
        hide, cam = False, True
        if floor == 0 and fl == 1:
            hide, cam = role != "slab", False
        elif fl == floor and role in ("hidden", "roof"):
            cam = False
        ob.hide_render = hide
        ob.visible_camera = cam
        if cam and not hide:
            blockers.objects.link(ob)


def set_layer(layer):
    for eid, lamps in LAMPS.items():
        for ob in lamps:
            ob.hide_render = eid != layer
    for eid, mats in EMIT.items():
        for m, strength in mats:
            principled(m).inputs["Emission Strength"].default_value = strength if eid == layer else 0.0


def setup_render():
    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type = "METAL"
    prefs.get_devices()
    for d in prefs.devices:
        d.use = d.type == "METAL"   # GPU only: CPU+GPU hybrid is slower on Apple silicon
    scene.render.engine = "CYCLES"
    scene.cycles.device = "GPU"
    scene.cycles.samples = SAMPLES
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.use_denoising = True
    scene.cycles.denoiser = "OPENIMAGEDENOISE"
    scene.cycles.max_bounces = 8
    scene.cycles.caustics_reflective = False
    scene.cycles.caustics_refractive = False
    scene.render.use_persistent_data = True
    scene.view_settings.view_transform = "AgX"
    try:
        scene.view_settings.look = "AgX - Punchy"
    except TypeError:
        pass
    scene.view_settings.exposure = 0.6
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_depth = "8"


def setup_camera():
    cd = bpy.data.cameras.new("cam")
    cd.lens = CAM_LENS
    cam = link(bpy.data.objects.new("cam", cd))
    scene.camera = cam
    el, az = math.radians(CAM_ELEVATION), math.radians(CAM_AZIMUTH)
    d = Vector((math.cos(el) * math.cos(az), math.cos(el) * math.sin(az), math.sin(el)))
    cam.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    corners = [Vector((MIRROR_X * x * CM, y * CM, z * CM)) for x in (-40, 536) for y in (-200, 1790) for z in (0, CUT)]
    scene.render.resolution_x = scene.render.resolution_y = WIDTH
    deps = bpy.context.evaluated_depsgraph_get()
    cam.location = cam.camera_fit_coords(deps, [c for v in corners for c in v])[0]
    bpy.context.view_layer.update()
    pts = [world_to_camera_view(scene, cam, c) for c in corners]
    xs, ys = [p.x for p in pts], [p.y for p in pts]
    aspect = (max(ys) - min(ys)) / (max(xs) - min(xs))
    scene.render.resolution_y = int(WIDTH * aspect / 2) * 2
    deps = bpy.context.evaluated_depsgraph_get()
    cam.location = cam.camera_fit_coords(deps, [c for v in corners for c in v])[0]
    bpy.context.view_layer.update()
    return cam


def main():
    for ob in list(bpy.data.objects):
        bpy.data.objects.remove(ob)
    build_materials()
    build_walls()
    build_slabs()
    build_stair()
    build_context()
    build_furniture()
    build_elements()
    mirror = link(bpy.data.objects.new("mirror", None))
    mirror.scale = (MIRROR_X, 1, 1)
    for ob in list(scene.objects):
        if ob.parent is None and ob is not mirror:
            ob.parent = mirror
    world()
    sky, blockers = sky_fill()
    setup_render()
    cam = setup_camera()
    base_loc = cam.location.copy()
    (OUT / "raw").mkdir(parents=True, exist_ok=True)
    points_file = OUT / "points.json"
    points = json.loads(points_file.read_text()) if points_file.exists() else {"floors": {}, "elements": {}}
    for f in FLOORS:
        configure(f, blockers)
        cam.location = base_loc + Vector((0, 0, F_BASE[f] * CM))
        bpy.context.view_layer.update()
        W, H = scene.render.resolution_x, scene.render.resolution_y
        points["floors"][str(f)] = {"size": [W, H]}
        for e in ELEMENTS:
            if e["floor"] != f:
                continue
            hx, hy, hz = e.get("hotspot") or [*e["fixtures"][0].get("at", e["fixtures"][0].get("from", [0, 0])[:2]), 100]
            p = world_to_camera_view(scene, cam, Vector((MIRROR_X * hx * CM, hy * CM, (F_BASE[f] + hz) * CM)))
            points["elements"][e["id"]] = {"floor": f, "xy": [round(p.x * W, 1), round((1 - p.y) * H, 1)]}
        layers = ["base"] + [e["id"] for e in ELEMENTS if f in e.get("floors", [e["floor"]])]
        for layer in layers:
            if ONLY and layer not in ONLY:
                continue
            set_layer(layer)
            scene.render.filepath = str(OUT / "raw" / f"f{f}_{layer}.png")
            bpy.ops.render.render(write_still=True)
            print("rendered", scene.render.filepath, flush=True)
    points_file.write_text(json.dumps(points, indent=1))


main()
