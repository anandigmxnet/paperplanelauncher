# v6: simulation

The release is the one from v4, see `../../v4/sim/v4_release.html`.

## Collision checks in the CAD model (2026-12-23)

How to read it: an overlap between sear and sled at trigger 0, 4 or 8 deg is wanted.
It shows that the sear stands in the way of the sled and holds it. Every other overlap would be a collision.
The checks only look at shapes. They do not cover forces, bending, friction or rubber bands.

| Trigger | Sled travel | Parts checked | Overlaps |
|---|---|---|---|
| 0 deg | 0 mm | 11 | 0 |
| 0 deg | 2 mm | 8 | sear_l and sled 18.01 mm3; sear_r and sled 18.01 mm3 |
| 4 deg | 6 mm | 8 | sear_l and sled 33.54 mm3; sear_r and sled 33.54 mm3 |
| 8 deg | 6 mm | 8 | sear_l and sled 13.22 mm3; sear_r and sled 13.22 mm3 |
| 12.5 deg | 6 mm | 8 | 0 |
| 18.5 deg | 0 mm | 8 | 0 |
| 18.5 deg | 6 mm | 8 | 0 |
| 18.5 deg | 14 mm | 8 | 0 |
| 18.5 deg | 26 mm | 8 | 0 |
| 18.5 deg | 45 mm | 8 | 0 |
| 18.5 deg | 60 mm | 8 | 0 |
| 18.5 deg | 90 mm | 8 | 0 |
| 18.5 deg | 110 mm | 8 | 0 |
| 18.5 deg | 130 mm | 8 | 0 |
| 18.5 deg | 150 mm | 8 | 0 |
| 18.5 deg | 172 mm | 8 | 0 |
| 0 deg | 172 mm | 8 | 0 |
| 0 deg | 150 mm | 8 | 0 |
| 0 deg | 130 mm | 8 | 0 |
| 0 deg | 110 mm | 8 | 0 |
| 0 deg | 90 mm | 8 | 0 |
| 0 deg | 60 mm | 8 | 0 |
| 0 deg | 45 mm | 8 | 0 |
| 0 deg | 36 mm | 8 | 0 |
| 0 deg | 0 mm | 8 | 0 |
