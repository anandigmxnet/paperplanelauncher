# Print plan — paper plane launcher, way 3

Model: `v2/cad/paper_plane_launcher_way3.sc`. Printer: Bambu Lab X2D, bed 256 × 256 mm.

Both print files are sliced. Nothing is printed yet, so all fits are still untested.

## Sliced files

Both plates are sliced for the X2D with the stock 0.4 mm nozzle and Bambu PLA Basic.
Settings: 0.2 mm layers, 2 walls, 10 % infill. This is a prototype setting, not a final one.

| File | Parts | Time | Plastic | Supports |
|---|---|---|---|---|
| `v2/print/sliced/plate_1_rail.gcode.3mf` | rail | 1 h 53 min | 67 g | none |
| `v2/print/sliced/plate_2_parts.gcode.3mf` | grip, sled, trigger, end cap | 2 h 21 min | 45 g | tree supports from the bed |

Each file holds one plate. The printer screen offers only plate 1 of a file.

`v2/print/plates.json` is the plan: the model, the parts of each print file, its preset, and the parts that need room for supports.
The shared print-files skill (`../.claude/skills/print-files/`) packs, slices and checks the files. Both files passed its check on 2026-12-22.

- To slice again: `v2/print/slice.sh plate_1_rail` or `v2/print/slice.sh plate_2_parts`.
- To check everything against the model: `bash ../.claude/skills/print-files/scripts/check.sh v2/print/plates.json`.
- The check lists the pocket for the guard foot as a bridge the plan accepts. It has not been printed yet, so look at it after the first print.
- After a change of the rail, export it and turn it again with `tools/turn_rail_diagonal.py`, as before.

## Parts

| Part | Size on the bed (mm) | Face on the bed | Supports |
|---|---|---|---|
| rail | 300 x 54 x 30, turned 45 degrees | bottom | none |
| sled | 30 x 76 x 25 | rear face (the flaps lie flat) | under the two hook bridges and the two band cages |
| trigger | 68 x 33 x 44 | top of the pivot ears, blade points up | under the two long arms and the plate |
| grip | 94 x 80 x 69 | guard foot on the bed, handle points up | under the whole top face, guard bar and trigger stop |
| end cap | 24 x 20 x 3 | rail side down, screw recesses up | none |
| pivot pin | 3 x 26.8 | not printed, use a steel pin | - |

The guard foot sits 4 mm inside the rail, so it is flush with the rail bottom.
That is why the grip now stands on the foot (110 mm2) and its top face rests on supports.
The top of the hand cover will be a little rough. Watch the first layers of the grip.

The trigger touches the bed with only 52 mm2. Watch its first layers. If it comes loose, add a wider brim.

## Rail

- It prints in one piece. No split is needed.
- It is turned 45 degrees on the bed and needs a square of 233 mm.
- The roofs of the two grooves are sloped at 45 degrees, so they print without support.
- The two front blocks stand on the bed. The band cages on them have only 45 degree undersides, so they need no support.
- The nut slots are short bridges of 5.7 mm. They print without support.
- The pocket for the guard foot is an 11 mm bridge. It prints without support.
- The honeycomb on both sides is decoration only: 51 pockets per side, 1 mm deep.
- The sled has 0.4 mm play on each side and below. Its rear inner edges have a 0.5 mm bevel.
- The sled's tongues carry a 45 degree wedge that follows the sloped groove roofs.
- The catch faces on the two sled hooks and the two trigger teeth are turned by 10 degrees, as a mirrored pair.
  The band pull then centres the sled between the teeth. The sled locks 0.5 mm further forward than before.

## Pivot pin

- Use a 3 mm steel pin, 26.8 mm long. A printed pin wears out fast.
- The pin is a push fit in the two trigger ears (3.0 mm holes).
- The hole in the rail is 3.2 mm, so the trigger turns freely.
- To take the trigger off, push the pin out with a nail or a 2.5 mm punch.

## Screws, nuts and small parts

- 2 x M3 x 10 countersunk, for the rear of the grip. They go in from below.
- 1 x M3 x 8 countersunk, for the guard foot. A 10 mm screw is too long there.
- 2 x M3 x 10 countersunk, for the end cap. They go in from the rear.
- 5 x M3 hex nut (5.5 mm wide, 2.4 mm thick). They slide into slots in the rail.
- The screws turn into the nuts, not into plastic. So parts can be swapped many times.
- 2 x foam pad, 3 mm thick, 10 x 30 mm, self-adhesive. One on the rear face of each front block.

## Where the nuts go

- Grip: three slots in the left side of the rail, at 29, 37 and 114 mm from the rear. The one at 114 mm sits 3 mm higher than the other two.
- End cap: one slot in each side of the rail, 4 mm from the rear.
- Put the two rear grip nuts in before the trigger goes on. The trigger arms cover those slots.

## Order of assembly

1. Slide all five nuts into the rail.
2. Put the trigger under the rail and push in the pivot pin.
3. Screw on the grip.
4. Push the sled onto the rail from the rear.
5. Screw on the end cap.
6. Stick on the two pads.
7. Hook in the two trigger bands, then the two main bands.

## Main bands at the front

- Each front block carries a short bracket with a free tip. The band loops around this bracket.
- A wall stands 0.9 mm beside the tip. Below the bracket runs a sloped channel for the lower strand.
- To mount a band: stretch it along the rail and lower one strand through the 0.9 mm slit. It drops into the channel. The other strand stays on top of the bracket.
- A slack band is thicker than the slit, so it cannot leave the bracket.

## Main bands on the sled

- Each sled peg sits in a cage that is open to the front.
- Between cage and sled there is a 0.9 mm gap at the top, rear and bottom.
- To mount a band: lay it behind the cage, stretch it and pull it forward through the gap onto the peg.
- A slack band is thicker than the gap, so it stays on the peg when the sled is at the front.
- The gap is the parameter `band_gate`. Make it wider if your bands do not go in.

## Swapping one part

| Part | What to undo |
|---|---|
| sled | main bands, 2 cap screws |
| grip with hand cover | 3 grip screws |
| trigger | trigger bands, 3 grip screws, pivot pin |
| rail | everything above |

## First test print

Print only the rear 120 mm of the rail, with sled, trigger, grip, end cap and pin.
That tests the catch, the trigger bands and all fits with little material.
