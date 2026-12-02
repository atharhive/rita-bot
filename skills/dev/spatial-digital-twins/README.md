# spatial-digital-twins

How to build a 3D digital twin that survives scrutiny: separate the metric layer from the pretty layer, keep geometry honest about what was measured, and get Gaussian splats, PLY meshes and a navmesh into a WebGL scene without inventing precision.

## When to use

- Photogrammetry or splat captures need to become an interactive scene.
- A spatial demo has to state what is measured, what is inferred, and what is decoration.

## What's inside

- `SKILL.md` — the dual-layer architecture, metric truth rules, the reconstruction procedure, and pitfalls around scale, units and navmesh baking.
- `references/real-reconstruction-pipeline.md` — capture-to-scene pipeline notes.
- `references/accessibility-thresholds.md` — clearance and accessibility numbers with the standard each one comes from.

## Install

```bash
./install.sh --skill spatial-digital-twins
```

## Requirements

None to read. The pipeline references Three.js, PLY tooling and a splat renderer.
