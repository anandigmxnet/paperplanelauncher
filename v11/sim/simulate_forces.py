"""Physics of the release: cock the sled, hold it, pull the trigger, let go.

The release works in one plane, so the simulation is flat (x along the rail, z up). It uses the real outlines
of sear and sled, cut from the print files. It covers one side; the finger moves both sides, so its force is doubled.
Not covered: bending, breaking, wear, and the play of the sled in its grooves.
Usage: python simulate_forces.py <stl dir>
"""
import math
import sys
from concurrent.futures import ProcessPoolExecutor
from itertools import product
from pathlib import Path

import pymunk
import trimesh
from pymunk.autogeometry import convex_decomposition
from shapely.geometry import Polygon
from shapely.geometry.polygon import orient

# Units: mm, s, g. One newton is 1e6 g mm/s2.
NEWTON = 1e6
SLICE_Y = 22.0
SEAR_PIN, TRIGGER_PIN = (50.0, -32.0), (115.0, -32.0)
STUD_UP, ROD_LENGTH, ROD_PLAY = 11.0, 65.0, 0.25
TRIGGER_STOP = math.radians(18.5)
FINGER_BELOW_PIN = 28.0
SLED_GRAMS, SEAR_GRAMS, TRIGGER_GRAMS, PLANE_GRAMS = 40.0, 2.2, 5.0, 8.0
BAND_TRAVEL = 172.0
TAB, PEG = (131.0, -34.0), (15.0, -8.5)     # rubber of the trigger: tab on the rail, peg seen from the trigger pin
TRIGGER_BAND_NEWTON, TRIGGER_BAND_RATE = 1.5, 0.15   # per side: pull at rest, more pull per mm
STEP = 2e-5

BAND_FORCES = (20, 50, 100)                 # N per side when cocked
FRICTIONS = (0.15, 0.3, 0.45, 0.6)          # printed plastic on printed plastic is about 0.3 to 0.4


def outline(path):
    section = trimesh.load(path).section(plane_origin=[0, SLICE_Y, 0], plane_normal=[0, 1, 0])
    polygons = [Polygon(loop[:, [0, 2]]) for loop in section.discrete]
    return [orient(p.simplify(0.01)) for p in polygons if p.area > 5]


def add_shapes(space, body, polygons, friction):
    for polygon in polygons:
        points = [(x - body.position.x, z - body.position.y) for x, z in polygon.exterior.coords]
        for convex in convex_decomposition(points, 0.01):
            shape = pymunk.Poly(body, convex)
            shape.friction = math.sqrt(friction)   # pymunk multiplies the values of both partners
            space.add(shape)


def turning_part(space, pin, grams, size):
    body = pymunk.Body(grams, grams * size ** 2 / 6)
    body.position = pin
    space.add(body, pymunk.PivotJoint(space.static_body, body, pin), pymunk.RotaryLimitJoint(space.static_body, body, -TRIGGER_STOP, 0))
    return body


