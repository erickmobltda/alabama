# Unidade 05 · house model

Generated 2026-12-16 13:49 from the interactive 3D model. Source drawings: floor plans (térreo, superior) and sections Corte AA / Corte BB at 1:50. Two-floor attached townhouse.

## How to read this file

- Units are centimetres unless stated.
- Plan coordinates (x, y): x runs across the lot, 0 = outer face of the left party wall, 496 = outer face of the right party wall. y runs along the lot, 0 = back line of the house, 1695 = street front; negative y is the back yard.
- Standing in the street facing the house: +x is to your right, −y is away from you (toward the back).
- Elevation: `z` is height above that floor's finished level. Absolute elevation = floor base + z (ground floor base = 0).
- Walls are centrelines from start to end; thickness is split equally on both sides.
- Openings: `offset` = distance along the wall from its start to the opening centre. Sizes use the Brazilian plan notation width × height / sill.
- Wall faces: with u = unit vector start→end, Face A is on the side of normal (−u.y, u.x); Face B is opposite. Every box also states the compass-free direction it faces.
- Room bounds are bounding rectangles, not exact outlines; irregular rooms overlap (smallest match wins).
- `approx` means the value was scaled from the drawing or derived from a room area, not read from a dimension.

## Floors

| Floor | Base elevation | Wall height | Slab below |
|---|---|---|---|
| Térreo | 0 | 290 | ground |
| Superior | 302 | 280 | 12 |

Stair (approximate): 90 wide, 17 risers of 17.8 cm, 28 cm treads. First flight: x 386–476, rising toward −y from y 1253 to y 973. Landing: x 386–476, y 885–973. Second flight: y 885–975, rising toward −x from x 386 to x 246, arriving on Superior.

## Rooms

| ID | Floor | Name | Area | Bounds x | Bounds y | Label at |
|---|---|---|---|---|---|---|
| r1 | Térreo | Lavanderia | 3,53 m² | 20–159 | 0–266 | 89, 128 |
| r2 | Térreo | Lavabo | 1,93 m² | 20–145 | 276–431 | 85, 353 |
| r3 | Térreo | Churrasqueira | 19,44 m² | 169–476 | 0–565 | 300, 280 |
| r4 | Térreo | Cozinha | 6,18 m² | 270–476 | 575–875 | 372, 725 |
| r5 | Térreo | Estar/Jantar | 26,97 m² | 20–476 | 575–1195 | 140, 900 |
| r6 | Térreo | Garagem | 13,10 m² | 20–290 | 1205–1695 | 155, 1450 |
| r7 | Superior | Dormitório | 9,80 m² | 155–476 | 10–315 | 315, 165 |
| r8 | Superior | BWC | 3,12 m² | 20–145 | 170–418 | 85, 295 |
| r9 | Superior | BWC | 3,12 m² | 20–145 | 575–825 | 85, 700 |
| r10 | Superior | Circ. | 6,13 m² | 155–240 | 325–975 | 200, 720 |
| r11 | Superior | Dormitório | 6,60 m² | 255–476 | 575–875 | 365, 730 |
| r12 | Superior | Suíte Casal | 14,71 m² | 20–295 | 835–1565 | 90, 1300 |
| r13 | Superior | Sacada | 3,36 m² | 20–295 | 1575–1690 | 160, 1635 |
| r14 | Superior | Vazio | — | 245–476 | 325–565 | 358, 445 |
| r15 | Superior | Vazio | — | 20–145 | 428–565 | 85, 496 |
| r16 | Superior | Vazio | — | 170–476 | 885–1475 | 390, 1250 |

## Walls

### Térreo

| ID | Name | Start (x,y) | End (x,y) | Length | Thick | Height | Type | Exterior | Approx | Openings |
|---|---|---|---|---|---|---|---|---|---|---|
| g1 | Party wall (left) | 10, -83 | 10, 1695 | 1778 | 20 | 290 | masonry | yes | yes | — |
| g2 | Party wall (right) | 486, -150 | 486, 1695 | 1845 | 20 | 290 | masonry | yes | no | — |
| g3 | A.Serviço back | 20, 5 | 164, 5 | 144 | 10 | 290 | masonry | yes | yes | window 100×120/90 @61 |
| g4 | A.Serviço side | 164, 0 | 164, 276 | 276 | 10 | 290 | masonry | no | yes | door 80×210 @216 |
| g5 | A.Serviço / Lavabo | 20, 271 | 164, 271 | 144 | 10 | 290 | masonry | no | yes | — |
| g6 | Lavabo side | 150, 276 | 150, 436 | 160 | 10 | 290 | masonry | no | no | door 70×210 @115 (approx) |
| g7 | Lavabo back | 20, 436 | 155, 436 | 135 | 10 | 290 | masonry | no | no | window 100×50/170 @58 |
| g8 | Churrasqueira / Estar | 20, 570 | 476, 570 | 456 | 10 | 290 | masonry | no | no | door 90×210 @184; window 130×100/110 @315 |
| g9 | Churrasqueira (grill) | 416, 41 | 476, 41 | 60 | 82 | 220 | masonry | no | yes | — |
| g10 | Cozinha / Estar | 268, 880 | 476, 880 | 208 | 10 | 290 | masonry | no | no | — |
| g11 | Garagem / Estar | 20, 1200 | 242, 1200 | 222 | 10 | 290 | masonry | no | no | window 150×120/90 @105 |
| g12 | Garagem chamfer | 242, 1200 | 295, 1253 | 75 | 10 | 290 | masonry | no | no | — |
| g13 | Garagem side | 295, 1253 | 295, 1695 | 442 | 10 | 290 | masonry | no | no | door 142×210 @311 (approx) |
| g14 | Entrance | 300, 1488 | 476, 1488 | 176 | 10 | 290 | masonry | yes | no | door 130×250 @88 |
| wyioquh | Wall 41 | 25, 1690 | 285, 1690 | 260 | 10 | 290 | masonry | yes | no | door 600×280 @0 |

### Superior

| ID | Name | Start (x,y) | End (x,y) | Length | Thick | Height | Type | Exterior | Approx | Openings |
|---|---|---|---|---|---|---|---|---|---|---|
| u1 | Party wall (left) | 10, 0 | 10, 1695 | 1695 | 20 | 280 | masonry | yes | no | — |
| u2 | Party wall (right) | 486, -150 | 486, 1695 | 1845 | 20 | 280 | masonry | yes | no | — |
| u3 | Dormitório back | 150, 5 | 476, 5 | 326 | 10 | 280 | masonry | yes | no | window 150×120/90 @165 |
| u4 | BWC / Dormitório | 150, 0 | 150, 437 | 437 | 10 | 280 | masonry | no | no | door 70×210 @386 |
| u5 | BWC window wall | 20, 172 | 150, 172 | 130 | 10 | 280 | masonry | no | no | window 100×50/160 @63 |
| u6 | BWC / Vazio | 20, 432 | 150, 432 | 130 | 10 | 280 | masonry | no | no | — |
| u7 | Dormitório front | 155, 320 | 476, 320 | 321 | 10 | 280 | masonry | no | no | door 80×210 @42 (approx) |
| u8 | Vazio glass (circulation) | 255, 327 | 255, 567 | 240 | 10 | 280 | glass | no | no | — |
| u9 | Vazio glass (light well) | 150, 437 | 150, 565 | 128 | 10 | 280 | glass | no | no | — |
| u10 | BWC 2 back | 20, 570 | 150, 570 | 130 | 10 | 280 | masonry | no | no | window 100×50/160 @63 |
| u11 | Dormitório 2 back | 240, 570 | 476, 570 | 236 | 10 | 280 | masonry | no | no | window 130×120/90 @155 |
| u12 | BWC 2 side | 150, 570 | 150, 867 | 297 | 10 | 280 | masonry | no | no | — |
| u13 | Dormitório 2 side | 250, 575 | 250, 856 | 281 | 10 | 280 | masonry | no | no | door 80×210 @52 |
| u14 | Dormitório 2 chamfer | 250, 856 | 275, 881 | 35 | 10 | 280 | masonry | no | no | — |
| u15 | Dormitório 2 front | 275, 881 | 476, 881 | 201 | 10 | 280 | masonry | no | no | — |
| u16 | BWC 2 / Suíte | 20, 830 | 150, 830 | 130 | 10 | 280 | masonry | no | no | door 70×210 @85 |
| u17 | Suíte chamfer (BWC) | 150, 867 | 165, 882 | 21 | 10 | 280 | masonry | no | no | — |
| u18 | Suíte side (circulation) | 165, 882 | 165, 1195 | 313 | 10 | 280 | masonry | no | no | door 80×210 @44 |
| u19 | Suíte step | 165, 1195 | 245, 1195 | 80 | 10 | 280 | masonry | no | yes | — |
| u20 | Suíte chamfer (vazio) | 245, 1195 | 295, 1245 | 71 | 10 | 280 | masonry | no | yes | — |
| u21 | Suíte side (vazio) | 295, 1245 | 295, 1570 | 325 | 10 | 280 | masonry | no | no | — |
| u22 | Suíte / Sacada | 20, 1570 | 300, 1570 | 280 | 10 | 280 | masonry | yes | yes | door 160×210 @129 |
| u23 | Sacada railing | 20, 1692 | 300, 1692 | 280 | 5 | 110 | glass | yes | yes | — |
| u24 | Sacada railing (side) | 297, 1575 | 297, 1692 | 117 | 5 | 110 | glass | yes | yes | — |
| u25 | Vidro fixo (façade) | 300, 1480 | 476, 1480 | 176 | 10 | 280 | glass | yes | no | — |
| u26 | Circulation guard | 170, 975 | 246, 975 | 76 | 5 | 110 | glass | no | yes | — |

## Junction boxes

189 boxes: 167 on walls, 22 on ceilings. Boxes are 12 × 12 cm squares (panels and the alarm central 30 × 45). Ceiling boxes sit on the underside of the slab or roof above their floor.

