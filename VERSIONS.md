# Versions of the paper plane launcher

Each version is its own design file. An old file is never changed again.
A new version starts as a copy of the latest file, with the next number.
Each version has its own folder: `v1` to `v11`, with `cad`, `pictures`, `sim` and `print`.
Start with `HANDOVER.md` for the current state.

| Version | Design file | Print files | What changed |
|---|---|---|---|
| v1 | `v1/cad/paper_plane_launcher.sc` | - | First model from the handover. |
| v2 | `v2/cad/paper_plane_launcher_way3.sc` | `v2/print/stl`, `v2/print/print_ready`, `v2/print/sliced` | "Way 3" mechanism, hand guard, honeycomb, band cages. See `v2/way3_print_plan.md`. |
| v3 | `v3/cad/paper_plane_launcher_v3.sc` | `v3/print` | Hooked front band holders, sharper nose, colour theme. |
| v4 | `v4/cad/paper_plane_launcher_v4.sc` | `v4/print` | New sled release with a sear block, bigger grip, deeper V. |
| v5 | `v5/cad/paper_plane_launcher_v5.sc` | `v5/print` | Wider rail with an exchangeable V inlay, sled fits every inlay. Dropped, see v6. |
| v6 | `v6/cad/paper_plane_launcher_v6.sc` | `v6/print` | Fixed V, 50 mm deep, no inlay. Rounded sled with stronger pull flaps. |
| v7 | `v7/cad/paper_plane_launcher_v7.sc` | `v7/print` | U channel as a slide-in inlay, front plate, light sled with stronger flaps and catch. |
| v8 | `v8/cad/paper_plane_launcher_v8.sc` | `v8/print` | The inlay is the outer frame, narrower channel. |
| v9 | `v9/cad/paper_plane_launcher_v9.sc` | `v9/print` | Walls 10 mm lower, channel 40 mm deep and 2 mm narrower. |
| v10 | `v10/cad/paper_plane_launcher_v10.sc` | `v10/print` | Front cap that encloses the inlay, stronger trigger rubber pins, clean inlay groove. |
| v11 | `v11/cad/paper_plane_launcher_v11.sc` | `v11/print` | The connection rods lock onto trigger and sears. **Current version.** |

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
The plan is `v3/print/print_ready/plates.json`. All three files passed the check of the print-files skill.

| File in `v3/print/sliced` | Colour | Parts | Time | Plastic | Supports |
|---|---|---|---|---|---|
| `black_1_rail.gcode.3mf` | black | rail | 2 h 17 min | 73 g | tree supports, also along both sides |
| `black_2_grip.gcode.3mf` | black | grip | 1 h 31 min | 25 g | tree supports |
| `blue_1_sled_trigger_end_cap.gcode.3mf` | blue | sled, trigger, end cap | 1 h 02 min | 20 g | tree supports on sled and trigger |

- The rail fills 91 % of the bed, so the grip cannot share its plate. Black needs two plates.
- `plate_layout.png` in `v3/print/sliced` shows the three plates to scale.
- The slicer puts supports along both sides of the rail too, not only under the pocket. Check in the preview that none sit in the sled grooves.
- The rail is sliced with supports. Without them the ceiling of the guard-foot pocket (6.4 mm wide, 4 mm above the bed) fails the check. v2's rail has the same spot.
- The slicer cannot print the trigger's rods and catch teeth black. The whole trigger is blue.

### Still to do

- Look at the three narrow spots on the rail in the preview before the first print (4.5 to 5.1 mm wide, at 6 and 9 mm height).
- Print and test how the band holds.

## v4

Sliced, not printed yet. Every part except the end cap changed, so no v3 print file fits.

### Why

- In v3 the sled pushed on two 50 mm long, 3 x 4 mm arms of the trigger. They bent, and one broke.
- The grip was too small and the finger had too little room.
- The V groove was too shallow.

### Sled release

