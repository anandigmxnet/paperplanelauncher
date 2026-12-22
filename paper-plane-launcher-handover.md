# Handover: 3D-printable paper plane launcher

This file hands a design conversation over to Claude Code (CLI). The design was worked out in chat with sketches only. Nothing has been modelled yet. Your job is to turn it into parametric CAD and printable files.

## Goal

A handheld, pistol-style launcher for folded paper planes, 3D printed, for children (roughly 6 to 10 years, age not confirmed). The plane sits in a V-shaped rail. A rubber band pulls a sled that pushes the plane. A trigger releases the sled.

## Status

- Concept and mechanism: agreed with the user.
- Dimensions: partly given by the user, partly estimated by the assistant (marked below).
- CAD: not started.
- Two geometry problems were found while writing this file and are resolved here on paper only (see "Changes made in this handover"). Check them in CAD before anything else.

## Requirements from the user (fixed)

1. The plane sits in a V-shaped rail.
2. A grip with a trigger. Pressing the trigger releases the sled, and the rubber band propels the plane.
3. The sled has a handle so it is easy to pull back.
4. The sled runs in a groove.
5. The trigger has its own small rubber band that keeps it up and locked. It sits close to the trigger and hooks upward onto the V rail.
6. The sled's cocked position is far back, behind the grip, and the release must still work.
7. Overall length about 30 cm.
8. Notches on both sides of the V rail (interpreted as hooks for the main band, not confirmed).
9. The rail is narrow and the V is 2 cm deep.
10. Sized for children's hands: trigger close to the grip, narrow grip.
11. It will be 3D printed.

## Coordinate system

- X: along the rail, 0 at the rear end, 300 at the front tip. The plane flies toward +X.
- Z: vertical, 0 at the top of the rail, negative downward.
- Y: across the rail, 0 on the centre line.

## Dimensions

| Item | Value | Source |
|---|---|---|
| Overall rail length | 300 mm | user |
| V depth | 20 mm | user |
| V width at top | 12 mm | assistant estimate ("narrow") |
| Rail outer width | 20 mm | assistant estimate |
| Rail outer height | 30 mm | assistant estimate |
| Sled guide grooves | one per side, 3 mm deep, 5 mm tall, Z = -10 to -15 | assistant, enlarged in this handover |
| Guide groove extent | X = 0 (open at rear) to about 280 | assistant |
| Main band notches | X = 285, one per side, cut down from the top edge | assistant |
| Sled body, cocked | X = 5 to 30 | assistant |
| Grip top joins rail | X = 55 to 79 (24 mm deep) | assistant, kid sizing |
| Grip height | 65 mm, slanted backwards about 10 to 15 degrees | assistant |
| Grip thickness (Y) | 16 mm | assistant |
| Trigger pivot | X = 84, Z = -24 | assistant, Z changed in this handover |
| Trigger blade | hangs below the rail at about X = 96 to 102 | assistant |
| Gap grip front to blade | about 20 mm | assistant |
| Reach, grip back to blade front | about 50 mm | assistant |
| Catch face (holds the hook) | X = 108 | assistant |
| Sliding clearance | 0.3 mm per side | assistant |

The user asked for a kid-sized grip but gave no numbers. All hand dimensions are estimates. Keep them as named parameters.

## Parts

### 1. Rail with grip (one body, possibly split for printing)

- Straight bar, 300 x 20 x 30 mm, with a V cut from the top: 12 mm wide at Z = 0, apex at Z = -20.
- The plane's keel hangs in the V. The wings rest on the two top edges.
- Upper side zone (Z = 0 to -15): reserved for the sled. One guide groove per side.
- Lower side zone (Z = -15 to -30): reserved for the trigger lever and the hook. The sled never enters it.
- Two band notches near the front tip. One main band loops through both and runs down both sides to the sled, so the pull is centred.
- Grip under the rail at X = 55 to 79. Edges rounded 2 to 3 mm.
- A peg on each side for the trigger band, in the lower zone at about X = 96, Z = -27.
- The rear 55 mm of the rail overhangs behind the grip. This overhang is what gives the long draw.

### 2. Sled with latch bar and pull tabs (one body)

- Saddle shape: sits over the rail, fills the V behind the plane's tail, and has a leg down each side with a tongue in the guide groove. The tongues stop it lifting off.
- Pull tabs stick out sideways on both sides, large enough for a child to pinch.
- Pegs or hooks for the main band, one per side.
- Latch bar: a thin bar on each side, running forward from the sled inside the guide groove to about X = 102, ending in a hook. When cocked, the bar is in compression between the sled and the catch. The groove stops it buckling.
- Hook: at the front of each latch bar, a lug that reaches down the outside of the rail into the lower zone, to pivot height (Z = -24). Its front face at X = 108 is what the catch holds.

### 3. Trigger lever (one body, fork shaped)