| ID | Label | Type | Circuit | Floor | Room | Mount | Wall | Along | z | Face | Faces | Plan x, y | Abs. elevation | Approx | Conduits |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gLb | Light b (A.Serviço) | Light point | 1 | Térreo | Lavanderia (r1) | ceiling | — | — | — | — | down (ceiling) | 90, 134 | 290 | no | 5 |
| gA1 | Outlet A.Serviço 1 | Outlet | 2 | Térreo | Lavanderia (r1) | wall | g1 Party wall (left) | 127 | 110 | B | +x (right) | 21, 44 | 110 | yes | 1 |
| gA2 | Outlet A.Serviço 2 | Outlet | 2 | Térreo | Lavanderia (r1) | wall | g1 Party wall (left) | 177 | 110 | B | +x (right) | 21, 94 | 110 | yes | 2 |
| gA3 | Outlet A.Serviço 3 | Outlet | 2 | Térreo | Lavanderia (r1) | wall | g4 A.Serviço side | 36 | 110 | A | −x (left) | 158, 36 | 110 | yes | 1 |
| gA4 | Switch b + outlet | Switch | 1/2 | Térreo | Lavanderia (r1) | wall | g4 A.Serviço side | 168 | 110 | A | −x (left) | 158, 168 | 110 | yes | 1 |
| gLc | Light c (Lavabo) | Light point | 1 | Térreo | Lavabo (r2) | ceiling | — | — | — | — | down (ceiling) | 84, 351 | 290 | no | 5 |
| gSc | Switch c | Switch | 1 | Térreo | Lavabo (r2) | wall | g6 Lavabo side | 69 | 110 | A | −x (left) | 144, 345 | 110 | yes | 1 |
| gShgi | Switch h/g/i | Switch | 1 | Térreo | — | wall | g6 Lavabo side | 15 | 110 | B | +x (right) | 156, 291 | 110 | yes | 1 |
| gLav | Outlet Lavabo | Outlet | 2 | Térreo | Lavabo (r2) | wall | g1 Party wall (left) | 489 | 110 | B | +x (right) | 21, 406 | 110 | yes | 2 |
| gLi | Wall light i (light well) | Light point | 1 | Térreo | — | wall | g1 Party wall (left) | 586 | 200 | B | +x (right) | 21, 503 | 200 | yes | 1 |
| gLg | Light g (Churrasqueira) | Light point | 1 | Térreo | Churrasqueira (r3) | ceiling | — | — | — | — | down (ceiling) | 323, 162 | 290 | no | 5 |
| gSf | Switch f | Switch | 1 | Térreo | Churrasqueira (r3) | wall | g9 Churrasqueira (grill) | 17 | 110 | A | +y (toward street) | 433, 83 | 110 | yes | 2 |
| gLf | Light f (grill hood) | Light point | 1 | Térreo | Churrasqueira (r3) | wall | g9 Churrasqueira (grill) | 39 | 160 | A | +y (toward street) | 455, 83 | 160 | yes | 1 |
| gC1 | Outlet Churrasqueira 1 | Outlet | 2 | Térreo | Churrasqueira (r3) | wall | g2 Party wall (right) | 248 | 110 | A | −x (left) | 475, 98 | 110 | yes | 1 |
| gC2 | Outlet Churrasqueira 2 | Outlet | 2 | Térreo | Churrasqueira (r3) | wall | g2 Party wall (right) | 338 | 110 | A | −x (left) | 475, 188 | 110 | yes | 2 |
| gC3 | Double outlet Churrasqueira | Outlet | 2 | Térreo | Churrasqueira (r3) | wall | g2 Party wall (right) | 441 | 110 | A | −x (left) | 475, 291 | 110 | yes | 3 |
| gLh | Wall light h | Light point | 1 | Térreo | Churrasqueira (r3) | wall | g2 Party wall (right) | 596 | 200 | A | −x (left) | 475, 446 | 200 | yes | 1 |
| gM | Spa motor (hidromassagem) | Other | 5 | Térreo | Churrasqueira (r3) | wall | g8 Churrasqueira / Estar | 437 | 30 | B | −y (toward back) | 457, 564 | 30 | yes | 1 |
| gLa | Light a (Estar) | Light point | 1 | Térreo | Estar/Jantar (r5) | ceiling | — | — | — | — | down (ceiling) | 146, 726 | 290 | no | 6 |
| gLj | Light j (Cozinha) | Light point | 1 | Térreo | Cozinha (r4) | ceiling | — | — | — | — | down (ceiling) | 373, 726 | 290 | no | 4 |
| gLk | Light k (Jantar) | Light point | 1 | Térreo | Estar/Jantar (r5) | ceiling | — | — | — | — | down (ceiling) | 94, 1037 | 290 | no | 3 |
| gK1 | Outlet Cozinha (under window) | Outlet | 3 | Térreo | Cozinha (r4) | wall | g8 Churrasqueira / Estar | 293 | 100 | A | +y (toward street) | 313, 576 | 100 | yes | 1 |
| gK2 | Outlet Cozinha 1 | Outlet | 3 | Térreo | Cozinha (r4) | wall | g2 Party wall (right) | 784 | 110 | A | −x (left) | 475, 634 | 110 | yes | 1 |
| gK3 | Outlet Cozinha 2 | Outlet | 3 | Térreo | Cozinha (r4) | wall | g2 Party wall (right) | 867 | 110 | A | −x (left) | 475, 717 | 110 | yes | 3 |
| gK4 | Outlet Cozinha 3 | Outlet | 3 | Térreo | Cozinha (r4) | wall | g2 Party wall (right) | 997 | 110 | A | −x (left) | 475, 847 | 110 | yes | 1 |
| gK5 | Outlet + switch j (Cozinha) | Switch | 1/3 | Térreo | Cozinha (r4) | wall | g10 Cozinha / Estar | 40 | 110 | B | −y (toward back) | 308, 874 | 110 | yes | 1 |
| gSak | Switch a + k | Switch | 1 | Térreo | Estar/Jantar (r5) | wall | g10 Cozinha / Estar | 12 | 110 | A | +y (toward street) | 280, 886 | 110 | yes | 2 |
| gQD1 | QD1 | Panel (QD) | QD1 | Térreo | Cozinha (r4) | wall | g10 Cozinha / Estar | 90 | 150 | B | −y (toward back) | 358, 874 | 150 | yes | 3 |
| gE1 | Outlet Estar 1 | Outlet | 4 | Térreo | Estar/Jantar (r5) | wall | g1 Party wall (left) | 699 | 30 | B | +x (right) | 21, 616 | 30 | yes | 2 |
| gE2 | Outlet Estar 2 | Outlet | 4 | Térreo | Estar/Jantar (r5) | wall | g1 Party wall (left) | 998 | 30 | B | +x (right) | 21, 915 | 30 | yes | 1 |
| gE3 | Outlet Jantar | Outlet | 4 | Térreo | Estar/Jantar (r5) | wall | g1 Party wall (left) | 1261 | 30 | B | +x (right) | 21, 1178 | 30 | yes | 1 |
| gLe1 | Stair light e 1 | Light point | 1 | Térreo | Estar/Jantar (r5) | wall | g2 Party wall (right) | 1080 | 200 | A | −x (left) | 475, 930 | 200 | yes | 1 |
| gS1 | Double outlet stair 1 | Outlet | 4 | Térreo | Estar/Jantar (r5) | wall | g2 Party wall (right) | 1216 | 30 | A | −x (left) | 475, 1066 | 30 | yes | 3 |
| gLe2 | Stair light e 2 | Light point | 1 | Térreo | Estar/Jantar (r5) | wall | g2 Party wall (right) | 1246 | 200 | A | −x (left) | 475, 1096 | 200 | yes | 2 |
| gS2 | Double outlet stair 2 | Outlet | 4 | Térreo | Estar/Jantar (r5) | wall | g2 Party wall (right) | 1289 | 30 | A | −x (left) | 475, 1139 | 30 | yes | 2 |
| gLe3 | Stair light e 3 | Light point | 1 | Térreo | — | wall | g2 Party wall (right) | 1431 | 200 | A | −x (left) | 475, 1281 | 200 | yes | 2 |
| gH1 | Outlet hall | Outlet | 4 | Térreo | — | wall | g2 Party wall (right) | 1525 | 30 | A | −x (left) | 475, 1375 | 30 | yes | 3 |
| gSuve | Switch u/v/e (riser up) | Switch | 1/8 | Térreo | — | wall | g2 Party wall (right) | 1591 | 110 | A | −x (left) | 475, 1441 | 110 | yes | 3 |
| gSd | Switch d | Switch | 1 | Térreo | — | wall | g2 Party wall (right) | 1631 | 110 | A | −x (left) | 475, 1481 | 110 | yes | 1 |
| gLd1 | Light d 1 (Garagem) | Light point | 1 | Térreo | Garagem (r6) | ceiling | — | — | — | — | down (ceiling) | 155, 1330 | 290 | no | 4 |
| gLd2 | Light d 2 (Garagem) | Light point | 1 | Térreo | Garagem (r6) | ceiling | — | — | — | — | down (ceiling) | 155, 1576 | 290 | no | 1 |
| gG1 | Outlet Garagem | Outlet | 4 | Térreo | Garagem (r6) | wall | g12 Garagem chamfer | 44 | 110 | A | +y (toward street) | 269, 1236 | 110 | yes | 1 |
| uLl | Light l (Dormitório) | Light point | 8 | Superior | Dormitório (r7) | ceiling | — | — | — | — | down (ceiling) | 315, 162 | 582 | no | 7 |
| uO1 | Outlet Dormitório 1 | Outlet | 10 | Superior | Dormitório (r7) | wall | u3 Dormitório back | 66 | 30 | A | +y (toward street) | 216, 11 | 332 | yes | 1 |
| uSl1 | Switch l (3-way) | Switch | 8 | Superior | Dormitório (r7) | wall | u3 Dormitório back | 263 | 110 | A | +y (toward street) | 413, 11 | 412 | yes | 2 |
| uO2 | Outlet Dormitório 2 | Outlet | 10 | Superior | Dormitório (r7) | wall | u3 Dormitório back | 285 | 30 | A | +y (toward street) | 435, 11 | 332 | yes | 1 |
| uSl2 | Switch l (3-way, door) | Switch | 8 | Superior | Dormitório (r7) | wall | u7 Dormitório front | 102 | 110 | B | −y (toward back) | 257, 314 | 412 | yes | 1 |
| uO3 | Outlet Dormitório 3 | Outlet | 10 | Superior | Dormitório (r7) | wall | u2 Party wall (right) | 432 | 30 | A | −x (left) | 475, 282 | 332 | yes | 1 |
| uLm | Light m (BWC) | Light point | 8 | Superior | BWC (r8) | ceiling | — | — | — | — | down (ceiling) | 82, 300 | 582 | no | 3 |
| uSmw | Switch m + w (3-way) | Switch | 8 | Superior | Circ. (r10) | wall | u4 BWC / Dormitório | 340 | 110 | B | +x (right) | 156, 340 | 412 | yes | 2 |
| uLmir1 | Wall light (BWC mirror) | Light point | 8 | Superior | BWC (r8) | wall | u1 Party wall (left) | 372 | 200 | B | +x (right) | 21, 372 | 502 | yes | 2 |
| uO4 | Outlet BWC | Outlet | 10 | Superior | BWC (r8) | wall | u1 Party wall (left) | 407 | 220 | B | +x (right) | 21, 407 | 522 | yes | 1 |
| uLw1 | Light w 1 (Circ.) | Light point | 8 | Superior | Circ. (r10) | ceiling | — | — | — | — | down (ceiling) | 204, 595 | 582 | no | 5 |
| uSw | Switch w (3-way) | Switch | 8 | Superior | Circ. (r10) | wall | u13 Dormitório 2 side | 6 | 110 | A | −x (left) | 244, 581 | 412 | yes | 1 |
| uLw2 | Light w 2 (stair top) | Light point | 8 | Superior | Circ. (r10) | ceiling | — | — | — | — | down (ceiling) | 226, 933 | 582 | no | 7 |
| uSeuv | Switch e/u/v | Switch | 1/8 | Superior | Dormitório (r11) | wall | u14 Dormitório 2 chamfer | 8 | 110 | A | +y (toward street) | 251, 866 | 412 | yes | 2 |
| uSw2 | Switch w (3-way, stair) | Switch | 8 | Superior | Dormitório (r11) | wall | u14 Dormitório 2 chamfer | 26 | 110 | A | +y (toward street) | 264, 879 | 412 | yes | 1 |
| uQD2 | QD2 | Panel (QD) | QD2 | Superior | Circ. (r10) | wall | u13 Dormitório 2 side | 242 | 150 | A | −x (left) | 244, 817 | 452 | yes | 4 |
| uLn | Light n (BWC suíte) | Light point | 8 | Superior | BWC (r9) | ceiling | — | — | — | — | down (ceiling) | 82, 696 | 582 | no | 5 |
| uSh | Shower | Shower | 11 | Superior | BWC (r9) | wall | u1 Party wall (left) | 600 | 220 | B | +x (right) | 21, 600 | 522 | yes | 1 |
| uLt | Wall light t (mirror) | Light point | 8 | Superior | BWC (r9) | wall | u1 Party wall (left) | 772 | 200 | B | +x (right) | 21, 772 | 502 | yes | 2 |
| uO5 | Outlet BWC suíte | Outlet | 9 | Superior | BWC (r9) | wall | u1 Party wall (left) | 808 | 220 | B | +x (right) | 21, 808 | 522 | yes | 1 |
| uStn | Switch t + n | Switch | 8 | Superior | BWC (r9) | wall | u16 BWC 2 / Suíte | 43 | 110 | B | −y (toward back) | 63, 824 | 412 | yes | 1 |
| uLr | Light r (Dormitório 2) | Light point | 8 | Superior | Dormitório (r11) | ceiling | — | — | — | — | down (ceiling) | 366, 724 | 582 | no | 6 |
| uSr1 | Switch r (3-way, door) | Switch | 8 | Superior | Dormitório (r11) | wall | u13 Dormitório 2 side | 98 | 110 | B | +x (right) | 256, 673 | 412 | yes | 2 |
| uO6 | Outlet Dormitório 2 (door) | Outlet | 10 | Superior | Dormitório (r11) | wall | u13 Dormitório 2 side | 125 | 30 | B | +x (right) | 256, 700 | 332 | yes | 2 |
| uO7 | Outlet Circ. | Outlet | 10 | Superior | Circ. (r10) | wall | u13 Dormitório 2 side | 125 | 30 | A | −x (left) | 244, 700 | 332 | yes | 1 |
| uO8 | Outlet Dormitório 2 right | Outlet | 10 | Superior | Dormitório (r11) | wall | u2 Party wall (right) | 774 | 30 | A | −x (left) | 475, 624 | 332 | yes | 1 |
| uO9 | Outlet Dormitório 2 front | Outlet | 10 | Superior | Dormitório (r11) | wall | u15 Dormitório 2 front | 140 | 30 | B | −y (toward back) | 415, 875 | 332 | yes | 2 |
| uSr2 | Switch r (3-way) | Switch | 8 | Superior | Dormitório (r11) | wall | u15 Dormitório 2 front | 177 | 110 | B | −y (toward back) | 452, 875 | 412 | yes | 1 |
| uLp | Light p (Suíte) | Light point | 8 | Superior | Suíte Casal (r12) | ceiling | — | — | — | — | down (ceiling) | 121, 1021 | 582 | no | 4 |
| uLo | Light o (Suíte) | Light point | 8 | Superior | Suíte Casal (r12) | ceiling | — | — | — | — | down (ceiling) | 155, 1386 | 582 | no | 6 |
| uSpo | Switch p + o (3-way) | Switch | 8 | Superior | Circ. (r10) | wall | u17 Suíte chamfer (BWC) | 13 | 110 | A | +y (toward street) | 155, 881 | 412 | yes | 1 |
| uO10 | Outlet Suíte 1 | Outlet | 9 | Superior | Suíte Casal (r12) | wall | u1 Party wall (left) | 1013 | 30 | B | +x (right) | 21, 1013 | 332 | yes | 1 |
| uO11 | Outlet Suíte 2 | Outlet | 9 | Superior | Suíte Casal (r12) | wall | u18 Suíte side (circulation) | 233 | 30 | A | −x (left) | 159, 1115 | 332 | yes | 1 |
| uO12 | Outlet Suíte 3 | Outlet | 9 | Superior | Vazio (r16) | wall | u19 Suíte step | 32 | 30 | A | +y (toward street) | 197, 1201 | 332 | yes | 2 |
| uO13 | Outlet Suíte 4 | Outlet | 9 | Superior | Vazio (r16) | wall | u20 Suíte chamfer (vazio) | 42 | 30 | A | +y (toward street) | 270, 1229 | 332 | yes | 1 |
| uO14 | Outlet Suíte 5 | Outlet | 9 | Superior | Suíte Casal (r12) | wall | u1 Party wall (left) | 1298 | 30 | B | +x (right) | 21, 1298 | 332 | yes | 1 |
| uSo | Switch o (3-way) | Switch | 8 | Superior | Suíte Casal (r12) | wall | u1 Party wall (left) | 1385 | 110 | B | +x (right) | 21, 1385 | 412 | yes | 2 |
| uO15 | Outlet Suíte 6 | Outlet | 9 | Superior | Suíte Casal (r12) | wall | u1 Party wall (left) | 1529 | 30 | B | +x (right) | 21, 1529 | 332 | yes | 2 |
| uO16 | Outlet Suíte 7 | Outlet | 9 | Superior | Vazio (r16) | wall | u21 Suíte side (vazio) | 227 | 30 | A | −x (left) | 289, 1472 | 332 | yes | 1 |
| uLv1 | Light v 1 (void) | Light point | 8 | Superior | Vazio (r16) | ceiling | — | — | — | — | down (ceiling) | 247, 1053 | 582 | no | 2 |
| uLv2 | Light v 2 (void) | Light point | 8 | Superior | Vazio (r16) | ceiling | — | — | — | — | down (ceiling) | 307, 1141 | 582 | no | 2 |
| uLu | Light u (void) | Light point | 8 | Superior | Vazio (r16) | ceiling | — | — | — | — | down (ceiling) | 389, 1359 | 582 | no | 3 |
| uSq | Switch q | Switch | 8 | Superior | Suíte Casal (r12) | wall | u22 Suíte / Sacada | 40 | 110 | B | −y (toward back) | 60, 1564 | 412 | yes | 1 |
| uLq1 | Light q 1 (Sacada) | Light point | 8 | Superior | Sacada (r13) | ceiling | — | — | — | — | down (ceiling) | 81, 1636 | 582 | no | 2 |
| uLq2 | Light q 2 (Sacada) | Light point | 8 | Superior | Sacada (r13) | ceiling | — | — | — | — | down (ceiling) | 241, 1636 | 582 | no | 2 |
| b0yzsqn | Box 88 | Outlet | — | Térreo | Churrasqueira (r3) | wall | g8 Churrasqueira / Estar | 239 | 122 | B | −y (toward back) | 259, 564 | 122 | no | 0 |
| binmxjl | Box 95 | Outlet | — | Térreo | Cozinha (r4) | wall | g10 Cozinha / Estar | 113 | 75 | B | −y (toward back) | 381, 874 | 75 | no | 1 |
| bhl7tz3 | Box 96 | Outlet | — | Térreo | Cozinha (r4) | wall | g10 Cozinha / Estar | 113 | 75 | B | −y (toward back) | 381, 874 | 75 | no | 0 |
| aJ0 | Alarm junction (rises to central) | Junction box | — | Térreo | Estar/Jantar (r5) | ceiling | — | — | — | — | down (ceiling) | 249, 821 | 290 | yes | 9 |
| aCam1 | Camera (back yard) | Camera | — | Térreo | Lavanderia (r1) | wall | g3 A.Serviço back | 8 | 220 | B | −y (toward back) | 28, -1 | 220 | no | 1 |
| aS1 | Sensor A.Serviço window | Alarm sensor (door/window) | — | Térreo | Lavanderia (r1) | wall | g3 A.Serviço back | 107 | 220 | A | +y (toward street) | 127, 11 | 220 | yes | 1 |
| aS2 | Sensor A.Serviço door | Alarm sensor (door/window) | — | Térreo | Churrasqueira (r3) | wall | g4 A.Serviço side | 176 | 220 | B | +x (right) | 170, 176 | 220 | yes | 2 |
| aM1 | Motion sensor Churrasqueira | Motion sensor | — | Térreo | Churrasqueira (r3) | wall | g4 A.Serviço side | 264 | 220 | B | +x (right) | 170, 264 | 220 | yes | 3 |
| aS3 | Sensor Lavabo door | Alarm sensor (door/window) | — | Térreo | — | wall | g6 Lavabo side | 74 | 220 | B | +x (right) | 156, 350 | 220 | yes | 2 |
| aS4 | Sensor Estar (door side) | Alarm sensor (door/window) | — | Térreo | Estar/Jantar (r5) | wall | g8 Churrasqueira / Estar | 234 | 220 | A | +y (toward street) | 254, 576 | 220 | yes | 2 |
| aS5 | Sensor Estar window | Alarm sensor (door/window) | — | Térreo | Cozinha (r4) | wall | g8 Churrasqueira / Estar | 257 | 220 | A | +y (toward street) | 277, 576 | 220 | yes | 2 |
| aVP | Video intercom | Video intercom | — | Térreo | Cozinha (r4) | wall | g10 Cozinha / Estar | 27 | 150 | B | −y (toward back) | 295, 874 | 150 | yes | 1 |
| aM2 | Motion sensor stair | Motion sensor | — | Térreo | Estar/Jantar (r5) | wall | g10 Cozinha / Estar | 48 | 220 | A | +y (toward street) | 316, 886 | 220 | yes | 1 |
| aS6 | Sensor Garagem window | Alarm sensor (door/window) | — | Térreo | Estar/Jantar (r5) | wall | g11 Garagem / Estar | 104 | 220 | B | −y (toward back) | 124, 1194 | 220 | yes | 2 |
| aKey | Alarm keypad | Alarm keypad | — | Térreo | — | wall | g13 Garagem side | 198 | 150 | B | +x (right) | 301, 1451 | 150 | no | 1 |
| aS7 | Sensor entrance door | Alarm sensor (door/window) | — | Térreo | — | wall | g14 Entrance | 24 | 260 | B | −y (toward back) | 324, 1482 | 260 | yes | 1 |
| aCam2 | Camera (entrance) | Camera | — | Térreo | — | wall | g2 Party wall (right) | 1655 | 220 | A | −x (left) | 475, 1505 | 220 | no | 1 |
| aCentral | Alarm central | Alarm central | — | Superior | Circ. (r10) | wall | u13 Dormitório 2 side | 205 | 150 | A | −x (left) | 244, 780 | 452 | yes | 7 |
| aS8 | Sensor Dormitório window | Alarm sensor (door/window) | — | Superior | Dormitório (r7) | wall | u3 Dormitório back | 164 | 220 | A | +y (toward street) | 314, 11 | 522 | yes | 1 |
| aS9 | Sensor BWC window | Alarm sensor (door/window) | — | Superior | BWC (r8) | wall | u5 BWC window wall | 13 | 220 | A | +y (toward street) | 33, 178 | 522 | yes | 2 |
| aS10 | Sensor BWC door | Alarm sensor (door/window) | — | Superior | Circ. (r10) | wall | u4 BWC / Dormitório | 348 | 220 | B | +x (right) | 156, 348 | 522 | yes | 2 |
| aS11 | Sensor light well (circulation) | Alarm sensor (door/window) | — | Superior | Vazio (r14) | wall | u8 Vazio glass (circulation) | 127 | 220 | A | −x (left) | 249, 454 | 522 | yes | 1 |
| aS12 | Sensor light well (BWC side) | Alarm sensor (door/window) | — | Superior | Circ. (r10) | wall | u9 Vazio glass (light well) | 70 | 220 | B | +x (right) | 156, 507 | 522 | yes | 3 |
| aS13 | Sensor BWC suíte window | Alarm sensor (door/window) | — | Superior | BWC (r9) | wall | u10 BWC 2 back | 120 | 220 | A | +y (toward street) | 140, 576 | 522 | yes | 3 |
| aS14 | Sensor Dormitório 2 window | Alarm sensor (door/window) | — | Superior | Dormitório (r11) | wall | u11 Dormitório 2 back | 158 | 220 | A | +y (toward street) | 398, 576 | 522 | yes | 1 |
| aS15 | Sensor Sacada door | Alarm sensor (door/window) | — | Superior | Suíte Casal (r12) | wall | u22 Suíte / Sacada | 235 | 220 | B | −y (toward back) | 255, 1564 | 522 | yes | 1 |
| aTV1 | TV Dormitório | TV outlet | — | Superior | Dormitório (r7) | wall | u3 Dormitório back | 257 | 30 | A | +y (toward street) | 407, 11 | 332 | yes | 1 |
| aD1 | Phone/data Dormitório | Phone/data outlet | — | Superior | Dormitório (r7) | wall | u2 Party wall (right) | 452 | 30 | A | −x (left) | 475, 302 | 332 | yes | 2 |
| aTV2 | TV Dormitório 2 | TV outlet | — | Superior | Dormitório (r11) | wall | u15 Dormitório 2 front | 123 | 30 | B | −y (toward back) | 398, 875 | 332 | yes | 2 |
| aD2 | Phone/data Dormitório 2 | Phone/data outlet | — | Superior | Dormitório (r11) | wall | u2 Party wall (right) | 756 | 30 | A | −x (left) | 475, 606 | 332 | yes | 1 |
| aTV3 | TV stair wall | TV outlet | — | Superior | Vazio (r16) | wall | u2 Party wall (right) | 1237 | 30 | A | −x (left) | 475, 1087 | 332 | yes | 2 |
| aD3 | Phone/data stair wall | Phone/data outlet | — | Superior | Vazio (r16) | wall | u2 Party wall (right) | 1274 | 30 | A | −x (left) | 475, 1124 | 332 | yes | 1 |
| aD4 | Phone/data Suíte | Phone/data outlet | — | Superior | Vazio (r16) | wall | u21 Suíte side (vazio) | 201 | 30 | A | −x (left) | 289, 1446 | 332 | yes | 2 |
| aTV4 | TV Suíte | TV outlet | — | Superior | Suíte Casal (r12) | wall | u1 Party wall (left) | 1507 | 30 | B | +x (right) | 21, 1507 | 332 | yes | 1 |
| bl403xe | Sirene Garagem | Outlet | — | Térreo | Garagem (r6) | wall | wyioquh Wall 41 | 110 | 284 | B | −y (toward back) | 135, 1684 | 284 | no | 1 |
| h_k_top_q | Riser hot (to roof) · Dorm. 2 | Pipe through slab | — | Superior | Dormitório (r11) | wall | u2 Party wall (right) | 781 | 272 | A | −x (left) | 475, 631 | 574 | yes | 1 |
| h_k_top_f | Riser cold (to roof) · Dorm. 2 | Pipe through slab | — | Superior | Dormitório (r11) | wall | u2 Party wall (right) | 792 | 272 | A | −x (left) | 475, 642 | 574 | yes | 1 |
| h_k_vq | Kitchen valve hot | Valve (registro) | — | Térreo | Cozinha (r4) | wall | g2 Party wall (right) | 768 | 69 | A | −x (left) | 475, 618 | 69 | yes | 3 |
| h_k_vf | Kitchen valve cold | Valve (registro) | — | Térreo | Cozinha (r4) | wall | g2 Party wall (right) | 784 | 69 | A | −x (left) | 475, 634 | 69 | yes | 3 |
| h_k_aq | Kitchen sink AQ | Hot water point (AQ) | — | Térreo | Cozinha (r4) | wall | g2 Party wall (right) | 851 | 62 | A | −x (left) | 475, 701 | 62 | yes | 1 |
| h_k_es | Kitchen sink drain | Drain point (esgoto) | — | Térreo | Cozinha (r4) | wall | g2 Party wall (right) | 859 | 62 | A | −x (left) | 475, 709 | 62 | yes | 1 |
| h_k_es0 | Kitchen drain (floor) | Pipe through slab | — | Térreo | Cozinha (r4) | wall | g2 Party wall (right) | 859 | 8 | A | −x (left) | 475, 709 | 8 | yes | 1 |
| h_k_af | Kitchen sink AF | Cold water point (AF) | — | Térreo | Cozinha (r4) | wall | g2 Party wall (right) | 871 | 62 | A | −x (left) | 475, 721 | 62 | yes | 1 |
| h_k_jf | Jacuzzi AF (through wall) | Cold water point (AF) | — | Térreo | Cozinha (r4) | wall | g8 Churrasqueira / Estar | 407 | 42 | A | +y (toward street) | 427, 576 | 42 | yes | 1 |
| h_k_jq | Jacuzzi AQ (through wall) | Hot water point (AQ) | — | Térreo | Cozinha (r4) | wall | g8 Churrasqueira / Estar | 395 | 33 | A | +y (toward street) | 415, 576 | 33 | yes | 1 |
| h_c_top_q | Riser hot (to roof) · Dormitório | Pipe through slab | — | Superior | Dormitório (r7) | wall | u2 Party wall (right) | 271 | 272 | A | −x (left) | 475, 121 | 574 | yes | 1 |
| h_c_top_f | Riser cold (to roof) · Dormitório | Pipe through slab | — | Superior | Dormitório (r7) | wall | u2 Party wall (right) | 287 | 272 | A | −x (left) | 475, 137 | 574 | yes | 1 |
| h_c_vq | Churrasqueira valve hot | Valve (registro) | — | Térreo | Churrasqueira (r3) | wall | g2 Party wall (right) | 248 | 141 | A | −x (left) | 475, 98 | 141 | yes | 2 |
| h_c_vf | Churrasqueira valve cold | Valve (registro) | — | Térreo | Churrasqueira (r3) | wall | g2 Party wall (right) | 273 | 141 | A | −x (left) | 475, 123 | 141 | yes | 2 |
| h_c_aq | Churrasqueira sink AQ | Hot water point (AQ) | — | Térreo | Churrasqueira (r3) | wall | g2 Party wall (right) | 297 | 27 | A | −x (left) | 475, 147 | 27 | yes | 1 |
| h_c_es | Churrasqueira sink drain | Drain point (esgoto) | — | Térreo | Churrasqueira (r3) | wall | g2 Party wall (right) | 305 | 27 | A | −x (left) | 475, 155 | 27 | yes | 1 |
| h_c_es0 | Churrasqueira drain (floor) | Pipe through slab | — | Térreo | Churrasqueira (r3) | wall | g2 Party wall (right) | 305 | 8 | A | −x (left) | 475, 155 | 8 | yes | 1 |
| h_c_af | Churrasqueira AF (capped) | Cold water point (AF) | — | Térreo | Churrasqueira (r3) | wall | g2 Party wall (right) | 273 | 14 | A | −x (left) | 475, 123 | 14 | yes | 1 |
| h_c_ext | Back yard AF | Cold water point (AF) | — | Térreo | — | wall | g2 Party wall (right) | 93 | 18 | A | −x (left) | 475, -57 | 18 | yes | 1 |
| h_c_ext0 | Back yard AF (ground) | Pipe through slab | — | Térreo | — | wall | g2 Party wall (right) | 93 | 8 | A | −x (left) | 475, -57 | 8 | yes | 1 |
| h_a_top_q | Riser hot (to roof) · Dormitório | Pipe through slab | — | Superior | Dormitório (r7) | wall | u4 BWC / Dormitório | 30 | 272 | B | +x (right) | 156, 30 | 574 | yes | 1 |
| h_a_top_f | Riser cold (to roof) · Dormitório | Pipe through slab | — | Superior | Dormitório (r7) | wall | u4 BWC / Dormitório | 45 | 272 | B | +x (right) | 156, 45 | 574 | yes | 1 |
| h_a_vq | Heater valve hot | Valve (registro) | — | Térreo | Lavanderia (r1) | wall | g4 A.Serviço side | 30 | 162 | A | −x (left) | 158, 30 | 162 | yes | 2 |
| h_a_vf | Heater valve cold | Valve (registro) | — | Térreo | Lavanderia (r1) | wall | g4 A.Serviço side | 45 | 162 | A | −x (left) | 158, 45 | 162 | yes | 2 |
| h_a_hq | Heater (aquecedor) hot | Water heater (aquecedor) | — | Térreo | Lavanderia (r1) | wall | g4 A.Serviço side | 30 | 132 | A | −x (left) | 158, 30 | 132 | yes | 1 |
| h_a_hf | Heater (aquecedor) cold | Water heater (aquecedor) | — | Térreo | Lavanderia (r1) | wall | g4 A.Serviço side | 45 | 132 | A | −x (left) | 158, 45 | 132 | yes | 1 |
| h_m_top | Drop for washing machine (to roof) | Pipe through slab | — | Superior | Dormitório (r7) | wall | u4 BWC / Dormitório | 70 | 272 | B | +x (right) | 156, 70 | 574 | yes | 1 |
| h_m_mlr | Washing machine AF | Cold water point (AF) | — | Térreo | Lavanderia (r1) | wall | g1 Party wall (left) | 178 | 118 | B | +x (right) | 21, 95 | 118 | yes | 2 |
| h_m_tq | Tanque AF | Cold water point (AF) | — | Térreo | Lavanderia (r1) | wall | g1 Party wall (left) | 244 | 118 | B | +x (right) | 21, 161 | 118 | yes | 1 |
| h_l_top | Lavabo riser cold | Pipe through slab | — | Térreo | Lavabo (r2) | wall | g5 A.Serviço / Lavabo | 21 | 282 | A | +y (toward street) | 41, 277 | 282 | yes | 2 |
| h_l_fv | Lavabo flush valve | Flush valve (descarga) | — | Térreo | Lavabo (r2) | wall | g5 A.Serviço / Lavabo | 21 | 110 | A | +y (toward street) | 41, 277 | 110 | yes | 2 |
| h_l_wc | Lavabo toilet | Cold water point (AF) | — | Térreo | Lavabo (r2) | wall | g5 A.Serviço / Lavabo | 21 | 33 | A | +y (toward street) | 41, 277 | 33 | yes | 1 |
| h_l_es | Lavabo sink drain | Drain point (esgoto) | — | Térreo | Lavabo (r2) | wall | g1 Party wall (left) | 474 | 27 | B | +x (right) | 21, 391 | 27 | yes | 1 |
| h_l_es0 | Lavabo drain (floor) | Pipe through slab | — | Térreo | Lavabo (r2) | wall | g1 Party wall (left) | 474 | 8 | B | +x (right) | 21, 391 | 8 | yes | 1 |
| h_l_af | Lavabo sink AF | Cold water point (AF) | — | Térreo | Lavabo (r2) | wall | g1 Party wall (left) | 461 | 27 | B | +x (right) | 21, 378 | 27 | yes | 1 |
| h_s_top_q | BWC riser hot | Pipe through slab | — | Superior | BWC (r8) | wall | u1 Party wall (left) | 403 | 272 | B | +x (right) | 21, 403 | 574 | yes | 1 |
| h_s_top_f | BWC riser cold | Pipe through slab | — | Superior | BWC (r8) | wall | u1 Party wall (left) | 353 | 272 | B | +x (right) | 21, 353 | 574 | yes | 1 |
| h_s_vq | BWC valve hot | Valve (registro) | — | Superior | BWC (r8) | wall | u1 Party wall (left) | 403 | 32 | B | +x (right) | 21, 403 | 334 | yes | 2 |
| h_s_vf | BWC valve cold | Valve (registro) | — | Superior | BWC (r8) | wall | u1 Party wall (left) | 353 | 32 | B | +x (right) | 21, 353 | 334 | yes | 2 |
| h_s_aq | BWC sink AQ | Hot water point (AQ) | — | Superior | BWC (r8) | wall | u1 Party wall (left) | 384 | 47 | B | +x (right) | 21, 384 | 349 | yes | 1 |
| h_s_es | BWC sink drain | Drain point (esgoto) | — | Superior | BWC (r8) | wall | u1 Party wall (left) | 375 | 26 | B | +x (right) | 21, 375 | 328 | yes | 1 |
| h_s_es0 | BWC drain (floor) | Pipe through slab | — | Superior | BWC (r8) | wall | u1 Party wall (left) | 375 | 8 | B | +x (right) | 21, 375 | 310 | yes | 1 |
| h_s_af | BWC sink AF | Cold water point (AF) | — | Superior | BWC (r8) | wall | u1 Party wall (left) | 366 | 47 | B | +x (right) | 21, 366 | 349 | yes | 1 |
| h_s_50t | BWC Ø50 mm cold riser (top) | Pipe through slab | — | Superior | BWC (r8) | wall | u1 Party wall (left) | 293 | 272 | B | +x (right) | 21, 293 | 574 | yes | 1 |
| h_s_50b | BWC Ø50 mm cold riser (floor) | Pipe through slab | — | Superior | BWC (r8) | wall | u1 Party wall (left) | 293 | 8 | B | +x (right) | 21, 293 | 310 | yes | 1 |
| h_s_wct | BWC toilet riser | Pipe through slab | — | Superior | BWC (r8) | wall | u1 Party wall (left) | 280 | 272 | B | +x (right) | 21, 280 | 574 | yes | 1 |
| h_s_fv | BWC flush valve | Flush valve (descarga) | — | Superior | BWC (r8) | wall | u1 Party wall (left) | 264 | 110 | B | +x (right) | 21, 264 | 412 | yes | 2 |
| h_s_wc | BWC toilet | Cold water point (AF) | — | Superior | BWC (r8) | wall | u1 Party wall (left) | 264 | 33 | B | +x (right) | 21, 264 | 335 | yes | 1 |
| h_s_sq0 | BWC shower hot (floor) | Pipe through slab | — | Superior | BWC (r8) | wall | u1 Party wall (left) | 203 | 8 | B | +x (right) | 21, 203 | 310 | yes | 1 |
| h_s_sf0 | BWC shower cold (floor) | Pipe through slab | — | Superior | BWC (r8) | wall | u1 Party wall (left) | 220 | 8 | B | +x (right) | 21, 220 | 310 | yes | 1 |
| h_s_mix | BWC shower mixer | Shower mixer (monocomando) | — | Superior | BWC (r8) | wall | u1 Party wall (left) | 211 | 111 | B | +x (right) | 21, 211 | 413 | yes | 3 |
| h_s_ch | BWC shower head | Shower head (chuveiro) | — | Superior | BWC (r8) | wall | u1 Party wall (left) | 209 | 220 | B | +x (right) | 21, 209 | 522 | yes | 1 |
| h_t_top_q | Suíte BWC riser hot | Pipe through slab | — | Superior | BWC (r9) | wall | u1 Party wall (left) | 811 | 272 | B | +x (right) | 21, 811 | 574 | yes | 1 |
| h_t_top_f | Suíte BWC riser cold | Pipe through slab | — | Superior | BWC (r9) | wall | u1 Party wall (left) | 773 | 272 | B | +x (right) | 21, 773 | 574 | yes | 1 |
| h_t_vq | Suíte BWC valve hot | Valve (registro) | — | Superior | BWC (r9) | wall | u1 Party wall (left) | 811 | 31 | B | +x (right) | 21, 811 | 333 | yes | 2 |
| h_t_vf | Suíte BWC valve cold | Valve (registro) | — | Superior | BWC (r9) | wall | u1 Party wall (left) | 773 | 31 | B | +x (right) | 21, 773 | 333 | yes | 2 |
| h_t_aq | Suíte BWC sink AQ | Hot water point (AQ) | — | Superior | BWC (r9) | wall | u1 Party wall (left) | 795 | 46 | B | +x (right) | 21, 795 | 348 | yes | 1 |
| h_t_es | Suíte BWC sink drain | Drain point (esgoto) | — | Superior | BWC (r9) | wall | u1 Party wall (left) | 789 | 26 | B | +x (right) | 21, 789 | 328 | yes | 1 |
| h_t_es0 | Suíte BWC drain (floor) | Pipe through slab | — | Superior | BWC (r9) | wall | u1 Party wall (left) | 789 | 8 | B | +x (right) | 21, 789 | 310 | yes | 1 |
| h_t_af | Suíte BWC sink AF | Cold water point (AF) | — | Superior | BWC (r9) | wall | u1 Party wall (left) | 779 | 46 | B | +x (right) | 21, 779 | 348 | yes | 1 |
| h_t_wct | Suíte BWC toilet riser | Pipe through slab | — | Superior | BWC (r9) | wall | u1 Party wall (left) | 720 | 272 | B | +x (right) | 21, 720 | 574 | yes | 1 |
| h_t_fv | Suíte BWC flush valve | Flush valve (descarga) | — | Superior | BWC (r9) | wall | u1 Party wall (left) | 702 | 110 | B | +x (right) | 21, 702 | 412 | yes | 2 |
| h_t_wc | Suíte BWC toilet | Cold water point (AF) | — | Superior | BWC (r9) | wall | u1 Party wall (left) | 702 | 33 | B | +x (right) | 21, 702 | 335 | yes | 1 |
| h_t_sq0 | Suíte shower hot (floor) | Pipe through slab | — | Superior | BWC (r9) | wall | u1 Party wall (left) | 605 | 8 | B | +x (right) | 21, 605 | 310 | yes | 1 |
| h_t_sf0 | Suíte shower cold (floor) | Pipe through slab | — | Superior | BWC (r9) | wall | u1 Party wall (left) | 625 | 8 | B | +x (right) | 21, 625 | 310 | yes | 1 |
| h_t_mix | Suíte shower mixer | Shower mixer (monocomando) | — | Superior | BWC (r9) | wall | u1 Party wall (left) | 615 | 111 | B | +x (right) | 21, 615 | 413 | yes | 3 |
| h_t_ch | Suíte shower head | Shower head (chuveiro) | — | Superior | BWC (r9) | wall | u1 Party wall (left) | 613 | 220 | B | +x (right) | 21, 613 | 522 | yes | 1 |