- The sled foot now pushes on a short **sear block**, one on each side of the rail.
- Each block turns on its own 3 mm steel pin through the rail, 20 mm in front of the catch face.
- So the push of the sled goes through 20 mm of solid block into the pin and the rail.
- The trigger turns on its own pin, 65 mm further forward.
- A flat **link** on each side joins trigger and block. Pressing the trigger pulls the link forward, the block turns and its tooth lifts.
- The link only pulls. It carries no sled force. Its section is 2.6 x 8 mm.
- Both link studs sit 11 mm above their pivot. So block and trigger turn by the same angle.
- The tooth is clear at 12.5 degrees. The trigger stops against the rail underside at 18.5 degrees.
- When the sled is pulled back, its foot lifts the tooth by the sloped underside and the tooth snaps in behind it.
- A small rubber band between the pegs on rail and trigger returns the trigger, as in v3.
- `v4/sim/v4_release.html` shows the mechanism moving. Open it in a browser.

### Print files

The plan is `v4/print/print_ready/plates.json`. All five files passed the check of the print-files skill.
The mechanism parts use the new preset `solid_0.20_support`: 100 % infill and 3 walls.

| File in `v4/print/sliced` | Colour | Parts | Infill | Time | Plastic |
|---|---|---|---|---|---|
| `black_1_rail.gcode.3mf` | black | rail | 10 % | 2 h 50 min | 92 g |
| `black_2_grip.gcode.3mf` | black | grip | 10 % | 2 h 00 min | 46 g |
| `black_3_sears_links_solid.gcode.3mf` | black | sear_l, sear_r, link_l, link_r | 100 % | 22 min | 8 g |
| `blue_1_sled_end_cap.gcode.3mf` | blue | sled, end cap | 10 % | 41 min | 15 g |
| `blue_2_trigger_solid.gcode.3mf` | blue | trigger | 100 % | 33 min | 9 g |

- The links and sears are their own parts now. They print black on the black plate, without multi-colour printing.
- Sears and links lie flat on their side, so the layers run along the pull of the sled.
- The trigger lies on its back, so the layers run along the blade.
- All files have tree supports from the bed.

### Sizes

| What | v3 | v4 |
|---|---|---|
| Rail height | 30 mm | 38 mm |
| V depth | 20 mm | 28 mm |
| Grip length | 65 mm | 110 mm |
| Grip depth, front to back | 24 mm | 40 mm |
| Grip thickness | 16 mm | 25 mm |
| Finger room in front of the blade | about 19 mm | 28 mm |
| Blade to grip front | about 4 mm | 20 mm |

The grip sizes are the user's measurement of a Nerf grip (110 x 40 x 25 mm).

### Parts and colours

| Part | Colour | Note |
|---|---|---|
| rail, grip | black | |
| sear_l, sear_r, link_l, link_r | black | new parts |
| sled, trigger, end cap | blue | |
| pivot_pin, sear_pin | steel grey | bought 3 mm steel pins, 26.8 mm long |

### Checks done in the model

- No two bodies overlap in 38 states: trigger at 0, 12.5 and 18.5 degrees, sled between 0 and 172 mm.
- With the trigger at rest and the sled pushed 2 mm forward, each tooth blocks its foot. So the lock holds.
- The old test step `SledTravel` moved only the sled plate, not the hooks. v4 moves the whole sled (`V4_SledTravel`).

### New and changed parameters

| Name | Value | Meaning |
|---|---|---|
| `sear_x` | 50 mm | Position of the sear pin |
| `stud_up` | 11 mm | Height of the link studs above their pivots |
| `pivot_x`, `pivot_z` | 115 mm, 32 mm | Trigger pin, was 84 and 24 |
| `trig_angle` | test | 0 locked, 12.5 clear, 18.5 fully pressed |

### Still to do

- Look at the grip in the app: wings, honeycomb and finger grooves were made for the small grip and only moved.
- The honeycomb corner rounding on the grip (`W3_HoneycombRoundCorners`) failed on the new grip and was removed.
- The tooth has a flat catch face. v3's tooth had a 10 degree centring face.
- Blade edges are not rounded yet.
- Adapt the pin holes when the steel pins are measured. The model assumes 3.0 mm pins in 3.2 mm holes.
- Look at the supports in the slicer preview before the first print.

## v5

Sliced, not printed yet. The v4 print files do not fit v5: every part but the grip handle got wider.

### Why

- The V was wrong twice: too shallow in v3, too narrow in v4. Each time the whole body was useless.
- Now the V is a separate inlay. A new V shape means a new inlay only.

### Rail and inlay

