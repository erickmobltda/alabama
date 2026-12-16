# Unidade 05 · 3D House Model

Interactive 3D model of a two-floor attached townhouse ("Unidade 05"), rebuilt from its architectural drawings (floor plans for the ground and upper floors, sections Corte AA and Corte BB, scale 1:50). Edit walls, doors, windows and rooms, and lay out electrical junction boxes connected by conduits. All model data lives in `house.json`, so every change can be committed and reviewed in git.

## Quick start

Requires [Node.js](https://nodejs.org/) 18 or newer. No packages to install.

```bash
node server.js        # or: npm start
```

Open http://127.0.0.1:8000. Every edit is written to `house.json` (and the AI brief `house.md`) within about half a second. Then:

```bash
git add house.json house.md && git commit -m "Update electrical layout"
```

Use another port with `PORT=9000 node server.js`.

## Files

| File | What it is |
|---|---|
| `index.html` | The whole app: HTML, CSS and JavaScript. Contains no house data. |
| `house.json` | The whole model, electrical layout and structure included: floors, slabs, stair, rooms, walls with openings, junction boxes, conduits. Source of truth. |
| `house.md` | Generated brief for AI agents, rewritten on every save. Created on the first edit. |
| `server.js` | Zero-dependency local server: serves the folder and saves `house.json` / `house.md`. |
| `package.json` | Only provides `npm start`. |
| `render/` | Photo-style renders of the model for the Home Assistant floor plan. See [Home Assistant floor plan](#home-assistant-floor-plan). |

## Where the page saves

The page detects how it was opened and shows the result under the title:

| Opened via | Loads from | Saves to |
|---|---|---|
| `node server.js` | `house.json` | `house.json` + `house.md` (green dot) |
| GitHub Pages or any static host | The committed `house.json` | Nowhere (blue dot). Changes last until you reload. |
| Double-clicking `index.html` (`file://`) | Nothing: browsers block reading local files from a page | Nowhere. Use the server instead. |

## Workflow

1. `node server.js`, then edit at http://127.0.0.1:8000. Every change lands in `house.json` and `house.md`.
2. `git add house.json house.md && git commit -m "…" && git push`
3. GitHub Pages redeploys and shows the new `house.json` once the deployment in the Actions tab finishes.

If you edit `house.json` by hand or switch branches while the page is open, use **Data → Reload from house.json**.

The JSON is formatted with one property per line and coordinate pairs on one line, so diffs show exactly which wall, box or conduit changed.

## Features

**View**
- Orbit, zoom and pan the camera (mouse, trackpad or touch), with preset views: 3D, Top and Street.
- Show or hide each floor, the exterior walls and the roof slab; toggle labels.
- "Exterior walls" hides every wall flagged exterior (by default the party walls and the front and back façades), together with their boxes and conduits. Any wall can be flagged in its inspector.
- Wall-height sliders per floor. Raising the ground floor lifts the whole upper floor.
- "Wall cut" slider to lower all walls and look inside.
- Approximate measurements are tinted amber.
- **Structure** (checkbox, on by default): pillars, grade beams and footings in a muted red. Pillars show as a red band across the wall they sit in, from the footing to the roof slab. With X-ray on, the ground slab turns see-through so the foundation shows.
- See past walls: Alt/Option-click a wall to make it see-through, Alt/Option+Shift-click to hide it, or use **See-through** / **Hide wall** in its inspector. **X-ray walls** (key X) makes every wall see-through. See-through walls let clicks pass, so you can select, drag and edit boxes, conduits and joints behind them. **Show all walls** restores everything. This is a view setting and is not saved to `house.json`.

**Walls and openings**
- Draw walls on the selected floor, snapping to a 5 cm grid and to wall ends (Shift keeps them straight).
- Edit coordinates, length, thickness, height and type (masonry or glass).
- Move and rotate walls with on-screen handles.
- Add, edit and remove doors and windows (width × height / sill, the Brazilian plan notation).

**Rooms**
- Rename rooms and edit their area label, label position, floor and bounding rectangle; add and delete rooms.
- Picking a room in the Rooms tab flies the camera to it.

**Electrical**
- Wall boxes (12 × 12 cm squares) on any wall face; drag them along a wall or onto another wall.
- Ceiling boxes for light points, placed with the **Ceiling** tool on the active floor; drag them across the ceiling.
- Each box has a type (outlet, switch, light point, AC outlet, shower, panel, other) and a circuit number. Panels (QD) are drawn 30 × 45 cm.
- **Data → Systems layout** replaces all boxes and conduits from a file, keeping walls and rooms.
- Conduits between boxes; a box can have zero or many. Routing is *automatic* (on the wall face when both boxes share a wall face; otherwise up to the ceiling, straight through the slab, and down), *straight*, or *custom*.
- Custom paths: double-click a conduit to add a joint where you click, or use **Add joint** in its inspector. Drag a joint to move it horizontally; hold Shift while dragging to change its height. Joints can also be typed in, removed, or reset to the automatic path. They are stored in absolute coordinates, so they stay put when a box moves.
- Conduit types: **power**, **lighting**, **communication**, **alarm**, **cold water**, **hot water** and **drain**, each with its own colour and a show/hide filter in the Systems tab.
- Box types also cover the alarm and communication systems: door/window sensor, motion sensor, alarm keypad, alarm central, camera, video intercom, TV outlet, phone/data outlet, junction box.
- Length per conduit and in total.
- Picking a box or conduit in the Systems tab flies the camera to it.

**Data**
- Undo and redo for every change.
- Markdown brief for AI agents (copy from the Data tab, or `house.md` when using the server).
- JSON import and export.

## Keyboard shortcuts

| Key | Action |
|---|---|
| V / W / B / L / C | Select / Wall / Box / Ceiling / Conduit tool |
| G / R | Move / rotate selected wall |
| Delete, Backspace | Delete selection |
| X | X-ray: all walls see-through |
| H | Hide selected wall |
| Alt/Option-click, + Shift | Make a wall see-through, or hide it |
| Esc | Stop drawing, clear selection |
| Ctrl/Cmd + Z | Undo |
| Ctrl/Cmd + Shift + Z, Ctrl/Cmd + Y | Redo |

## Working with AI agents

Point the agent at `house.md` to understand the house: coordinate system, floors, stair, rooms with bounds, every wall and opening, each box's room, wall, face and position, and each conduit's route and length. To make changes, the agent edits `house.json` following the schema below; reload the page to see them.

## Data model

All dimensions are in centimetres.

- **Plan coordinates (x, y):** x runs across the lot, 0 = outer face of the left party wall, 496 = outer face of the right one. y runs along the lot, 0 = back line of the house, 1695 = street front; negative y is the back yard. Standing in the street facing the house, +x is to your right.
- **Elevation:** `z` is height above a floor's finished level. Ground floor base is 0; upper floor base = ground floor height + slab.
- **Walls** are centrelines from start to end; thickness is split equally on both sides. Face A is on the side of the normal (−u.y, u.x), where u is the unit vector from start to end; Face B is opposite.

```text
version     2
floors[2]   {name, height}
slab        upper-floor slab thickness
slabs       {ground: {outer, holes, top, thickness}, upper: {outer, holes}, roof: {outer, holes}}
            outer = [[x, y], ...]   holes = [[[x, y], ...], ...]
stair       {width, tread, risers, approx,
             flight1: {x0, x1, yStart, treads}, landing: {x0, x1, y0, y1}, flight2: {y0, y1, xStart, treads}}
rooms[]     {id, floor (0|1), name, area, x, y, bounds [x0, y0, x1, y1]}
walls[]     {id, floor (0|1), name, x1, y1, x2, y2, t, h (null = floor height),
             type ("wall"|"glass"), exterior, approx, note,
             openings[] {id, kind ("door"|"window"), offset, width, height, sill, approx, note}}
boxes[]     {id, label, kind ("outlet"|"switch"|"light"|"ac"|"shower"|"panel"|"sensor"|"motion"|"keypad"|"alarm_central"|
             "camera"|"intercom"|"tv"|"data"|"junction"|"water_cold"|"water_hot"|"drain"|"valve"|"flush_valve"|
             "shower_mixer"|"shower_head"|"water_heater"|"pipe_end"|"other"), circuit, approx,
             mount "wall":    wallId, along, z, side (1 = Face A, -1 = Face B)
             mount "ceiling": floor, x, y}
conduits[]  {id, a, b, type ("power"|"lighting"|"communication"|"alarm"|"water_cold"|"water_hot"|"sewer"),
             mode ("orthogonal"|"straight"|"custom"), points [{x, y, z}] (custom joints; z = elevation above the Térreo floor)}
structure   {source, locked, notes[],
             pillars[]  {id, section, x0, y0, x1, y1, bottom, top ("roof"|z), footing, note},
             beams[]    {id, section, b, h, x1, y1, x2, y2, level (m, project datum), top (z), note},
             footings[] {id, pillar, x0, y0, x1, y1, height, bottom, note},
             joists[]   {id, label, x0, y0, x1, y1, dir ("x"|"y"), spacing, width, approx, note},
             rooftop[]  {id, label, x0, y0, x1, y1, height, approx, note}}
```

`offset` on an opening is the distance from the wall start to the opening centre; `along` on a box is the distance from the wall start. Slabs and the stair are only editable in `house.json`.

## How the drawings were read

- Lot 496 × 1695 cm; party walls 20 cm, interior walls 10 cm.
- Heights from Corte BB: ground floor 290 cm, slab 12 cm, upper floor 280 cm.
- Door and window sizes come from the plan labels; their positions along each wall were scaled from the drawing (about ±10 cm).
- Marked approximate: the service area walls (placed from the 3,53 m² area), the barbecue grill block, the glass panels around the light wells, the suite's chamfered walls and door, the balcony railings, the stair and the room bounding rectangles.
- Not modelled: floor level steps (−0,70 / −0,65 / +0,60 / +0,65 m), roof parapet, rufo, marquise, façade cladding, door leaves and swing direction.
- The three junction boxes labelled "(example)" are samples; remove them from the Systems tab.

## How it is built

- One HTML file with vanilla JavaScript, no build step.
- [three.js](https://threejs.org/) 0.147.0 from jsDelivr, with `OrbitControls` and `TransformControls` from `examples/js`. 0.147 is the last line that ships these as non-module scripts; moving to a newer three.js means switching to ES modules.
- Fonts from Google Fonts with system fallbacks. Needs internet access for the CDN files.
- The scene is rebuilt from the state object on every change; undo and redo store JSON snapshots.
- `server.js` listens on 127.0.0.1 only, refuses cross-origin saves, validates the JSON before writing, and writes atomically (temp file, then rename).

## Publishing on GitHub Pages

1. Push the repository to GitHub.
2. Go to **Settings → Pages**.
3. Under **Build and deployment**, choose **Deploy from a branch**, select your default branch and the `/ (root)` folder, and save.
4. The site is served at `https://<user>.github.io/<repo>/` once the deployment finishes.

The published site always shows the committed `house.json` and is read-only: anything changed there is gone on reload.

## Electrical layout (TIPO A)

The boxes and conduits in `house.json` were read from the electrical sheet *016-13 Elétrico*, plans "TIPO A · Pavimento Térreo" and "TIPO A · Pavimento Superior" (1:50). Unidade 05 is a TIPO A unit per the sheet's key plan.

- Symbols follow NBR 5444 as drawn: double circle = ceiling light (letter = switch, number = circuit); triangle outline / half-filled / filled = outlet low / mid / high; open circle = one-way switch; filled circle = three-way switch; half circle = wall light.
- Positions are measured at the conduit end squares on the sheet and converted with the same 1:50 scale as the plans (about ±5 cm).
- Mounting heights are not on the sheet. Defaults: outlets 30 / 110 / 220 cm, switches 110, panels 150, wall lights 200, spa motor 30, grill light 160. Every wall box is flagged approximate.
- Conduits follow the drawn connections between points; their automatic routing is schematic (vertical on walls, straight across the slab), not the drawn curves. Use custom joints to match a real route.
- Conduit types were assigned automatically: runs between lights and switches only are *lighting*, everything else *power*. The sheet has no communication points.
- Circuits 12–14 (air conditioning) run over the roof slab and have no points on the plans, so they are not modelled. The QD1 → QD2 feeder and the hall switch riser to the void lights are cross-floor conduits.

## Alarm and communication layout (TIPO A)

Read from the sheet *016-13 Comunicação/Alarme*, plans "TIPO A · Pavimento Térreo" and "TIPO A · Pavimento Superior" (1:50): 31 boxes and 31 conduits (20 alarm, 11 communication), stored in `house.json` with everything else. Box IDs start with `a`, conduit IDs with `ca`.

- The sheet has no legend. Symbols were read as: filled circle on a door or window = alarm sensor; labelled "Sensor Presença" = motion sensor; camera icons = cameras ("Caixa 2x4", H = 220 cm); "Teclado do Alarme" = keypad ("Caixa 4x4", H = 150 cm); "Vídeo Porteiro" = video intercom; triangle with a bar = TV outlet; the "a"-shaped symbol = phone/data outlet.
- Two line styles: "— · · —" runs (sensors, keypad) are typed **alarm**; "— · —" runs (TV, phone/data, cameras, intercom) are typed **communication**.
- The Térreo runs meet at a ceiling junction in the Estar that rises ("Sobe para central do Alarme") to the alarm central on the Superior circulation wall, next to QD2. The "Deixar espera sobre a laje" stub above the slab is not modelled.
- Heights given on the sheet: cameras 220, keypad 150. Defaults: opening sensors 10 cm above the opening (220, entrance 260), motion sensors 220, intercom and central 150, TV and phone/data 30. Those boxes are flagged approximate.
- TV and phone/data points that fall on a power outlet were shifted 15–20 cm along the wall so the boxes don't overlap.
- The TV and phone/data pair on the right wall at the stair ("Corre pela parede") is drawn on the Superior plan, over the stair void. It is placed there, 30 cm above the upper floor level; check whether it belongs on the Térreo instead.

## Plumbing layout

Read from twelve wall views titled "Casa 01 - esquerda" (one A4 sheet per wall: cozinha, churrasqueira, área de serviço ×2, lavabo, banho social ×2, banho suíte ×2, quarto do meio, quarto dos fundos ×2): 67 points and 44 pipes (24 cold water, 15 hot water, 5 drain), stored in `house.json`. Point IDs start with `h_`, pipe IDs with `ch`.

- The views are elevations without a plan, so each one was matched to a wall by cross-checks: the kitchen risers line up with the riser in Dormitório 2 above; both bathroom sinks fall under the mirror lights of the electrical layout; the suíte shower sits by the electric shower point; the heater risers line up with the riser in the back Dormitório. Corrected by hand afterwards: both showers are on the left party wall with the sink and toilet, and the lavabo has its sink on the party wall opposite the door and its toilet on the wall with the área de serviço.
- Horizontal positions are the dimensions on the views, measured from the corner each view shows. Heights are not dimensioned: they were measured on the drawings, which are close to scale, and every point is flagged approximate. The lavabo view is a perspective sketch, so its toilet flush valve (110 cm) and inlet (33 cm) use the heights of the other toilets.
- Pipes that leave a room through the ceiling or floor end at a "Pipe through slab" point. Risers that run through both floors are joined across the slab.
- Assumptions to check: the upstairs chimney face is taken at y ≈ 36 so the back-bedroom risers line up with the churrasqueira below; the washing machine drop runs from the back-bedroom wall across under the slab to the left party wall; the jacuzzi feeds are drawn on the kitchen face of the churrasqueira wall, as on the view.
- Not modelled: drain lines beyond the outlet (only a short drop to the floor), toilet drains, the gas line to the heater and the roof tank.

## Structure (locked)

From the builder's structural set (`Est01-04` "Forma do pavimento Baldrame", 1:50, and the beam details `Est02–04`), measured on the vector PDF: 15 pillars, 13 grade beams (vigas baldrame) and 14 footings (sapatas) of Unidade 05. Unidade 05 is the last unit from left to right; its party wall with Unidade 04 is at X = 1914 of 2400 cm on the sheet.

- The builder's set only covers the foundation. There are no upper-floor or roof beam layouts and no pillar heights, so pillars are drawn from the footing to the roof slab.
- Memorial: reinforced-concrete pillars and beams, hollow-brick infill walls, precast slab. Pillars and beams must not be cut, drilled or removed.
- Grade beams are −0.50 / −0.55 m in the structural datum; −0.50 is placed at the unit subfloor. Footing depth comes from the unlabeled last column of the footing table (1.20 / 1.50 m).
- P11, P17, P30, P52, their footings and beam VB136 sit on the party wall and are shared with Unidade 04.
- P7: the plan says 10×40 and the table 10×35; per the structural plan it projects ~30 cm into the área de serviço, which the architectural plan does not show.
- Roof slab over Dormitório 2 (`LJ-D2`): precast joists (vigotas) with ceramic lajotas. The direction, from the corridor wall to the external wall, was seen on site through the light-fixture opening. The ~42 cm spacing is an estimate.
- Water tank housing (`CX-AGUA`): position and height estimated from a drone photo and the facade, with an error that can exceed 50 cm. Shown as a translucent volume on the roof.
- In the editor, structure is locked: click an element to see its data; it cannot be moved or deleted. Edit `house.json` to change it.

## Builder documents check (Dec 2026)

All builder PDFs were compared with this model. The hydraulic views and the alarm/communication sheet are the same files used before; `Elétrica-2` is the same drawing, rotated. Re-measured on the vector architectural plans and corrected: the Churrasqueira/Estar sliding door (x 159–249), the entrance door (x 323–453), the glass beside the stair void (x 255), the social bathroom walls (y 172 and 431.5), the Dormitório 2 chamfer (≈25×25 cm) and the suite corner (bathroom wall to y 867, 15×15 chamfer, sliding suite door at y 882–967). Ceiling lights match the electrical plan within 5 cm, wall boxes within about 8 cm.

## Home Assistant floor plan

`render/` turns `house.json` into the interactive floor plan on the Home Assistant dashboard **Casa** (`/casa-3d`): a cutaway of both floors at dusk, where each light, AC and the TV lights up on the picture when it is on, and tapping its icon toggles it (hold for details).

| File | What it is |
|---|---|
| `render/elements.json` | What the plan shows: each light/AC/TV, its Home Assistant entity, fixture type and position (cm, model coordinates). Positions marked *guess* in `note` were not on the drawings. |
| `render/fetch_assets.py` | Downloads the CC0 [Poly Haven](https://polyhaven.com) textures, dusk sky and models into `render/assets/` (gitignored). |
| `render/scene.py` | Blender script: builds the house (walls with openings, floors, slabs, stair, furniture, lamps) and renders each floor with every light off (`base`) and once per element with only that element on. |
| `render/compose.py` | Stacks the floors, crops each element's render to the area it lights, and writes the dashboard config. |
| `render/deploy.py` | Copies the images to `/config/www/floorplan` and saves the dashboard. |

```bash
brew install --cask blender                                              # once
python3 render/fetch_assets.py                                           # once
blender -b -P render/scene.py -- --preview                               # quick 1000 px check (~2 min)
blender -b -P render/scene.py                                            # final 2400 px (~30-40 min on an M5)
uv run --with pillow python render/compose.py
source ~/.zshrc && uv run --with websockets python render/deploy.py      # needs HA_URL, HA_TOKEN and `ssh ha`
```

`--floors 0` and `--only base,kitchen_ceiling` re-render just part of it; `compose.py` reuses the other images.

How it looks real:
- **Cycles** path tracing on the GPU (Metal), denoised, AgX colour management.
- Walls are **cut at 1.60 m** (the party wall facing the camera at 0.30 m). Everything above the cut, the ceilings and the upper floor are **invisible to the camera but still there for the light**, so each lamp lights only its own room, as in the real house.
- A soft blue-hour light from above ignores those hidden ceilings (light linking), so the house reads even with every lamp off.
- Overlays are blended with `mix-blend-mode: lighten`, so any combination of lights on looks right.
- Wall-mounted items above the cut (AC units, sconces on the near wall) are hidden. Their light still shows.

To change a fixture, edit `render/elements.json` and run again from `scene.py` (with `--only <id>` for just that one). Furniture positions are in `build_furniture()` in `scene.py`.

