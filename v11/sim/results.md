# v11: simulation

| File | What it is |
|---|---|
| `make_collision_sweep.py`, `collision_sweep.json` | The full collision run as steps for SolidCraft. Run them with `batch` and the path of the JSON file, with v11 open. |
| `simulate_snap_in.py` | Pulls the sled back and searches how far its foot turns the sears. |
| `snap_in_result.txt` | Its result. |
| `check_side_hold.py` | Pushes sears and trigger sideways, to see if they can slip off their pin. |
| `side_hold_result.txt` | Its result. |
| `check_rod_lock.py` | Puts the rod on, swings it and tries to pull it off. |
| `rod_lock_result.txt` | Its result. |

Run the snap-in from the project folder:

`uv run -q --with trimesh --with manifold3d --with numpy --with scipy python v11/sim/simulate_snap_in.py v11/print/stl`

## Full collision run (2026-12-26)

Run on v11 (2026-12-26). The results are the same as in v7 to v10.

How to read it: an overlap between sear and sled at trigger 0, 4 or 8 deg is wanted.
It shows that the sear stands in the way of the sled and holds it. Every other overlap would be a collision.
The checks only look at shapes. They do not cover forces, bending, friction or rubber bands.

| Trigger | Sled travel | Parts checked | Overlaps |
|---|---|---|---|
| 0 deg | 0 mm | 14 | 0 |
| 0 deg | 2 mm | 6 | sear_l and sled 18.01 mm3; sear_r and sled 18.01 mm3 |
| 4 deg | 0 mm | 6 | sear_l and sled 0.01 mm3; sear_r and sled 0.01 mm3 |
| 4 deg | 6 mm | 6 | sear_l and sled 34.63 mm3; sear_r and sled 34.63 mm3 |
| 8 deg | 0 mm | 6 | sear_l and sled 0.00 mm3; sear_r and sled 0.00 mm3 |
| 8 deg | 6 mm | 6 | sear_l and sled 14.23 mm3; sear_r and sled 14.23 mm3 |
| 12.5 deg | 0 mm | 6 | 0 |
| 12.5 deg | 6 mm | 6 | 0 |
| 18.5 deg | 0 mm | 6 | 0 |
| 18.5 deg | 6 mm | 6 | 0 |
| 18.5 deg | 14 mm | 6 | 0 |
| 18.5 deg | 20 mm | 6 | 0 |
| 18.5 deg | 26 mm | 6 | 0 |
| 18.5 deg | 36 mm | 6 | 0 |
| 18.5 deg | 45 mm | 6 | 0 |
| 18.5 deg | 60 mm | 6 | 0 |
| 18.5 deg | 75 mm | 6 | 0 |
| 18.5 deg | 90 mm | 6 | 0 |
| 18.5 deg | 96 mm | 6 | 0 |
| 18.5 deg | 102 mm | 6 | 0 |
| 18.5 deg | 108 mm | 6 | 0 |
| 18.5 deg | 114 mm | 6 | 0 |
| 18.5 deg | 120 mm | 6 | 0 |
| 18.5 deg | 130 mm | 6 | 0 |
| 18.5 deg | 140 mm | 6 | 0 |
| 18.5 deg | 150 mm | 6 | 0 |
| 18.5 deg | 160 mm | 6 | 0 |
| 18.5 deg | 172 mm | 6 | 0 |
| 0 deg | 172 mm | 6 | 0 |
| 0 deg | 150 mm | 6 | 0 |
| 0 deg | 130 mm | 6 | 0 |
| 0 deg | 110 mm | 6 | 0 |
| 0 deg | 90 mm | 6 | 0 |
| 0 deg | 75 mm | 6 | 0 |
| 0 deg | 60 mm | 6 | 0 |
| 0 deg | 50 mm | 6 | 0 |
| 0 deg | 45 mm | 6 | 0 |
| 0 deg | 0 mm | 14 | 0 |

At 4 and 8 deg with the sled at 0 mm the sear tooth brushes the foot by at most 0.09 mm while it swings.

## Snap-in (2026-12-26)

The foot meets the sears at 28 mm and lifts them to 12 deg at 16 mm. They fall back to 0 when the sled is home. The stop is at 18.5 deg.

## Sideways hold (2026-12-26)

Before: nothing stopped the two sears from sliding off the steel pin. The collision run cannot see that, because it only turns the parts.
Now a lip on the hand cover stops each sear after 0.5 mm. 2.1 mm stay on the pin. The trigger stops at the rail after 0.4 mm.
The full collision run was repeated with the lips: all 38 checks give the same result as in the table above.
