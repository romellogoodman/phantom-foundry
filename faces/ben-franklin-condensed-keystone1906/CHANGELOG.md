# Ben. Franklin Condensed — changelog

Revival of Philadelphia : Keystone Type Foundry **Ben. Franklin Condensed** from *Abridged specimen book, type : nickel-alloy on universal line comprising a price list of types, borders, leads and slugs, brass rule, brass galleys; miscellaneous cuts and general supplies for printers* (1906), leaf 118, leaf 119, leaf 120 (p. 339) — archive.org `abridgedspecimen00keysrich`, 500 ppi, public domain.

Maturity: **proto** (0.x, traced, machine-spaced) → **draft** (reviewed by a person) → **release** (1.0: spaced, kerned, cleaned, tested).

## 0.2.0 — 2026-12-16 · proto

- Retraced with [glyph-tracer](https://github.com/romellogoodman/glyph-tracer) (0.1.0, commit `999797e`)
  in place of potrace. Every outline is now traced from the scan's gray values, with the
  black-and-white cut saying which ink is the letter: fewer points, and points at the extremes of
  curves. potrace still traces every cut as the control (`svg/potrace/`). No letters added or
  removed; spacing is rebuilt by the same rules from the new outlines.

## 0.1.0 — 2026-09-21 · proto

- Founded from the book catalog: every letter the specimen shows at display size, traced with potrace.
  Who read each line is recorded with the reading (`books/abridgedspecimen00keysrich/readings.json`, `by`) and
  shown on the face's page; the archive's OCR is only a cross-check. No constructed letters.
