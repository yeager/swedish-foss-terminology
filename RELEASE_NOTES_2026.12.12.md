# Stellarium: geodet och geologiska ytformationer

Korrigerar två termbanksposter som felaktigt lämnade den engelska yrkesbeteckningen `geodesist` oöversatt. Svensk terminologisk granskning i Stellarium bekräftar `geodet` enligt SAOL. CSV, JSON, TBX och Weblate-exporten har genererats om och validerats mot samma poster.


## Rätta planetologiska termposter

Korrigerar 43 termer för Stellariums “Named geological features of …” från den felaktiga singularformen “Namngiven geologisk yta” till pluralformen “Namngivna geologiska ytformationer”. Uppdaterar canonical CSV, JSON, TBX och Weblate-exporten. Ändringen följer Stellariums nomenklatur och svenskt språkbruk om Mars geologiska formationer hos [Rymdstyrelsen](https://www.rymdstyrelsen.se/upptack-rymden/bloggen/2026/06/hon-kartlagger-mars-frusna-landskap/).


## Rätta LMMS-termer för hyllfilter

Byter de felaktiga termerna `Lågsockel` och `Högsockel` mot `lågfrekvent hyllfilter` och `högfrekvent hyllfilter` i LMMS:s EQ-etiketter. Samma formulering används konsekvent i aktiverings-, frekvens-, förstärknings- och resonanstermer. Granskningsunderlaget finns i `yeager/swedish-tm` för LMMS EQ Controls. CSV, JSON, TBX och Weblate-CSV har synkroniserats.
