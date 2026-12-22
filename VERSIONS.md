# Versions of the paper plane launcher

Each version is its own design file. An old file is never changed again.
A new version starts as a copy of the latest file, with the next number.

| Version | Design file | Print files | What changed |
|---|---|---|---|
| v1 | `paper_plane_launcher.sc` | - | First model from the handover. |
| v2 | `paper_plane_launcher_way3.sc` | `print/stl`, `print/print_ready`, `print/sliced` | "Way 3" mechanism, hand guard, honeycomb, band cages. See `way3_print_plan.md`. |
| v3 | `paper_plane_launcher_v3.sc` | `print/v3` | Hooked front band holders, sharper nose, colour theme. |
| v4 | `paper_plane_launcher_v4.sc` | `print/v4` | Hand cover is its own part, so black prints on one plate. Screws turn straight into the rail, no nuts. |

## v3

Only the rail changed. Grip, sled, trigger and end cap are the same as in v2, so their v2 print files still fit.

### Front band holders

- They are enclosed again, like in v2: a nub on the block, a retaining plate outside it, and a 0.9 mm gate between them.
- v2's nub had a flat, angled front. A slack band could slide along it to the gate and out.
- v3's nub has a hook: its tip stands 3 mm in front of the band seat.
- The band sits in the 2.6 mm wide seat between the block wall and that lip. The pull holds it there.
- To leave, the band would have to move 3 mm forward over the lip and then through the gate.
- The cage is 9 mm long (v2: 6 mm), so the plate also covers the lip.
- A first v3 try used open posts with caps. It was dropped, because an open holder does not keep the band.

### Nose

- Each front block got a swept-back fin, 36 mm from the centre line.
- The fins end 14 mm below the rail top, so the band's lower strand passes above them.
- The fins have a 6 mm bevel underneath and the blocks an 8 mm rake on top.
- The fin tips are rounded with 1.5 mm, because children use the launcher.
- The rail is now 72 mm wide at the nose. Turned 45 degrees it needs a square of 239 mm on the bed (v2: 233 mm).
- The nose is one piece with the rail. It is not screwed on.

### Colours

| Part | Colour | Filament |
|---|---|---|
| rail, grip | black | PLA black |
| sled, trigger, end cap | blue | PLA blue |
| pivot pin | steel grey | not printed, 3 mm steel pin |
| the two rods on the trigger, from the pivot back, with their catch teeth | black | shown black in the model only |

The rods and teeth are one piece with the blue trigger. So they print blue, unless the trigger is printed in two colours or the rods are painted.

White is not used yet. It would suit the end cap or the sled if a third colour is wanted.

### New parameters

| Name | Value | Meaning |
|---|---|---|
| `hook_lip` | 3 mm | How far the nub's tip stands in front of the band seat |
| `hook_seat` | 2.6 mm | Width of the band seat |
| `fin_tip_y` | 36 mm | Half span of the fins |
| `fin_top` | 14 mm | Depth of the fins' top face below the rail top |

### Print files

Sliced for the X2D with 0.2 mm layers, 2 walls and 10 % infill. One file per plate, grouped by colour.
The plan is `print/v3/print_ready/plates.json`. All three files passed the check of the print-files skill.

| File in `print/v3/sliced` | Colour | Parts | Time | Plastic | Supports |
|---|---|---|---|---|---|
| `black_1_rail.gcode.3mf` | black | rail | 2 h 17 min | 73 g | tree supports, also along both sides |
| `black_2_grip.gcode.3mf` | black | grip | 1 h 31 min | 25 g | tree supports |
| `blue_1_sled_trigger_end_cap.gcode.3mf` | blue | sled, trigger, end cap | 1 h 02 min | 20 g | tree supports on sled and trigger |

- The rail fills 91 % of the bed, so the grip cannot share its plate. Black needs two plates.
- `plate_layout.png` in `print/v3/sliced` shows the three plates to scale.
- The slicer puts supports along both sides of the rail too, not only under the pocket. Check in the preview that none sit in the sled grooves.
- The rail is sliced with supports. Without them the ceiling of the guard-foot pocket (6.4 mm wide, 4 mm above the bed) fails the check. v2's rail has the same spot.
- The slicer cannot print the trigger's rods and catch teeth black. The whole trigger is blue.

