# Changelog

## 1.0.1

- Add the conventional spelling of complete file names that the Catppuccin theme lowercases. Winc
  compares complete file names case-sensitively, so `CMakeLists.txt`, `Dockerfile`, `Makefile`,
  `README.md`, `LICENSE`, `Cargo.toml`, `Directory.Build.props`, `Taskfile.yml`, `CODEOWNERS` and
  similar files now show their icon instead of the extension icon. 86 spellings added; the
  lowercased names stay.

## 1.0.0

- First release: 388 Catppuccin Latte SVG icons in 389 `fileIcons` entries, covering 727
  extensions and 1084 complete file names, from Catppuccin Icons for VS Code 1.26.0.
- Requires Winc 0.4.0 or later, the release this manifest is checked against.
- Dropped the two upstream extensions containing a slash (`workflows/yml`, `workflows/yaml`) that
  Winc rejects, and left folder icons and language identifier maps to the built-in icons.
