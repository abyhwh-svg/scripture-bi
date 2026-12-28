# Update 109 — Embedded atlas globe controls

The live Update 108 Taiwanese prophecy view had translated navigation but still
showed English controls inside the globe iframe. Update 109 moves the globe's
control labels into a single dedicated catalog. Initial HTML is explicitly
localized and escaped before JavaScript runs, and its dynamic mode/spin actions
consume the same locale-specific labels. Zoom controls expose localized names
and tooltips. The selected query locale is preferred, with the remembered
network locale as a fallback. HTML lang and RTL controls are also retained.

The catalog includes eight labels across 67 of the registered 71 language
options (English + 66 non-English, 536 entries total). Fifty language sets are
newly authored drafts. Hakha Chin (cnh), Tiddim Chin (ctd), Navajo (nv), and
Romany (rom) still require reliable translations; no fabricated entries.
All drafts need native-speaker verification. This change does not localize
underlying marker text, all research content, or every plot in the project.

Unit tests parse rendered markup for all 67 locale sets, test mode/spin labels,
localized accessibility names and tooltips, language inheritance, RTL,
escaping, and exact Taiwanese strings. Existing globe behavior and data are
unchanged. The shared coverage counter now incorporates globe keys.
