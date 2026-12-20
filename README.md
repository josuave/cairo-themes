# Cairo Themes

31 themes for [Cairo Desktop](https://github.com/cairoshell/cairoshell), based on popular editor color schemes: Dracula/Alucard, One Dark/Light, Solarized, GitHub, Night Owl, Ayu, VS Code, Visual Studio, JetBrains and more.

![preview](preview.png)

## Install

**With [Theme Manager](https://github.com/josuave/cairo-extensions#theme-manager)** (a Cairo extension): open **Themes...** from the Cairo menu, enter `josuave/cairo-themes`, click Install, pick a theme and Apply. Update pulls new and changed themes later.

**By hand:**

1. Download `cairo-themes.zip` from the [latest release](https://github.com/josuave/cairo-themes/releases/latest), or clone the repo.
2. Copy the `.xaml` files from `themes/editor/` into `%LOCALAPPDATA%\Cairo Desktop\Themes\`. Create the folder if it doesn't exist.
3. In Cairo Settings, pick the theme by name.
4. Restart Cairo so every element picks up the theme.

Tested with Cairo 0.4.434.

## Omarchy themes

Earlier versions bundled 24 themes ported from [Omarchy](https://github.com/basecamp/omarchy). Theme Manager now builds those straight from Omarchy: install `https://github.com/basecamp/omarchy/tree/master/themes` for all stock themes, or any community Omarchy theme repo.

## What a theme changes

Each theme only overrides parts of Cairo's built-in default theme: menu bar, menus, search, desktop toolbar and taskbar. Dialogs keep the default look. Light themes turn off dark mode and invert the tray icons.

## Making themes

- `tools/palettes.txt`: one line per theme with 10 colors (background, darker background, surface, border, text, muted text, accent, attention, red, green) and its source.
- `tools/gen.py` writes `themes/editor/*.xaml` from it, using `tools/templates/dark.xaml` or `light.xaml`.
- `tools/preview.py` redraws `preview.png` (needs Pillow).

```
python tools/gen.py tools/palettes.txt
python tools/preview.py
```

To add a theme, add a line to `palettes.txt`, run both scripts and open a PR.

## License

MIT, see [LICENSE](LICENSE). Palettes belong to their original authors; sources and licenses are listed in [NOTICE.md](NOTICE.md).

Product names (GitHub, Visual Studio, VS Code, JetBrains and others) are trademarks of their owners and are used only to say which palette a theme is based on. This project is not affiliated with or endorsed by them.