## Conduits

170 conduits, 502.12 m in total. Orthogonal routing runs on the wall face; otherwise it rises to 6 cm below the ceiling, runs straight through the ceiling/slab to the other box (ceiling boxes connect directly at that level) and drops to it. Straight routing is a direct line. Custom routing passes through the listed joints.

| ID | Type | From | To | Routing | Length (m) | Path points (x, y, abs. elevation) |
|---|---|---|---|---|---|---|
| c1 | Power | gLb Light b (A.Serviço) | gA2 Outlet A.Serviço 2 | orthogonal | 2.53 | (90, 134, 284) → (21, 94, 284) → (21, 94, 110) |
| c2 | Power | gA2 Outlet A.Serviço 2 | gA1 Outlet A.Serviço 1 | orthogonal | 0.50 | (21, 94, 110) → (21, 44, 110) |
| c3 | Power | gLb Light b (A.Serviço) | gA3 Outlet A.Serviço 3 | orthogonal | 2.93 | (90, 134, 284) → (158, 36, 284) → (158, 36, 110) |
| c4 | Lighting | gLb Light b (A.Serviço) | gA4 Switch b + outlet | orthogonal | 2.50 | (90, 134, 284) → (158, 168, 284) → (158, 168, 110) |
| c5 | Lighting | gLb Light b (A.Serviço) | gLg Light g (Churrasqueira) | orthogonal | 2.35 | (90, 134, 284) → (323, 162, 284) |
| c6 | Lighting | gLb Light b (A.Serviço) | gLc Light c (Lavabo) | orthogonal | 2.17 | (90, 134, 284) → (84, 351, 284) |
| c7 | Lighting | gLg Light g (Churrasqueira) | gSf Switch f | orthogonal | 2.56 | (323, 162, 284) → (433, 83, 214) → (433, 83, 110) |
| c8 | Lighting | gSf Switch f | gLf Light f (grill hood) | orthogonal | 0.72 | (433, 83, 110) → (433, 83, 160) → (455, 83, 160) |
| c9 | Power | gLg Light g (Churrasqueira) | gC3 Double outlet Churrasqueira | orthogonal | 3.73 | (323, 162, 284) → (475, 291, 284) → (475, 291, 110) |
| c10 | Power | gC1 Outlet Churrasqueira 1 | gC2 Outlet Churrasqueira 2 | orthogonal | 0.90 | (475, 98, 110) → (475, 188, 110) |
| c11 | Power | gC2 Outlet Churrasqueira 2 | gC3 Double outlet Churrasqueira | orthogonal | 1.03 | (475, 188, 110) → (475, 291, 110) |
| c12 | Power | gC3 Double outlet Churrasqueira | gLh Wall light h | orthogonal | 2.45 | (475, 291, 110) → (475, 291, 200) → (475, 446, 200) |
| c13 | Lighting | gLg Light g (Churrasqueira) | gShgi Switch h/g/i | orthogonal | 3.85 | (323, 162, 284) → (156, 291, 284) → (156, 291, 110) |
| c14 | Lighting | gLg Light g (Churrasqueira) | gLc Light c (Lavabo) | orthogonal | 3.05 | (323, 162, 284) → (84, 351, 284) |
| c15 | Lighting | gLc Light c (Lavabo) | gSc Switch c | orthogonal | 2.34 | (84, 351, 284) → (144, 345, 284) → (144, 345, 110) |
| c16 | Power | gLc Light c (Lavabo) | gLav Outlet Lavabo | orthogonal | 2.57 | (84, 351, 284) → (21, 406, 284) → (21, 406, 110) |
| c17 | Power | gLav Outlet Lavabo | gLi Wall light i (light well) | orthogonal | 1.87 | (21, 406, 110) → (21, 406, 200) → (21, 503, 200) |
| c18 | Lighting | gLc Light c (Lavabo) | gLa Light a (Estar) | orthogonal | 3.80 | (84, 351, 284) → (146, 726, 284) |
| c19 | Power | gLa Light a (Estar) | gK1 Outlet Cozinha (under window) | orthogonal | 4.08 | (146, 726, 284) → (313, 576, 284) → (313, 576, 100) |
| c20 | Power | gLa Light a (Estar) | gE1 Outlet Estar 1 | orthogonal | 4.20 | (146, 726, 284) → (21, 616, 284) → (21, 616, 30) |
| c21 | Power | gE1 Outlet Estar 1 | gE2 Outlet Estar 2 | orthogonal | 2.99 | (21, 616, 30) → (21, 915, 30) |
| c22 | Lighting | gLa Light a (Estar) | gLj Light j (Cozinha) | orthogonal | 2.27 | (146, 726, 284) → (373, 726, 284) |
| c23 | Lighting | gLa Light a (Estar) | gSak Switch a + k | orthogonal | 3.83 | (146, 726, 284) → (280, 886, 284) → (280, 886, 110) |
| c24 | Lighting | gSak Switch a + k | gK5 Outlet + switch j (Cozinha) | orthogonal | 3.79 | (280, 886, 110) → (280, 886, 284) → (308, 874, 284) → (308, 874, 110) |
| c25 | Lighting | gLa Light a (Estar) | gLk Light k (Jantar) | orthogonal | 3.15 | (146, 726, 284) → (94, 1037, 284) |
| c26 | Power | gLj Light j (Cozinha) | gM Spa motor (hidromassagem) | orthogonal | 4.37 | (373, 726, 284) → (457, 564, 284) → (457, 564, 30) |
| c27 | Power | gLj Light j (Cozinha) | gK3 Outlet Cozinha 2 | orthogonal | 2.76 | (373, 726, 284) → (475, 717, 284) → (475, 717, 110) |
| c28 | Power | gK2 Outlet Cozinha 1 | gK3 Outlet Cozinha 2 | orthogonal | 0.83 | (475, 634, 110) → (475, 717, 110) |
| c29 | Power | gK3 Outlet Cozinha 2 | gK4 Outlet Cozinha 3 | orthogonal | 1.30 | (475, 717, 110) → (475, 847, 110) |
| c30 | Power | gLj Light j (Cozinha) | gQD1 QD1 | orthogonal | 2.82 | (373, 726, 284) → (358, 874, 284) → (358, 874, 150) |
| c31 | Power | gLk Light k (Jantar) | gE3 Outlet Jantar | orthogonal | 4.13 | (94, 1037, 284) → (21, 1178, 284) → (21, 1178, 30) |
| c32 | Lighting | gLk Light k (Jantar) | gLd1 Light d 1 (Garagem) | orthogonal | 2.99 | (94, 1037, 284) → (155, 1330, 284) |
| c33 | Lighting | gLd1 Light d 1 (Garagem) | gLd2 Light d 2 (Garagem) | orthogonal | 2.46 | (155, 1330, 284) → (155, 1576, 284) |
| c34 | Power | gLd1 Light d 1 (Garagem) | gG1 Outlet Garagem | orthogonal | 3.22 | (155, 1330, 284) → (269, 1236, 284) → (269, 1236, 110) |
| c35 | Power | gLd1 Light d 1 (Garagem) | gH1 Outlet hall | orthogonal | 5.77 | (155, 1330, 284) → (475, 1375, 284) → (475, 1375, 30) |
| c36 | Power | gLe1 Stair light e 1 | gS1 Double outlet stair 1 | orthogonal | 3.06 | (475, 930, 200) → (475, 930, 30) → (475, 1066, 30) |
| c37 | Power | gS1 Double outlet stair 1 | gLe2 Stair light e 2 | orthogonal | 2.00 | (475, 1066, 30) → (475, 1066, 200) → (475, 1096, 200) |
| c38 | Power | gLe2 Stair light e 2 | gS2 Double outlet stair 2 | orthogonal | 2.13 | (475, 1096, 200) → (475, 1096, 30) → (475, 1139, 30) |
| c39 | Power | gS2 Double outlet stair 2 | gLe3 Stair light e 3 | orthogonal | 3.12 | (475, 1139, 30) → (475, 1139, 200) → (475, 1281, 200) |
| c40 | Power | gLe3 Stair light e 3 | gH1 Outlet hall | orthogonal | 2.64 | (475, 1281, 200) → (475, 1281, 30) → (475, 1375, 30) |
| c41 | Power | gH1 Outlet hall | gSuve Switch u/v/e (riser up) | orthogonal | 1.46 | (475, 1375, 30) → (475, 1375, 110) → (475, 1441, 110) |
| c42 | Lighting | gSuve Switch u/v/e (riser up) | gSd Switch d | orthogonal | 0.40 | (475, 1441, 110) → (475, 1481, 110) |
| c43 | Power | uLl Light l (Dormitório) | uO1 Outlet Dormitório 1 | orthogonal | 4.24 | (315, 162, 576) → (216, 11, 576) → (216, 11, 332) |
| c44 | Lighting | uLl Light l (Dormitório) | uSl1 Switch l (3-way) | orthogonal | 3.44 | (315, 162, 576) → (413, 11, 576) → (413, 11, 412) |
| c45 | Power | uSl1 Switch l (3-way) | uO2 Outlet Dormitório 2 | orthogonal | 1.02 | (413, 11, 412) → (413, 11, 332) → (435, 11, 332) |
| c46 | Power | uLl Light l (Dormitório) | uO3 Outlet Dormitório 3 | orthogonal | 4.44 | (315, 162, 576) → (475, 282, 576) → (475, 282, 332) |
| c47 | Lighting | uLl Light l (Dormitório) | uLm Light m (BWC) | orthogonal | 2.71 | (315, 162, 576) → (82, 300, 576) |
| c48 | Lighting | uLl Light l (Dormitório) | uSmw Switch m + w (3-way) | orthogonal | 4.02 | (315, 162, 576) → (156, 340, 576) → (156, 340, 412) |
| c49 | Lighting | uLl Light l (Dormitório) | uSl2 Switch l (3-way, door) | orthogonal | 3.26 | (315, 162, 576) → (257, 314, 576) → (257, 314, 412) |
| c50 | Lighting | uLl Light l (Dormitório) | uLw1 Light w 1 (Circ.) | orthogonal | 4.47 | (315, 162, 576) → (204, 595, 576) |
| c51 | Lighting | uLm Light m (BWC) | uSmw Switch m + w (3-way) | orthogonal | 2.48 | (82, 300, 576) → (156, 340, 576) → (156, 340, 412) |
| c52 | Lighting | uLm Light m (BWC) | uLmir1 Wall light (BWC mirror) | orthogonal | 1.68 | (82, 300, 576) → (21, 372, 576) → (21, 372, 502) |
| c53 | Power | uLmir1 Wall light (BWC mirror) | uO4 Outlet BWC | orthogonal | 0.55 | (21, 372, 502) → (21, 372, 522) → (21, 407, 522) |
| c54 | Lighting | uLw1 Light w 1 (Circ.) | uSw Switch w (3-way) | orthogonal | 2.06 | (204, 595, 576) → (244, 581, 576) → (244, 581, 412) |
| c55 | Lighting | uLw1 Light w 1 (Circ.) | uLn Light n (BWC suíte) | orthogonal | 1.58 | (204, 595, 576) → (82, 696, 576) |
| c56 | Lighting | uLw1 Light w 1 (Circ.) | uLr Light r (Dormitório 2) | orthogonal | 2.07 | (204, 595, 576) → (366, 724, 576) |
| c57 | Lighting | uLw1 Light w 1 (Circ.) | uLw2 Light w 2 (stair top) | orthogonal | 3.39 | (204, 595, 576) → (226, 933, 576) |
| c58 | Power | uLn Light n (BWC suíte) | uSh Shower | orthogonal | 1.68 | (82, 696, 576) → (21, 600, 576) → (21, 600, 522) |
| c59 | Lighting | uLn Light n (BWC suíte) | uLt Wall light t (mirror) | orthogonal | 1.71 | (82, 696, 576) → (21, 772, 576) → (21, 772, 502) |
| c60 | Power | uLt Wall light t (mirror) | uO5 Outlet BWC suíte | orthogonal | 0.56 | (21, 772, 502) → (21, 772, 522) → (21, 808, 522) |
| c61 | Lighting | uLn Light n (BWC suíte) | uStn Switch t + n | orthogonal | 2.93 | (82, 696, 576) → (63, 824, 576) → (63, 824, 412) |
| c62 | Power | uLn Light n (BWC suíte) | uQD2 QD2 | orthogonal | 3.26 | (82, 696, 576) → (244, 817, 576) → (244, 817, 452) |
| c63 | Power | uQD2 QD2 | uLw2 Light w 2 (stair top) | orthogonal | 2.41 | (244, 817, 452) → (244, 817, 576) → (226, 933, 576) |
| c64 | Power | uQD2 QD2 | uLr Light r (Dormitório 2) | orthogonal | 2.78 | (244, 817, 452) → (244, 817, 576) → (366, 724, 576) |
| c65 | Lighting | uLr Light r (Dormitório 2) | uSr1 Switch r (3-way, door) | orthogonal | 2.85 | (366, 724, 576) → (256, 673, 576) → (256, 673, 412) |
| c66 | Power | uSr1 Switch r (3-way, door) | uO6 Outlet Dormitório 2 (door) | orthogonal | 1.07 | (256, 673, 412) → (256, 673, 332) → (256, 700, 332) |
| c67 | Power | uO6 Outlet Dormitório 2 (door) | uO7 Outlet Circ. | orthogonal | 5.01 | (256, 700, 332) → (256, 700, 576) → (244, 700, 576) → (244, 700, 332) |
| c68 | Power | uLr Light r (Dormitório 2) | uO8 Outlet Dormitório 2 right | orthogonal | 3.92 | (366, 724, 576) → (475, 624, 576) → (475, 624, 332) |
| c69 | Power | uLr Light r (Dormitório 2) | uO9 Outlet Dormitório 2 front | orthogonal | 4.02 | (366, 724, 576) → (415, 875, 576) → (415, 875, 332) |
| c70 | Power | uO9 Outlet Dormitório 2 front | uSr2 Switch r (3-way) | orthogonal | 1.17 | (415, 875, 332) → (415, 875, 412) → (452, 875, 412) |
| c71 | Lighting | uLr Light r (Dormitório 2) | uLw2 Light w 2 (stair top) | orthogonal | 2.52 | (366, 724, 576) → (226, 933, 576) |
| c72 | Lighting | uLw2 Light w 2 (stair top) | uSeuv Switch e/u/v | orthogonal | 2.35 | (226, 933, 576) → (251, 866, 576) → (251, 866, 412) |
| c73 | Lighting | uSeuv Switch e/u/v | uSw2 Switch w (3-way, stair) | orthogonal | 0.18 | (251, 866, 412) → (264, 879, 412) |
| c74 | Lighting | uLw2 Light w 2 (stair top) | uSpo Switch p + o (3-way) | orthogonal | 2.52 | (226, 933, 576) → (155, 881, 576) → (155, 881, 412) |
| c75 | Lighting | uLw2 Light w 2 (stair top) | uLp Light p (Suíte) | orthogonal | 1.37 | (226, 933, 576) → (121, 1021, 576) |
| c76 | Lighting | uLw2 Light w 2 (stair top) | uLv1 Light v 1 (void) | orthogonal | 1.22 | (226, 933, 576) → (247, 1053, 576) |
| c77 | Lighting | uLv1 Light v 1 (void) | uLv2 Light v 2 (void) | orthogonal | 1.07 | (247, 1053, 576) → (307, 1141, 576) |
| c78 | Lighting | uLv2 Light v 2 (void) | uLu Light u (void) | orthogonal | 2.33 | (307, 1141, 576) → (389, 1359, 576) |
| c79 | Power | uLp Light p (Suíte) | uO10 Outlet Suíte 1 | orthogonal | 3.44 | (121, 1021, 576) → (21, 1013, 576) → (21, 1013, 332) |
| c80 | Power | uLp Light p (Suíte) | uO11 Outlet Suíte 2 | orthogonal | 3.45 | (121, 1021, 576) → (159, 1115, 576) → (159, 1115, 332) |
| c81 | Lighting | uLp Light p (Suíte) | uLo Light o (Suíte) | orthogonal | 3.67 | (121, 1021, 576) → (155, 1386, 576) |
| c82 | Power | uLo Light o (Suíte) | uO12 Outlet Suíte 3 | orthogonal | 4.33 | (155, 1386, 576) → (197, 1201, 576) → (197, 1201, 332) |
| c83 | Power | uO12 Outlet Suíte 3 | uO13 Outlet Suíte 4 | orthogonal | 5.66 | (197, 1201, 332) → (197, 1201, 576) → (270, 1229, 576) → (270, 1229, 332) |
| c84 | Lighting | uLo Light o (Suíte) | uLu Light u (void) | orthogonal | 2.36 | (155, 1386, 576) → (389, 1359, 576) |
| c85 | Power | uLo Light o (Suíte) | uO16 Outlet Suíte 7 | orthogonal | 4.03 | (155, 1386, 576) → (289, 1472, 576) → (289, 1472, 332) |
| c86 | Power | uLo Light o (Suíte) | uO15 Outlet Suíte 6 | orthogonal | 4.40 | (155, 1386, 576) → (21, 1529, 576) → (21, 1529, 332) |
| c87 | Power | uO15 Outlet Suíte 6 | uSo Switch o (3-way) | orthogonal | 2.24 | (21, 1529, 332) → (21, 1529, 412) → (21, 1385, 412) |
| c88 | Power | uSo Switch o (3-way) | uO14 Outlet Suíte 5 | orthogonal | 1.67 | (21, 1385, 412) → (21, 1385, 332) → (21, 1298, 332) |
| c89 | Lighting | uLo Light o (Suíte) | uLq2 Light q 2 (Sacada) | orthogonal | 2.64 | (155, 1386, 576) → (241, 1636, 576) |
| c90 | Lighting | uLq2 Light q 2 (Sacada) | uLq1 Light q 1 (Sacada) | orthogonal | 1.60 | (241, 1636, 576) → (81, 1636, 576) |
| c91 | Lighting | uLq1 Light q 1 (Sacada) | uSq Switch q | orthogonal | 2.39 | (81, 1636, 576) → (60, 1564, 576) → (60, 1564, 412) |
| c92 | Power | gQD1 QD1 | uQD2 QD2 | orthogonal | 5.77 | (358, 874, 150) → (358, 874, 284) → (244, 817, 576) → (244, 817, 452) |
| c93 | Lighting | gSuve Switch u/v/e (riser up) | uLu Light u (void) | orthogonal | 4.89 | (475, 1441, 110) → (475, 1441, 284) → (389, 1359, 576) |
| co8uyqu | Power | binmxjl Box 95 | gQD1 QD1 | orthogonal | 0.99 | (381, 874, 75) → (381, 874, 150) → (358, 874, 150) |
| ca1 | Communication | aCam1 Camera (back yard) | aJ0 Alarm junction (rises to central) | orthogonal | 9.16 | (28, -1, 220) → (28, -1, 284) → (249, 821, 284) |
| ca2 | Alarm | aS1 Sensor A.Serviço window | aS2 Sensor A.Serviço door | orthogonal | 2.98 | (127, 11, 220) → (127, 11, 284) → (170, 176, 284) → (170, 176, 220) |
| ca3 | Alarm | aS2 Sensor A.Serviço door | aM1 Motion sensor Churrasqueira | orthogonal | 0.88 | (170, 176, 220) → (170, 264, 220) |
| ca4 | Alarm | aM1 Motion sensor Churrasqueira | aJ0 Alarm junction (rises to central) | orthogonal | 6.27 | (170, 264, 220) → (170, 264, 284) → (249, 821, 284) |
| ca5 | Alarm | aM1 Motion sensor Churrasqueira | aS3 Sensor Lavabo door | orthogonal | 2.15 | (170, 264, 220) → (170, 264, 284) → (156, 350, 284) → (156, 350, 220) |
| ca6 | Alarm | aS3 Sensor Lavabo door | aS4 Sensor Estar (door side) | orthogonal | 3.75 | (156, 350, 220) → (156, 350, 284) → (254, 576, 284) → (254, 576, 220) |
| ca7 | Alarm | aS4 Sensor Estar (door side) | aS5 Sensor Estar window | orthogonal | 0.23 | (254, 576, 220) → (277, 576, 220) |
| ca8 | Alarm | aS5 Sensor Estar window | aJ0 Alarm junction (rises to central) | orthogonal | 3.10 | (277, 576, 220) → (277, 576, 284) → (249, 821, 284) |
| ca9 | Communication | aJ0 Alarm junction (rises to central) | aVP Video intercom | orthogonal | 2.04 | (249, 821, 284) → (295, 874, 284) → (295, 874, 150) |
| ca10 | Alarm | aJ0 Alarm junction (rises to central) | aM2 Motion sensor stair | orthogonal | 1.58 | (249, 821, 284) → (316, 886, 284) → (316, 886, 220) |
| ca11 | Alarm | aJ0 Alarm junction (rises to central) | aS6 Sensor Garagem window | orthogonal | 4.57 | (249, 821, 284) → (124, 1194, 284) → (124, 1194, 220) |
| ca12 | Alarm | aS6 Sensor Garagem window | aS7 Sensor entrance door | orthogonal | 4.39 | (124, 1194, 220) → (124, 1194, 284) → (324, 1482, 284) → (324, 1482, 260) |
| ca13 | Alarm | aJ0 Alarm junction (rises to central) | aKey Alarm keypad | orthogonal | 7.66 | (249, 821, 284) → (301, 1451, 284) → (301, 1451, 150) |
| ca14 | Communication | aJ0 Alarm junction (rises to central) | aCam2 Camera (entrance) | orthogonal | 7.84 | (249, 821, 284) → (475, 1505, 284) → (475, 1505, 220) |
| ca15 | Alarm | aS8 Sensor Dormitório window | aS9 Sensor BWC window | orthogonal | 4.35 | (314, 11, 522) → (314, 11, 576) → (33, 178, 576) → (33, 178, 522) |
| ca16 | Alarm | aS9 Sensor BWC window | aS10 Sensor BWC door | orthogonal | 3.18 | (33, 178, 522) → (33, 178, 576) → (156, 348, 576) → (156, 348, 522) |
| ca17 | Alarm | aS10 Sensor BWC door | aS12 Sensor light well (BWC side) | orthogonal | 2.67 | (156, 348, 522) → (156, 348, 576) → (156, 507, 576) → (156, 507, 522) |
| ca18 | Alarm | aS12 Sensor light well (BWC side) | aS13 Sensor BWC suíte window | orthogonal | 1.79 | (156, 507, 522) → (156, 507, 576) → (140, 576, 576) → (140, 576, 522) |
| ca19 | Alarm | aS13 Sensor BWC suíte window | aCentral Alarm central | orthogonal | 4.06 | (140, 576, 522) → (140, 576, 576) → (244, 780, 576) → (244, 780, 452) |
| ca20 | Alarm | aS11 Sensor light well (circulation) | aS12 Sensor light well (BWC side) | orthogonal | 2.14 | (249, 454, 522) → (249, 454, 576) → (156, 507, 576) → (156, 507, 522) |
| ca21 | Alarm | aS13 Sensor BWC suíte window | aS14 Sensor Dormitório 2 window | orthogonal | 3.66 | (140, 576, 522) → (140, 576, 576) → (398, 576, 576) → (398, 576, 522) |
| ca22 | Alarm | aCentral Alarm central | aS15 Sensor Sacada door | orthogonal | 9.62 | (244, 780, 452) → (244, 780, 576) → (255, 1564, 576) → (255, 1564, 522) |
| ca23 | Communication | aCentral Alarm central | aD1 Phone/data Dormitório | orthogonal | 8.99 | (244, 780, 452) → (244, 780, 576) → (475, 302, 576) → (475, 302, 332) |
| ca24 | Communication | aD1 Phone/data Dormitório | aTV1 TV Dormitório | orthogonal | 7.86 | (475, 302, 332) → (475, 302, 576) → (407, 11, 576) → (407, 11, 332) |
| ca25 | Communication | aCentral Alarm central | aTV2 TV Dormitório 2 | orthogonal | 5.49 | (244, 780, 452) → (244, 780, 576) → (398, 875, 576) → (398, 875, 332) |
| ca26 | Communication | aTV2 TV Dormitório 2 | aD2 Phone/data Dormitório 2 | orthogonal | 7.67 | (398, 875, 332) → (398, 875, 576) → (475, 606, 576) → (475, 606, 332) |
| ca27 | Communication | aCentral Alarm central | aTV3 TV stair wall | orthogonal | 7.52 | (244, 780, 452) → (244, 780, 576) → (475, 1087, 576) → (475, 1087, 332) |
| ca28 | Communication | aTV3 TV stair wall | aD3 Phone/data stair wall | orthogonal | 0.37 | (475, 1087, 332) → (475, 1124, 332) |
| ca29 | Communication | aCentral Alarm central | aD4 Phone/data Suíte | orthogonal | 10.36 | (244, 780, 452) → (244, 780, 576) → (289, 1446, 576) → (289, 1446, 332) |
| ca30 | Communication | aD4 Phone/data Suíte | aTV4 TV Suíte | orthogonal | 7.62 | (289, 1446, 332) → (289, 1446, 576) → (21, 1507, 576) → (21, 1507, 332) |
| ca31 | Alarm | aJ0 Alarm junction (rises to central) | aCentral Alarm central | orthogonal | 4.19 | (249, 821, 284) → (244, 780, 576) → (244, 780, 452) |
| ch1 | Hot water | h_k_top_q Riser hot (to roof) · Dorm. 2 | h_k_vq Kitchen valve hot | custom | 5.06 | (475, 631, 574) → (475, 624, 304) → (475, 618, 288) → (475, 618, 69) |
| ch2 | Cold water | h_k_top_f Riser cold (to roof) · Dorm. 2 | h_k_vf Kitchen valve cold | custom | 5.06 | (475, 642, 574) → (475, 640, 304) → (475, 634, 288) → (475, 634, 69) |
| ch3 | Hot water | h_k_vq Kitchen valve hot | h_k_aq Kitchen sink AQ | custom | 1.72 | (475, 618, 69) → (475, 618, 21) → (475, 701, 21) → (475, 701, 62) |
| ch4 | Cold water | h_k_vf Kitchen valve cold | h_k_af Kitchen sink AF | custom | 1.36 | (475, 634, 69) → (475, 634, 41) → (475, 721, 41) → (475, 721, 62) |
| ch5 | Drain | h_k_es Kitchen sink drain | h_k_es0 Kitchen drain (floor) | orthogonal | 0.54 | (475, 709, 62) → (475, 709, 8) |
| ch6 | Cold water | h_k_vf Kitchen valve cold | h_k_jf Jacuzzi AF (through wall) | custom | 1.34 | (475, 634, 69) → (475, 634, 41) → (475, 576, 41) → (427, 576, 41) → (427, 576, 42) |
| ch7 | Hot water | h_k_vq Kitchen valve hot | h_k_jq Jacuzzi AQ (through wall) | custom | 1.61 | (475, 618, 69) → (475, 618, 21) → (475, 576, 21) → (415, 576, 21) → (415, 576, 33) |
| ch8 | Hot water | h_c_top_q Riser hot (to roof) · Dormitório | h_c_vq Churrasqueira valve hot | custom | 4.40 | (475, 121, 574) → (475, 121, 304) → (475, 121, 288) → (475, 121, 241) → (475, 98, 204) → (475, 98, 141) |
| ch9 | Cold water | h_c_top_f Riser cold (to roof) · Dormitório | h_c_vf Churrasqueira valve cold | custom | 4.36 | (475, 137, 574) → (475, 137, 304) → (475, 137, 288) → (475, 137, 241) → (475, 123, 204) → (475, 123, 141) |
| ch10 | Hot water | h_c_vq Churrasqueira valve hot | h_c_aq Churrasqueira sink AQ | custom | 1.67 | (475, 98, 141) → (475, 98, 25) → (475, 147, 25) → (475, 147, 27) |
| ch11 | Cold water | h_c_vf Churrasqueira valve cold | h_c_af Churrasqueira AF (capped) | orthogonal | 1.27 | (475, 123, 141) → (475, 123, 14) |
| ch12 | Drain | h_c_es Churrasqueira sink drain | h_c_es0 Churrasqueira drain (floor) | orthogonal | 0.19 | (475, 155, 27) → (475, 155, 8) |
| ch13 | Cold water | h_c_ext0 Back yard AF (ground) | h_c_ext Back yard AF | orthogonal | 0.10 | (475, -57, 8) → (475, -57, 18) |
| ch14 | Hot water | h_a_hq Heater (aquecedor) hot | h_a_vq Heater valve hot | orthogonal | 0.30 | (158, 30, 132) → (158, 30, 162) |
| ch15 | Cold water | h_a_hf Heater (aquecedor) cold | h_a_vf Heater valve cold | orthogonal | 0.30 | (158, 45, 132) → (158, 45, 162) |
| ch16 | Hot water | h_a_vq Heater valve hot | h_a_top_q Riser hot (to roof) · Dormitório | custom | 4.12 | (158, 30, 162) → (158, 30, 288) → (156, 30, 304) → (156, 30, 574) |
| ch17 | Cold water | h_a_vf Heater valve cold | h_a_top_f Riser cold (to roof) · Dormitório | custom | 4.12 | (158, 45, 162) → (158, 45, 288) → (156, 45, 304) → (156, 45, 574) |
| ch18 | Cold water | h_m_top Drop for washing machine (to roof) | h_m_mlr Washing machine AF | custom | 5.99 | (156, 70, 574) → (156, 70, 304) → (156, 70, 286) → (21, 88, 286) → (21, 88, 118) → (21, 95, 118) |
| ch19 | Cold water | h_m_mlr Washing machine AF | h_m_tq Tanque AF | orthogonal | 0.66 | (21, 95, 118) → (21, 161, 118) |
| ch20 | Cold water | h_l_top Lavabo riser cold | h_l_fv Lavabo flush valve | orthogonal | 1.72 | (41, 277, 282) → (41, 277, 110) |
| ch21 | Cold water | h_l_fv Lavabo flush valve | h_l_wc Lavabo toilet | orthogonal | 0.77 | (41, 277, 110) → (41, 277, 33) |
| ch22 | Cold water | h_l_top Lavabo riser cold | h_l_af Lavabo sink AF | custom | 4.11 | (41, 277, 282) → (41, 277, 253) → (24, 277, 236) → (24, 277, 3) → (21, 281, 3) → (21, 378, 3) → (21, 378, 27) |
| ch23 | Drain | h_l_es Lavabo sink drain | h_l_es0 Lavabo drain (floor) | orthogonal | 0.19 | (21, 391, 27) → (21, 391, 8) |
| ch24 | Hot water | h_s_top_q BWC riser hot | h_s_vq BWC valve hot | orthogonal | 2.40 | (21, 403, 574) → (21, 403, 334) |
| ch25 | Cold water | h_s_top_f BWC riser cold | h_s_vf BWC valve cold | orthogonal | 2.40 | (21, 353, 574) → (21, 353, 334) |
| ch26 | Hot water | h_s_vq BWC valve hot | h_s_aq BWC sink AQ | custom | 0.58 | (21, 403, 334) → (21, 403, 322) → (21, 384, 322) → (21, 384, 349) |
| ch27 | Cold water | h_s_vf BWC valve cold | h_s_af BWC sink AF | custom | 0.52 | (21, 353, 334) → (21, 353, 322) → (21, 366, 322) → (21, 366, 349) |
| ch28 | Drain | h_s_es BWC sink drain | h_s_es0 BWC drain (floor) | orthogonal | 0.18 | (21, 375, 328) → (21, 375, 310) |
| ch29 | Cold water | h_s_50t BWC Ø50 mm cold riser (top) | h_s_50b BWC Ø50 mm cold riser (floor) | orthogonal | 2.64 | (21, 293, 574) → (21, 293, 310) |
| ch30 | Cold water | h_s_wct BWC toilet riser | h_s_fv BWC flush valve | custom | 1.67 | (21, 280, 574) → (21, 280, 479) → (21, 264, 453) → (21, 264, 412) |
| ch31 | Cold water | h_s_fv BWC flush valve | h_s_wc BWC toilet | orthogonal | 0.77 | (21, 264, 412) → (21, 264, 335) |
| ch32 | Hot water | h_s_sq0 BWC shower hot (floor) | h_s_mix BWC shower mixer | custom | 1.11 | (21, 203, 310) → (21, 203, 413) → (21, 211, 413) |
| ch33 | Cold water | h_s_sf0 BWC shower cold (floor) | h_s_mix BWC shower mixer | custom | 1.12 | (21, 220, 310) → (21, 220, 413) → (21, 211, 413) |
| ch34 | Hot water | h_s_mix BWC shower mixer | h_s_ch BWC shower head | orthogonal | 1.11 | (21, 211, 413) → (21, 211, 522) → (21, 209, 522) |
| ch35 | Hot water | h_t_top_q Suíte BWC riser hot | h_t_vq Suíte BWC valve hot | orthogonal | 2.41 | (21, 811, 574) → (21, 811, 333) |
| ch36 | Cold water | h_t_top_f Suíte BWC riser cold | h_t_vf Suíte BWC valve cold | orthogonal | 2.41 | (21, 773, 574) → (21, 773, 333) |
| ch37 | Hot water | h_t_vq Suíte BWC valve hot | h_t_aq Suíte BWC sink AQ | custom | 0.53 | (21, 811, 333) → (21, 811, 322) → (21, 795, 322) → (21, 795, 348) |
| ch38 | Cold water | h_t_vf Suíte BWC valve cold | h_t_af Suíte BWC sink AF | custom | 0.43 | (21, 773, 333) → (21, 773, 322) → (21, 779, 322) → (21, 779, 348) |
| ch39 | Drain | h_t_es Suíte BWC sink drain | h_t_es0 Suíte BWC drain (floor) | orthogonal | 0.18 | (21, 789, 328) → (21, 789, 310) |
| ch40 | Cold water | h_t_wct Suíte BWC toilet riser | h_t_fv Suíte BWC flush valve | custom | 1.66 | (21, 720, 574) → (21, 720, 505) → (21, 702, 464) → (21, 702, 412) |
| ch41 | Cold water | h_t_fv Suíte BWC flush valve | h_t_wc Suíte BWC toilet | orthogonal | 0.77 | (21, 702, 412) → (21, 702, 335) |
| ch42 | Hot water | h_t_sq0 Suíte shower hot (floor) | h_t_mix Suíte shower mixer | custom | 1.13 | (21, 605, 310) → (21, 605, 413) → (21, 615, 413) |
| ch43 | Cold water | h_t_sf0 Suíte shower cold (floor) | h_t_mix Suíte shower mixer | custom | 1.13 | (21, 625, 310) → (21, 625, 413) → (21, 615, 413) |
| ch44 | Hot water | h_t_mix Suíte shower mixer | h_t_ch Suíte shower head | orthogonal | 1.11 | (21, 615, 413) → (21, 615, 522) → (21, 613, 522) |
| ccaugnm | Alarm | bl403xe Sirene Garagem | gS1 Double outlet stair 1 | custom | 23.28 | (135, 1684, 284) → (36, 1681, 284) → (84, 679, 284) → (322, 646, 284) → (350, 880, 284) → (359, 880, 180) → (359, 877, 284) → (457, 882, 284) → (467, 880, 60) → (467, 1068, 60) → (475, 1066, 30) |

