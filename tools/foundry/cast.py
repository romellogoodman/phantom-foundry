"""cast — vectorize cut glyphs.

Three engines:
  glyph-tracer  the production trace: reads the ink edge from the scan's gray
           values, with the cut saying which ink is the letter. Run locally.
  potrace  deterministic control trace of the black-and-white cut, run locally
           here beside every glyph-tracer trace.
  arrow    Quiver's model, called by the driving agent through the Quiver MCP
           server; the returned SVG is ingested here so the run is logged with
           model id, task/creation ids, and the input's checksum.

`diff` compares potrace's and Arrow's traces against each other and against the scan.
"""

from __future__ import annotations

import hashlib
import json
import os
import shutil
import subprocess
import time
from pathlib import Path

import numpy as np
from PIL import Image

from .face import Face, fname
from .outline import bbox_of_mask, path_stats, rasterize, regions, svg_shapes, svg_to_path, svg_viewbox

# glyph-tracer runs with its defaults: `trace <scan crop> --mask <cut>`.
GLYPH_TRACER_ARGS = ["trace", "<scan>", "--mask", "<cut>"]
POTRACE_ARGS = ["--svg", "--turdsize", "2", "--alphamax", "1.0", "--opttolerance", "0.2"]


def _sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def _glyph_list(face: Face, glyphs: list[str] | None) -> list[str]:
    if glyphs:
        return glyphs
    return [e.glyph for e in face.read_manifest()]


def cast_potrace(face: Face, glyphs: list[str] | None = None) -> dict:
    face.ensure_layout()
    potrace = shutil.which("potrace")
    if not potrace:
        raise RuntimeError("potrace not found on PATH (brew install potrace)")
    version = subprocess.run([potrace, "--version"], capture_output=True, text=True).stdout.splitlines()[0]
    results = []
    for g in _glyph_list(face, glyphs):
        png = face.glyphs / f"{fname(g)}.png"
        pbm = face.svg_potrace / f"{fname(g)}.pbm"
        svg = face.svg_potrace / f"{fname(g)}.svg"
        Image.open(png).convert("1").save(pbm)
        t0 = time.time()
        subprocess.run([potrace, *POTRACE_ARGS, "-o", str(svg), str(pbm)], check=True)
        dt = time.time() - t0
        pbm.unlink()
        stats = path_stats(svg_to_path(svg))
        rec = {"glyph": g, "engine": "potrace", "version": version, "args": POTRACE_ARGS,
               "input": str(png.relative_to(face.dir)), "input_sha256": _sha256(png),
               "output": str(svg.relative_to(face.dir)), "seconds": round(dt, 3), **stats}
        face.log_event("cast", **rec)
        results.append(rec)
    return {"face": face.name, "cast": results}


def gray_cut(face: Face, info: dict, page: Image.Image) -> Image.Image:
    """The scan under a cut: the page's gray values in the cut PNG's frame
    (the tight ink box plus its pad), pixel for pixel. Where the frame runs
    off the page it is paper."""
    x0, y0 = info["tight_box_page"][0] - info["pad"], info["tight_box_page"][1] - info["pad"]
    w, h = info["cut_size"]
    out = Image.new("L", (w, h), 255)
    box = (max(0, x0), max(0, y0), min(page.width, x0 + w), min(page.height, y0 + h))
    out.paste(page.crop(box), (box[0] - x0, box[1] - y0))
    return out


