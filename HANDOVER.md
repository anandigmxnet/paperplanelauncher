# Handover: paper plane launcher

State: 2026-12-25. Current version: **v11**. It is designed, simulated and sliced.
From v7 only the fit test is printed. It was too loose, so v8 makes the inlay the outer frame.
This document describes v7. What v8 to v11 change is in `VERSIONS.md`. The CAD file and all print files come from `v11`.

## What it is

- A 3D-printed pistol that shoots folded paper planes with rubber bands.
- The plane sits in a U-shaped channel, 50 mm deep.
- You pull the sled back at its two flaps until it locks. The trigger lets it go.

## Folders

| Folder | Content |
|---|---|
| `v1` to `v11` | One folder per version. Old versions are never changed. |
| `sticks` | The two USB sticks A and B: what is on them (`STICKS.md`) and the script that updates them. |
| `vN/cad` | The complete CAD file of the version. `.sc` is for SolidCraft, `.step` (v7) for any other CAD program. |
| `vN/pictures` | Pictures of the version |
| `vN/sim` | Simulations and their results. Start with `results.md`. |
| `vN/print` | `stl`: parts. `print_ready`: parts on their print face, with the plan `plates.json`. `sliced`: files for the printer. |
| `tools` | Scripts used by more than one version |
| `walls_infill_picture` | Picture page that explains walls, infill and modifiers |
| `VERSIONS.md` | What changed in each version, and why |

- v1 has no print files. The plan of v2 is `v2/way3_print_plan.md`.
- A new version is a copy of the latest folder with the next number.

## CAD files of v7

| File | Use |
|---|---|
| `v7/cad/paper_plane_launcher_v7.sc` | The original with all steps and parameters. Change things here. |
| `v7/cad/paper_plane_launcher_v7.step` | For any other CAD program (Fusion, FreeCAD, Onshape). Exact shapes, no history. |

- The STEP file holds all 14 parts with their names, in assembled position.
- It was read back with a second CAD kernel: 14 valid solids, same total volume.
- Export the STEP file again after each change of the `.sc` file.

## Parts

| Part | Colour | Print |
|---|---|---|
| `rail` | black | light, solid at the rubber mounts, pins and screws |
| `grip`, `hand_cover` | black | light |
| `sear_l`, `sear_r`, `link_l`, `link_r` | black | solid |
| `inlay` | blue | light |
| `sled` | blue | 4 walls and light infill, solid at the catch and the rubber mounts |
| `trigger`, `end_cap`, `front_plate` | blue | solid |
| `sear_pin`, `pivot_pin` | steel | bought |

## To buy or have ready

Screw lengths are measured in the v7 model. They differ from older versions.

| Number | Part | Where |
|---|---|---|
| 2 | Steel pin, 4 mm thick, 40 mm long (at most 40.8 mm) | sears, trigger |
| 2 | M3 x 10 countersunk | rear of the grip. **Not M3 x 12**, that is 1 mm too long. |
| 1 | M3 x 6 countersunk | trigger guard. **Not M3 x 8**, that is 2 mm too long. |
| 2 | M3 x 8 countersunk | end cap. M3 x 10 only just fits. |
| 2 | M3 x 10 cylinder head | front plate |
| 5 | M3 hex nut, 2.4 mm thick | slots in the rail |
| 2 | ruthex M3 thread insert | front of the rail, holes 4.0 mm wide and 7.5 mm deep |
| - | Rubber bands: main bands, and small ones for the trigger | |

## How the release works

1. The rubber bands pull the sled forward. On each side a foot of the sled leans on a sear.
2. Each sear turns on the rear steel pin, 20 mm in front of the contact. So the pull goes into the pin and not into the trigger.
3. The trigger pulls both sears with two links. At 12.5 degrees the sled is free. The stop is at 18.5 degrees.
4. When you pull the sled back, its feet lift the sears to 12 degrees. They snap in behind the feet.
5. Small rubber bands pull the trigger back.
6. The sears sit on the open ends of their steel pin. A lip on each side of the hand cover keeps them there. **Never shoot without the hand cover.**

