# Ordlistor från språkgranskningar

Denna utgåva innehåller **110 390 uppslag i 198 projektordlistor** (se `stats.json` för aktuell verifierad fördelning).

## Granskningar den 17 december

Dagens 25 ordlistor innehåller 3 013 ordpar. Varje post har gransknings-ID och kontrollsumma för sin källfil. Källorna är [första omgången](https://github.com/yeager/translations/tree/3bfb3e1c99d1c25595c7101a18a721f7644fa9db), [senare uppladdningar](https://github.com/yeager/translations/tree/79997ca9e2c295533ace6d7f2d97bbd6d65cb7be) och [0 A.D. samt Parted](https://github.com/yeager/translations/tree/eca31f2bcc7caf3caf2f77c850f1e55537cb0a6f). Statusen `reviewed-source` avser projektets granskningsunderlag. Den garanterar ingen särskild godkännandenivå på plattformen. Flera betydelser förekommer. Använd kontexten vid uppslag.

Av de tidigare ordparen har 17 för Veyon och ett för OctoPrint tagits bort från 16 december eftersom översättningen ändrats. Nya översättningar som består av ett enda svenskt ord ingår i det nya urvalet. Exempelvis blir Lifetime i Veyons administratörshandbok Giltighetstid. För OctoPrint står Home för Kör hem i det aktuella kommandot. Den frasen hör hemma i det fullständiga minnet.

## Tidigare granskningar

Den 16 december 2026 tillkom 1 357 svenska enordsöversättningar ur [Transifex-granskningarna](https://github.com/yeager/translations/tree/6f7137701a8dee3f067daa135d273346d094cea0/Transifex). Av dessa kommer 712 från granskade TMX-filer för Veyon (268), qBittorrent (208), ownCloud för Android (95), OctoPrint (83), Nextcloud News för Android (39) och eopkg (19). Övriga 645 kommer från återlästa granskningsbeslut för MuseScore (258), ownCloud för iOS (250), QGIS (44), två versioner av HandBrake (53), fyra Deepin-program (38) och Midnight Commander (2). Varje uppslag hänvisar till en granskad källpost med eget ID. Ord som varierar mellan projekten ska bedömas i sin kontext.

[glossaries](glossaries/) innehåller CSV och TBX med korta termer och gränssnittsfraser från granskningarna. [data](data/) är motsvarande JSONL-källa och [stats.json](stats.json) innehåller verifierade antal. Uppslagen är avgränsade till respektive projekt och kontext; de ersätter inte den allmänna termbanken.

Granskningsunderlagen inventerades den 20 september 2026. Den offentliga översättningssamlingen lästes vid revision `67e6d27877c9cfd6b6dbc74bd852b10bdbe09c3c` av [yeager/translations](https://github.com/yeager/translations). Hermes Agent tillför 22 projektspecifika termer från terminologiunderlaget vid revision `f60889b413494b02c1bc9765d92bca524a7ce1ea`; en tvetydig post med två ordklasser har utelämnats. Home Assistant-glossariet innehåller nu 88 kontextbundna poster: OpenEVSE, ViCare, USB-dongel, Tibbers hushållsnod i energiflödet, Matters temperaturavvikelse vid närvaro, Yardians tryckslag, HDFurys hotplug-knapp Husqvarna Automowers guidekabel och GeoFence, Teslas förkonditionering, Matter-strömmens och spänningens effektivvärden, Fytas gränsvärden, Habiticas uppdragsföremål 1-Wire-ingångskanaler, KNX-jalusiställdon, IMEON-smartlast KNX-dimmer-/brytaktorer och Bayesiansk terminologi. Sex ytterligare poster dokumenterar ViCare-engångsuppvärmning samt FWI, BUI, DC, DMC och FFMC enligt SMHI/MSB:s brandriskmaterial. Tibbers nodtolkning är källbaserad och har en dokumenterad uppföljningspunkt. Ytterligare HA-termer från WOLF, Tuya, E3/DC och andra 2026-11-29-uppföljningar har käll- och API-spårbarhet. Annat arbete i pågående granskningar ingår inte automatiskt. Stellariums planetfunktionsgranskning har nu sju verifierade termer: `astrometry` → `astrometri` enligt NE, `geodesist` → `geodet` enligt SAOL, `astrogeologist` → `astrogeolog` enligt Lunds universitet, `geochemist` → `geokemist` enligt NE, `Fates` → `moirerna` enligt NE, `Minotaur` → `Minotauros` enligt NE och `moon deity` → `mångudom` i Cherokee-traditionskontext enligt USGS/IAU:s planetnamnsgazetteer. API-readback och granskningsunderlagets SHA-256 finns i Stellariums JSONL-poster.

Underlaget omfattar individuella beslut i FreeCADs 36 filer, bekräftade rättelser från Translation Project, GNOME och Ubuntu-granskningen, tidigare granskade filleveranser samt ändrade tvåspråkiga poster i översättningssamlingens granskningscommits. Automatiska varningar utan språkbeslut räknas inte som granskade rättelser.

`publication_status` skiljer lokala rättelser, inskickade förslag, publiceringskvitton, granskade filleveranser och ändringar i granskningscommits åt. En granskad filleverans bevisar inte att varje oförändrad post har ett separat registrerat radbeslut. Ingen av dessa beteckningar innebär formellt godkännande i Crowdin eller Weblate. FreeCADs ordlista är lokalt granskad; helfilsimporten nekas av Crowdin för filformatet glossary.

Varje post innehåller projekt, komponent, ursprunglig kontext, källtext, svensk text, hänvisning och SHA-256 för granskningsunderlaget. En källa kan ha flera korrekta svenska översättningar. Välj utifrån projekt, betydelse och kontext; ersätt aldrig globalt enbart utifrån det engelska ordet. Metadata och kontrolltecken bevaras i exporterna.

## Wireshark qt-50

Ordlistan innehåller 30 kontextbundna termer från radgranskningen av Wiresharks `qt-50`-resurs. Granskningsraderna 801–1 050, API-återläsningarna och QA-underlagen finns i [yeager/translations](https://github.com/yeager/translations/tree/8efbe623d822740165fdc2b2baf6389a86fcea55/Transifex/2026-12-19/wireshark-qt50-delta). Termerna förklarar bl.a. Expert Information-nivån `Chat` som `Info`, `Display Filter Macros` som `Makron för visningsfilter` och `Macro Expression` som `Makrouttryck`. Transifex-översättarollen kan inte godkänna strängar; ordlistan visar manuell granskning och API-återläsning, inte plattformsgranskning.

## Urval och format

Urvalet omfattar enskilda käll- och målformer, högst sex ord och 65 tecken i källtexten samt högst 100 tecken på svenska. Kodmallar, flerradstext, formatparametrar, identiska egennamn och uttryckligen olösta kontextfrågor väljs bort. Urvalet är en extraktion ur granskningsunderlagen; det är inte en ny, oberoende språklig granskning av varje uppslag.

CSV-kolumnerna är `id,source,canonical,project,component,context,note,scope,review_id,publication_status,reference,evidence_sha256,source_evidence`. TBX 2008 innehåller samma engelska/svenska termpar och bevarar metadata i en anteckning för varje begrepp. Filerna har inga fabricerade konsensusvärden. Använd kontexten även när ett uppslag saknar separat definition.

```sh
python3 scripts/reviewed.py
python3 scripts/reviewed.py --write
```

Kontrollen jämför samtliga termpar och metadata mellan JSONL, CSV och TBX. För import i ett projekt, välj dess ordlista och kontrollera först hur målverktyget hanterar flera betydelser av samma källterm.

## Avgränsning och spårbarhet

Källtexter som saknades i publiceringskvitton återställdes med kvalificerade projekt- och sträng-ID:n från Crowdin-exporter och Weblates API. API-källan och dess kontrollsumma sparas i `source_evidence`. Källtext och översättning kopplas aldrig ihop enbart genom ordens position i en fil. `inventory.json` redovisar underlag, undantag och kompletterande lokala rättelser.

23 pluralposter i Bitwarden, en pluralpost i PCSX2 och 30 poster i Libre Menu Editor fick kompletterande lokala rättelser vid insamlingen. De har särskild publiceringsstatus och är inte rapporterade som uppladdade till respektive översättningsplattform. Kontrollsumman i `evidence` avser det lästa granskningsunderlaget, medan länken kan gå till projektets översättningsvy; en levande Crowdin- eller Weblate-sida är inte ett oföränderligt arkiv.

## Lokala rättningar den 16 december 2026

25 äldre uppslag i åtta projekt har rättats lokalt. Anteckning och publiceringsstatus markerar ändringen, och hänvisningen avser fortfarande det ursprungliga underlaget. I den allmänna termbanken har även 162 svenska måltexter korrigerats, bland annat för teckenkodning och tre lika konsonanter. Källtexterna och konsensusvärdena är bevarade. Se [Språkrådets råd om tre lika konsonanter](https://frageladan.isof.se/faqs/31080), [bindestreck](https://frageladan.isof.se/faqs/30528) och [foge-s](https://frageladan.isof.se/faqs/30843).
