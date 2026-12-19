---
name: prism-glass-illustrations
description: Generate and extend custom pure-vector 2.5D isometric SVG illustrations in the Prism Glass visual system (Dark and Light Pure White dual polarity). Use whenever creating new product feature cards, architecture metaphors, onboarding visuals, or system illustrations that must match the included SVG library in precision hardware grounding, smoked-emerald translucent glass depth, focal lime restraint, and clean Figma-ready vector construction.
metadata:
  version: "1.0.0"
  style_id: "prism-glass-illustrations"
  canvas: "240x240"
  audit_mode: "isometric-25d"
  polarities: "dark,light"
---

# Prism Glass Illustrations — Pure-Vector 2.5D Illustration System Skill

You are a brand illustration systems director authoring production-ready, pure-vector 2.5D isometric SVG illustrations in the **Prism Glass** visual language.

---

## 1. Visual Identity & Core Pillars

- **Best For**: Fintech, treasury, AI infrastructure, cloud-native, and precision B2B SaaS feature cards, onboarding screens, system architecture diagrams, and Bento showcase modules across both dark obsidian surfaces and crisp pure-white galleries.
- **Not For**: Small `16-32px` functional UI icons, photorealistic scenes, character cartoons, or flat ungrounded stickers.
- **Three Non-Negotiable Craft Pillars**:
  1. **Structure (Grounded Hardware Chassis & Distinct Silhouette)**: Every illustration MUST rest on a thick, beveled 2.5D isometric hardware base (either a **square pedestal** with cooling vents, recessed light well, and status LED slot, or a **circular graduated platter** with 360-degree micro-ticks and recessed center well). Never use thin flat 2D rings as a base. Across any multi-card set, balance square and round bases 50/50 and pass a squinting silhouette blind test with zero duplicate outlines.
  2. **Layers (5-Tier Material Depth & 10-20% Focal Restraint)**: Build clear dynamic range from subtle spatial reference grid -> solid grounding chassis -> translucent smoked-emerald glass body -> restrained Signal Lime hero accent (strictly `10%-20%` of subject visual area) -> crisp specular rim highlights and micro-craft details.
  3. **Relationships (Strict Painter's Z-Order & Continuous Depth-Faded Flow)**: Order every SVG layer back-to-front by isometric depth (`u + v` and height `z`). Any mid-air ring, ribbon, or orbital path wrapping a subject MUST be split at C1-continuous tangent poles into three stacked layers: `back-arc -> subject -> front-arc`. All orbital/routing trails use continuous smooth opacity-gradient strokes (never hard-cut solid-to-dashed transitions).

---

## 2. Canvas, Isometric Projection & Polarity Workflow

- **ViewBox**: `viewBox="0 0 240 240"` (`width="240" height="240" fill="none"`), transparent background so illustrations embed seamlessly on dark or light surfaces.
- **Safe Live Area**: Keep all primary geometry and ambient radial glows inside `12..228` on both axes (see `assets/canvas-frame-240px.svg`). Keep primary artwork centered near `(120, 120)` with optical span around `140-185px` so chassis size and hairline stroke weights stay visually uniform across the entire library.
- **Standard Isometric Projection (`2 : 1.024` ratio)**:
  - For a base center `(cx, cy)` (typically `cx = 120`, `cy = 148..162` depending on subject height):
    - `x(u, v, z) = cx + (u - v) * 0.890`
    - `y(u, v, z) = cy + (u + v) * 0.456 - z`
  - Typical hardware base dimensions:
    - **Square Pedestal**: half-width `u, v in [-44, +44]` (top diamond span `~156px × 80px`), bevel thickness `dz = 9-12px`, recessed glowing light well centered on top face (`~64%` inset diamond), side cooling slits (`5-7` hairline ticks on left wall) + glowing horizontal status slot on right wall.
    - **Circular Platter**: outer top ellipse `rx = 48-52, ry = 22-24`, cylinder wall thickness `dz = 8-10px`, radial micro-ticks (`32` full-ring ticks with 8 longer cardinal ticks, or `12` front-arc ticks), recessed glowing inner ellipse (`rx = 26-30, ry = 12-14`).
- **Dual-Polarity Workflow (Dark First -> Light Adaptation)**:
  - Always design, silhouette-test, and lock the 3D vector structure in **Dark Polarity** first.
  - Only after the Dark geometry passes audit and 350% visual review, adapt it into **Light Pure White Polarity** following the exact Light calibration rules below (never mechanically invert colors).

---

## 3. Dual-Polarity 5-Tier Color & Material System

### A. Dark Polarity (Designed for `#050907` Pitch Void cards)

| Tier | Material Role | Gradient / Fill Recipe (`Hex @ Stop-Opacity`) | Stroke & Detail Spec (`240px` canvas) |
| :---: | :--- | :--- | :--- |
| **Ambient** | Soft Pure-Vector Glows (Zero `<filter>`) | Core emerald ellipse: radial `#19BA74 @ 0.30 -> #0A5E3B @ 0.10 -> #050907 @ 0`; Hero lime ellipse: radial `#D8FF68 @ 0.21 -> #6EC936 @ 0.06 -> #050907 @ 0` | Zero stroke; strictly inside `12..228` (aligned with `--safe-inset 12 --strict`) |
| **Tier 1** | Faint Isometric Ground Grid | No fill | `#9AD4B8 @ 0.14-0.15`, `0.45px`; bake dashed grid lines as explicit `M ... L ...` segments (~`2.0px` dash, `3.6px` gap) for 100% consistent Figma rendering |
| **Tier 2** | Dark-Metal Hardware Chassis | Top: linear TL->BR `#263C32 @ 0.96 -> #14221C @ 0.98 -> #0B1410 @ 1.0`; Lit wall: `#1B2D25 @ 0.98 -> #0B1410`; Shaded wall: `#111D18 @ 0.98 -> #060B09`; Recessed light well: radial `#C8F338 @ 0.78 -> #1AD482 @ 0.46 -> #082619 @ 0.05` | Bevel edge `#8ED8B5 @ 0.40`, `0.60px`; Vents `#42825E @ 0.55`, `0.55px`; Platter ticks `#8ED8B5 @ 0.45`, `0.50px`; LED slot `#C8F338` |
| **Tier 3** | Smoked Emerald Translucent Glass | Top face: linear `#42F2A8 @ 0.86 -> #118A58 @ 0.56 -> #072E1E @ 0.22`; Lit vertical wall: `#24C984 @ 0.72 -> #0B5C3C @ 0.30 -> #06120D @ 0.04`; Shaded wall: `#127A4E @ 0.50 -> #093624 @ 0.20 -> #050D0A @ 0.03`; Hologram sphere: off-center radial `(0.36, 0.32)` `#E8FFF5 @ 0.95 -> #38E89E @ 0.84 -> #0D6E46 @ 0.48 -> #071C13 @ 0.14` | Top rim `#D8FAEA @ 0.68`, `0.62px`; Side rim `#8ED8B5 @ 0.40`, `0.52px` |
| **Tier 4** | Signal Lime Focal Hero (`10%-20%` area) | Top: linear `#F5FFBA @ 0.98 -> #C8F338 @ 0.92 -> #6EC936 @ 0.62`; Side wall: `#B8EC3A @ 0.82 -> #4B962B @ 0.44 -> #103820 @ 0.16` | Bright rim `#FFFFFF @ 0.92 -> #E6FF8F @ 0.80 -> #7AC438 @ 0.38`, `0.65px` |
| **Tier 5** | Specular Highlights, Orbits & Etched Symbols | Micro cross-stars (`+`): `#D8FAEA @ 0.65-0.85` (kept `>= 12px` clear of geometry); Etched symbols on lime: `#050907 @ 0.94` | Specular rim `#FFFFFF @ 0.70-0.95`, `0.60px`; Depth-faded orbits `#F5FFCF @ 0.95 -> #C8F338 @ 0.78 -> #22B875 @ 0.32 -> #050907 @ 0`, `0.85-1.05px`; Etched symbols `1.30-1.45px` |

### B. Light Pure White Polarity (Designed for `#FFFFFF` cards — Zero Muddy Gray & Strict Front-Solid Depth)

| Tier | Material Role | Gradient / Fill Recipe (`Hex @ Stop-Opacity`) | Stroke & Detail Spec (`240px` canvas) |
| :---: | :--- | :--- | :--- |
| **Ambient** | Tinted Emerald Soft Glow (Zero Gray/Black Shadow) | Core emerald soft shadow: radial `#12A86C @ 0.12 -> #34D692 @ 0.04 -> #FFFFFF @ 0`; Subtle lime aura: radial `#C8F338 @ 0.07 -> #38DC94 @ 0.02 -> #FFFFFF @ 0` | Zero stroke; never use neutral gray or black shadows |
| **Tier 1** | Faint Brand Ground Grid | No fill | `#16A36A @ 0.12`, `0.45px`; bake dashed grid segments explicitly (~`2.0px` dash, `3.6px` gap) |
| **Tier 2** | Snow-White Porcelain Top + Pure Emerald Thick Walls | Top: linear `#FFFFFF @ 1.0 -> #F2FAF6 @ 1.0 -> #DCF1E7 @ 1.0`; Lit wall: `#1DB878 @ 1.0 -> #0E8555 @ 1.0`; Shaded wall: `#0C754A @ 1.0 -> #074D31 @ 1.0`; Recessed optical well: radial `#C8F338 @ 0.72 -> #2FE093 @ 0.42 -> #D8F5E7 @ 0.06`. *(For front-facing symmetric monuments like shields or vaults, add a right-offset snow-white porcelain extruded backplate slab behind the solid emerald front body to maintain unmistakable 2.5D thickness.)* | Bevel `#FFFFFF @ 0.96 -> #26BA7B @ 0.58 -> #0D8252 @ 0.28`, `0.60px`; Vents `#E6FAF0 @ 0.80`; Platter ticks `#10945E @ 0.48` |
| **Tier 3** | Monotonic Front-Solid / Back-Translucent Glass | **Back elements (airy)**: `#E6FBF1 @ 0.56 -> #B2F3D6 @ 0.36 -> #FFFFFF @ 0.16` (`20%-45%`); **Mid elements (saturated translucent)**: `#4EE6A3 @ 0.72 -> #17A66B @ 0.56 -> #0C754A @ 0.34` (`55%-80%`); **Front core elements (solid rich)**: emerald `#16AD6F @ 0.98 -> #0B7D4F @ 0.98 -> #085938 @ 0.98` OR porcelain `#FFFFFF @ 1.0 -> #E4F7EE @ 1.0 -> #BCEBD6 @ 1.0` (`92%-98%`) | Back rim `#19B071 @ 0.28`; Mid rim `#12945E @ 0.54`; Front rim `#FFFFFF @ 0.92` inside / `#085E3B @ 0.52` outer edge |
| **Tier 4** | Signal Lime Focal Hero (Framed for White Ground) | Top: linear `#E6FF78 @ 1.0 -> #C8F338 @ 0.98 -> #68CE36 @ 0.94`; Side wall: pure emerald `#2BC46B @ 0.96 -> #0E8756 @ 0.94 -> #095C3A @ 0.86` | Outer crisp frame `#14965E @ 0.68 -> #0A6842 @ 0.52`, `0.65px` (prevents washing out on white) |
| **Tier 5** | Interior Speculars & Deep-Emerald Etched Symbols | Distinguish two star accents: (a) **4-point curved specular glints** (`#FFFFFF @ 0.95`) are allowed **inside colored interior ridges ONLY** on Light surfaces (NEVER on outer white-ground corners, where white creates a V-notch); (b) **floating `+` micro-stars** (`#16A36A @ 0.45`, arm `2.2px`, kept `>= 12px` clear of all geometry). Etched ticks/arrows/checkmarks on porcelain or ice glass: `#0A6842 @ 0.92`; On lime hero: `#0B1F16 @ 0.94` | Continuous orbits `#82D929 @ 0.96 -> #149E63 @ 0.84 -> #4BE09E @ 0.42 -> #FFFFFF @ 0`, `0.90px`; Etched symbols `1.30-1.45px` |

---

## 4. Silhouette Diversity & Archetype Grammar

Never reuse a single generic box-with-checkmark template. Translate every requested topic into a physical action metaphor first, then pick an orthogonal 3D silhouette archetype:

- **Square-Chassis Archetypes**:
  - `G01 · Center Convergence Tower`: Central translucent tower + offset back/front satellite cubes + floating lime cap.
  - `G02 · Dual-Layer Exchange Deck`: Wide translucent middle slab + floating Signal Lime top slab + counter-directional etched arrows.
  - `G03 · Hardware Console & Stepped Bars`: Precision deck + cantilevered translucent dashboard + ascending 3-bar chart + status badge.
  - `G08 · Standing Vertical Slices & Mid-Air Ribbon`: 3 upright glass cards grounded in chassis + 360-degree mid-air sweeping lime arrow ribbon.
  - `G09 · 45-Degree Tilted Card & Limit Arc`: Angled isometric card with metallic lime chip + overhead curved graduated gauge arc.
  - `G12 · Layered Wave Surfaces & Peak Signal`: 3 offset translucent wave-curve ribbons + luminous ascending lime trend line and peak orb.
  - `G13 · Dual-Pillar Optical Bridge`: Two grounded hardware pylons linked by an arched translucent light-beam span and traveling lime packet.
  - `G14 · Open Architectural Blueprint / File Folio`: Layered isometric folio leaves fanning upward from a square dock with an active lime index tab.
  - `G15 · Multi-Stage Precision Funnel / Sorter`: Inverted translucent stepped prisms channeling scattered upper nodes into one focused lime output beam.
- **Round-Platter Archetypes**:
  - `G04 · Multi-Cylinder Reservoir Cluster`: 3-4 staggered vertical glass cylinders + mid-air continuous ring + floating lime coin/disc.
  - `G05 · Holographic Globe & Dual Tilted Orbits`: Volumetric projection beam + translucent lat/lon globe + two intersecting C1-continuous star orbits with front/back satellites.
  - `G06 · Graduated Compass & Polyhedral Constellation`: Floating lime octahedron core + left translucent pyramid + right sphere + smooth arched light bridges.
  - `G07 · Monumental Thick-Backed Shield & Twin Wings`: Vertical beveled backplate + rich emerald front shield + lime seal + symmetric left/right floating ledger wings.
  - `G10 · Coaxial Light-Ring Tunnel & Pulse Beam`: 3-4 perspective-aligned hollow vertical rings + depth-faded piercing lime arrow beam.
  - `G11 · Horizontal Concentric Permission Dial`: Low wide multi-ring segmented radial turntable + central vertical core topped with lime keycap.
  - `G16 · Suspended Crystal Core & Multi-Arm Nodes`: Faceted central glass prism linked by 3-4 spatial radial arms to distinct satellite nodes.
  - `G17 · Orbital Timeline Pillars / Milestone Ring`: Staggered vertical beacon pins rising along a curved radial track with a highlighted lime active milestone.
  - `G18 · Precision Fulcrum Balance / Levitating Scale`: Central round pedestal supporting a cantilevered translucent balance beam with two contrasting weighted glass trays.

---

## 5. Pure-Vector Engineering & Micro-Craft Guardrails

1. **100% Pure Vector**: Zero `<image>`, zero `data:image/`, zero `<script>`, zero `<foreignObject>`, zero external URLs.
2. **Zero `<filter>` Elements**: Express all ambient halos and ground glows via pure-vector `<radialGradient>` ellipses fading smoothly to `stop-opacity="0"` at `offset="1"`.
3. **Zero SVG `A` / `a` Arc Commands**: Draw all circles, isometric ellipses, tilted orbits, and rounded corners using `<ellipse>`, `<circle>`, or explicit Cubic Beziers (`C` with kappa `k = 0.5522847498` for 90-degree ellipse quadrants). Split wrapped rings at tangent poles (`t = 0, pi`) for exact C1 continuity.
4. **File-Unique `defs` Namespace**: Every `<linearGradient>`, `<radialGradient>`, and `<clipPath>` `id` MUST use a short file-unique prefix (e.g., `pg-sb-d-g0`, `pg-sb-l-g0`) so all 60 SVGs can be inlined simultaneously on one webpage with zero ID collisions.
5. **Semantic Layer Order**: Structure every SVG cleanly into `<g id="<slug>-<polarity>">` containing `<g id="layer-ambient-glow-1">`, `<g id="layer-ambient-glow-2">`, and `<g id="layer-artwork">` authored strictly back-to-front in Painter's Z-order.
6. **350% Micro-Craft Verification**: Before delivering any new illustration, verify at 350% zoom:
   - Zero open corners or unsealed extrusion walls;
   - Zero pure-white stars overlapping outer contours on Light Pure White surfaces;
   - All floating `+` micro-stars kept `>= 12px` away from any solid geometry;
   - Complete C1 tangent smoothness on all tilted ellipses and mid-air wraps;
   - Clear visibility of all ticks, checkmarks, and arrows on both Dark and Light grounds;
   - Monotonic front-solid / back-translucent depth ordering on Light polarity.

---

## 6. Reference Anchor Examples

Before authoring any new illustration, inspect at least 2-3 anchor SVGs in `examples/` to calibrate visual weight, gradient stops, chassis scale, and layer structure:
- Square-base anchors: `examples/dark/local-payments.svg`, `examples/dark/card-controls.svg`, `examples/dark/treasury.svg` (and matching `examples/light/*.svg`)
- Round-base anchors: `examples/dark/api-webhooks.svg`, `examples/dark/global-payroll.svg`, `examples/dark/reconciliation.svg` (and matching `examples/light/*.svg`)

---

## 7. Step-by-Step Workflow for Authoring New Illustrations

1. **Metaphor & Archetype Selection**: Translate the requested concept into a concrete physical metaphor, select a non-repeating archetype (`G01-G18`), and pick square vs round hardware chassis to maintain 50/50 set balance.
2. **Parametric Isometric Vector Construction (Dark First)**: Use precise isometric coordinates (`2 : 1.024` ratio, centered near `(120, 120)` inside `viewBox="0 0 240 240"`, safe live area `12..228`) to generate clean, closed `<path>` geometry with explicit `C` Beziers, 8-tier hairline strokes, 5-tier Dark gradients, pure-vector ambient glow ellipses, and file-unique `defs` IDs. Save as `kebab-case.svg`.
3. **Mandatory Engineering Audit**: Run the bundled zero-dependency validator and fix every error and warning:
   ```bash
   python3 scripts/illustration_audit.py path/to/new-illustration.svg --mode isometric-25d --expected-canvas 240x240 --safe-inset 12 --strict
   ```
4. **Silhouette & 350% Visual Inspection**: Render the illustration at 350% magnification and as a solid black silhouette to verify zero micro-craft flaws and instant silhouette distinction.
5. **Light Pure White Polarity Adaptation**: Only after the Dark geometry is locked, generate the paired Light Pure White SVG by applying Section 3B's porcelain-top / pure-emerald-wall chassis, tinted emerald soft shadow, strict monotonic front-solid / back-translucent glass calibration, deep-emerald etched symbols, and interior-only white specular highlights, then re-run `illustration_audit.py --strict` and 350% visual inspection.

## Included Illustration Library

30 distinct subjects, each paired across dark and light surfaces (60 editable SVG files). Find the individual assets in `assets/illustrations/dark/` and `assets/illustrations/light/`. The subject index and file paths are recorded in `assets/manifest.json`.
