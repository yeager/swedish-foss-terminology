# Stoppar engelska plugin-former i svenska termer

- Lade till validering som avvisar `plugin`, `plugins`, `plug-in`, `plug-ins` och synliga sammansättningar i svenska måltermer.
- Bevarar identifierare, kod, CLI-flaggor och platshållare där dessa strängar är tekniska värden.
- Rättade 282 kanoniska mål och synkroniserade JSON- och TBX-exporterna från den senaste `main`-termbanken.
- Behåller den befintliga ordningen i JSON-exporten vid synkronisering.
- Valideringen omfattar 325 968 CSV/JSON-termer och 325 966 matchande TBX-termer; två XML-undantag redovisas.
- Alla 28 tester passerar.