def cast_glyph_tracer(face: Face, glyphs: list[str] | None = None) -> dict:
    """Trace each cut with glyph-tracer (https://github.com/romellogoodman/glyph-tracer).
    It is given the scan's gray values in the cut's frame, cropped losslessly
    from the leaf, and the cut itself as the mask of which ink is the letter."""
    from .cut import load_page
    face.ensure_layout()
    tracer = os.environ.get("GLYPH_TRACER") or shutil.which("glyph-tracer")
    if not tracer:
        raise RuntimeError("glyph-tracer not found on PATH (or set GLYPH_TRACER to the binary)")
    version = subprocess.run([tracer, "--version"], capture_output=True, text=True).stdout.strip()
    pages: dict[int, Image.Image] = {}
    results = []
    for g in _glyph_list(face, glyphs):
        info = face.glyph_info(g)
        png = face.glyphs / f"{fname(g)}.png"
        gray = face.svg_glyph_tracer / f"{fname(g)}.gray.png"
        svg = face.svg_glyph_tracer / f"{fname(g)}.svg"
        if info["leaf"] not in pages:
            pages[info["leaf"]] = load_page(face, info["leaf"])
        gray_cut(face, info, pages[info["leaf"]]).save(gray)
        t0 = time.time()
        r = subprocess.run([tracer, "trace", str(gray), "--mask", str(png), "--output", str(svg), "--json"],
                           capture_output=True, text=True)
        dt = time.time() - t0
        gray_sha = _sha256(gray)
        gray.unlink()
        if r.returncode != 0:
            # A cut it finds no letter in (a sliver of page-edge shadow, a two-pixel speck):
            # recorded, and `sort` takes that glyph from the potrace control instead.
            svg.unlink(missing_ok=True)
            try:
                why = json.loads(r.stderr.strip().splitlines()[-1]).get("reason")
            except (ValueError, IndexError):
                why = None
            if why != "no_ink":
                raise RuntimeError(f"glyph-tracer failed on {face.name}/{g}: {r.stderr.strip()[-500:]}")
            rec = {"glyph": g, "engine": "glyph-tracer", "version": version, "args": GLYPH_TRACER_ARGS,
                   "input": str(png.relative_to(face.dir)), "input_sha256": _sha256(png),
                   "failed": why, "fallback": "potrace"}
            face.log_event("cast", **rec)
            results.append(rec)
            continue
        stats = path_stats(svg_to_path(svg))
        rec = {"glyph": g, "engine": "glyph-tracer", "version": version, "args": GLYPH_TRACER_ARGS,
               "input": str(png.relative_to(face.dir)), "input_sha256": _sha256(png),
               "scan": {"leaf": info["leaf"], "frame": "tight_box_page less pad, cut_size", "sha256": gray_sha},
               "output": str(svg.relative_to(face.dir)), "seconds": round(dt, 3), **stats}
        face.log_event("cast", **rec)
        results.append(rec)
    return {"face": face.name, "cast": results}