- The rail is 34 mm wide (v4: 20 mm) and has a channel, 24 mm wide and 28 mm deep.
- The channel is 27 mm wide in its lowest 1.5 mm. This dovetail keeps the inlay from lifting out.
- The inlay slides in from the open front. No tools, no screws.
- The end cap stops it at the rear. The locking pin stops it at the front.
- The locking pin goes through the left rail wall at x = 272 mm, 22 mm below the rail top. Pull it to change the inlay.
- The inlay is one piece, 299.8 mm long, so the track has no joint.
- The first inlay has a V 20 mm wide and 26 mm deep (v4: 12 x 28 mm).
- Clearance of the inlay in the channel: 0.2 mm per side.

### Rules for every inlay

- Outer shape as in `V5_InlaySketch`: 23.6 mm wide, 28 mm tall, 26.6 mm wide at the foot.
- A centre slot, 3.6 mm wide, down to 26 mm below the top. The sled's blade runs in it.
- A blind hole of 4.3 mm for the locking pin, on the left side at x = 272 mm, 22 mm below the top.

### Sled

- The V-shaped filler is gone. A blade, 3 mm wide and 25.4 mm deep, pushes the plane.
- The blade runs in the centre slot. So the same sled fits every inlay.
- The sled is 90 mm wide now (v4: 76 mm).

### What else moved

- Sears, links, trigger ears, sled hooks, band cages, front blocks and wings sit 7 mm further out on each side.
- The steel pins are 40.8 mm long now (v4: 26.8 mm).
- The end cap screws moved down into the rail floor, 33 mm below the top. They sat where the channel is now.
- The nose fins reach 43 mm from the centre (`fin_tip_y`), so the nose is 86 mm wide.
- The lead-in chamfer at the sled's rear (`W3_SledRearLeadIn`) sat on the old filler and was removed.

### Parts and colours

| Part | Colour |
|---|---|
| rail, grip, sears, links | black |
| sled, trigger, end cap, lock_pin | blue |
| inlay | white |
| pivot_pin, sear_pin | bought 3 mm steel pins, 40.8 mm long |

### Checks done in the model

- No two bodies overlap in the locked state and in 14 more states of trigger and sled, up to 172 mm travel.
- With the trigger at rest and the sled pushed 2 mm forward, each tooth blocks its foot.

### Still to do

- The locking pin holds by friction only: 4.0 mm pin in a 4.1 mm hole. Test the fit on a print.
- Check that the rail still fits the bed diagonally with the 86 mm nose.
- Slice. Print a short test piece of rail and inlay first to test the sliding fit.
- The open points of v4 still apply: grip details, flat tooth face, blade edges, pin sizes.

### v5 changes after the first draft

- **V 50 mm deep.** The inlay stands 24 mm above the rail top (`inlay_up`). Its V is 20 mm wide and 50 mm deep.
  The rail, the grip and the release mechanism did not change for this. The sled bridges over the inlay.
- **Sled.** Its top plate sits 24.4 mm above the rail. The pusher blade is 50 mm tall.
- **Front band holders.** They work like the ones on the sled now: a 4 mm peg across, a plate outside,
  walls on top, bottom and front, and the 0.9 mm entry gap. The band pulls to the rear, so the cage opens to the rear.
- **Pull flaps.** They sit 20 mm behind the sled (`flap_back`), so a finger has 27.5 mm between flap and band holder.
  Each flap is 6 mm thick and 30 mm tall. It sits on a 6 mm arm that runs 15 mm along the sled wall, with a rib behind it.
  The old flaps hung on the top plate and one broke.
- Rules for every inlay, updated: it may be up to 24 mm taller than the channel.

### v5 print files

Plan: `v5/print/print_ready/plates.json`. All five files and the model passed the check of the print-files skill.
All files have ironing on the top faces (presets `proto_smooth_0.20_support` and `solid_smooth_0.20_support`).

| File in `v5/print/sliced` | Colour | Parts | Infill | Time | Plastic |
|---|---|---|---|---|---|
| `black_1_rail.gcode.3mf` | black | rail | 10 % | 3 h 54 min | 104 g |
| `black_2_grip.gcode.3mf` | black | grip | 10 % | 2 h 21 min | 49 g |
| `black_3_sears_links_solid.gcode.3mf` | black | sear_l, sear_r, link_l, link_r | 100 % | 29 min | 8 g |
| `blue_1_sled_trigger_end_cap_lock_pin_solid.gcode.3mf` | blue | sled, trigger, end cap, lock pin | 100 % | 2 h 35 min | 69 g |
| `white_1_inlay.gcode.3mf` | white | inlay | 10 % | 2 h 10 min | 104 g |

