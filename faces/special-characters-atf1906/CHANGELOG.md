# Special Characters — changelog

Revival of [s.\U+fffd\] American type founders co. **Special Characters** from *American line type book, borders, ornaments, price list printing material and machinery* (1906), leaf 194 (p. 144), leaf 296 (p. 246), leaf 297 (p. 247), leaf 306 (p. 256), leaf 307 (p. 257), leaf 320 (p. 270), leaf 330 (p. 280), leaf 331 (p. 281), leaf 334 (p. 284), leaf 335 (p. 285), leaf 338 (p. 288), leaf 339 (p. 289), leaf 342 (p. 292), leaf 346 (p. 296), leaf 366 (p. 316), leaf 367 (p. 317) — archive.org `americanlinetype00daysrich`, 400 ppi, public domain.

Maturity: **proto** (0.x, traced, machine-spaced) → **draft** (reviewed by a person) → **release** (1.0: spaced, kerned, cleaned, tested).

## 0.2.0 — 2026-12-16 · proto

- Retraced with [glyph-tracer](https://github.com/romellogoodman/glyph-tracer) (0.1.0, commit `999797e`)
  in place of potrace. Every outline is now traced from the scan's gray values, with the
  black-and-white cut saying which ink is the letter: fewer points, and points at the extremes of
  curves. potrace still traces every cut as the control (`svg/potrace/`). No letters added or
  removed; spacing is rebuilt by the same rules from the new outlines.

## 0.1.0 — 2026-09-21 · proto

- Founded from the book catalog: every letter the specimen shows at display size, traced with potrace.
  Who read each line is recorded with the reading (`books/americanlinetype00daysrich/readings.json`, `by`) and
  shown on the face's page; the archive's OCR is only a cross-check. No constructed letters.
