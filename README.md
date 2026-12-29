# Swedish FOSS Terminology Database

**Engelsk–svensk terminologi för program med öppen källkod**

[![License: CC BY 4.0](https://img.shields.io/badge/License-CC%20BY%204.0-lightgrey.svg)](https://creativecommons.org/licenses/by/4.0/)
[![Terms](https://img.shields.io/badge/Terms-326K-blue.svg)](#statistik)
[![Projects](https://img.shields.io/badge/Projects-3299-green.svg)](#projektomfattning)

## [Release 1.1.7](https://github.com/yeager/swedish-foss-terminology/releases/tag/v1.1.7) · December 29, 2026

Refresh the review statistics to match the published project glossaries.

## [Release 1.1.6](https://github.com/yeager/swedish-foss-terminology/releases/tag/v1.1.6) · December 29, 2026

Add reviewed 0 A.D. terminology for ramming ships and battering rams. Correct PALISADE WALLS to PALISSADMURAR.

## [Utgåva 1.1.5](https://github.com/yeager/swedish-foss-terminology/releases/tag/v1.1.5) · 22 december 2026

Lade till 0 A.D.-termen `Biomes` → `Biom` i den kontextbundna ordlistan. NE belägger `biom` som biotisk region och pluralformen `biom`, vilket skiljer sig från termbankens generella `Biomes` → `Biotoper`. Se [granskade termer](reviewed/glossaries/0ad-tillagg-20261222.csv).

## [Utgåva 1.1.4](https://github.com/yeager/swedish-foss-terminology/releases/tag/v1.1.4) · 17 december 2026

Välj den gemensamma termbanken för bred täckning eller en
[projektordlista](reviewed/glossaries/) för ett visst program.
I [Ordverk](https://github.com/yeager/ordverk) kan du importera CSV eller TBX.
Välj ett format per ordlista för att undvika dubbletter.

De **199 projektordlistorna** innehåller **110 390 uppslag**.
Den 17 december tillkom 3 013 ordpar i 25 samlingar. Efter omgranskning av
Veyon och OctoPrint återstår totalt 4 352 ordpar i de 41 samlingarna från
16–17 december. Samma par finns i [PO och TMX](https://github.com/yeager/swedish-tm/blob/main/GRANSKNING-20261217.md).
Se [granskningsunderlaget](reviewed/) för källor och sammanhang.

### Installation

Med [Debianförrådet](https://github.com/yeager/debian-repo) aktiverat kör du
`sudo apt install swedish-foss-terminology`. På Fedora 44 använder du
[RPM-förrådet](https://github.com/yeager/rpm-repo) och `sudo dnf install swedish-foss-terminology`.
Filerna installeras i `/usr/share/swedish-foss-terminology/`.

## Aktuell export och kontroll

Den aktuella exporten innehåller 325 971 termpar efter att två tvetydiga, kontextlösa “Annotation Frames”-träffar tagits bort. Scribus har i stället projektkontextuella termer i `reviewed/glossaries/scribus.csv`. CSV- och JSON-filerna är den
fullständiga källan; TBX-exporten innehåller 325 969 XML-kompatibla poster.
Två poster med XML-förbjudna kontrolltecken redovisas separat i
`swedish-foss.excluded.json`, så att data aldrig tyst ändras för att passa ett
format. Kontrollskript och CI jämför exporternas text, översättning och
konfidens innan ändringar publiceras. Senaste verifierade korrigeringar: [0 A.D. `flare` → `signal`](RELEASE_NOTES_2026.12.17.md), [`Cyrus II The Great` → `Kyros II den store`](RELEASE_NOTES_2026.12.17.md), [`Sri Lankan Rupee` → `Lankesisk rupie`](RELEASE_NOTES_2026.12.13.md), 43 Stellarium-termer för geologiska ytformationer, [`geodesist` → `geodet`](RELEASE_NOTES_2026.12.12.md) och LMMS-termer för hyllfilter (low/high-shelf). Tidigare: [Stellarium-terminologi för kinesisk astronomi](RELEASE_NOTES_2026.12.11.md), [LMMS-termen för bläddraren för insticksmoduler](RELEASE_NOTES_2026.12.09.md). Tidigare: [rättade plugin-termer](RELEASE_NOTES_2026.12.08.md), [kalkylatortermer och synkroniserade exporter](RELEASE_NOTES_2026.12.07.md) och [`Dominica` skiljs från Dominikanska republiken](RELEASE_NOTES_2026.11.28.md).

### Kärnfunktioner

- **Omfattande täckning**: 325 971 extraherade termpar (engelska → svenska)
- **Kvalitetssäkrad**: 95.9% av termerna har stark konsensus (≥80% överensstämmelse)
- **Domänspecifik**: 134 466 domänspecifika anpassningar för olika programvarukontexter
- **Format**: CSV, TBX (TermBase eXchange), JSON och genererad Weblate CSV
- **Fri att använda**: CC BY 4.0-licens för maximal återanvändning

## Statistik

- **Totalt antal termer:** 325 971
- **Stark konsensus (≥80%):** 312 572 (95.9%)
- **Svag konsensus (50-79%):** 12 629 (3.9%)
- **Splittrad konsensus (<50%):** 772 (0.2%)
- **Domänspecifika overrides:** 134 466
- **Projektomfattning:** 3 299 projekt

## Format och filer

### 📁 Tillgängliga format

| Fil | Format | Användningsområde |
|-----|--------|------------------|
| `termbank-flat.csv` | CSV | Allmän import, analys, databehandling |
| `swedish-foss.tbx` | TBX 2008 (MARTIF) | CAT-verktyg och Weblate; 325 969 XML-kompatibla poster |
| `weblate-glossary.json` | Egen JSON-struktur | Maskinläsbar export med anteckningar; konvertera till CSV för Weblate |
| `swedish-foss.excluded.json` | JSON | Två poster med kontrolltecken som XML 1.0 inte kan representera |

### 📊 CSV-struktur

Engelska former av `plugin` godkänns inte som svenska målord. Använd
`insticksmodul` i svensk löptext; identifierare, kod och platshållare bevaras.

```csv
source,canonical,confidence
Cancel,Avbryt,1.0
Save,Spara,1.0
...
```

**Kolumner:**
- `source`: Ursprunglig engelsk term
- `canonical`: Kanonisk svensk översättning
- `confidence`: Konsensusandel (0–1); `0.9` motsvarar 90 %. Värdet anger överensstämmelse i källmaterialet, inte garanterad språklig korrekthet.

## Användning i språkgranskning

Termbanken ger etablerade svenska förslag med konfidens, inte bindande
översättningar. Kontrollera termens funktion i källtexten och använd den
tillsammans med [l10n-lint](https://github.com/yeager/l10n-lint),
[svlang](https://github.com/yeager/svlang),
[hunspell-sv](https://github.com/yeager/hunspell-sv) och
[swedish-tm](https://github.com/yeager/swedish-tm). Hög konfidens ersätter inte
projektets egen terminologi eller en tydlig kontext.

Följ den gemensamma svenska skrivpolicyn även när en termbanksträff används:
ingen komma omedelbart före `och`, svenska citattecken, `…` för utelämning,
korrekt procentformat, siffergruppering och tankstreck i intervall. Em dash
(`—`) får endast användas när den finns i källsträngen; välj annars svensk
interpunktion efter sammanhanget. Prefixet
före `|` i Crowdin-källtext är metadata, inte översättningsbar text. Kontroll
av betydelse, tilltal och register utförs manuellt.

## Användning

### Weblate Glossary Import

```bash
# Kör i en klon av detta repo (Python 3.10+, inga extra beroenden).
python3 scripts/exports.py --weblate weblate-glossary.csv
```

Ladda upp den genererade filen i ordlistans svenska översättning i Weblate med
filformatet **CSV file** och teckenkodningen UTF-8. Exporten använder kolumnerna
`source`, `target` och `developer_comments` enligt
[Weblates CSV-dokumentation](https://docs.weblate.org/en/latest/formats/csv.html).
Anteckningar om konfidens och domänvarianter bevaras. CSV-formatet överför inte
JSON-fältet `flag`; markera vid behov termer som terminologi i Weblate.

`weblate-glossary.json` är ett eget exportformat, inte ett direktimportformat
för Weblate. Det tidigare kommandot `weblate import_glossary` var felaktigt.

### CAT-verktyg (Trados, memoQ, etc.)

1. Ladda ner `swedish-foss.tbx`
2. Importera som termbank i ditt CAT-verktyg
3. Aktivera terminologikontroll för svenska översättningsprojekt

### Egna verktyg och analys

```python
import pandas as pd

# Läs terminologin
terms = pd.read_csv('termbank-flat.csv')

# Filtrera på hög konfidensgrad
high_confidence = terms[terms['confidence'].astype(float) >= 0.9]

# CSV-exporten innehåller inte domänfält eller förekomstfrekvenser.
```

## Kontroll och återgenerering

```bash
python3 scripts/exports.py
python3 scripts/exports.py --tbx swedish-foss.tbx
# Synkronisera JSON-exporten efter ändringar i termbank-flat.csv.
python3 scripts/exports.py --glossary-json weblate-glossary.json
python3 -m pip install -r requirements-dev.txt
python3 -m pytest -q
```

Kontrollen jämför källtext, översättning och konfidens mellan CSV, JSON och TBX,
och upptäcker dubbletter, ogiltiga värden, felaktiga språkattribut och saknade
poster. Tester verifierar också import via Translate Toolkit, som Weblate
använder. TBX följer
[2008 års MARTIF-struktur](https://www.tbxinfo.net/validating-a-tbx-file/)
med `xml:lang`, och vagnreturer kodas som `&#13;` för att överleva XML-import.

Två poster innehåller U+001F eller U+001B, som är förbjudna i XML 1.0.
De finns kvar oförändrade i CSV och JSON samt i `swedish-foss.excluded.json`,
och utelämnas uttryckligen från TBX. Den tidigare TBX-exporten tog bort dessa
kontrolltecken ur texterna utan att dokumentera förändringen.

Statistiken om konsensus kan räknas från CSV-exporten. Projektantal och
uppgifter om domänanpassningar kommer från den ursprungliga insamlingen;
den platta exporten innehåller inte underlaget för att verifiera dem.

## Projektomfattning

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
