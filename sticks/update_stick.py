"""Brings one USB stick up to date and writes down what is on it.

There are two sticks, A and B. Only current print files stay on a stick, so nobody picks an old one at the printer.
A print file is only removed if the project has the same file. If not, it is first copied to sticks/saved_from_stick.
Videos and pictures of the printer are never touched.

Usage: python3 sticks/update_stick.py <stick folder> <serial of the stick>
A new current file goes into sticks.json first.
"""
import filecmp
import json
import shutil
import subprocess
import sys
from datetime import date
from pathlib import Path

PROJECT = Path(__file__).resolve().parent.parent
RECORD = PROJECT / "sticks/sticks.json"
OVERVIEW = PROJECT / "sticks/STICKS.md"
SAVED_FROM_STICK = PROJECT / "sticks/saved_from_stick"
LOADER_FILES = Path("/home/ahanika/personel/solidcraft/nerfmagazinloader")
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


def is_in_history(file):
    """True if this exact file was committed once, so git can always bring it back."""
    git = ["git", "-C", str(PROJECT)]
    file_hash = subprocess.run([*git, "hash-object", str(file)], capture_output=True, text=True, check=True).stdout.strip()
    return subprocess.run([*git, "cat-file", "-e", file_hash], capture_output=True).returncode == 0


def is_loader_file(file):
    same_size = (saved for saved in LOADER_FILES.rglob(PRINT_FILES) if saved.stat().st_size == file.stat().st_size)
    return any(filecmp.cmp(saved, file, shallow=False) for saved in same_size)


def save_copy(file):
    SAVED_FROM_STICK.mkdir(exist_ok=True)
    copy = SAVED_FROM_STICK / file.name
    if copy.exists() and not filecmp.cmp(copy, file, shallow=False):
        sys.exit(f"Another {file.name} is saved already. Look at both files first.")
    shutil.copyfile(file, copy)
    if not filecmp.cmp(copy, file, shallow=False):
        sys.exit(f"The copy of {file.name} is not identical.")
    print("saved in the project:", file.name)


def remove_other_files(stick_folder, current_files):
    old_folder = stick_folder / "old"
    others = [file for file in stick_folder.glob(PRINT_FILES) if file.name not in current_files]
    for file in sorted([*others, *old_folder.glob(PRINT_FILES)]):
        if not is_in_history(file) and not is_loader_file(file):
            save_copy(file)
        file.unlink()
        print("removed from the stick:", file.name)
    if old_folder.exists() and not any(old_folder.iterdir()):
        old_folder.rmdir()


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
    OVERVIEW.write_text("\n".join(lines) + "\n")


def main(stick_folder, serial):
    record = json.loads(RECORD.read_text())
    name = name_of(serial, record["sticks"])
    remove_other_files(stick_folder, record["current_files"])
    copy_current_files(stick_folder, record["current_files"])
    write_label(stick_folder, name, record["current_files"])
    record["sticks"][name].update(last_seen=str(date.today()), main_folder=names_in(stick_folder))
    RECORD.write_text(json.dumps(record, indent=1) + "\n")
    write_overview(record)
    print("This is stick", name)


if __name__ == "__main__":
    main(Path(sys.argv[1]), sys.argv[2])
