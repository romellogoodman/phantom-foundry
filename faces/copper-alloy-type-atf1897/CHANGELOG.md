# Copper Alloy Type — changelog

Revival of Chicago : American Type Founders **Copper Alloy Type** from *Specimens of type, borders, ornaments, brass rules and cuts, etc* (1897), leaf 27 (p. 25), leaf 123 (p. 121), leaf 141 (p. 139), leaf 153 (p. 151), leaf 155 (p. 153), leaf 189 (p. 187), leaf 193 (p. 191), leaf 203 (p. 201), leaf 223 (p. 221), leaf 229 (p. 227), leaf 233 (p. 231), leaf 243 (p. 241), leaf 245 (p. 243), leaf 261 (p. 259), leaf 287 (p. 285), leaf 293 (p. 291), leaf 297 (p. 295), leaf 303 (p. 301), leaf 305 (p. 303), leaf 335 (p. 333), leaf 347 (p. 345), leaf 375 (p. 373), leaf 405 (p. 403), leaf 409 (p. 407), leaf 445 (p. 443), leaf 529 (p. 527), leaf 555 (p. 553), leaf 577 (p. 575), leaf 591 (p. 589), leaf 597 (p. 595), leaf 605 (p. 603), leaf 607 (p. 605), leaf 609 (p. 607), leaf 639 (p. 637), leaf 675 (p. 673), leaf 677 (p. 675) — archive.org `specimensoftypeb00amer`, 500 ppi, public domain.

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