class Release:
    def __init__(self, folder, band_newton, friction, sled_start, trigger_band=TRIGGER_BAND_NEWTON):
        self.space = pymunk.Space(threaded=False)
        self.space.iterations, self.space.collision_slop, self.space.collision_bias = 60, 0.005, 1e-9
        self.band_newton, self.friction, self.trigger_band = band_newton, friction, trigger_band
        self.sear = turning_part(self.space, SEAR_PIN, SEAR_GRAMS, 26)
        self.trigger = turning_part(self.space, TRIGGER_PIN, TRIGGER_GRAMS / 2, 40)
        self.sled = pymunk.Body((SLED_GRAMS + PLANE_GRAMS) / 2, float("inf"))
        self.space.add(self.sled)
        self.space.add(pymunk.GrooveJoint(self.space.static_body, self.sled, (-500, 0), (500, 0), (0, 0)))
        add_shapes(self.space, self.sear, outline(folder / "sear_l.stl"), friction)
        low = [p for p in outline(folder / "sled.stl") if p.bounds[1] < -25]
        add_shapes(self.space, self.sled, low, friction)
        self.rod = pymunk.SlideJoint(self.sear, self.trigger, (0, STUD_UP), (0, STUD_UP), ROD_LENGTH - ROD_PLAY, ROD_LENGTH + ROD_PLAY)
        self.space.add(self.rod)
        self.sled.position = (sled_start, 0)
        self.finger = 0.0
        self.hand_speed = None
        self.largest_rod_newton = 0.0

    def travel(self):
        return self.sled.position.x

    def degrees(self, body):
        return -math.degrees(body.angle)

    def step(self):
        band = self.band_newton * max(0.0, 1 - 0.9 * self.travel() / BAND_TRAVEL)
        self.sled.apply_force_at_local_point((band * NEWTON, 0))
        peg = self.trigger.local_to_world((PEG[0], PEG[1]))
        pull = pymunk.Vec2d(*TAB) - peg
        stretch = pull.length - math.dist(TAB, (TRIGGER_PIN[0] + PEG[0], TRIGGER_PIN[1] + PEG[1]))
        if self.trigger_band:
            self.trigger.apply_force_at_world_point(pull.normalized() * (self.trigger_band + TRIGGER_BAND_RATE * stretch) * NEWTON, peg)
        self.trigger.apply_force_at_world_point((-self.finger * NEWTON, 0), self.trigger.local_to_world((0, -FINGER_BELOW_PIN)))
        for body in (self.sear, self.trigger):
            body.angular_velocity *= 1 - 20 * STEP     # a little loss in the pins
        if self.hand_speed is not None:
            self.sled.velocity = (self.hand_speed, 0)
        self.space.step(STEP)
        self.largest_rod_newton = max(self.largest_rod_newton, self.rod.impulse / STEP / NEWTON)

    def run(self, seconds):
        for _ in range(round(seconds / STEP)):
            self.step()


def one_case(case):
    folder, band, friction = case
    m = Release(folder, band, friction, 45.0)
    # Cock: the hand pulls the sled back against the rubber, then lets go.
    m.hand_speed, opened = -300.0, 0.0
    while m.travel() > -1.5:
        m.step()
        opened = max(opened, m.degrees(m.sear))
    m.hand_speed = None
    m.run(0.15)
    holds = abs(m.travel()) < 1.0
    at_rest, sear_rest = m.travel(), m.degrees(m.sear)
    # Shoot: the finger pulls harder and harder.
    m.largest_rod_newton = 0.0
    while holds and m.travel() < at_rest + 8 and m.finger < 150:
        m.finger += STEP * 150
        m.step()
    pull, rod = 2 * m.finger, m.largest_rod_newton
    shoots = holds and m.travel() >= at_rest + 8
    while shoots and m.travel() < BAND_TRAVEL and m.sled.velocity.x > 0:
        m.step()
    speed = m.sled.velocity.x / 1000
    # Let go: the trigger rubber has to bring trigger and sears back.
    m.finger = 0.0
    m.sled.position, m.sled.velocity, m.band_newton = (BAND_TRAVEL, 0), (0, 0), 0.0
    m.run(0.3)
    returns = m.degrees(m.trigger) < 1.5 and m.degrees(m.sear) < 1.5
    return band, friction, opened, holds, at_rest, sear_rest, shoots, pull, rod, speed, returns


def main(folder):
    print("band/side  friction | sear lifts | holds, sled at   | shoots  finger  rod   | sled speed | back to rest")
    passed = True
    with ProcessPoolExecutor(max_workers=6) as pool:
        for r in pool.map(one_case, [(folder, *c) for c in product(BAND_FORCES, FRICTIONS)]):
            band, friction, opened, holds, at_rest, sear_rest, shoots, pull, rod, speed, returns = r
            passed &= holds and shoots and returns
            print(f"{band:5} N    {friction:5.2f}    | {opened:5.1f} deg  | {holds!s:5} {at_rest:6.2f} mm | {shoots!s:5} {pull:6.1f} N {rod:5.1f} N | {speed:6.1f} m/s | {returns}")
    print("everything works in all cases" if passed else "NOT everything works, see the lines with False")
    return passed


if __name__ == "__main__":
    sys.exit(0 if main(Path(sys.argv[1])) else 1)
