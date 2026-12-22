# Versions of the paper plane launcher

Each version is its own design file. An old file is never changed again.
A new version starts as a copy of the latest file, with the next number.

| Version | Design file | Print files | What changed |
|---|---|---|---|
| v1 | `paper_plane_launcher.sc` | - | First model from the handover. |
| v2 | `paper_plane_launcher_way3.sc` | `print/stl`, `print/print_ready`, `print/sliced` | "Way 3" mechanism, hand guard, honeycomb, band cages. See `way3_print_plan.md`. |
| v3 | `paper_plane_launcher_v3.sc` | `print/v3` (rail only) | New front band holders, sharper nose, colour theme. |

## v3

Only the rail changed. Grip, sled, trigger and end cap are the same as in v2, so their v2 print files still fit.

### Front band holders

- v2 had a short nub with a loose plate beside it and a 0.9 mm gap. A slack band could leave through the gap.
- v3 has a round post on each side, standing on a ledge, with a flared cap on top.
- Ledge, post and cap form a closed U groove, 5 mm high and 2.5 mm deep. The band sits in it and cannot slide off.
- To fit the band, stretch its loop over the cap and let it drop into the groove.
- The post is vertical and the cap has a 45 degree underside, so the rail still prints without supports.
- The band now lies flat around the post. At the sled it stands upright. The quarter turn in between does no harm.

### Nose

- Each front block got a swept-back fin, 36 mm from the centre line.
- The fins have a 6 mm bevel underneath and the blocks an 8 mm rake on top.
- The fin tips are rounded with 1.5 mm, because children use the launcher.
- The rail is now 72 mm wide at the nose. Turned 45 degrees it needs a square of 239 mm on the bed (v2: 233 mm).

### Colours

| Part | Colour | Filament |
|---|---|---|
| rail, grip | black | PLA black |
| sled, trigger, end cap | blue | PLA blue |
| pivot pin | steel grey | not printed, 3 mm steel pin |

White is not used yet. It would suit the end cap or the sled if a third colour is wanted.

### New parameters

| Name | Value | Meaning |
|---|---|---|
| `horn_x` | 289 mm | Post position along the rail |
| `horn_y` | 28 mm | Post distance from the centre line |
| `horn_r` | 3 mm | Post radius |
| `horn_flange` | 2.5 mm | How far the cap overhangs the post |
| `horn_groove` | 5 mm | Height of the U groove, centred on `band_z` |
| `fin_tip_y` | 36 mm | Half span of the fins |
| `fin_top` | `band_z + horn_groove/2` | Depth of the ledge below the rail top |

### Still to do

- Slice `print/v3/print_ready/rail.stl`. It is exported and turned, but not sliced.
- Print it and test how the band holds.