- The sled prints top plate down and solid, so the layers run along the flap arms.
- The rail uses 99 % of the bed diagonally (248.6 of 256 mm).

### v5 was dropped

- The inlay was dropped on 2026-12-23. The user wants a fixed V.
- The saved v5 file has a 40 mm inlay and one failed rounding on the pull flaps. Its print files in `v5/print` are from the 50 mm inlay and do not match the file any more. Do not print v5.

## v6

Sliced, not printed yet. v6 is v5 without the inlay.

### V

- The V is one piece with the rail again. No inlay, no channel, no locking pin.
- It is 50 mm deep and 30 mm wide at the top. That is the angle of v3 (12 mm wide at 20 mm depth).
- The V cannot go lower, because the two steel pins cross 4 mm under its tip.
- So its walls stand 24 mm above the rail top (`inlay_up`). The walls are as wide as the rail, 34 mm. They are 2 mm thick at the top edge.
- The rail with walls is 62 mm tall.
- `v_depth`, `v_width` and `inlay_up` drive V, walls, sled height and pusher. Keep `inlay_up = v_depth - 26 mm`.

### Sled

- Its top plate bridges over the V walls, 24.4 mm above the rail top.
- The pusher is V-shaped again and fits the V with 0.5 mm clearance per side.
- Pull flaps: 20 mm behind the sled, 6 mm thick, 25 mm tall, each on a 6 mm arm with a rib. A finger has 27.5 mm between flap and band holder.
- The flaps end 15 mm below the rail top. Lower flaps hit the trigger when the sled passes it.
- Rounded: flap corners 6 mm, top plate edges 2.5 mm, arm ends 3 mm, flap front edges 1.5 mm.

### Unchanged from v5

- Rail 34 mm wide, release mechanism, grip, front band holders like the ones on the sled.

### Hand cover as its own part

- The grip is two parts again: the grip with the trigger guard, and the flat hand cover (`hand_cover`). The split was first made on branch `launcher-v4-split-grip` and was missing here, because v6 grew from the other v4.
- Order under the rail: rail, hand cover, grip.
- The two wings are joined by a 2 mm web (`cover_web`). It lies in a 2 mm step in the top of the grip, from x 24 to 74.
- The two rear grip screws go through the grip flange and the web into the rail and clamp both.
- The flange behind the handle is 2 mm deeper, so it keeps 4 mm under the web. **The two rear grip screws are M3 x 12 countersunk now.**
- The wings have 0.2 mm play (`cover_clr`) to the sides of the grip.
- The grip prints on its side: its layers run along the handle, which is stronger. The hand cover prints flat, rail side down, without supports.
- Checked: grip and hand cover overlap nothing, also with the trigger pulled.

### Smooth edges

- V wall tops: outer edge 1.2 mm round, inner edge 0.6 mm round.
- Catch: the corner where the sear ramp starts has a 1.5 mm round. The sled foot has a 1.2 mm round on the edge that meets the ramp and 0.5 mm on its long inner edges. The flat catch faces are untouched, so the hold is the same.
- Sled: front edges of the legs 1.5 mm round.
- Not done: the V mouth at the front. The app cannot build that round next to the wall top rounds.

### Engraving

- Both V walls carry a strip of 12 alien glyphs on the outside. The glyphs are the user's picture, `tools/alien_glyphs.jpg`.
- The strip is 225 mm long and 24 mm tall, from x 50 to 275, and 0.6 mm deep. It reads left to right on both walls.
- `tools/trace_glyphs.py` traces the picture into outlines. `tools/alien_engraving.py` turns the outlines into steps for the app.
- Tried and removed before: a shark mouth, and a self-made glyph row with an alien head.

### Steel pins

- Both pivots use 4 mm steel pins (`pin_d`), assumed 40 mm long (`pin_len`). The user has 3 mm and 4 mm pins; 4 mm is about three times stiffer.
- The rail holes are exactly 4.0 mm, so the pins are pressed in. Nothing else holds a pin sideways, and its end sits 0.6 mm beside the path of the sled hook.
- The bores in the sears and the trigger are 4.3 mm, so they turn freely.
- A pin longer than 40.8 mm blocks the sled.

