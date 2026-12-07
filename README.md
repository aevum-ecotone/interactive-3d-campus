# Interactive 3D Campus — Hybrid Reality Reconstruction

## Current state: **DATA-BLOCKED**

The complete Pages-ready text project is committed to `reality-campus-rebuild` and has been read back through the GitHub API. GitHub repository metadata still reports `private: true` and `visibility: private`; the public repository and expected Pages URL therefore return 404. A bootstrap workflow now exists on `main` and listens for GitHub's `public` repository event. Once repository visibility is changed to **Public**, it checks out `reality-campus-rebuild`, validates the governed project, enables/configures Pages, deploys the truthful status site, and verifies the public URL and GLB/KTX2/WASM MIME behavior. See [`docs/deployment-attempts/2026-12-08-connector-upload-status.md`](docs/deployment-attempts/2026-12-08-connector-upload-status.md). No successful public deployment is claimed yet.

This repository no longer presents the former procedural box campus as the product. The target is a reality-grounded, game-explorable campus built from approved field capture and building data. No real campus photos, scans, GCPs, BIM, or approved production character binary are present yet, so a realistic vertical slice has **not** been implemented and is not claimed.

Open `index.html` to see the readiness status and required gates. The old experiment is archived under `legacy/procedural-prototype/`; it must not be exported to GLB or used as a production fallback.

## Approved architecture

- **Campus-scale visual base:** UAV + terrestrial/close-range photogrammetry, georeferenced mesh/3D Tiles, or 3D Gaussian Splatting with Streamed SOG.
- **Close-range playable layer:** cleaned GLB from capture, BIM, or photo-calibrated reconstruction for the representative building, complete interior, furniture/equipment, interaction, collision, and navmesh.
- **Characters:** licensed skinned glTF 2.0/GLB with verified skeleton, Idle/Walk/Run/Turn/Stairs/Door/Elevator clips and LOD.
- **Runtime:** TypeScript/Vite, Three.js, Rapier, mesh BVH, navmesh, a reality-base adapter, bilingual UI, and TTS.
- **Coordinates:** authoritative CRS → local ENU, meters, Y-up. Exterior and interior stay in one world frame.

GLB is an important runtime format, but it is not the source of photorealism by itself. Reality quality comes from acquisition, survey control, reconstruction, cleanup, PBR materials, spatial registration, lighting, and checkpoint review.

## Case-study basis

The direction is grounded in:

- FudanCampus: editable Blender sources, photos, per-building reconstruction, LOD, independent collision, first-person walking.
- LSU Patrick F. Taylor Hall: LiDAR + photogrammetry + high-fidelity model + Unreal Engine.
- UC Berkeley Campus Digital Twin: drone, LiDAR, photogrammetry, Gaussian Splatting, GIS, BIM, Blender, ArcGIS Pro, Unreal Engine.
- Lanzhou Jiaotong University: UAV oblique photography and multi-source fusion into 3D Tiles/Cesium.
- BYU: UAV + terrestrial imagery + GPS GCP, 80,384 images across 1.7 km².
- yunshang-campus: aerial 3DGS, SOG chunks, multi-level LOD, browser streaming.
- Digital Miancheng: close-range photogrammetry, model reconstruction/optimization, Unreal Engine.

See `docs/CASE_STUDY_FINDINGS.md` for sourced findings and limits.

## Read first

1. [`docs/HYBRID_TECHNICAL_DECISION.md`](docs/HYBRID_TECHNICAL_DECISION.md)
2. [`docs/DATA_ACQUISITION_PLAN.md`](docs/DATA_ACQUISITION_PLAN.md)
3. [`docs/GLB_ASSET_STANDARD.md`](docs/GLB_ASSET_STANDARD.md)
4. [`docs/VERTICAL_SLICE_SPEC.md`](docs/VERTICAL_SLICE_SPEC.md)
5. [`docs/REALITY_VISUAL_ACCEPTANCE.md`](docs/REALITY_VISUAL_ACCEPTANCE.md)
6. [`docs/HYBRID_PERFORMANCE_BUDGET.md`](docs/HYBRID_PERFORMANCE_BUDGET.md)
7. [`docs/ASSET_SOURCE_REGISTER.md`](docs/ASSET_SOURCE_REGISTER.md)
8. [`docs/PAGES_DEPLOYMENT.md`](docs/PAGES_DEPLOYMENT.md)

## Repository structure

```text
apps/reality-client/              Production runtime boundary; blocked until governed assets exist
assets/manifests/                 Asset inventory, readiness, coordinate and approval state
assets/reality-base/              3D Tiles or Streamed SOG
assets/buildings/ interiors/      Cleaned GLB building and interior zones
assets/characters/ props/         Skinned characters, furniture, equipment, signs
assets/colliders/ navmesh/        Gameplay collision and navigation data
docs/                             Case study, capture, pipeline, slice, visual and performance gates
schemas/                          Governed asset schema
scripts/validate_assets.py        GLB/header/skeleton/clip/provenance/readiness validation
legacy/procedural-prototype/      Historical experiment; not a product or fallback
```

## Validation

```bash
npm run validate
npm run hooks:install
```

GLB and KTX2 are allowed. Hooks and Actions reject unmanifested, unlicensed, mis-scaled, invalid, or unreviewed assets rather than rejecting all external assets.

## What is implemented

- Evidence-backed technical decision and case-study matrix.
- Capture and georeferencing checklist.
- GLB/PBR/KTX2/LOD/collision/animation/compression standard.
- Governed manifest and schema.
- Binary/manifest validator and Git LFS policy.
- Reality client contracts that refuse to start before production assets exist.
- Updated hooks, Actions, agents, instructions, visual acceptance, and performance budgets.
- Public-event Pages bootstrap on `main`, targeting `reality-campus-rebuild`.

## What is not implemented

- No real campus reality base.
- No representative real building or complete interior GLB.
- No downloaded and inspected production character GLB.
- No photorealistic playable vertical slice.
- No walkthrough video, reference-photo comparison, or production performance trace.
- No verified public Pages deployment while the repository remains private.

The repository remains data-blocked until approved source data is supplied or acquired. This is a deliberate quality gate, not a fallback to generic assets.
