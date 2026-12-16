# Copper Alloy Type — changelog

Revival of [San Francisco] **Copper Alloy Type** from *Pacific coast blue book, containing specimens of type, printing machinery, printing material* (1896), leaf 191 (p. 187), leaf 193 (p. 189), leaf 199 (p. 195), leaf 201 (p. 197), leaf 209 (p. 205), leaf 231 (p. 227), leaf 233 (p. 229), leaf 235 (p. 231), leaf 237 (p. 233), leaf 239 (p. 235), leaf 241 (p. 237), leaf 251 (p. 247), leaf 259 (p. 255), leaf 261 (p. 257), leaf 269 (p. 265), leaf 278 (p. 274), leaf 281 (p. 277), leaf 287 (p. 283), leaf 289 (p. 285), leaf 293 (p. 289), leaf 295 (p. 291), leaf 303 (p. 299), leaf 309 (p. 305), leaf 311 (p. 307), leaf 315 (p. 311), leaf 321 (p. 317), leaf 327 (p. 323), leaf 329 (p. 325), leaf 355 (p. 351), leaf 375 (p. 371), leaf 521 (p. 517), leaf 525 (p. 521), leaf 533 (p. 529), leaf 547 (p. 543), leaf 593 (p. 589) — archive.org `pacificcoastblue00amerrich`, 600 ppi, public domain.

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
