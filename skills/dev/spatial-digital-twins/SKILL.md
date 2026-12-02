---
name: spatial-digital-twins
description: "3D digital twins: Gaussian splats, NavMesh, WebGL & PLY."
version: 1.0.0
author: Rita Bot contributors
license: MIT
platforms: [linux, macos, windows]
metadata:
  hermes:
    tags: [spatial-computing, digital-twins, threejs, webgl, gaussian-splatting, photogrammetry, navmesh, lidar-radar, 3d-modeling]
    category: software-development
    related_skills: [claude-design, popular-web-designs, architecture-diagram]
---

# Spatial Digital Twins Skill

Design and build browser-native, production 3D spatial digital twins from physical captures (photos/videos). Implements dual-layer spatial architecture (photometric radiance fields + discrete NavMesh collision geometry), interactive first-person roaming, LiDAR radar minimaps, client-side media ingestion, and Stanford `.PLY` export.

## When to Use

- Building 3D indoor digital twins for campus, facility, real estate, or spatial commerce applications.
- Implementing dual-layer WebGL spatial engines (photorealistic appearance decoupled from physical collision).
- Visualizing 3D Gaussian Splats or dense point clouds in the browser at 60 FPS.
- Creating first-person walkthroughs (WASD + pointer lock) with physical boundary collision.
- Building client-side image/video ingestion with Laplacian blur filtering, including the demo-only pseudo-depth path.
- Exporting downloadable 3D point cloud models in standard Stanford `.PLY` format.

## Architecture: The Dual-Layer Separation

Never couple visual rendering directly to physical collision constraints. Maintain two independent layers registered in a shared Cartesian $[X, Y, Z]$ world coordinate frame:

1. **Photometric Radiance Field Layer:**
   - 3D Gaussian Splats (40k–65k particles) or high-detail PBR meshes.
   - Provides view-dependent lighting, soft ambient occlusion, and texture reflection.
   - Optimized for WebGL/WebGPU fragment alpha blending at 60 FPS.
2. **Geometric NavMesh & Collision Layer:**
   - Polygon navmesh built from the reconstructed mesh with Recast and eroded by the agent radius ($0.30$–$0.40\text{m}$); coarse AABB proxies only for props too small to mesh.
   - Enforces human walkability: clamped eye-level height ($1.65\text{m}$), radius-derived clearance, step and slope limits, and obstacle clipping.
   - Executes Detour path queries with Catmull-Rom spline smoothing; the clearance figure is an output of the erosion, not a constant typed into the code.
3. **Semantic POI & Commerce Graph:**
   - Spatial Points of Interest indexed with 3D vectors $[X, Y, Z]$.
   - Contextual metadata cards, distance calculation, and interactive transactional modals (e.g. smart checkout / booking).

## Metric truth and honest geometry

- **A twin counts as reconstructed only with poses, dense depth in metres, novel-view appearance, and a surface you can collide with and measure.** Everything short of that is a particle effect: badge it "synthetic" in the UI and state it in the README status line.
- **Take scale from the geometry model, never from a post-hoc calibration.** Feed-forward metric reconstructors (MapAnything, VGGT-class) emit metres in one pass; COLMAP-style SfM is scale-free and must be calibrated against a known object. If the product measures, routes or audits, metric from the first stage is a requirement, not an upgrade.
- **Render inferred geometry differently from measured geometry.** Generative fill and completion are inference; colour or hatch them and label the legend. Blending a guess into a measured wall is the fastest way to lose a technical Q&A.

Real pipeline, model choices, licences, budgets and failure modes: `references/real-reconstruction-pipeline.md`.

## Procedure

1. **Capture & Preprocessing Protocol (SOP):**
   - 4K 60FPS video with manual shutter (1/120s) and locked 5600K white balance.
   - Closed-loop perimeter walk with 75–80% inter-frame visual overlap.
   - Filter frames before reconstruction using Laplacian sharpness variance:
     $$B_k = \operatorname{Var}(\Delta I_k) \ge \tau_{\text{blur}}$$
2. **Scene Assembly in Three.js:**
   - Coordinate convention: $Y$-up, $X$-lateral, $Z$-depth.
   - Standard materials: `MeshStandardMaterial` with roughness/metalness for PBR realism.
   - Point Cloud / Gaussian Splats: `THREE.Points` with `BufferGeometry` holding `position` and `color` Float32 arrays, `sizeAttenuation: true`.
3. **Dual-Mode Camera System:**
   - **First-Person Roam:** `PointerLockControls` or manual Euler look, WASD translation with velocity damping, and bounding box collision checks.
   - **Dollhouse Orbit:** Elevated isometric camera ($Y \approx 4.2\text{m}$, radius $\approx 6\text{m}$) orbiting the scene center with ceiling/wall cutaways.
4. **LiDAR Radar Minimap:**
   - Top-down 2D canvas displaying $(X, Z)$ room geometry, obstacle bounding boxes, and camera position with an active field-of-view (FOV) directional cone.
