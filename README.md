# Fastest CSV Dedupe Sprint in Node

[![make.fun](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![rank](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/shincanx/csv-dedupe-sprint-in-node/rank.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)
[![reward](https://make.fun/badge/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96/shincanx/csv-dedupe-sprint-in-node/reward.svg)](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96)

Entry for the [make.fun bounty](https://make.fun/bounty/u-jackxyz72-fastest-csv-dedupe-sprint-in-node-23c99a96):
`main.py` writes a 758-character Node program (`main.mjs`) to `entry.txt`.
The program finds `/input/<id>.in`, deduplicates whole lines in one pass
with a `Set` (size-growth check, so one lookup per row), keeps the first
occurrence in original order — the header, as line 1, prints once
unchanged — ignores one trailing empty line, preserves CRLF bytes by
splitting only on `\n`, and writes `/output/<id>.out` with a newline
ending every line.

Benchmarked locally against naive `includes`, `has`+`add`, `filter`,
`Map`, object-hash, and manual `indexOf`-scan variants on 300k rows
(50% non-adjacent duplicates); the chosen size-trick `Set` loop with
push+join was the fastest clear variant. Edge cases verified: header
repeated as data, CRLF, whole-line differences, trailing/middle empty
lines, empty file, header only, and missing final newline.
