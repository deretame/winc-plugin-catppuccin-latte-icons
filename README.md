# Winc plugin: Catppuccin Latte Icons

A [Winc](https://winc.si/) plugin that shows the
[Catppuccin Latte](https://github.com/catppuccin/vscode-icons) file icons in the file tree, Git
views, editor tabs, quick open, search results and the file menus.

Plugin id: `deretame.catppuccin-latte-icons`. Requires Winc 0.4.0 or later.

## Install

1. Update Winc to 0.4.0 or later.
2. Open **Settings → Plugins → Add plugin** and install this repository from its Git URL (for
   example `https://github.com/deretame/winc-plugin-catppuccin-latte-icons`), or install
   `plugins/catppuccin-latte-icons` from a ZIP made with `winc plugin pack`.
3. Enable **Catppuccin Latte Icons**. It asks for no permission and starts no program.
4. If another file-icon plugin is enabled, disable it so Catppuccin Latte keeps the names it shares
   with that plugin.

## Layout

```text
winc-plugin-catppuccin-latte-icons/
├── plugins/catppuccin-latte-icons/   the plugin
│   ├── plugin.json                   manifest with 389 fileIcons entries
│   ├── icons/                        388 Catppuccin Latte SVGs
│   ├── locales/                      en-US and zh-CN strings
│   ├── README.md, README.zh-CN.md
│   ├── CHANGELOG.md
│   ├── LICENSE
│   └── NOTICE
└── scripts/generate_icons.py         regenerates the icons from the pinned release
```

## Regenerating

```shell
python scripts/generate_icons.py
python scripts/generate_icons.py --check
winc plugin check plugins/catppuccin-latte-icons
```

The pinned release and its SHA-256 are constants in the script. The icons are copied byte for byte;
the file associations are read from the Latte icon theme and filtered to what Winc can express.
Because Winc compares complete file names case-sensitively, the generator also adds the conventional
spelling of names the upstream theme lowercases, such as `CMakeLists.txt`, `Dockerfile` and
`README.md`.

## License

MIT. The icons and their associations are from Catppuccin Icons for VS Code, copyright Catppuccin and
thang-nm. See `plugins/catppuccin-latte-icons/LICENSE` and `NOTICE`.