## Structure (do not alter)

Reinforced-concrete elements from the builder's structural set. Do not cut, drill or remove them; route conduits and pipes around them. z is cm relative to the Térreo floor.

- Only the foundation level is in the builder's structural set: grade beams (VB), pillar locations and footings. No upper floor or roof beams.
- Memorial: reinforced concrete pillars and beams, hollow-brick infill walls, precast slab. Pillars and beams must not be cut, drilled or removed.
- Pillar heights are not given; pillars are drawn from the footing to the roof slab.
- Grade-beam levels: −0.50 m in the structural datum is taken as the unit subfloor; −0.55 sits 5 cm lower.
- Roof slab over Dormitório 2: joist direction seen on site; joist spacing and the water tank housing position are estimates (see LJ-D2 and CX-AGUA).

### Pillars

| ID | Section (cm) | Plan x | Plan y | From z | To z | Footing | Note |
|---|---|---|---|---|---|---|---|
| P7 | 10x40 | 145–155 | 0–40 | -90 | 594 | S7 | Plan says 10x40, table says 10x35. Per the structural plan it projects ~30 cm into the área de serviço; the architectural plan does not show it — check on site. Height not given in the project: drawn from the footing to the roof slab. |
| P8 | 14x35 | 482–496 | 0–35 | -90 | 594 | S8 | Height not given in the project: drawn from the footing to the roof slab. |
| P11 | 14x40 | 3–17 | 165–205 | -50 | 594 | S11 | Shared with Unidade 04 (party wall) Height not given in the project: drawn from the footing to the roof slab. |
| P14 | 14x35 | 482–496 | 360–395 | -90 | 594 | S14 | Height not given in the project: drawn from the footing to the roof slab. |
| P17 | 14x40 | 3–17 | 565–605 | -40 | 594 | S17 | Shared with Unidade 04 (party wall) Height not given in the project: drawn from the footing to the roof slab. |
| P20 | 14x35 | 482–496 | 730–765 | -90 | 594 | S20 | Height not given in the project: drawn from the footing to the roof slab. |
| P25 | 10x40 | 270–310 | 875–885 | -60 | 594 | S25 | Height not given in the project: drawn from the footing to the roof slab. |
| P30 | 14x40 | 3–17 | 1050–1090 | -50 | 594 | S30 | Shared with Unidade 04 (party wall) Height not given in the project: drawn from the footing to the roof slab. |
| P31 | 14x35 | 482–496 | 1090–1125 | -90 | 594 | S31 | Height not given in the project: drawn from the footing to the roof slab. |
| P36 | 10x30 | 214–244 | 1195–1205 | -60 | 594 | S36 | Height not given in the project: drawn from the footing to the roof slab. |
| P41 | 10x30 | 290–300 | 1251–1281 | -60 | 594 | S41 | Height not given in the project: drawn from the footing to the roof slab. |
| P48 | 10x20 | 290–310 | 1475–1485 | -35 | 594 | — | "NASCE": starts on beam VB120, no footing. Height not given in the project: drawn from the footing to the roof slab. |
| P49 | 14x35 | 482–496 | 1450–1485 | -90 | 594 | S49 | Height not given in the project: drawn from the footing to the roof slab. |
| P52 | 14x40 | 3–17 | 1535–1575 | -60 | 594 | S52 | Shared with Unidade 04 (party wall) Height not given in the project: drawn from the footing to the roof slab. |
| P57 | 10x60 | 290–300 | 1635–1695 | -90 | 594 | S57 | Height not given in the project: drawn from the footing to the roof slab. |

