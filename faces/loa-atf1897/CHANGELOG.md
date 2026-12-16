# Loa — changelog

Revival of Chicago : American Type Founders **Loa** from *Specimens of type, borders, ornaments, brass rules and cuts, etc* (1897), leaf 119 (p. 117), leaf 129 (p. 127), leaf 130 (p. 128), leaf 135 (p. 133), leaf 139 (p. 137), leaf 154 (p. 152), leaf 161 (p. 159), leaf 164 (p. 162), leaf 182 (p. 180), leaf 196 (p. 194), leaf 205 (p. 203), leaf 207 (p. 205), leaf 209 (p. 207), leaf 213 (p. 211), leaf 216 (p. 214), leaf 230 (p. 228), leaf 235 (p. 233), leaf 249 (p. 247), leaf 251 (p. 249), leaf 253 (p. 251), leaf 255 (p. 253), leaf 269 (p. 267), leaf 271 (p. 269), leaf 272 (p. 270), leaf 286 (p. 284), leaf 292 (p. 290), leaf 304 (p. 302), leaf 307 (p. 305), leaf 308 (p. 306), leaf 309 (p. 307), leaf 338 (p. 336), leaf 341 (p. 339), leaf 342 (p. 340), leaf 344 (p. 342), leaf 353 (p. 351), leaf 358 (p. 356), leaf 364 (p. 362), leaf 383 (p. 381), leaf 385 (p. 383), leaf 415 (p. 413), leaf 435 (p. 433), leaf 437 (p. 435), leaf 446 (p. 444), leaf 451 (p. 449), leaf 474 (p. 472), leaf 489 (p. 487), leaf 507 (p. 505), leaf 552 (p. 550), leaf 581 (p. 579) — archive.org `specimensoftypeb00amer`, 500 ppi, public domain.

Maturity: **proto** (0.x, traced, machine-spaced) → **draft** (reviewed by a person) → **release** (1.0: spaced, kerned, cleaned, tested).

## 0.2.0 — 2026-12-16 · proto

- Retraced with [glyph-tracer](https://github.com/romellogoodman/glyph-tracer) (0.1.0, commit `999797e`)
  in place of potrace. Every outline is now traced from the scan's gray values, with the
  black-and-white cut saying which ink is the letter: fewer points, and points at the extremes of
  curves. potrace still traces every cut as the control (`svg/potrace/`). No letters added or
  removed; spacing is rebuilt by the same rules from the new outlines.

## 0.1.0 — 2026-09-21 · proto

- Founded from the book catalog: every letter the specimen shows at display size, traced with potrace.
  Who read each line is recorded with the reading (`books/specimensoftypeb00amer/readings.json`, `by`) and
  shown on the face's page; the archive's OCR is only a cross-check. No constructed letters.
