#!/usr/bin/env python3
"""
illustration_audit.py — Zero-Dependency Pure-Vector SVG Illustration Auditor
Self-contained Python 3 validator suitable for both design validation and client skill packages.

Validates pure-vector SVG illustrations for structural hygiene, Figma safety,
multi-SVG inline DOM safety, and style consistency:
  - Valid positive viewBox
  - Zero forbidden tags (<image>, <foreignObject>, <script>, <iframe>, <video>, <audio>)
  - Zero external HTTP(S) links or embedded raster data URIs
  - Zero fragile <filter> dependencies (configurable via --allow-filters)
  - Optional SVG arc ('A'/'a') guard for isometric/tilted-ellipse Figma safety
  - Transparent-canvas backdrop guard (configurable via --background-mode)
  - Undefined url(#id) detection & duplicate defs ID checks (intra-file & cross-file!)
  - Primitive budget & heuristic bounding-box / safe-area margin check
  - Supports individual files or recursive directory scans
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import xml.etree.ElementTree as ET
from collections import defaultdict
from pathlib import Path
from typing import Any

PRIMITIVE_TAGS = {"path", "rect", "circle", "ellipse", "polygon", "polyline", "line"}
FORBIDDEN_TAGS = {"image", "foreignObject", "script", "iframe", "video", "audio"}
DEFS_ID_TAGS = {
    "linearGradient",
    "radialGradient",
    "clipPath",
    "mask",
    "pattern",
    "filter",
    "symbol",
}
VALID_MODES = [
    "isometric-25d",
    "flat-editorial",
    "print-collage",
    "line-duotone",
    "geometric-expressive",
]
URL_REF_RE = re.compile(r"url\(\s*#([^)\s]+)\s*\)")
ARC_CMD_RE = re.compile(r"[Aa]\s*[-+]?(?:\d|\.)")
EXTERNAL_URL_RE = re.compile(r"(?:href|src)\s*=\s*[\"']\s*https?://", re.IGNORECASE)
DATA_IMAGE_RE = re.compile(r"data:image/", re.IGNORECASE)


def local_name(tag: str) -> str:
    return tag.split("}", 1)[-1] if "}" in tag else tag


def parse_viewbox(vb: str | None) -> tuple[float, float, float, float] | None:
    if not vb:
        return None
    parts = re.split(r"[\s,]+", vb.strip())
    if len(parts) != 4:
        return None
    try:
        return (float(parts[0]), float(parts[1]), float(parts[2]), float(parts[3]))
    except ValueError:
        return None


def _parse_float(val: str | None) -> float | None:
    if val is None:
        return None
    m = re.match(r"^\s*([-+]?(?:\d+\.?\d*|\.\d+))", val)
    return float(m.group(1)) if m else None


def _estimate_path_bbox(d: str) -> tuple[float, float, float, float] | None:
    """Lightweight heuristic bounding box for absolute/relative SVG path commands."""
    tokens = re.findall(r"[A-Za-z]|[-+]?(?:\d+\.?\d*|\.\d+)(?:[eE][-+]?\d+)?", d)
    if not tokens:
        return None
    xs: list[float] = []
    ys: list[float] = []
    cx, cy = 0.0, 0.0
    sx, sy = 0.0, 0.0
    idx = 0
    cmd = ""

    def next_num() -> float | None:
        nonlocal idx
        if idx >= len(tokens):
            return None
        try:
            v = float(tokens[idx])
            idx += 1
            return v
        except ValueError:
            return None

    while idx < len(tokens):
        if re.match(r"^[A-Za-z]$", tokens[idx]):
            cmd = tokens[idx]
            idx += 1
            if cmd in {"Z", "z"}:
                cx, cy = sx, sy
                continue
        if not cmd:
            break

        if cmd in {"M", "L", "T"}:
            x, y = next_num(), next_num()
            if x is None or y is None:
                break
            cx, cy = x, y
            if cmd == "M":
                sx, sy = cx, cy
                cmd = "L"
            xs.append(cx)
            ys.append(cy)
        elif cmd in {"m", "l", "t"}:
            dx, dy = next_num(), next_num()
            if dx is None or dy is None:
                break
            cx += dx
            cy += dy
            if cmd == "m":
                sx, sy = cx, cy
                cmd = "l"
            xs.append(cx)
            ys.append(cy)
        elif cmd == "H":
            x = next_num()
            if x is None:
                break
            cx = x
            xs.append(cx)
            ys.append(cy)
        elif cmd == "h":
            dx = next_num()
            if dx is None:
                break
            cx += dx
            xs.append(cx)
            ys.append(cy)
        elif cmd == "V":
            y = next_num()
            if y is None:
                break
            cy = y
            xs.append(cx)
            ys.append(cy)
        elif cmd == "v":
            dy = next_num()
            if dy is None:
                break
            cy += dy
            xs.append(cx)
            ys.append(cy)
        elif cmd in {"C", "c"}:
            nums = [next_num() for _ in range(6)]
            if any(v is None for v in nums):
                break
            x1, y1, x2, y2, x, y = nums  # type: ignore[misc]
            if cmd == "c":
                x1 += cx
                y1 += cy
                x2 += cx
                y2 += cy
                x += cx
                y += cy
            xs.extend([x1, x2, x])
            ys.extend([y1, y2, y])
            cx, cy = x, y
        elif cmd in {"S", "s", "Q", "q"}:
            nums = [next_num() for _ in range(4)]
            if any(v is None for v in nums):
                break
            x1, y1, x, y = nums  # type: ignore[misc]
            if cmd in {"s", "q"}:
                x1 += cx
                y1 += cy
                x += cx
                y += cy
            xs.extend([x1, x])
            ys.extend([y1, y])
            cx, cy = x, y
        elif cmd in {"A", "a"}:
            nums = [next_num() for _ in range(7)]
            if any(v is None for v in nums):
                break
            rx, ry, _rot, _laf, _sf, x, y = nums  # type: ignore[misc]
            if cmd == "a":
                x += cx
                y += cy
            xs.extend([cx, x])
            ys.extend([cy, y])
            cx, cy = x, y
        else:
            break

    if not xs or not ys:
        return None
    return (min(xs), min(ys), max(xs), max(ys))


def _element_bbox(el: ET.Element) -> tuple[float, float, float, float] | None:
    tag = local_name(el.tag)
    if tag == "path":
        return _estimate_path_bbox(el.attrib.get("d", ""))
    if tag == "rect":
        x = _parse_float(el.attrib.get("x")) or 0.0
        y = _parse_float(el.attrib.get("y")) or 0.0
        w = _parse_float(el.attrib.get("width"))
        h = _parse_float(el.attrib.get("height"))
        if w is not None and h is not None:
            return (x, y, x + w, y + h)
    elif tag == "circle":
        cx = _parse_float(el.attrib.get("cx")) or 0.0
        cy = _parse_float(el.attrib.get("cy")) or 0.0
        r = _parse_float(el.attrib.get("r"))
        if r is not None:
            return (cx - r, cy - r, cx + r, cy + r)
    elif tag == "ellipse":
        cx = _parse_float(el.attrib.get("cx")) or 0.0
        cy = _parse_float(el.attrib.get("cy")) or 0.0
        rx = _parse_float(el.attrib.get("rx"))
        ry = _parse_float(el.attrib.get("ry"))
        if rx is not None and ry is not None:
            return (cx - rx, cy - ry, cx + rx, cy + ry)
    elif tag == "line":
        x1 = _parse_float(el.attrib.get("x1"))
        y1 = _parse_float(el.attrib.get("y1"))
        x2 = _parse_float(el.attrib.get("x2"))
        y2 = _parse_float(el.attrib.get("y2"))
        if None not in (x1, y1, x2, y2):
            return (min(x1, x2), min(y1, y2), max(x1, x2), max(y1, y2))  # type: ignore[type-var]
    elif tag in {"polygon", "polyline"}:
        nums = [float(n) for n in re.findall(r"[-+]?(?:\d+\.?\d*|\.\d+)", el.attrib.get("points", ""))]
        if len(nums) >= 4:
            xs = nums[0::2]
            ys = nums[1::2]
            return (min(xs), min(ys), max(xs), max(ys))
    return None


def _is_full_canvas_rect(
    el: ET.Element, vx: float, vy: float, vw: float, vh: float
) -> bool:
    if local_name(el.tag) != "rect":
        return False
    fill = (el.attrib.get("fill") or "").strip().lower()
    if fill in {"none", "transparent"}:
        return False
    x = _parse_float(el.attrib.get("x")) or 0.0
    y = _parse_float(el.attrib.get("y")) or 0.0
    w = _parse_float(el.attrib.get("width")) or 0.0
    h = _parse_float(el.attrib.get("height")) or 0.0
    if el.attrib.get("width", "").strip() == "100%":
        w = vw
    if el.attrib.get("height", "").strip() == "100%":
        h = vh
    return (
        abs(x - vx) <= max(2.0, vw * 0.02)
        and abs(y - vy) <= max(2.0, vh * 0.02)
        and w >= vw * 0.96
        and h >= vh * 0.96
    )


def audit_svg(
    svg_path: Path,
    mode: str = "isometric-25d",
    background_mode: str = "transparent",
    safe_inset: float | None = None,
    allow_filters: bool = False,
    forbid_arcs: bool | None = None,
    max_primitives: int = 320,
    expected_canvas: tuple[float, float] | None = None,
) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []

    raw = svg_path.read_text(encoding="utf-8", errors="ignore")
    if DATA_IMAGE_RE.search(raw):
        errors.append("Embedded raster `data:image/` found; pure vector SVGs only.")
    if EXTERNAL_URL_RE.search(raw):
        errors.append("External HTTP(S) asset reference found inside SVG.")
    if re.search(r"@import\b", raw, flags=re.IGNORECASE):
        errors.append("CSS `@import` found inside SVG.")

    try:
        root = ET.fromstring(raw)
    except ET.ParseError as exc:
        return {
            "file": str(svg_path),
            "passed": False,
            "errors": [f"XML parse error: {exc}"],
            "warnings": [],
            "stats": {},
            "defs_ids": [],
        }

    if local_name(root.tag) != "svg":
        errors.append(f"Root element must be <svg>, found <{local_name(root.tag)}>.")

    vb = parse_viewbox(root.attrib.get("viewBox"))
    if vb is None:
        errors.append("Missing or invalid `viewBox` attribute.")
        vx, vy, vw, vh = 0.0, 0.0, 240.0, 240.0
    else:
        vx, vy, vw, vh = vb
        if vw <= 0 or vh <= 0:
            errors.append(f"Invalid non-positive viewBox dimensions: {vb}")
        if expected_canvas is not None:
            ew, eh = expected_canvas
            if abs(vw - ew) > 0.5 or abs(vh - eh) > 0.5:
                errors.append(
                    f"viewBox size ({vw:g}x{vh:g}) does not match expected canvas ({ew:g}x{eh:g})."
                )

    if forbid_arcs is None:
        forbid_arcs = mode == "isometric-25d"

    all_ids: list[str] = []
    defs_ids: list[str] = []
    id_counts: dict[str, int] = defaultdict(int)
    referenced_ids: set[str] = set()
    primitive_count = 0
    arc_paths = 0
    filter_count = 0
    empty_groups = 0
    in_defs_stack: set[int] = set()

    # Track elements inside <defs>/<clipPath>/<mask>/<pattern> so we do not count clip rects as artwork
    parent_map = {child: parent for parent in root.iter() for child in parent}

    def is_inside_non_rendering(el: ET.Element) -> bool:
        cur = parent_map.get(el)
        while cur is not None:
            if local_name(cur.tag) in {"defs", "clipPath", "mask", "pattern", "symbol"}:
                return True
            cur = parent_map.get(cur)
        return False

    bboxes: list[tuple[float, float, float, float]] = []

    for el in root.iter():
        tag = local_name(el.tag)
        if tag in FORBIDDEN_TAGS:
            errors.append(f"Forbidden element <{tag}> found; pure vector only.")

        if tag == "filter":
            filter_count += 1
            if not allow_filters:
                errors.append(
                    "Found <filter> element; avoid fragile SVG filters and use pure-vector gradients instead."
                )

        el_id = el.attrib.get("id")
        if el_id:
            all_ids.append(el_id)
            id_counts[el_id] += 1
            if tag in DEFS_ID_TAGS:
                defs_ids.append(el_id)

        for attr_val in el.attrib.values():
            for ref in URL_REF_RE.findall(attr_val):
                referenced_ids.add(ref)
            if "filter" in el.attrib and not allow_filters:
                # Caught once via filter_count or if external/broken
                pass

        if tag == "g" and len(list(el)) == 0:
            empty_groups += 1

        if tag in PRIMITIVE_TAGS and not is_inside_non_rendering(el):
            primitive_count += 1
            if background_mode == "transparent" and _is_full_canvas_rect(el, vx, vy, vw, vh):
                errors.append(
                    "Full-canvas opaque <rect> backdrop found under `background_mode=transparent`."
                )
            if tag == "path":
                d_str = el.attrib.get("d", "")
                if ARC_CMD_RE.search(d_str):
                    arc_paths += 1
            # Only compute heuristic bbox when no complex transform shifts coordinate space
            if not el.attrib.get("transform"):
                bb = _element_bbox(el)
                if bb is not None and not _is_full_canvas_rect(el, vx, vy, vw, vh):
                    bboxes.append(bb)

    for dup_id, cnt in id_counts.items():
        if cnt > 1:
            errors.append(f"Duplicate id=`{dup_id}` appears {cnt} times within file.")

    defined_set = set(all_ids)
    for ref in sorted(referenced_ids):
        if ref not in defined_set:
            errors.append(f"Broken internal reference `url(#{ref})` — target id not defined.")

    if primitive_count == 0:
        errors.append("SVG contains 0 visible vector primitives.")
    elif primitive_count > max_primitives:
        warnings.append(
            f"High primitive count ({primitive_count} > {max_primitives}); inspect for bloated auto-trace paths."
        )

    if empty_groups > 0:
        warnings.append(f"Contains {empty_groups} empty <g> group(s); remove dead containers.")

    if arc_paths > 0:
        msg = (
            f"Found SVG arc command (`A`/`a`) in {arc_paths} path(s); "
            "use explicit cubic/quadratic Beziers (`C`/`Q`) to prevent Figma arc-flip regressions."
        )
        if forbid_arcs:
            errors.append(msg)
        else:
            warnings.append(msg)

    # Heuristic outer bounds & safe-area check (only on untransformed elements)
    bbox_summary = None
    if bboxes and vb is not None:
        min_x = min(b[0] for b in bboxes)
        min_y = min(b[1] for b in bboxes)
        max_x = max(b[2] for b in bboxes)
        max_y = max(b[3] for b in bboxes)
        bbox_summary = [round(min_x, 2), round(min_y, 2), round(max_x, 2), round(max_y, 2)]

        tol = 1.5
        if min_x < vx - tol or min_y < vy - tol or max_x > vx + vw + tol or max_y > vy + vh + tol:
            warnings.append(
                f"Geometry extends outside viewBox bounds: bbox={bbox_summary} vs viewBox=[{vx:g}, {vy:g}, {vx+vw:g}, {vy+vh:g}]."
            )
        if safe_inset is not None and safe_inset > 0:
            if (
                min_x < vx + safe_inset - tol
                or min_y < vy + safe_inset - tol
                or max_x > vx + vw - safe_inset + tol
                or max_y > vy + vh - safe_inset + tol
            ):
                warnings.append(
                    f"Artwork approaches/crosses safe inset ({safe_inset:g}px): bbox={bbox_summary}."
                )

    return {
        "file": str(svg_path),
        "passed": len(errors) == 0,
        "errors": errors,
        "warnings": warnings,
        "stats": {
            "viewBox": [vx, vy, vw, vh],
            "primitives": primitive_count,
            "defs_ids": len(defs_ids),
            "arc_paths": arc_paths,
            "filters": filter_count,
            "bbox": bbox_summary,
        },
        "defs_ids": defs_ids,
    }


def collect_svgs(targets: list[str]) -> list[Path]:
    found: list[Path] = []
    for raw in targets:
        p = Path(raw)
        if p.is_file() and p.suffix.lower() == ".svg":
            found.append(p)
        elif p.is_dir():
            found.extend(sorted(p.rglob("*.svg")))
    # Deduplicate preserving order
    seen: set[Path] = set()
    unique: list[Path] = []
    for f in found:
        rf = f.resolve()
        if rf not in seen:
            seen.add(rf)
            unique.append(f)
    return unique


def check_cross_file_defs_collisions(reports: list[dict[str, Any]]) -> list[str]:
    """Detect duplicate gradient/clipPath/mask IDs across multiple SVGs in the same library."""
    id_owners: dict[str, list[str]] = defaultdict(list)
    for rep in reports:
        fname = Path(rep["file"]).name
        for did in rep.get("defs_ids", []):
            id_owners[did].append(fname)
    collisions: list[str] = []
    for did, files in sorted(id_owners.items()):
        if len(files) > 1:
            sample = ", ".join(files[:4])
            more = f" (+{len(files) - 4} more)" if len(files) > 4 else ""
            collisions.append(
                f"Cross-file defs id collision `{did}` shared by {len(files)} SVGs ({sample}{more}). "
                "Prefix every gradient/clipPath ID with a file-unique slug."
            )
    return collisions


def main() -> int:
    ap = argparse.ArgumentParser(
        description="Zero-dependency pure-vector SVG illustration engineering auditor."
    )
    ap.add_argument("targets", nargs="+", help="SVG file(s) or directory(ies) to audit")
    ap.add_argument(
        "--mode",
        choices=VALID_MODES,
        default="isometric-25d",
        help="Illustration style audit profile (default: isometric-25d)",
    )
    ap.add_argument(
        "--background-mode",
        choices=["transparent", "card-ground", "any"],
        default="transparent",
        help="Whether full-canvas background rects are forbidden or allowed (default: transparent)",
    )
    ap.add_argument("--safe-inset", type=float, default=None, help="Optional safe-area inset in viewBox units")
    ap.add_argument("--expected-canvas", default=None, help="Optional expected WxH (e.g. 240x240 or 174x174)")
    ap.add_argument("--allow-filters", action="store_true", help="Allow <filter> elements")
    ap.add_argument("--allow-arcs", action="store_true", help="Allow SVG A/a arc commands even in isometric-25d mode")
    ap.add_argument("--forbid-arcs", action="store_true", help="Forbid SVG A/a arc commands in any mode")
    ap.add_argument("--max-primitives", type=int, default=320, help="Warning threshold for SVG primitives (default: 320)")
    ap.add_argument("--strict", action="store_true", help="Treat warnings and cross-file ID collisions as failures")
    ap.add_argument("--skip-cross-id-check", action="store_true", help="Skip cross-file defs ID collision check")
    ap.add_argument("--json", action="store_true", dest="as_json", help="Emit JSON report")
    args = ap.parse_args()

    svgs = collect_svgs(args.targets)
    if not svgs:
        sys.stderr.write("ERROR: No .svg files found in target path(s).\n")
        return 2

    expected_canvas: tuple[float, float] | None = None
    if args.expected_canvas:
        m = re.match(r"^\s*(\d+(?:\.\d+)?)\s*[xX]\s*(\d+(?:\.\d+)?)\s*$", args.expected_canvas)
        if not m:
            sys.stderr.write(f"ERROR: Invalid --expected-canvas `{args.expected_canvas}` (use WxH, e.g. 240x240).\n")
            return 2
        expected_canvas = (float(m.group(1)), float(m.group(2)))

    forbid_arcs: bool | None = None
    if args.forbid_arcs:
        forbid_arcs = True
    elif args.allow_arcs:
        forbid_arcs = False

    reports = [
        audit_svg(
            svg,
            mode=args.mode,
            background_mode=args.background_mode,
            safe_inset=args.safe_inset,
            allow_filters=args.allow_filters,
            forbid_arcs=forbid_arcs,
            max_primitives=args.max_primitives,
            expected_canvas=expected_canvas,
        )
        for svg in svgs
    ]

    cross_collisions = [] if (args.skip_cross_id_check or len(reports) < 2) else check_cross_file_defs_collisions(reports)

    total_errors = sum(len(r["errors"]) for r in reports)
    total_warnings = sum(len(r["warnings"]) for r in reports)
    passed_all = total_errors == 0 and (not args.strict or (total_warnings == 0 and len(cross_collisions) == 0))

    if args.as_json:
        print(
            json.dumps(
                {
                    "mode": args.mode,
                    "files_checked": len(reports),
                    "passed": passed_all,
                    "total_errors": total_errors,
                    "total_warnings": total_warnings,
                    "cross_file_id_collisions": cross_collisions,
                    "reports": reports,
                },
                indent=2,
            )
        )
        return 0 if passed_all else 1

    for rep in reports:
        status = "PASS" if (len(rep["errors"]) == 0 and (not args.strict or len(rep["warnings"]) == 0)) else "FAIL"
        name = Path(rep["file"]).name
        st = rep.get("stats", {})
        prim = st.get("primitives", 0)
        print(f"[{status}] {name} (primitives={prim}, errors={len(rep['errors'])}, warnings={len(rep['warnings'])})")
        for e in rep["errors"]:
            print(f"  ERROR: {e}")
        for w in rep["warnings"]:
            print(f"  WARN : {w}")

    if cross_collisions:
        level = "ERROR" if args.strict else "WARN "
        print(f"\nCross-file defs ID audit ({len(cross_collisions)} collision(s)):")
        for col in cross_collisions:
            print(f"  {level}: {col}")

    print(
        f"\nSummary: {len(reports)} SVG(s) checked | errors={total_errors} | "
        f"warnings={total_warnings} | cross_id_collisions={len(cross_collisions)} | "
        f"result={'PASS' if passed_all else 'FAIL'}"
    )
    return 0 if passed_all else 1


if __name__ == "__main__":
    raise SystemExit(main())