## Assembly

This order is read from the model. Nobody has built v7 yet.

1. Melt the two thread inserts into the front of the rail.
2. Push the five nuts into their slots in the rail. The sears cover two of them later.
3. Lock the links onto the studs of trigger and sears: push them on upright, then swing them down (`v11/pictures/rod_twist_lock_steps.png`). Hold them at the rail and press in the two steel pins.
4. Screw on hand cover and grip. The two lips of the hand cover stand outside the sears. Check that both sears still turn freely.
5. Push the sled onto the rail from the rear. Screw on the end cap.
6. Slide the inlay in from the front. Screw on the front plate.
7. Hook in the trigger bands, then the main bands.

To change the inlay, take off the front plate only.

## Printing

Printer: Bambu Lab X2D, one colour per file. The files are in `v7/print`.

| Order | File | Colour | Time | Plastic |
|---|---|---|---|---|
| 1 | `fit_test/sliced/fit_test_rail_inlay_40mm` | black | 1 h 15 | 33 g |
| 2 | `sliced/black_1_rail` | black | 6 h 03 | 183 g |
| 3 | `sliced/black_2_grip_release_loader` | black | 2 h 54 | 66 g |
| 4 | `sliced/blue_1_inlay_sled_trigger_plates` | blue | 6 h 21 | 203 g |
| - | `loader_pusher/sliced/loader_pusher_loose` | black | 0 h 23 | 8 g |

- Print the fit test first. Go on only if the inlay slides in by hand.
- File 3 also holds eight parts of the magazine loader. The last file is only for the magazine loader.
- Slice one file again: `bash tools/slice_strong_plate.sh v7/print/print_ready/plates.json <file>`.
- Check before printing: `check.sh` of the shared `print-files` skill. Only a file with `ok` goes to the printer.
- The model check of the skill reports the eight loader parts as faults. That is expected, they are not in the launcher model.

## Main parameters in the `.sc` file

| Name | Value | Meaning |
|---|---|---|
| `u_bottom`, `u_top` | 8, 14 mm | Notes for the channel width. The sketch `V7_ChannelSketch` has its own plain numbers, so change it there too. |
| `inlay_clr` | 0.25 mm | Play per side between inlay and rail |
| `frame_wall` | 3 mm | Rail wall beside the inlay |
| `pin_d`, `pin_len` | 4, 40 mm | Steel pins |
| `catch_back` | 12 mm | Extra length of the sled catch |
| `band_gate` | 0.9 mm | Gap where the rubber band slips into its holder |
| `sled_travel` | 0 mm | For tests: 0 is locked, 172 is the front stop |
| `trig_angle` | 0 deg | For tests: 12.5 is free, 18.5 is the stop |

Set `sled_travel` and `trig_angle` back to 0 before you save or export.

Coordinates: X runs along the rail (0 rear, 300 front), Y across, Z up. The top of the rail body is Z = 0.

## What is checked

- Collisions in 38 positions of trigger and sled: only the wanted hold between sears and sled. See `v7/sim/results.md`.
- Snap-in of the sears when the sled is pulled back.
- Sideways hold: sears and trigger cannot slip off their pins (`v7/sim/check_side_hold.py`).
- All five print files pass the print check.

## Open points

- **Only the fit tests of v7 and v8 are confirmed as printed.** The gap of 0.10 mm is tested on 25 mm, not on the full 300 mm. All fits are untested, above all the inlay and the pressed-in pins.
- **Strength is not calculated.** The simulation only looks at shapes. Shoot with one rubber band before you use two.
- The wall in the foot of the trigger guard is only 1.3 mm thick. Look there first for cracks.
- The supports were never looked at in Bambu Studio. Check that none sit in the sled grooves.
- Wear safety glasses, and never aim at people.
