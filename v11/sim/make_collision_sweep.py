"""Writes the steps of the full v11 collision run as a batch file for SolidCraft.

The run moves trigger and sled through one whole shot and back and looks for overlaps in every position.
It ends in the rest position and saves nothing.
Usage: python make_collision_sweep.py <steps.json>
"""
import json
import sys

LOCK = [(0, 2)]
HALF_PULLED = [(4, 0), (4, 6), (8, 0), (8, 6)]
RELEASE = [(12.5, 0), (12.5, 6)]
SHOT = [(18.5, travel) for travel in
        (0, 6, 14, 20, 26, 36, 45, 60, 75, 90, 96, 102, 108, 114, 120, 130, 140, 150, 160, 172)]
# Behind 45 mm the foot meets the sears. That part is in simulate_snap_in.py.
WAY_BACK = [(0, travel) for travel in (172, 150, 130, 110, 90, 75, 60, 50, 45)]
MOVING_PARTS = ["sled", "trigger", "sear_l", "sear_r", "link_l", "link_r"]


def set_position(trigger_angle, sled_travel):
    return [{"command": "parameters.change", "params": {"name": name, "expression": value}}
            for name, value in (("trig_angle", f"{trigger_angle} deg"), ("sled_travel", f"{sled_travel} mm"))]


def check(**what):
    return {"command": "inspect.interference", "params": {"budget_s": 900, **what}}


if __name__ == "__main__":
    steps = [check()]
    for trigger_angle, sled_travel in LOCK + HALF_PULLED + RELEASE + SHOT + WAY_BACK:
        steps += set_position(trigger_angle, sled_travel) + [check(bodies=MOVING_PARTS, against="*")]
    steps += set_position(0, 0) + [check()]
    with open(sys.argv[1], "w") as file:
        json.dump(steps, file, indent=1)