### Grade beams (baldrame)

| ID | Section b×h (cm) | Axis from (x,y) | Axis to (x,y) | Top z | Bottom z | Level in project (m) |
|---|---|---|---|---|---|---|
| VB101 | 14x30 | 3, 7 | 496, 7 | -5 | -35 | -0.55 |
| VB104 | 10x30 | 10, 268 | 150, 268 | -5 | -35 | -0.55 |
| VB107 | 10x30 | 10, 433 | 150, 433 | -5 | -35 | -0.55 |
| VB109 | 10x35 | 10, 570 | 489, 570 | 0 | -35 | -0.50 |
| VB113 | 10x35 | 270, 880 | 489, 880 | 0 | -35 | -0.50 |
| VB116 | 10x35 | 10, 1200 | 244, 1200 | 0 | -35 | -0.50 |
| VB142 | 10x35 | 244, 1200 | 295, 1251 | 0 | -35 | -0.50 |
| VB120 | 10x30 | 295, 1480 | 489, 1480 | -5 | -35 | -0.55 |
| VB123 | 14x30 | 10, 1688 | 295, 1688 | -5 | -35 | -0.55 |
| VB136 | 14x35 | 10, 0 | 10, 1695 | 0 | -35 | -0.50 |
| VB137 | 10x30 | 150, 0 | 150, 570 | -5 | -35 | -0.55 |
| VB138 | 10x30 | 295, 1251 | 295, 1695 | -5 | -35 | -0.55 |
| VB139 | 14x35 | 489, 0 | 489, 1635 | 0 | -35 | -0.50 |

