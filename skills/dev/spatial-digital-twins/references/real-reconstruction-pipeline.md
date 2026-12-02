# Real capture → metric twin pipeline

Use when a twin has to survive measurement, navigation or an on-site judge — not
when it only has to look convincing on a landing page.

## Definition of done

A scene is reconstructed only when it has all four: camera poses, dense depth in
metres, appearance you can render from novel views, and a surface you can collide
with and measure. Anything short of that is a particle effect, and the UI and
README must say so.

## Stages

1. **Capture.** Locked exposure and white balance, 4K/60, closed loop around each
   room at 60–80% overlap, one second held at every corner. Sample keyframes at
   2–3 fps behind a Laplacian-variance gate.
2. **Geometry, without COLMAP.** One feed-forward pass over 40–100 keyframes gives
   poses, metric depth and pointmaps. Chunk long walks into 40–60-view windows with
   ~20% overlap and align chunks on shared frames; global bundle adjustment is an
   optional refinement, not a prerequisite. This stage is the 20–45 minute saving.
3. **Appearance.** Train splats from the predicted poses (gsplat / Splatfacto):
   7–15k iterations at half resolution, then upsample. Pose error from the
   feed-forward pass is the quality ceiling — refine poses for a few hundred
   iterations before training if the twin looks soft.
4. **Surface.** TSDF-fuse the depth maps (Open3D) into a mesh, then RANSAC planes
   for floor, ceiling and walls so the layout is analytic rather than noisy.
5. **Navigation.** Build the navmesh with recast on that mesh, agent radius
   0.30–0.40 m. The walkable area is eroded by the radius, so a gap narrower than
   twice the radius disappears — that is the whole difference between a navmesh
   and an AABB clamp, and it is where clearance audits come from.
6. **Semantics.** Layout and boxes from a point-cloud layout model; open-vocabulary
   instances from text-prompt segmentation; lift masks to 3D by depth and dedupe
   across views into one scene graph with captions.
7. **Delivery.** Compress splats (SPZ/SOG), ship mesh + splats + navmesh + scene
   graph from one world frame, render splats with a THREE.js splat renderer.

## Model choices and licences

- **MapAnything** — repo Apache-2.0; two checkpoints, `map-anything` (CC-BY-NC)
  and `map-anything-apache` (Apache-2.0), same API. One interface for VGGT, π³,
  Depth Anything 3, MASt3R and others; exports COLMAP format and feeds gsplat.
  Memory-efficient mode reaches ~2000 views on 140 GB.
- **VGGT-class backbones** — read the checkpoint licence per release before any
  commercial claim; several are research-only.
- **gsplat / nerfstudio** — Apache-2.0.
- **recast-navigation-js** — MIT; WASM Recast/Detour with `@recast-navigation/three`.
- **Splat renderers** — Spark (MIT, THREE.js, WebGL2, ~98% device reach) and Radix
  (WebGPU, in-frame radix sort, ~1.4x Spark, ~1.8x at 10M splats, ~95% WebGPU
  coverage). Spark for reach, Radix when the counts get big and WebGPU is safe.
- **Single image to 3D object** — TRELLIS.2 (MIT, 4B, 24 GB VRAM, PBR with opacity,
  arbitrary topology; ~3 s at 512³, ~17 s at 1024³, ~60 s at 1536³ on an H100).
  Hunyuan3D 2.1 is a community licence that excludes the EU, UK and South Korea;
  TripoSG is MIT but shape-only.
- **Segmentation** — SAM 3 gives text-prompted instances but is gated under a
  custom licence; SAM 2.1 remains the permissive path for mask-only work.
- **Hosted world models** — e.g. Atlas-style APIs chain pose/depth → splats →
  mesh, cost a few dollars per scene and take 15–25 min for the splat step. They
  *imagine* unobserved regions, so their output is inference, not measurement.

## Budgets

- Phone splat budget: Android 1–2M, iPhone 1–3M, desktop 1–5M. Over budget, cut
  the count, not the resolution.
- Room-scale, 60 frames: geometry in seconds, splat training 2–6 min on a 4090,
  mesh + navmesh under a minute. Under 10 minutes end-to-end is a product; 40
  minutes is a demo.
- Compress before transfer (SPZ/SOG). Ship PLY only as an archival export.

## Metric verification

Measure 15–20 real features — door widths, corridor gaps, table heights, step
rises — against a physical tape, and publish mean and max error. A stated ±2 cm
earns more trust than a claimed millimetre, and it is the one number a judge can
reproduce on stage in ten seconds.

## Failure modes

- Textureless walls and mirrors break matching. Lights on, something textured in
  frame, and show the holes rather than smoothing them.
- Motion blur and rolling shutter: fast shutter, slower walk, gate frames.
- Long corridors drift: chunk and align; one global pass over 400 frames will bow.
- Mixed lighting bakes exposure seams into the splats: lock exposure.
- Stairs and mezzanines need off-mesh links or ramps, or the route planner will
  refuse a floor it cannot reach.

## Quality gate

Score coverage per wall, blur ratio and pose confidence before training. Below
threshold, refuse to publish and tell the operator which wall to reshoot. A twin
that admits it is incomplete survives Q&A; a silently bad one fails the first
question.