5. **Client-Side Media Ingestion & Rate Limiting (demo path only):**
   - Ingest uploaded photos or `.mp4` video via `<canvas>` keyframe sampling.
   - Enforce strict session quotas (e.g. max 3 conversions per session in `localStorage`) and file size caps (max 50MB) to prevent browser WebGL context crashes.
   - Projecting luminance into depth (`z = a + b·brightness + noise`) is a particle effect, not photogrammetry. Do not label it reconstruction, do not publish PSNR or latency numbers against a real pipeline, and gate it behind a visible synthetic badge — a reviewer who opens the shader finds it, and the finding discredits every honest claim in the project.
   - When the twin must be measured or navigated, use the capture → geometry → splats → mesh → navmesh pipeline in `references/real-reconstruction-pipeline.md`.
6. **Stanford `.PLY` Export:**
   - Generate standard ASCII `.ply` format headers with `element vertex N`, `property float x/y/z`, and `property uchar red/green/blue`.
   - Trigger instant download via `URL.createObjectURL(blob)`.

## Pitfalls

- **Module Bundling with Three.js**: In modular bundlers (Vite/ESBuild), auxiliary helper classes that construct geometries or materials will throw `ReferenceError: THREE is not defined` if `THREE` is not explicitly imported in that module (`import * as THREE from 'three'`). In addition, bind `window.THREE = THREE` at the main entry point to ensure global availability.
- **Vite Base Path for File/Static Hosting**: Always set `base: './'` in `vite.config.js`. Default absolute paths (`/assets/...`) break when previewed over `file:///` or served from subpaths and static tunnels.
- **Ephemeral Tunnels vs Production URLs**: Cloudflare Quick Tunnels (`*.trycloudflare.com`) terminate on process exit and change on reboot. Always provide a persistent static deployment (Vercel, GitHub Pages) for multi-day hackathon evaluations.
- **Memory Leaks in Dynamic Point Clouds**: When re-synthesizing point clouds from user uploads, always call `geometry.dispose()` and `material.dispose()` on previous meshes before replacing them; WebGL contexts crash on mobile devices after 3–4 uncollected 50k-point buffers.
- **Recast needs an explicit WASM init**: `recast-navigation-js` throws `"init" must be called before using any recast-navigation-js APIs` until `await init()` (exported from `recast-navigation`) resolves. Do it once behind a cached promise before generating a NavMesh.
- **Triangle winding decides walkability**: Recast classifies a surface by its normal, so a floor authored clockwise becomes a ceiling and the whole room generates zero walkable area. Box faces built with a consistent outward winding are fine; hand-written quads are not. Test with a top-down ASCII probe of `findClosestPoint` over a grid before blaming the planner.
- **Detour queries reject library Vector3 instances**: `computePath`/`findClosestPoint` silently fail when passed the library's own Vector3. Always convert to a plain `{x, y, z}` object first.
- **A profile is a geometry filter, not just a config value**: Recast's `walkableSlopeAngle` classifies walkability but can still leave a steep ramp climbable. To enforce an accessibility policy, strip triangles whose normal sits between the wall cutoff and the slope limit from the mesh before generation, and keep floors (normal.y ~ 1) and walls (normal.y ~ 0).
- **Spark PLY conventions need a visual check**: write standard 3DGS PLY (`f_dc`, log scales, logit opacity, 68 bytes/record) and confirm with one screenshot. Spark reads `rot_0..3` as `(x, y, z, w)`; INRIA exports write `(w, x, y, z)`, so identity is `(0, 0, 0, 1)` here and a swapped file renders as edge-on discs. Decode `f_dc` partially (`c ** 1.75 * 1.05`) rather than with an exact sRGB transform: a physically correct decode on an unlit splat scene produces a frame that reads as black. Isotropic splats with random rotation are the safe baseline for an authored fixture.
- **A route that fails to a valid destination is usually the snap, not the navmesh.** `findClosestPoint` on a POI that sits against furniture lands up to a metre and a half away on nearby floor, and the path is rejected for the gap. Give destination snapping its own tolerance (~1.6 m) separate from the origin tolerance, and test a route to open floor first: if that succeeds, the graph is fine and the destination is the bug.
- **Audit findings must carry four fields or they read as opinions**: element id, the measured value, the required value, and the clause. Thresholds, per-standard tables and the credibility rules are in `references/accessibility-thresholds.md`.
- **Static builds drop authored asset folders**: Vite only emits imported assets. A twin package directory that is fetched at runtime must be copied into `dist/` from a `closeBundle` plugin, otherwise dev works and the deployed site 404s on every manifest.
- **AABBs are not a NavMesh**: clamping the camera inside a room-sized box looks like collision but encodes no clearance. Build the navmesh from the reconstructed mesh with Recast eroded by the agent radius, so a 0.6 m gap is unroutable and a 0.95 m gap is not — that erosion is what makes accessibility and clearance claims defensible.
- **Splats have no surfaces**: they cannot occlude, collide, cast shadows or be measured reliably. Keep the mesh layer as the physical truth, register it to the splat layer in one frame, and derive every number the product reports from the mesh.
