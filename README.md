# Prism Glass Illustrations

[Preview the collection](https://intobrand.design/illustrations/prism-glass) · [Asset guide](references/assets.md) · [License](LICENSE.txt)

## Install the style skill

```sh
npx skills add intobrand/prism-glass-illustrations
```

Choose your agent when prompted. For the artwork alone, browse [assets](assets/) or download the [asset pack](https://intobrand.design/prism-glass-illustrations.zip).

## Version 1.0.0

A cohesive, production-ready pure-vector 2.5D isometric SVG illustration system and extensible AI design skill built for fintech, AI infrastructure, cloud platforms, and precision digital products — engineered natively for both **Dark** (`#050907`) and **Light Pure White** (`#FFFFFF`) surfaces.

## Key Characteristics

- **100% Pure Vector SVG**: Zero embedded rasters, zero fragile `<filter>` blur clipping, zero SVG `A` arc-flip issues, and file-unique gradient `id` namespaces so distinct illustrations do not share paint-server IDs. Use separate image elements if repeating an illustration.
- **Dual-Polarity Native**: Every subject ships as a calibrated pair — smoked emerald glass on dark-metal hardware for dark interfaces, and monotonic front-solid emerald glass on snow-white porcelain hardware with zero muddy gray for pure-white interfaces.
- **Extensible AI Design Skill**: Includes complete isometric projection math, 5-tier material tables, 18 silhouette archetypes, anchor SVG examples, and a zero-dependency validator so your AI agent can generate matching illustration #31, #32, and beyond on demand.

## What's Included

- **`SKILL.md`** — Full 2.5D isometric construction grammar, 5-tier Dark/Light palette recipes, silhouette diversity system, and validation workflow.
- **`spec.json`** — Machine-readable canvas, polarity, surface, and audit profile parameters.
- **`assets/canvas-frame-240px.svg`** — Physical `240x240` composition frame and safe-area guide.
- **`examples/dark/` & `examples/light/`** — Audited anchor SVGs (3 square-chassis + 3 round-chassis pairs) calibrating scale, gradients, and craft density.
- **`scripts/illustration_audit.py`** — Zero-dependency Python 3 validator to verify every newly generated SVG.

## Quick Start

### Use the SVG Files
Drop any SVG directly into Figma, React, Next.js, Vue, or static HTML. Every illustration uses a transparent `240x240` canvas and semantic `<g>` layers for effortless editing.

### Generate New Matching Illustrations
1. Point your AI design agent to `SKILL.md` in this directory.
2. Request the concepts you need (e.g., *"Create 3 new Prism Glass illustrations in Dark and Light polarity: usage-billing, team-invitations, data-export"*).
3. Validate the generated SVGs automatically:
   ```bash
   python3 scripts/illustration_audit.py path/to/generated/*.svg --mode isometric-25d --expected-canvas 240x240 --safe-inset 12 --strict
   ```

## License
Licensed under the intobrand Free Commercial License v1.0 (see `LICENSE.txt`). Free for personal and commercial projects; redistribution or resale as a standalone asset pack is prohibited.

## Included Illustration Library

30 distinct subjects, each paired across dark and light surfaces (60 editable SVG files). Find the individual assets in `assets/illustrations/dark/` and `assets/illustrations/light/`. The subject index and file paths are recorded in `assets/manifest.json`.