### Checks done in the model

- Rounded catch: no overlaps in 7 states of trigger and sled. With the sled pushed 2 mm forward each tooth still blocks its foot (18.0 mm3 overlap, 18.2 before the rounds).
- 4 mm pins: no overlaps in 7 states of trigger and sled, and each tooth still blocks its foot.
- 40 mm stage: no two bodies overlap in the locked state and in 18 more states of trigger and sled. With the sled pushed 2 mm forward each tooth blocks its foot.
- 50 mm stage: the sled overlaps nothing at 0, 60, 130 and 172 mm travel. The mechanism did not change between the stages.

### Print files

Plan: `v6/print/print_ready/plates.json`. Ironing is on. Three files instead of four.

| File in `v6/print/sliced` | Colour | Parts | Time | Plastic |
|---|---|---|---|---|
| `black_1_rail.gcode.3mf` | black | rail, 10 % infill | 4 h 54 min | 158 g |
| `black_2_grip_sears_links_loader_bits.gcode.3mf` | black | grip, hand cover (10 %), sear_l, sear_r, link_l, link_r (100 %), nine small loader parts | 2 h 41 min | 64 g |
| `blue_1_sled_trigger_end_cap_solid.gcode.3mf` | blue | sled, trigger, end cap, 100 % | 2 h 47 min | 83 g |

- Why not one plate: the rail fills the bed diagonal. The grip does not fit beside it once both have room for their supports. Blue needs its own file, because the print files use one filament.
- The second file mixes solid and light parts. Make it with `bash tools/slice_mixed_plate.sh v6/print/print_ready/plates.json black_2_grip_sears_links_loader_bits sear_l sear_r link_l link_r`. The plain `slice.sh` would print the sears and links with 10 % infill.
- The nine loader parts (`print_ready/loader/`) are copies from `nerfmagazinloader/v3/print/print_ready`: lever_pivot_pin, lever_link_pin, follower_bead, flap_bump_0_27, flap_bump_0_45, and since 17:40 on 2026-12-23, added by the loader session, driver_journal, journal_bearing, tongue_lever, centre_post_bushing (these four solid). Which parts are solid is listed under `solid_parts` in the plan.
- Added on 2026-12-23, also copies from the loader and printed solid: driver_journal, journal_bearing, tongue_lever, centre_post_bushing. The slice command then also names these four as solid parts. The lever has the follower built in, so `follower_bead` is a spare now.
- Check result: all three files `ok`. The model check lists the five loader parts as faults, because they are not bodies of the launcher model. They are byte-identical to the loader's files.
- On the USB stick since 2026-12-23 as `launcher_v6_<name>.gcode.3mf`.

### Simulation of the final model

- Locked: no two of the 11 bodies overlap.
- Sled pushed 2 mm forward: each tooth blocks its foot.
- Trigger pulled 4 and 8 degrees: the sled is still held. At 12.5 degrees it is free.
- Shot with the trigger at its stop, 11 sled positions from 0 to 172 mm: no overlaps.
- Return with the trigger released, 172 to 36 mm: no overlaps.
- Not simulated: the snap of the foot under the sear in the last 36 mm.

### Still to do

- The 4 mm pins are 40 mm long (confirmed by the user on 2026-12-25). `pin_len` is right.
- Look at the supports in the preview, above all in the sled grooves and in the front band holders.
- Grip details, flat tooth face and trigger blade edges are still as noted under v4.

## v7 — U channel as a slide-in inlay

File: `v7/cad/paper_plane_launcher_v7.sc`. v6 stays untouched in `v6/cad/paper_plane_launcher_v6.sc`.

