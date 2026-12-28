# Catppuccin Latte Icons

Catppuccin Latte file icons for [Winc](https://winc.si/), ported from
[Catppuccin Icons for VS Code](https://github.com/catppuccin/vscode-icons). The icons keep their own
Latte colours and replace the built-in icon wherever a listed extension or complete file name
appears: the file tree, Git views, editor tabs, quick open, search results and the menus that list
files. Any other name keeps the built-in Winc icon.

## What is included

388 colour SVG icons in 389 `fileIcons` entries, covering **727 extensions** and **1170 complete
file names**. `webpack` has 177 file names, so its entry is split in two to respect the
128-names-per-entry limit.

Winc matches complete file names case-sensitively, while VS Code does not. The upstream theme
lowercases every name, so the plugin also lists the conventional spelling of common files such as
`CMakeLists.txt`, `Dockerfile`, `Makefile`, `README.md`, `LICENSE` and `Cargo.toml`. The lowercased
names stay as well.

Examples: `main.rs` (crab), `main.py` (snake), `index.html`, `styles.css`, `app.ts`, `main.go`
(gopher), `Dockerfile` and `compose.yaml` (whale), `Cargo.toml` (package), `Makefile` (wrench),
`package.json` (package), `README.md`, `.gitignore`, `LICENSE`, `archive.zip`, `photo.png`, `video.mp4`.

## Requirements

Winc 0.4.0 or later. Winc added `contributes.fileIcons` after 0.3.1030; this manifest also exceeds
the 64-entry limit of the first implementation, and 0.4.0 is the release this plugin is checked
against.

## Install

- **Git URL:** in Winc open **Settings → Plugins → Add plugin → Install from Git URL**, enter the
  URL of this repository (for example
  `https://github.com/deretame/winc-plugin-catppuccin-latte-icons`) and install the
  **Catppuccin Latte Icons** plugin.
- **ZIP:** run `winc plugin pack plugins/catppuccin-latte-icons`, then choose
  **Add plugin → Choose ZIP Archive**.
- **Development:** add the absolute path of this folder to `plugins.dev` in Winc's `config.json`, or
  use **Add plugin → Load Development Plugin**, and approve the plugin once when Winc asks.

No program, network access or permission is needed. The plugin only contributes icons.

## Other icon plugins

Winc keeps only one icon for each extension or file name when several enabled plugins provide one,
so another icon pack such as `lazhenyi.file-icons` can claim the same names. Disable the other icon
plugin if every icon should come from Catppuccin Latte.

## Regenerating the icons

`scripts/generate_icons.py` downloads the pinned Catppuccin Icons for VS Code release, copies the
Latte SVGs and rewrites `contributes.fileIcons`:

```shell
python scripts/generate_icons.py          # download, regenerate, write
python scripts/generate_icons.py --check  # verify the committed files
```

The script uses only the Python standard library. It skips the two upstream extensions that contain
a slash (`workflows/yml`, `workflows/yaml`) because Winc rejects them, and it drops folder icons and
language-identifier maps, which the declarative manifest cannot express.

## Credits and license

The icons and the file associations come from Catppuccin Icons for VS Code v1.26.0, copyright
Catppuccin and thang-nm, distributed under the MIT License. See [LICENSE](LICENSE) and
[NOTICE](NOTICE). The plugin manifest and the generator are MIT as well.

Catppuccin is not affiliated with Winc or with this plugin.
