# Swedish FOSS Terminology Database

English and Swedish terminology for free and open source software.

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)

## Release 1.1.7

[Release 1.1.7](https://github.com/yeager/swedish-foss-terminology/releases/tag/v1.1.7)
refreshes review statistics. Recent updates include reviewed 0 A.D. terminology
for ramming ships and battering rams.

## Files

| File | Format | Use |
| --- | --- | --- |
| `termbank-flat.csv` | CSV | Import and analysis |
| `swedish-foss.tbx` | TBX | CAT tools |
| `weblate-glossary.json` | JSON | Machine readable export |
| `swedish-foss.excluded.json` | JSON | Entries excluded from XML |
| [reviewed](reviewed/) | JSONL, CSV, TBX | Project specific reviewed terms |

The CSV contains source and canonical Swedish text and a confidence value
representing agreement in the source material. Confidence does not establish
correctness in a particular context. Check the project's terminology and the
source string before applying a suggestion. The JSON includes additional domain
and frequency information.

## Using the data

Import CSV or TBX into a compatible CAT tool. For Weblate, convert the JSON
export to the supported glossary format or use the CSV after checking its
column mapping. Use one format per glossary to avoid duplicates.

Preserve code, identifiers and placeholders. In Swedish prose use
`insticksmodul` for `plugin` when appropriate. A Crowdin prefix before `|`
can be metadata and should be checked against the source format.

## Maintenance

From a clone, run `python3 scripts/exports.py` and
`python3 scripts/reviewed.py` to validate exports. Use the scripts' help
options to inspect regeneration options before changing data. Review the
original source and context before editing a term. See the
[reviewed data](reviewed/) for provenance.

Use this resource with [l10n-lint](https://github.com/yeager/l10n-lint),
[svlang](https://github.com/yeager/svlang),
[hunspell-sv](https://github.com/yeager/hunspell-sv) and
[swedish-tm](https://github.com/yeager/swedish-tm).

## Project coverage


The terminology comes from the following categories of FOSS projects:

### 🖥️ Desktop Environments & Window Managers
- **GNOME** (gnome-shell, nautilus, gedit, etc.)
- **KDE** (plasma, dolphin, kate, etc.)  
- **XFCE** (thunar, xfce4-panel, etc.)
- **MATE**, **Cinnamon**, **LXDE**

### 🌐 Web Browsers & Internet
- **Mozilla Firefox** (inkl. Thunderbird)
- **Chromium** ecosystem
- **Web standards** (HTML5, CSS, JavaScript)

### 📊 Office & Productivity  
- **LibreOffice** (Writer, Calc, Impress, Draw)
- **GIMP**, **Inkscape**, **Blender**
- **Evolution**, **Geary** (e-postklienter)

### ⚙️ System & Development
- **Ubuntu**, **Debian**, **Fedora** (pakethantering)
- **Git**, **autotools**, **CMake**
- **GCC**, **Python**, **GTK+**, **Qt**

### 🎮 Multimedia & Gaming  
- **VLC**, **GStreamer**, **PulseAudio**
- **Steam**, **WINE**, **Lutris**

## Contributing

Review the source and project context before changing a term. Submit corrections
with a reference to an official translation project or standard. See
[reviewed glossaries](reviewed/README.md) for individual project evidence.

## License

The terminology is distributed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).

## Support

Report issues at [GitHub](https://github.com/yeager/swedish-foss-terminology/issues).