- The V in the rail is gone. The rail has a pocket, open at the front.
- `inlay`: a 300 mm bar that slides into the pocket from the front. The end cap stops it at the rear.
- Channel in the inlay: flat floor 8 mm (`u_bottom`), 14 mm at the top (`u_top`), 50 mm deep. The channel sketch `V7_ChannelSketch` uses plain numbers.
- The pocket is stepped: 28 mm wide above z -7, 22 mm wide below. Reason: the rail has 3 mm deep sled grooves on the outside at z -15 to -10. A straight 28 mm pocket would cut into them.
- Frame wall beside the upper inlay: 3 mm (`frame_wall`). Play per side: 0.25 mm (`inlay_clr`).
- A 1 mm tongue on each side of the inlay, at z -24 to -20, runs in a groove of the rail. It keeps the inlay from lifting.
- `front_plate`: 5 mm, closes the pocket, window 23 mm wide for the plane. Two M3 screws at y ±8, z -33 into ruthex M3 inserts. Insert holes in the rail: 4.0 mm wide, 7.5 mm deep.
- Sled: the V pusher is replaced by a flat blade, 5 mm wide (`V7_Pusher`). It fits every inlay with a floor of 6 mm or more.
- Suppressed, not deleted: `V6_VCut`, `V6_WallTopInnerRound`, `V6_Pusher`.
- Checked: inlay, front plate, sled and rail overlap nothing at rest. Sled overlaps nothing at travel 90 and 172 mm.

### Frame floor 8 mm

- The underside of the rail is 2 mm higher (`floor_lift`, cut `V7_FloorThinner`). The floor under the inlay is 8 mm: 2 mm above the 4 mm pins, 2 mm below.
- Grip and hand cover are moved up 2 mm (`V7_GripUp`). Finger room in the trigger guard is 38 mm, was 40 mm.
- The hand cover has two 1.5 mm deep pockets under the sears (`V7_SearReliefL/R`). It is 2.5 mm thick there.
- The nut slots of the two rear grip screws are 2 mm higher.
- **Screws changed, measured on 2026-12-25:** the two rear grip screws are M3 x 10 countersunk (M3 x 12 is 1 mm too long and hits solid plastic). The guard screw is M3 x 6 countersunk (M3 x 8 is 2 mm too long).
- The guard foot is 3 mm thick, was 4 mm. The wall between its pocket and its nut slot is 1.3 mm, was 2.3 mm.
- The two round pegs for the trigger band are flat tabs now, flush with the underside of the rail (`V7_TrigBandTab...`). Pegs 2 mm higher made the sled foot hit them at 110 mm travel, and a rib under the rail kept it from lying flat on the bed.
- The nut slots of the end cap are open at the bottom now.
- Front plate screws sit at z -32.
- Checked, 0 overlaps of all 14 bodies: locked, trigger at 12.5 deg, trigger at 18.5 deg with sled at 60 mm, sled at 172 mm.

### Stronger sled

- Both flap arms are raised to the top of the sled (`V7_ArmRiserL/R`).
- A 4 mm bridge over the rail joins the two arms behind the sled plate (`V7_RearBridge`). The flaps no longer hang on one arm each.
- The pull flaps are taller: 43 mm, was 25 mm (`V7_FlapTallL/R`).
- The diagonal gussets behind the flaps run over the full 43 mm now (`V5_FlapRibL`, mirrored). Each is a triangle 9 mm deep and 17 mm wide.
- The sled prints top side down, so the bridge lies on the bed and all joints are inside the layers.
- Checked: sled overlaps nothing at rest and at 172 mm.

### Stronger catch

- The catch of the sled (leg, foot and bridge on each side) is 18 mm long, was 6 mm (`catch_back` 12 mm, features `V7_Catch...`). The catch face at the front did not move.
- Lock proof: with the trigger at rest and the sled pushed 2 mm, each sear holds the foot with 18.0 mm3 overlap, as in v6.
- Sweep with the trigger pulled (18.5 deg): sled at 6, 14, 26, 36, 45, 60, 75, 90, 100, 105, 110, 115, 120, 130, 140, 150, 160, 172 mm, 0 overlaps each. All 14 bodies at rest: 0 overlaps.
- The way back is simulated below, under "Full simulation of the final model".

### Rubber mounts and release, stronger

- Rubber pegs on sled and rail front: 5 mm deep along the pull, was 4 mm (`V7_SledPegDeeper...`, `V7_FrontPegDeeper...`). Added on the side the rubber does not touch.
- Catch leg: 6 mm thick below z -11.5, was 3 mm (`V7_CatchThick...`).
- Checked after this: all 14 bodies at rest, and the sled at 20, 60, 90, 102, 110, 140, 172 mm with the trigger pulled: 0 overlaps. Lock proof at 2 mm: 18.0 mm3 per side.

### Print files (`v7/print/sliced`, plan `v7/print/print_ready/plates.json`)

