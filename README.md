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


Terminologin är extraherad från följande kategorierna av FOSS-projekt:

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

## Exempel på inkonsistenta termer

*Dessa termer kräver extra uppmärksamhet vid översättning:*

| Engelsk term | Antal varianter | Konfidensgrad | Rekommendation |
|--------------|-----------------|---------------|----------------|
| Bottom | 12 | 31.4% | **Kontextuell:** "Nedre" (UI), "Botten" (fysisk) |
| Top | 12 | 26.6% | **Kontextuell:** "Övre" (UI), "Toppen" (fysisk) |
| D | 11 | 22.2% | **Förkorta inte:** Använd fullständiga termer |
| Completed | 10 | 34.3% | **"Slutförd"** (standard), "Klar" (informell) |
| Note | 10 | 41.1% | **"Anteckning"** (allmänt), "Obs" (kort varning) |
| Custom | 10 | 73.1% | **"Anpassad"** (rekommenderat) |
| Success | 10 | 72.2% | **"Lyckades"** (verb), "Framgång" (substantiv) |
| Body | 9 | 40.4% | **Kontextuell:** "Brödtext", "Huvuddel", "Kropp" |
| Complete | 9 | 26.3% | **"Fullständig"** (adjektiv), "Slutför" (verb) |
| Power | 9 | 48.9% | **"Ström"** (el), "Kraft" (allmänt) |
| Rate | 9 | 29.4% | **"Hastighet"** (teknik), "Betyg" (utvärdering) |
| Unmute | 9 | 20.0% | **"Aktivera ljud"** (rekommenderat) |
| Collapse | 8 | 40.5% | **"Fäll ihop"** (UI), "Kollapsa" (teknisk) |
| Controls | 8 | 65.0% | **"Kontroller"** (rekommenderat) |
| File not found | 8 | 47.3% | **"Filen hittades inte"** (standard) |
| Fix | 8 | 25.0% | **"Åtgärda"** (formell), "Fixa" (informell) |

*CSV-exporten innehåller kanonisk översättning och konsensusandel, men inte antalet varianter.*

## Bidrag och förbättringar

### 🤝 Hur du bidrar

1. **Rapportera inkonsistenser**: Öppna en issue med konkreta exempel
2. **Föreslå förbättringar**: Pull requests för README, dokumentation
3. **Domänexpertis**: Bidra med terminologi från specifika FOSS-områden
4. **Kvalitetsgranskning**: Hjälp till att granska låg-konfidensfall

### 📋 Bidragsriktlinjer

- **Belägga förslag**: Referera till etablerade svenska IT-termer eller språkråd
- **Konsensus**: Sträva efter terminologi som fungerar över projektgränser  
- **Kontext**: Förklara när en term bör användas vs alternativ
- **Källor**: Hänvisa till officiella översättningsprojekt eller standarder
- **Stöd**: Skriv hellre att något *har stöd för*, *ger stöd för* eller *inte
  kan användas* än passivformerna *stöds* och *stödjs*. Välj formulering efter
  vad programmet faktiskt gör.

## Licens

Detta arbete är licensierat under [Creative Commons Attribution 4.0 International License](https://creativecommons.org/licenses/by/4.0/).

**Du får:**
- ✅ Använda terminologin kommersiellt
- ✅ Ändra och bygga vidare på materialet  
- ✅ Distribuera i alla format och media

**Du måste:**
- 📝 Tillskriva originalverket (länka till detta repo)
- 📝 Ange om du gjort ändringar

## Kontakt och support

- **Repository**: https://github.com/yeager/swedish-foss-terminology
- **Issues**: [Rapportera problem eller föreslå förbättringar](https://github.com/yeager/swedish-foss-terminology/issues)
- **Diskussioner**: [Community diskussioner](https://github.com/yeager/swedish-foss-terminology/discussions)

---

**Utvecklat av svenska FOSS-översättningscommunity • Underhålls av @yeager**

*Denna terminologibank representerar kollektiv kunskap från hundratals svenska översättare som arbetat med FOSS-projekt under mer än två decennier.*

## Ordlistor från samtliga språkgranskningar

Projektvisa ordlistor och korta gränssnittsfraser från de inventerade granskningarna finns i [reviewed/README.md](reviewed/README.md), med CSV, TBX, kontext och källhänvisningar. De läggs till som separata resurser så att olika betydelser av samma ord bevaras.

Sex fel i den allmänna termbanken har rättats i [granskningsloggen](reviews/global-corrections-20260920.json), bland annat generalbas, påminnelseförtecken och mikrokontroller. Konfidensvärdena för dessa poster beskriver den historiska insamlingen före rättelserna; de har inte räknats om som om de vore nya observerade konsensusandelar. JSON och TBX anger detta vid respektive rättelse.

Granskningen 2026-12-09 korrigerade även `Deepin Store` från `Deepin Affär` till det officiella produktnamnet. Den historiska konfidensen behålls och är inte ett nytt mått på konsensus; se [granskningsloggen](reviews/global-corrections-20261209.json).

Granskningen 2026-12-11 ändrade `Increase verbosity` från `ordrikedom` till `detaljnivå` för kommandoradsutmatning, med MKVToolNix-källkod och officiell dokumentation som belägg. Historiska konfidensvärden behölls; se [granskningsloggen](reviews/global-corrections-20261211.json).

Granskningen 2026-12-18 rättade 24 grafiska termer för `Drop Shadow` till `slagskugga` och ersatte de felaktiga teckennamnen för `Single Left/Right Guillemet`. Historiska konfidensvärden behölls; rättelserna och källorna finns i [granskningsloggen](reviews/global-corrections-20261218.json).

## English reference

This repository provides a Swedish FOSS terminology bank in CSV, TBX and JSON.
The canonical translation and confidence value are suggestions, not a substitute
for source and product context. Use it with l10n-lint, svlang, hunspell-sv and
swedish-tm; retain placeholders and markup exactly.

Apply the shared Swedish style policy when using a term: no comma immediately
before `och`, Swedish quotation marks, `…` for ellipses, a space before `%`,
digit grouping and an en dash for numeric ranges. Text before `|` in a Crowdin
source string is metadata and must not appear in the visible translation.
Meaning, register and context-sensitive terminology need manual review.

Granskningen 2026-12-19 rättade nätverkstermen `Toggle crosshairs` från `Byt hårkors` till `Visa/dölj hårkorset` efter kontroll av Wiresharks I/O-grafåtgärd. CSV-, JSON- och TBX-exporterna uppdaterades; se [granskningsloggen](reviews/global-corrections-20261219.json).
