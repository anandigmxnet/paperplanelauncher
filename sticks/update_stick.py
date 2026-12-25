"""Brings one USB stick up to date and writes down what is on it.

There are two sticks, A and B. Only current print files stay in the main folder of a stick.
Every other print file moves to the folder "old", so nobody picks it at the printer. Nothing is deleted.

Usage: python3 sticks/update_stick.py <stick folder> <serial of the stick>
A new current file goes into sticks.json first.
"""
import filecmp
import json
import shutil
import sys
from datetime import date
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
RECORD = PROJECT / "sticks/sticks.json"
OVERVIEW = PROJECT / "sticks/STICKS.md"
PRINT_FILES = "*.gcode.3mf"


def name_of(serial, sticks):
    for name, stick in sticks.items():
        if stick["serial"] == serial:
            return name
    unnamed = [name for name, stick in sticks.items() if stick["serial"] is None]
    if not unnamed:
        sys.exit(f"Unknown stick {serial}. Both names are taken.")
    sticks[unnamed[0]]["serial"] = serial
    return unnamed[0]


def names_in(folder):
    return sorted(file.name for file in folder.glob(PRINT_FILES))


def move_old_files(stick_folder, current_files):
    old_folder = stick_folder / "old"
    old_folder.mkdir(exist_ok=True)
    for name in names_in(stick_folder):
        if name in current_files:
            continue
        if (old_folder / name).exists():
            sys.exit(f"old/{name} exists already. Look at both files first.")
        shutil.move(stick_folder / name, old_folder / name)
        print("moved to old:", name)


def copy_current_files(stick_folder, current_files):
    for name, file in current_files.items():
        saved, on_stick = PROJECT / file["saved_as"], stick_folder / name
        if on_stick.exists() and filecmp.cmp(saved, on_stick, shallow=False):
            continue
        shutil.copyfile(saved, on_stick)
        print("copied:", name)


def write_label(stick_folder, name, current_files):
    lines = [f"STICK {name}", f"Updated {date.today()}", ""]
    for file_name, file in current_files.items():
        lines += [f"{file['status']}: {file_name}", f"    {file['note']}", ""]
    lines += ["The folder 'old' holds outdated or already printed files. Do not print them.", ""]
    for label in stick_folder.glob("STICK_*.txt"):
        label.unlink()
    (stick_folder / f"STICK_{name}.txt").write_text("\r\n".join(lines), newline="")


def write_overview(record):
    lines = ["# USB sticks", "", "Written by `update_stick.py`. Do not edit by hand, change `sticks.json`.", "",
             "## What to print", "", "| File | Status | Note |", "|---|---|---|"]
    lines += [f"| `{name}` | {file['status']} | {file['note']} |" for name, file in record["current_files"].items()]
    for name, stick in record["sticks"].items():
        lines += ["", f"## Stick {name}", "", f"Last seen: {stick['last_seen']}", ""]
        for file_name in stick["main_folder"]:
            outdated = "" if file_name in record["current_files"] else " (not up to date)"
            lines.append(f"- `{file_name}`{outdated}")
        lines += [f"- `old/{file_name}`" for file_name in stick["old_folder"]]
    OVERVIEW.write_text("\n".join(lines) + "\n")


def main(stick_folder, serial):
    record = json.loads(RECORD.read_text())
    name = name_of(serial, record["sticks"])
    move_old_files(stick_folder, record["current_files"])
    copy_current_files(stick_folder, record["current_files"])
    write_label(stick_folder, name, record["current_files"])
    record["sticks"][name].update(last_seen=str(date.today()), main_folder=names_in(stick_folder), old_folder=names_in(stick_folder / "old"))
    RECORD.write_text(json.dumps(record, indent=1) + "\n")
    write_overview(record)
    print("This is stick", name)


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])
