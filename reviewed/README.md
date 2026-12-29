# Glossaries from language reviews

The project glossaries contain reviewed Swedish terms and short interface
phrases. See [stats.json](stats.json) for current counts. The JSONL files in
[data](data/) are the source. [glossaries](glossaries/) contains CSV and TBX exports.

## Review evidence

The December 17 review added 3,013 pairs across 25 glossaries. Each entry has a
review ID and source checksum. The December 16 review added 1,357 single word
translations. Review status describes the local evidence and does not guarantee
approval on a translation platform. Terms can have multiple meanings.

- <https://github.com/yeager/translations/tree/3bfb3e1c99d1c25595c7101a18a721f7644fa9db>
- <https://github.com/yeager/translations/tree/79997ca9e2c295533ace6d7f2d97bbd6d65cb7be>
- <https://github.com/yeager/translations/tree/eca31f2bcc7caf3caf2f77c850f1e55537cb0a6f>
- <https://github.com/yeager/translations/tree/6f7137701a8dee3f067daa135d273346d094cea0/Transifex>
- <https://github.com/yeager/translations/tree/8efbe623d822740165fdc2b2baf6389a86fcea55/Transifex/2026-12-19/wireshark-qt50-delta>

## Selection and formats

Source strings contain at most six words and 65 characters, and Swedish targets
at most 100 characters. Code templates, multiline text, format parameters,
identical proper names and unresolved context cases are excluded. TBX retains
metadata in a note for each term. Consult the project and context before use.

```sh
python3 scripts/reviewed.py
python3 scripts/reviewed.py --write
```

The checker compares term pairs and metadata across JSONL, CSV and TBX. Check
how the destination tool handles multiple senses before importing.

## Provenance

Source text missing from publication receipts was recovered using qualified
project and string IDs from Crowdin exports and the Weblate API. The source and
checksum are recorded in `source_evidence`. See `inventory.json` for exceptions
and local corrections. The 23 Bitwarden plural entries, one PCSX2 plural entry
and 30 Libre Menu Editor entries with local corrections have separate publication
status and were not reported as uploaded. Live translation views can change.