def frame(face: Face, glyph: str, size: int = 768, margin: float = 0.2) -> dict:
    """Re-frame a cut glyph for Arrow: square canvas, `margin` of the side as
    whitespace, longest ink side scaled to fit. Saved as a variant, never in
    place of the cut, so every Arrow attempt records exactly what it was shown."""
    src = face.glyphs / f"{fname(glyph)}.png"
    im = Image.open(src).convert("L")
    bbox = im.point(lambda v: 255 if v < 128 else 0).getbbox()
    ink = im.crop(bbox)
    inner = int(size * (1 - 2 * margin))
    scale = inner / max(ink.size)
    ink = ink.resize((max(1, round(ink.width * scale)), max(1, round(ink.height * scale))), Image.LANCZOS)
    canvas = Image.new("L", (size, size), 255)
    canvas.paste(ink, ((size - ink.width) // 2, (size - ink.height) // 2))
    canvas = canvas.point(lambda v: 0 if v < 128 else 255)
    out_dir = face.glyphs / "variants"
    out_dir.mkdir(exist_ok=True)
    out = out_dir / f"{fname(glyph)}-sq{size}-m{int(margin * 100)}.png"
    canvas.save(out)
    rec = {"glyph": glyph, "variant": str(out.relative_to(face.dir)), "size": size, "margin": margin,
           "scale": round(scale, 4), "sha256": _sha256(out)}
    face.log_event("frame", **rec)
    return rec


def cast_arrow_ingest(face: Face, glyph: str, from_svg: str, model: str | None = None,
                      task_id: str | None = None, creation_id: str | None = None,
                      input_png: str | None = None) -> dict:
    """Record an Arrow result. svg/arrow/<glyph>.svg is always the latest attempt;
    every attempt is also kept under svg/arrow/attempts/ keyed by task id."""
    face.ensure_layout()
    src = Path(from_svg)
    png = Path(input_png) if input_png else face.glyphs / f"{fname(glyph)}.png"
    dest = face.svg_arrow / f"{fname(glyph)}.svg"
    shutil.copyfile(src, dest)
    attempts = face.svg_arrow / "attempts"
    attempts.mkdir(exist_ok=True)
    n = 1 + sum(1 for p in attempts.glob(f"{fname(glyph)}-*.svg"))
    keep = attempts / f"{fname(glyph)}-{n:02d}-{(task_id or 'notask')[:8]}.svg"
    shutil.copyfile(src, keep)
    stats = path_stats(svg_to_path(dest))
    rec = {"glyph": glyph, "engine": "arrow", "attempt": n, "model": model, "task_id": task_id,
           "creation_id": creation_id, "input": str(png.resolve().relative_to(face.dir.resolve())),
           "input_sha256": _sha256(png), "output": str(dest.relative_to(face.dir)),
           "kept_as": str(keep.relative_to(face.dir)), "viewbox": svg_viewbox(dest), **stats}
    face.log_event("cast", **rec)
    return rec


def _fit_to_box(path, target_bbox: tuple[int, int, int, int]) -> tuple[float, float, float, float]:
    """Transform mapping the path's bounds onto target_bbox (uniform-ish: separate sx, sy)."""
    l, t, r, b = path.bounds
    tx0, ty0, tx1, ty1 = target_bbox
    sx = (tx1 - tx0) / (r - l)
    sy = (ty1 - ty0) / (b - t)
    return (sx, sy, tx0 - l * sx, ty0 - t * sy)


def diff(face: Face, glyphs: list[str] | None = None) -> dict:
    """Ink-mask comparison. Each trace is bbox-fitted onto the scan's ink bbox so
    the metric is shape fidelity, independent of how each engine framed its output."""
    results = []
    for g in _glyph_list(face, glyphs):
        png = face.glyphs / f"{fname(g)}.png"
        scan = np.asarray(Image.open(png).convert("L")) < 128
        size = (scan.shape[1], scan.shape[0])
        scan_bbox = bbox_of_mask(scan)
        masks = {}
        stats = {}
        for engine, d in (("potrace", face.svg_potrace), ("arrow", face.svg_arrow)):
            svg = d / f"{fname(g)}.svg"
            if not svg.exists():
                continue
            path = svg_to_path(svg)
            masks[engine] = rasterize(path, size, _fit_to_box(path, scan_bbox))
            stats[engine] = path_stats(path)

        def iou(a, b):
            return float((a & b).sum() / max(1, (a | b).sum()))

        rec = {"glyph": g, "scan_ink_px": int(scan.sum()), "engines": list(masks)}
        for e, m in masks.items():
            rec[f"{e}_iou_scan"] = round(iou(m, scan), 4)
            rec[f"{e}_ink_px"] = int(m.sum())
            rec[f"{e}_points"] = stats[e]["points"]
            rec[f"{e}_contours"] = stats[e]["contours"]
        # per-region scoring: fit each independent ink region onto the scan bbox
        # and keep the best, so stray shapes (a bar, a speck) don't sink the glyph.
        for e, d in (("potrace", face.svg_potrace), ("arrow", face.svg_arrow)):
            svg = d / f"{fname(g)}.svg"
            if not svg.exists():
                continue
            # regions per drawn ink shape (pre-union), so a plinth that touches the
            # glyph in the flattened result is still scored as its own shape
            regs = [r for kind, shape in svg_shapes(svg) if kind == "ink" for r in regions(shape)]
            best = None
            for r in regs:
                m = rasterize(r, size, _fit_to_box(r, scan_bbox))
                score = iou(m, scan)
                if best is None or score > best[0]:
                    best = (score, r, m)
            if best:
                rec[f"{e}_regions"] = len(regs)
                rec[f"{e}_best_region_iou_scan"] = round(best[0], 4)
                rec[f"{e}_best_region_contours"] = path_stats(best[1])["contours"]
                masks[f"{e}_best"] = best[2]
        if "potrace_best" in masks and "arrow_best" in masks:
            rec["arrow_best_iou_potrace_best"] = round(iou(masks["arrow_best"], masks["potrace_best"]), 4)
        if "potrace" in masks and "arrow" in masks:
            rec["arrow_iou_potrace"] = round(iou(masks["arrow"], masks["potrace"]), 4)
            rec["arrow_minus_potrace_px"] = int((masks["arrow"] & ~masks["potrace"]).sum())
            rec["potrace_minus_arrow_px"] = int((masks["potrace"] & ~masks["arrow"]).sum())
        face.log_event("diff", **rec)
        results.append(rec)
        (face.proofs / f"{fname(g)}_diff.json").write_text(json.dumps(rec, indent=2))
    return {"face": face.name, "diff": results}
