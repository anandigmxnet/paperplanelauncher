# v5: simulation

The release is the one from v4, see `../../v4/sim/v4_release.html`.

## Collision checks in the CAD model (2026-12-23)

How to read it: an overlap between sear and sled at trigger 0, 4 or 8 deg is wanted.
It shows that the sear stands in the way of the sled and holds it. Every other overlap would be a collision.
The checks only look at shapes. They do not cover forces, bending, friction or rubber bands.

| Trigger | Sled travel | Parts checked | Overlaps |
|---|---|---|---|
| 0 deg | 0 mm | 6 | 0 |
| 0 deg | 2 mm | 6 | sear_l and sled 18.22 mm3; sear_r and sled 18.22 mm3 |
| 18.5 deg | 0 mm | 6 | 0 |
| 18.5 deg | 6 mm | 6 | 0 |
| 18.5 deg | 14 mm | 6 | 0 |
| 18.5 deg | 26 mm | 6 | 0 |
| 18.5 deg | 60 mm | 6 | 0 |
| 18.5 deg | 90 mm | 6 | 0 |
| 18.5 deg | 98 mm | 6 | 0 |
| 18.5 deg | 172 mm | 6 | 0 |
| 12.5 deg | 6 mm | 6 | 0 |
| 0 deg | 60 mm | 6 | 0 |
| 0 deg | 90 mm | 6 | 0 |
| 0 deg | 98 mm | 6 | 0 |
| 0 deg | 172 mm | 6 | 0 |
| 0 deg | 0 mm | 6 | 0 |

This run is from the stage with the 40 mm inlay. Later in v5 the taller pull flaps hit the trigger at 130 mm travel (8.21 mm3). They were made lower, and the check at 130 mm was 0 again.
