# Barnhart Old Style Italic — changelog

Revival of Chicago, Barnhart bros. & Spindler **Barnhart Old Style Italic** from *Book of type specimens* ([1907]), leaf 150 (p. 142), leaf 151 (p. 143), leaf 152 (p. 144) — archive.org `bookoftypespecim00barnrich`, 400 ppi, public domain.

Maturity: **proto** (0.x, traced, machine-spaced) → **draft** (reviewed by a person) → **release** (1.0: spaced, kerned, cleaned, tested).

## 0.2.0 — 2026-12-16 · proto

- Retraced with [glyph-tracer](https://github.com/romellogoodman/glyph-tracer) (0.1.0, commit `999797e`)
  in place of potrace. Every outline is now traced from the scan's gray values, with the
  black-and-white cut saying which ink is the letter: fewer points, and points at the extremes of
  curves. potrace still traces every cut as the control (`svg/potrace/`). No letters added or
  removed; spacing is rebuilt by the same rules from the new outlines.

## 0.1.0 — 2026-09-04 · proto

- Founded from the book catalog: every letter the specimen shows at display size, traced with potrace.
  Letters read from the page by Claude and cross-checked against the archive's OCR; no constructed letters.
