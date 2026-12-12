# Cairo Themes

57 themes for [Cairo Desktop](https://github.com/cairoshell/cairoshell): 24 ported from [Omarchy](https://github.com/basecamp/omarchy), 33 based on popular editor color schemes.

![preview](preview.png)

## Install

1. Copy the `.xaml` files from `themes/omarchy/` and/or `themes/editor/` into `%LOCALAPPDATA%\Cairo Desktop\Themes\`. Create the folder if it doesn't exist.
2. In Cairo Settings, pick the theme by name.
3. Restart Cairo so every element picks up the theme.

## Contents

- `themes/omarchy/`: palettes from Omarchy's `themes/*/colors.toml`.
- `themes/editor/`: Dracula/Alucard, One Dark/Light, Solarized, GitHub, VS Code, Visual Studio, JetBrains and more. Palette sources are credited in `tools/palettes.txt` and in a comment inside each theme.
- `tools/gen.py`: builds the editor themes from `tools/palettes.txt`, using Omarchy Nord (dark) and Catppuccin Latte (light) as templates.

```
python tools/gen.py tools/palettes.txt
```

Each theme only overrides parts of Cairo's built-in default theme: menu bar, menus, search, desktop toolbar and taskbar. Dialogs keep the default look. Light themes turn off dark mode and invert the tray icons.

Palettes belong to their original authors (see `tools/palettes.txt`).
