#!/usr/bin/env python3
"""Regenerate the Catppuccin Latte file icons of this plugin.

The SVGs and the file associations come from the Catppuccin Icons for VS Code
release pinned below. Only the Latte flavor is used, and only the icons that a
file name or an extension can reach: Winc has no language identifier
associations and no folder icons.

Usage:

    python scripts/generate_icons.py             # download, regenerate, write
    python scripts/generate_icons.py --check     # verify the committed files
    python scripts/generate_icons.py --vsix FILE # use a local VSIX
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import re
import sys
import unicodedata
import urllib.request
import xml.etree.ElementTree as ElementTree
import zipfile
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugins" / "catppuccin-latte-icons"
VSIX_DIR = ROOT / ".tmp"

RELEASE = "v1.26.0"
ASSET = f"catppuccin-vsc-icons-{RELEASE[1:]}.vsix"
URL = f"https://github.com/catppuccin/vscode-icons/releases/download/{RELEASE}/{ASSET}"
SHA256 = "57566136d0a8ba8d040eb6e5be866c88ccbb04f3d219d3a7e52a19978900ff3d"

# Limits of Winc's `contributes.fileIcons`, see crates/winc-config/src/plugin/file_icons.rs
# and crates/winc-config/src/plugin.rs upstream.
MAX_NAMES_PER_ENTRY = 128
MAX_ICON_BYTES = 16 * 1024
MAX_ICON_BUDGET = 8 * 1024 * 1024


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def fetch_vsix(path: Path | None) -> Path:
    """Return the pinned VSIX, downloading it into .tmp when it is not given."""
    if path is not None:
        return path
    VSIX_DIR.mkdir(exist_ok=True)
    vsix = VSIX_DIR / ASSET
    if not vsix.exists() or sha256(vsix) != SHA256:
        print(f"Downloading {URL}")
        urllib.request.urlretrieve(URL, vsix)
    found = sha256(vsix)
    if found != SHA256:
        raise SystemExit(f"{vsix} has SHA-256 {found}, expected {SHA256}")
    return vsix


def valid_extension(text: str) -> bool:
    """One or more dot separated parts without path characters, per Winc."""
    return not text.endswith(" ") and all(
        part
        and not any(
            unicodedata.category(char) == "Cc" or char in '/\\:<>"|?*'
            for char in part
        )
        for part in text.split(".")
    )


def valid_file_name(text: str) -> bool:
    """A relative path Winc accepts as a complete file name."""
    for part in text.split("/"):
        stem = part.split(".")[0].upper()
        if (
            not part
            or part.endswith((".", " "))
            or any(
                unicodedata.category(char) == "Cc" or char in '\\:<>"|?*'
                for char in part
            )
            or stem in ("CON", "PRN", "AUX", "NUL")
            or (
                stem.startswith(("COM", "LPT"))
                and stem[3:] in (*map(str, range(1, 10)), "¹", "²", "³")
            )
        ):
            return False
    return True


def read_theme(vsix: Path) -> tuple[dict[str, str], dict[str, str], dict[str, bytes]]:
    """Return the Latte extension map, file name map and the icons they use."""
    with zipfile.ZipFile(vsix) as archive:
        theme = json.loads(archive.read("extension/dist/latte/theme.json"))
        extensions: dict[str, str] = theme["fileExtensions"]
        file_names: dict[str, str] = theme["fileNames"]
        icons = {
            icon: archive.read(f"extension/dist/latte/icons/{icon}.svg")
            for icon in set(extensions.values()) | set(file_names.values())
        }
    return extensions, file_names, icons


def build_entries(
    extensions: dict[str, str], file_names: dict[str, str]
) -> tuple[list[dict[str, object]], dict[str, list[str]]]:
    """Group the associations by icon and split them into Winc entries."""
    grouped: defaultdict[str, dict[str, list[str]]] = defaultdict(
        lambda: {"extensions": [], "fileNames": []}
    )
    skipped: dict[str, list[str]] = {"extensions": [], "fileNames": []}
    seen_extensions: set[str] = set()
    seen_file_names: set[str] = set()

    for extension, icon in extensions.items():
        name = extension.lower()
        if not valid_extension(name):
            skipped["extensions"].append(extension)
        elif name in seen_extensions:
            skipped["extensions"].append(extension)
        else:
            seen_extensions.add(name)
            grouped[icon]["extensions"].append(name)

    for file_name, icon in file_names.items():
        if not valid_file_name(file_name):
            skipped["fileNames"].append(file_name)
        elif file_name in seen_file_names:
            skipped["fileNames"].append(file_name)
        else:
            seen_file_names.add(file_name)
            grouped[icon]["fileNames"].append(file_name)

    entries: list[dict[str, object]] = []
    for icon in sorted(grouped):
        lists = grouped[icon]
        chunks = max(
            1,
            math.ceil(len(lists["extensions"]) / MAX_NAMES_PER_ENTRY),
            math.ceil(len(lists["fileNames"]) / MAX_NAMES_PER_ENTRY),
        )
        for index in range(chunks):
            start = index * MAX_NAMES_PER_ENTRY
            stop = start + MAX_NAMES_PER_ENTRY
            entry: dict[str, object] = {"icon": f"icons/{icon}.svg"}
            if lists["extensions"][start:stop]:
                entry["extensions"] = lists["extensions"][start:stop]
            if lists["fileNames"][start:stop]:
                entry["fileNames"] = lists["fileNames"][start:stop]
            entries.append(entry)
    return entries, skipped


def check_icons(entries: list[dict[str, object]], icons: dict[str, bytes]) -> None:
    """Fail on icons Winc cannot load."""
    used = {str(entry["icon"]).removeprefix("icons/").removesuffix(".svg") for entry in entries}
    missing = sorted(used - icons.keys())
    if missing:
        raise SystemExit(f"Missing icons: {missing}")

    total = 0
    for icon in sorted(used):
        path = f"icons/{icon}.svg"
        data = icons[icon]
        total += len(data)
        if len(data) > MAX_ICON_BYTES:
            raise SystemExit(f"{path} is {len(data)} bytes, limit {MAX_ICON_BYTES}")
        try:
            ElementTree.fromstring(data)
        except ElementTree.ParseError as error:
            raise SystemExit(f"{path} is not well formed XML: {error}") from error
        for href in re.findall(rb'(?:xlink:)?href="([^"]*)"', data):
            if not href.startswith((b"#", b"data:")):
                raise SystemExit(f"{path} references the external file {href!r}")
    if total > MAX_ICON_BUDGET:
        raise SystemExit(f"{total} bytes of icons exceed the {MAX_ICON_BUDGET} budget")


def write_plugin(
    entries: list[dict[str, object]], icons: dict[str, bytes]
) -> tuple[int, int]:
    """Write the icons and the manifest; return the changed file counts."""
    icons_dir = PLUGIN / "icons"
    icons_dir.mkdir(exist_ok=True)
    wanted = {str(entry["icon"]) for entry in entries}
    source = {path: icons[path.removeprefix("icons/").removesuffix(".svg")] for path in wanted}

    changed = 0
    for path in sorted(wanted):
        target = PLUGIN / path
        if not target.exists() or target.read_bytes() != source[path]:
            target.write_bytes(source[path])
            changed += 1
    removed = 0
    for target in icons_dir.iterdir():
        if target.is_file() and f"icons/{target.name}" not in wanted:
            target.unlink()
            removed += 1

    manifest_path = PLUGIN / "plugin.json"
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    contributes = manifest.setdefault("contributes", {})
    if contributes.get("fileIcons") != entries:
        contributes["fileIcons"] = entries
        manifest_path.write_text(
            json.dumps(manifest, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        changed += 1
    return changed, removed


def check_plugin(entries: list[dict[str, object]], icons: dict[str, bytes]) -> list[str]:
    """Return the differences between the committed plugin and the release."""
    found: list[str] = []
    manifest = json.loads((PLUGIN / "plugin.json").read_text(encoding="utf-8"))
    if manifest.get("contributes", {}).get("fileIcons") != entries:
        found.append("plugin.json does not match the release")

    icons_dir = PLUGIN / "icons"
    committed = {f"icons/{path.name}" for path in icons_dir.iterdir() if path.is_file()}
    wanted = {str(entry["icon"]) for entry in entries}
    for path in sorted(committed - wanted):
        found.append(f"{path} is not used")
    for path in sorted(wanted - committed):
        found.append(f"{path} is missing")
    for path in sorted(wanted & committed):
        icon = icons[path.removeprefix("icons/").removesuffix(".svg")]
        if (PLUGIN / path).read_bytes() != icon:
            found.append(f"{path} differs from the release")
    return found


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--vsix", type=Path, help="use a local VSIX instead of downloading")
    parser.add_argument(
        "--check", action="store_true", help="report differences instead of writing"
    )
    arguments = parser.parse_args()

    vsix = fetch_vsix(arguments.vsix)
    extensions, file_names, icons = read_theme(vsix)
    entries, skipped = build_entries(extensions, file_names)
    check_icons(entries, icons)

    used_extensions = sum(len(entry.get("extensions", [])) for entry in entries)
    used_file_names = sum(len(entry.get("fileNames", [])) for entry in entries)
    summary = (
        f"{len(entries)} entries, {len({entry['icon'] for entry in entries})} icons, "
        f"{used_extensions} extensions, {used_file_names} file names"
    )
    for kind, names in skipped.items():
        if names:
            print(f"Skipped {kind}: {', '.join(names)}")

    if arguments.check:
        found = check_plugin(entries, icons)
        if found:
            print(f"{summary}: stale")
            for item in found:
                print(f"  - {item}")
            return 1
        print(f"{summary}: up to date")
        return 0

    changed, removed = write_plugin(entries, icons)
    print(f"{summary}: {changed} files written, {removed} icons removed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