### Footings (sapatas)

| ID | Pillar | Plan x | Plan y | Base z | Height | Note |
|---|---|---|---|---|---|---|
| S7 | P7 | 100–200 | -40–80 | -150 | 60 | Depth from the unlabeled last column of the footing table (1.50 m), taken below the unit floor. |
| S8 | P8 | 406–496 | -38–72 | -150 | 60 | Depth from the unlabeled last column of the footing table (1.50 m), taken below the unit floor. |
| S11 | P11 | -50–70 | 115–255 | -120 | 70 | Shared with Unidade 04 (party wall). Depth from the unlabeled last column of the footing table (1.20 m), taken below the unit floor. |
| S14 | P14 | 406–496 | 322–432 | -150 | 60 | Depth from the unlabeled last column of the footing table (1.50 m), taken below the unit floor. |
| S17 | P17 | -65–85 | 500–670 | -120 | 80 | Shared with Unidade 04 (party wall). Depth from the unlabeled last column of the footing table (1.20 m), taken below the unit floor. |
| S20 | P20 | 406–496 | 692–802 | -150 | 60 | Depth from the unlabeled last column of the footing table (1.50 m), taken below the unit floor. |
| S25 | P25 | 235–345 | 834–924 | -120 | 60 | Depth from the unlabeled last column of the footing table (1.20 m), taken below the unit floor. |
| S30 | P30 | -50–70 | 1000–1140 | -120 | 70 | Shared with Unidade 04 (party wall). Depth from the unlabeled last column of the footing table (1.20 m), taken below the unit floor. |
| S31 | P31 | 406–496 | 1052–1162 | -150 | 60 | Depth from the unlabeled last column of the footing table (1.50 m), taken below the unit floor. |
| S36 | P36 | 194–264 | 1170–1230 | -120 | 60 | Depth from the unlabeled last column of the footing table (1.20 m), taken below the unit floor. |
| S41 | P41 | 264–324 | 1231–1301 | -120 | 60 | Depth from the unlabeled last column of the footing table (1.20 m), taken below the unit floor. |
| S49 | P49 | 406–496 | 1412–1522 | -150 | 60 | Depth from the unlabeled last column of the footing table (1.50 m), taken below the unit floor. |
| S52 | P52 | -40–60 | 1490–1620 | -120 | 60 | Shared with Unidade 04 (party wall). Depth from the unlabeled last column of the footing table (1.20 m), taken below the unit floor. |
| S57 | P57 | 264–324 | 1610–1720 | -150 | 60 | Depth from the unlabeled last column of the footing table (1.50 m), taken below the unit floor. |