| File | Colour | Parts |
|---|---|---|
| `fit_test/sliced/fit_test_rail_inlay_40mm` | black | 40 mm of rail and inlay, to try the sliding fit. Print this first. |
| `black_1_rail` | black | rail |
| `black_2_grip_release_loader` | black | grip, hand cover, sears and links, eight loader parts |
| `blue_1_inlay_sled_trigger_plates` | blue | inlay, sled, trigger, end cap, front plate |

- Slice with `bash tools/slice_strong_plate.sh v7/print/print_ready/plates.json <file>`.
- `part_strength` in the plan: `solid` is 100 % and 3 walls, `strong` is 15 % gyroid and 4 walls (sled). Everything else is 10 % and 2 walls.
- `solid_zones` in the plan: boxes in model coordinates that print solid. Sled: catch and rubber mounts. Rail: front rubber mounts, both steel pins, grip and guard screws, thread inserts.
- A zone changes only the infill. With another wall count the slicer closes the walls at the edge of the zone and cuts the part in two there.
- The loader parts are the content of the loader's print file `pins_bump_and_fixes`. `follower_bead` is gone, it is one piece with `tongue_lever` now.

### Full simulation of the final model

- The longer catch had buried the rounded edge that lifts the sears. It is back at the new rear end of the foot (`V7_FootLeadInRound`, 1.2 mm).
- At rest: all 14 bodies, 0 overlaps.
- Lock: trigger 0 deg, sled pushed 2 mm: 18.0 mm3 per side. Trigger 4 deg and 8 deg, sled pushed 6 mm: still blocked (34.6 and 14.2 mm3 per side).
- At 4 and 8 deg with the sled at rest the sear tooth brushes the foot by at most 0.09 mm (0.01 mm3) while it swings.
- Release at 12.5 deg: free. Shot at 18.5 deg, 20 sled positions from 0 to 172 mm: 0 overlaps.
- Way back with the trigger at rest, 9 positions from 172 to 45 mm: 0 overlaps.
- Snap-in (`v7/sim/simulate_snap_in.py`): the foot meets the sears at 28 mm, lifts them to 12 deg at 16 mm, and they fall back to 0 when the sled is home. The stop is at 18.5 deg.
- Not covered: forces, bending, friction, rubber bands.

### Looser pusher for the magazine loader

- Print file `v7/print/loader_pusher/sliced/loader_pusher_loose`: black, 23 min, 8 g. Its own plan is in `v7/print/loader_pusher/print_ready`.
- `pusher_head` and `tongue_carrier` are 8.1 mm wide, were 8.5 mm. The head is also 0.4 mm shorter. Play in the guide is 0.55 mm per side, was 0.35 mm.
- The printed guide stays. The new parts replace the two old ones.
- Made from the loader's STL files by `tools/loosen_loader_pusher.py`. The loader model itself is not changed. The fit is not tried.

### Lips that keep the sears on their pin

- Found on 2026-12-25: the steel pin ends inside the sears, and nothing stopped them from sliding off sideways. If one comes off, the launcher can fire by itself.
- The hand cover has a lip on each side now (`V7_SearLipL/R`), 14 mm long. It stands 0.5 mm outside the sear and 1 mm below the sled foot. It prints solid.
- Because of the lips the hand cover prints with its underside on the bed. The web between the wings needs supports there.
- Checked: full collision run with the same result as before, and the new test `v7/sim/check_side_hold.py`.
- Only the print file `black_2_grip_release_loader` changed: 2 h 54, 66 g.
- v4, v5 and v6 have the same release and no lips. Do not shoot with them.

## v8 — the inlay is the outer frame

File: `v8/cad/paper_plane_launcher_v8.sc`. v7 stays untouched.

Why: the v7 fit test was too loose. The thin 3 mm rail walls stood away from the inlay, and the inlay leaned.

- Rail: the walls above z 0 are gone. The rail is 24 mm lower and has 6 mm shoulders.
- Inlay: 34 mm wide above the rail. It rests on the shoulders and is the outer frame.
- Gap between the lower inlay and the rail: 0.10 mm per side instead of 0.25 (`inlay_clr`), chosen with the fit test below.
- Channel: 5 mm at the bottom and 10 mm at the top, instead of 8 and 14. Still 50 mm deep.
- The pusher of the sled is 4 mm wide instead of 5.
- The alien pattern is on the outside of the inlay, at 90 % size.
- The hold tongues of the inlay have a 45 deg slope, and the inlay prints upside down without support. Support in the 5 mm channel could not be taken out.
- Grip, hand cover, release, trigger, end cap and front plate are the same as in v7.

