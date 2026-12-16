# Loa — changelog

Revival of [San Francisco] **Loa** from *Pacific coast blue book, containing specimens of type, printing machinery, printing material* (1896), leaf 198 (p. 194), leaf 200 (p. 196), leaf 218 (p. 214), leaf 222 (p. 218), leaf 244 (p. 240), leaf 318 (p. 314), leaf 366 (p. 362), leaf 382 (p. 378), leaf 419 (p. 415), leaf 426 (p. 422), leaf 433 (p. 429), leaf 449 (p. 445), leaf 475 (p. 471), leaf 478 (p. 474), leaf 483 (p. 479), leaf 512 (p. 508) — archive.org `pacificcoastblue00amerrich`, 600 ppi, public domain.

Maturity: **proto** (0.x, traced, machine-spaced) → **draft** (reviewed by a person) → **release** (1.0: spaced, kerned, cleaned, tested).

## 0.2.0 — 2026-12-16 · proto

- Retraced with [glyph-tracer](https://github.com/romellogoodman/glyph-tracer) (0.1.0, commit `999797e`)
  in place of potrace. Every outline is now traced from the scan's gray values, with the
  black-and-white cut saying which ink is the letter: fewer points, and points at the extremes of
  curves. potrace still traces every cut as the control (`svg/potrace/`). No letters added or
  removed; spacing is rebuilt by the same rules from the new outlines.

## 0.1.0 — 2026-09-21 · proto

- Founded from the book catalog: every letter the specimen shows at display size, traced with potrace.
  Who read each line is recorded with the reading (`books/pacificcoastblue00amerrich/readings.json`, `by`) and
  shown on the face's page; the archive's OCR is only a cross-check. No constructed letters.