- Two side plates straddling the rail in the lower zone, joined under the rail by the arm and the finger blade.
- Pivot at the rear of the lever (X = 84). Arm runs forward under the rail. A catch tooth rises at the front end (X = 108 to 113) on each side, in front of the hooks. The blade hangs down from the arm between pivot and catch.
- A peg on the blade for the trigger band.
- Stop: the arm rests against the underside of the rail when locked.
- A ramp on the rear face of each catch tooth, so the returning hook pushes the tooth down and it re-latches by itself.

### 4. Pivot pin

- Through the rail at X = 84, Z = -24. This is below the V floor (Z = -20), so a through pin does not cross the V. A printed pin, a 3 mm screw or a piece of filament all work.

### 5. Rear end cap or pin

- Closes the open rear of the guide grooves after the sled is slid on from behind.

### 6. Rubber bands (bought, not printed)

- Main band: one ordinary office band to start. Children must be able to cock it.
- Trigger band: one small weak band per side, or one side only if that is enough.

## How the mechanism works

1. Pull the sled back by its tabs. The hooks ride over the ramps on the catch teeth, push them down, and the teeth snap up in front of the hooks.
2. Put the plane's keel in the V with its tail against the sled.
3. Press the trigger blade toward the grip. The lever rotates, the front end with the catch teeth drops, the hooks are free, and the main band pulls sled and plane forward.
4. The sled stops when the hooks reach the end of the guide path near the front. The plane flies on.
5. Release the trigger. The trigger band pulls the lever back up against the rail.

## Rules the geometry must obey

These were learned the hard way in the chat. Do not break them.

- **Catch in front of the pivot.** The first sketch had the catch behind the pivot, and pressing the trigger pushed the catch into the sled instead of away from it. With the blade below the pivot and pulled rearward, only a point in front of the pivot moves down.
- **Catch contact at pivot height.** The main band's force on the catch must point through the pivot axis, so the band cannot fire the launcher by itself and the trigger pull stays light. If the contact is above the pivot, the load tries to open the catch.
- **The trigger band pulls the catch up.** It runs from the blade (in front of and below the pivot) up to a peg on the rail.
- **Nothing may cross the top of the V.** The sled and the plane travel there.
- **The sled must pass the trigger.** Sled legs live in the upper side zone, the lever and hooks in the lower side zone.

## Changes made in this handover (not yet shown to the user in a drawing)

While writing this file, two conflicts in the last sketches became clear:

1. **Sled versus trigger pivot.** In the sketches the pivot sat at guide-groove height. A pin there would cross the V, and the lever plates would block the sled legs as the sled travels forward. Fix used here: pivot, catch and hook contact all moved down to Z = -24 in the lower side zone, and the hook became a lug reaching down from the latch bar.
2. **Latch bar size.** The chat suggested a bar of about 3 x 5 mm, but the groove was drawn 2 mm deep and 3 mm tall. Fix used here: groove enlarged to 3 mm deep and 5 mm tall. At that height the rail wall is still about 4 mm thick behind the groove.

Verify both in CAD with the sled at several positions along its travel, and the lever both locked and pressed.

## Open questions for the user

- Printer bed size. A 300 mm rail will not fit most beds in one piece.
- Plane type and size (A4 dart assumed).
- Age of the children.
- Notches: band hooks at the front (assumed), or several notches in a row for adjustable tension?
- Is 12 mm V width right? 14 to 15 mm is more forgiving for planes with fat keels.

## Things to tune

- **Sled stroke.** The hooks lead the sled body by about 78 mm, so the sled body stops near X = 200. Choose the main band so it is nearly slack there.
- **Lever drop.** The catch teeth must drop fully below the hook lugs within a comfortable trigger travel. Check the rotation angle and that the blade does not hit the grip.
- **Trigger band strength.** It only lifts the lever, so weak is good.
- **Balance.** The rear overhang makes the launcher tail-heavy.

## Printing notes

- Split the rail if needed, in front of the catch (X greater than 120), with a joint that keeps the V and both guide grooves aligned.
- Print band notches, pegs, hooks and catch teeth so layers do not run across the load. These are the parts that snap.
- PLA is fine. PETG is tougher for the lever and latch bars.
- Round every edge a child touches.
- Print the grip alone first as a fit test for the hand sizes.

## Suggested next steps for Claude Code

1. Ask the user the open questions above, at least bed size.
2. Build a parametric model with every number in this file as a named parameter. OpenSCAD or CadQuery both suit this. Use whichever is installed.
3. Model the rail cross-section first and confirm it with the user.
4. Add sled, lever and pin as separate bodies. Check for collisions along the full sled travel and through the lever's rotation.
5. Export one STL or 3MF per part, oriented for printing, plus an assembly view.
6. Write a short assembly and band-fitting guide.

## Safety

This is a toy that shoots paper planes. Keep the main band weak, and do not design it to launch anything hard or pointed.