Print files (`v8/print/sliced`): rail 4 h 31, 138 g. Blue plate 6 h 13, 205 g. The grip file is the v7 file, unchanged.

Fit test (`v8/print/fit_test`, 1 h 30, 41 g): one rail piece and three inlay pieces.

| Dots | Gap per side |
|---|---|
| 1 | 0.10 mm |
| 2 | 0.15 mm |
| 3 | 0.20 mm |

Result (2026-12-26): the piece with 1 dot fits best. The gap is now 0.10 mm in the model and in the blue plate.

Checked: full collision run, snap-in, sideways hold, all print files `ok`.
Bending stiffness up and down, from the cross-section: the rail alone has a third of v7. Rail and inlay together have about 80 %.

## v9 — lower walls, narrower channel

File: `v9/cad/paper_plane_launcher_v9.sc`. v8 stays untouched. The blue v8 parts were never printed.

- Walls 10 mm lower: the top is at z 14 instead of 24 (`inlay_up`).
- Channel: 40 mm deep instead of 50. 3 mm wide at the bottom and 8 mm at the top, instead of 5 and 10.
- Gap between inlay and rail: 0.10 mm per side, from the v8 fit test.
- Sled: the top plate sits 10 mm lower and keeps its thickness. The finger flaps are 10 mm shorter.
- The pusher of the sled is a wedge, 2 mm at the bottom and 6 mm at the top.
- The alien pattern is about half as big and stands twice in a row on each side.
- Rail, grip, hand cover, release, trigger and end cap are the same as in v8. A printed v8 rail fits.

Print files (`v9/print/sliced`): blue plate 5 h 36, 175 g. The two black files are the v8 files, unchanged.

## v10 — enclosing front cap, stronger trigger pins, clean groove

File: `v10/cad/paper_plane_launcher_v10.sc`. v9 stays untouched.

- Front cap (`front_plate`): it reaches 8 mm back over both sides of the inlay and 4 mm over its top edge. Its opening follows the channel, 0.5 mm wider on each side.
- The inlay has a matching step at the front, so the cap is flush. A v9 inlay does not fit the v10 cap.
- The cap still slides on from the front and is held by the same two screws. It keeps the inlay from moving up, sideways or forward.
- Rubber pins on the rail: 6 mm wide instead of 3, with a 6.5 mm high block at the root. The tip cannot get higher, the foot of the sled passes 0.4 mm above it.
- Rubber pins on the trigger: 5 mm thick instead of 3, a 7 mm head and a stronger arm.
- Inlay groove in the rail: the ceiling has a 45 deg slope. It prints clean without support. Before, 1 mm hung in the air.
- Rail, inlay, trigger and front cap are new. Sled, grip, hand cover, release and end cap are the same as in v9.

Print files (`v10/print/sliced`): rail 4 h 30, 139 g. Blue plate 5 h 44, 180 g. The grip file is unchanged since v7.

## v11 — the connection rods lock on

File: `v11/cad/paper_plane_launcher_v11.sc`. v10 stays untouched.

Why: the rods were only slipped onto their studs. The rail trapped them once everything was mounted, but they fell off during assembly.

- Every stud has two wings, every rod end has a keyhole. The rod goes on upright and is locked as soon as it swings down.
- Nothing bends, so there is no thin snap hook that can break.
- The studs are 4 mm thick instead of 5, to make room for the wings. The rod ends are 0.4 mm larger in radius.
- New parts: both sears, both rods, trigger. They only fit each other, not the ones of v10 and older. All other parts are the v10 parts.
- Assembly in pictures: `v11/pictures/rod_twist_lock_steps.png`.
- New test: `v11/sim/check_rod_lock.py`. The rod goes on, swings freely and stays locked from 0 to 18.5 deg. The v10 parts fail this test.

Print files (`v11/print/sliced`): `black_3_sears_and_rods` has only the four new black parts, 30 min, 8 g. Use it if grip, hand cover and loader parts are printed already. `black_2_grip_release_loader` has everything, 2 h 56. The rail file is the one of v10.