### Still to do

- Look at the three narrow spots on the rail in the preview before the first print (4.5 to 5.1 mm wide, at 6 and 9 mm height).
- Print and test how the band holds.

## v4

The grip is now two parts: the grip with the trigger guard, and the hand cover.
The rail has no nut slots any more. Sled, trigger and end cap are the same as in v3.

### Why

In v3 the grip with its wide hand cover did not fit beside the rail, so black needed two plates.
Split, both parts fit in a free corner beside the diagonal rail. Black is one plate now.

### How the two parts go together

- The order under the rail is: rail, hand cover, grip.
- The hand cover is a flat plate. Its two wings are joined by a 2 mm web (`cover_web`).
- The web lies in a 2 mm deep step in the top of the grip, between grip and rail.
- The two rear grip screws go through the grip strip and the web into the rail. They clamp both parts.
- The step ends at 74 mm from the rear. The lip there and the two screws keep the cover in place.
- The wings have 0.2 mm play (`cover_clr`) to the sides of the grip strip.
- To take the cover off, undo the grip screws.

### What else changed on the grip

- The rear strip of the grip, from 24 to 54 mm, is 2 mm deeper. It keeps its full 4 mm under the web.
- So the two rear screw heads sit 2 mm lower.
- **The two rear grip screws are now M3 x 12 countersunk, not M3 x 10.** The guard screw stays M3 x 8.
- The old screw recesses are filled and cut again from the new underside.

### Screws without nuts

- The five nut slots in the rail are switched off (suppressed, not deleted): `W3_GripNutSlot1..3`, `W3_CapNutSlotL`, `W3_CapNutSlotR`.
- The five screw holes in the rail are pilot holes of 2.5 mm (`screw_pilot`). An M3 screw cuts its own thread in them.
- The holes in grip, hand cover and end cap stay 3.4 mm, so the screw passes freely and pulls the parts onto the rail.

| Screw | Count | Where | Thread in the rail |
|---|---|---|---|
| M3 x 12 countersunk | 2 | rear of the grip, through the hand cover | 6 mm |
| M3 x 8 countersunk | 1 | guard foot | 4 mm |
| M3 x 10 countersunk | 2 | end cap, from the rear | 7 mm |

- No nuts are needed.
- 2.5 mm is a first value, not tested. Printed holes come out a little smaller. If a screw is too hard to turn, set `screw_pilot` to 2.7 mm; if it turns loose, to 2.4 mm.
- Turn the screws in slowly and stop when the head sits. A thread in plastic strips if it is overtightened.
- A plastic thread wears. Swapping a part a few times is fine, dozens of times is not. To go back to nuts, unsuppress the five slots and set the holes back to 3.4 mm.
- The guard screw has only 4 mm of thread. The hole ends 1 mm under the V groove, so a longer screw does not fit.

### Checks in the model

- No two bodies overlap.
- The cover touches the rail above and the grip below. It is clamped, not loose.
- The cover is more than 0.15 mm away from trigger and sled.
- Not checked in motion: the motion study was not run again. Sled and trigger did not change, and the cover's outline is the outline of the old wings.

### Print files

Sliced for the X2D with 0.2 mm layers, 2 walls and 10 % infill. One plate per file.
The plan is `print/v4/print_ready/plates.json`. Both files passed the check of the print-files skill.

| File in `print/v4/sliced` | Colour | Parts | Time | Plastic | Supports |
|---|---|---|---|---|---|
| `black_1_rail_grip_cover.gcode.3mf` | black | rail, grip, hand cover | 3 h 06 min | 93 g | tree supports on rail and grip |
| `blue_1_sled_trigger_end_cap.gcode.3mf` | blue | sled, trigger, end cap | 1 h 02 min | 20 g | tree supports on sled and trigger |

- The grip lies on its side now. Its layers run along the handle, which makes it stronger.
- The hand cover lies flat with its rail side down. It needs no support, so both faces come out clean.
- In v3 black took 2 h 17 and 1 h 31 on two plates. Now it is 3 h 06 on one.
- The `.png` files next to the print files show both plates from above.

### Still to do

- Nothing is printed. The fit of the web in its step and the pilot holes are untested.
- The supports along both sides of the rail are still there, as in v3. Check in the preview that none sit in the sled grooves.
