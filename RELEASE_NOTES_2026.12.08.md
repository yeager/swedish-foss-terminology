# Reject English plugin forms in Swedish terms

Added validation for `plugin`, `plugins`, `plug-in`, `plug-ins` and visible compounds. Preserve identifiers, code, CLI flags and placeholders when they are technical values. Corrected 289 canonical targets and synchronized JSON and TBX while retaining JSON order. Validation covered 325,968 CSV/JSON terms, 325,966 TBX terms and two XML exclusions. All 28 tests passed.