### Roof slab and rooftop (estimates)

| ID | What | Plan x | Plan y | Details | Note |
|---|---|---|---|---|---|
| LJ-D2 | Roof slab joists over Dormitório 2 | 255–476 | 576–876 | joists run along x, spacing ≈42 cm, under the roof slab (z 582) | Precast slab (vigotas + ceramic lajotas). Direction confirmed on site through the light-fixture opening (Dec 2026): joists run from the corridor wall to the external wall. Spacing ~42 cm estimated from the lajota marking (30 cm) plus a ~12 cm joist; position of each joist not measured. |
| CX-AGUA | Water tank housing (casinha) | 255–476 | 900–1150 | 180 cm above the roof slab (z 594) | Estimated from a drone photo and the facade (Dec 2026): external half of the unit, around the Dormitório 2 front wall and the corridor. Error can exceed 50 cm; height ~1.8 m above the roof slab from the facade. Measure on the roof to confirm. |

## Not modelled

- Floor level steps (−0,70 / −0,65 / +0,60 / +0,65 m); every floor plate is flat.
- Roof parapet, rufo, marquise and façade cladding.
- Door leaves and swing direction.

## Editing the model

The full model lives in `house.json` next to this file; edit it directly (then use Data → Reload in the page) or through the page. This file is regenerated on every save. Schema: `floors[2]{name,height}`, `slab`, `walls[]{id,floor(0|1),name,x1,y1,x2,y2,t,h(null = floor height),type("wall"|"glass"),exterior,approx,openings[]{id,kind("door"|"window"),offset,width,height,sill}}`, `rooms[]{id,floor,name,area,x,y,bounds[x0,y0,x1,y1]}`, `boxes[]{id,label,kind,circuit,approx,mount("wall"|"ceiling"); wall: wallId,along,z,side(1 = Face A, -1 = Face B); ceiling: floor,x,y}`, `structure{source,locked,notes[],pillars[]{id,section,x0,y0,x1,y1,bottom,top("roof"|z),footing,note},beams[]{id,section,b,h,x1,y1,x2,y2,level,top,note},footings[]{id,pillar,x0,y0,x1,y1,height,bottom,note},joists[]{id,label,x0,y0,x1,y1,dir("x"|"y"),spacing,width,approx,note},rooftop[]{id,label,x0,y0,x1,y1,height,approx,note}}` (locked in the editor), `conduits[]{id,a,b,type("power"|"lighting"|"communication"|"alarm"|"water_cold"|"water_hot"|"sewer"),mode("orthogonal"|"straight"|"custom"),points[]{x,y,z(abs. elevation)}}`, plus `slabs{ground,upper,roof}{outer[[x,y]],holes[[[x,y]]]}` and `stair`.
