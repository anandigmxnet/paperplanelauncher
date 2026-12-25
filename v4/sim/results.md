# v4: simulation

- `v4_release.html`: the new release with sears and links, moving. Open it in a browser. v5, v6 and v7 use the same mechanism.
- `check_v4_release.js`: tests the page without a browser. Run `node check_v4_release.js v4_release.html`.

## Collision checks in the CAD model (2026-12-23)

How to read it: an overlap between sear and sled at trigger 0, 4 or 8 deg is wanted.
It shows that the sear stands in the way of the sled and holds it. Every other overlap would be a collision.
The checks only look at shapes. They do not cover forces, bending, friction or rubber bands.

| Trigger | Sled travel | Parts checked | Overlaps |
|---|---|---|---|
| 0 deg | 0 mm | 11 | 0 |
| 18.5 deg | 0 mm | 3 | 0 |
| 18.5 deg | 12 mm | 3 | 0 |
| 18.5 deg | 26 mm | 3 | 0 |
| 18.5 deg | 92 mm | 3 | 0 |
| 0 deg | 92 mm | 3 | 0 |
| 0 deg | 60 mm | 3 | 0 |
| 12.5 deg | 6 mm | 3 | 0 |
| 0 deg | 2 mm | 2 | 0 |
| 0 deg | 3 mm | 1 | 0 |
