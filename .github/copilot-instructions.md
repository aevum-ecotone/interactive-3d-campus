# Copilot repository instructions

## Mission and truthfulness

Build a campus that is visually grounded in approved reality-capture, survey, GIS, BIM, and photographic evidence. The accepted architecture is hybrid:

1. UAV/ground photogrammetry, 3D Tiles, or Streamed SOG for the georeferenced exterior reality base;
2. cleaned GLB/BIM/manual reconstruction for important close-range exteriors, complete interiors, collision, doors, stairs, elevators, and semantic spaces;
3. licensed skinned GLB characters and NPCs with verified humanoid skeletons and animation clips.

The manifest is currently `data-blocked`. Do not claim a vertical slice, realistic campus, or production asset until the governed manifest and visual acceptance gates say so. Never export or reuse the legacy procedural boxes as production GLB assets.

## Required reading

- `docs/CASE_STUDY_FINDINGS.md`
- `docs/HYBRID_TECHNICAL_DECISION.md`
- `docs/DATA_ACQUISITION_PLAN.md`
- `docs/GLB_ASSET_STANDARD.md`
- `docs/VERTICAL_SLICE_SPEC.md`
- `docs/REALITY_VISUAL_ACCEPTANCE.md`
- `docs/HYBRID_PERFORMANCE_BUDGET.md`

## Asset governance

- GLB/glTF is allowed and expected for close-range buildings, interiors, characters, props, and collision proxies.
- Every binary must have a manifest entry, SHA-256, source, license, coordinate frame, units, review state, and appropriate LOD/material/collision/animation metadata.
- Reality-base assets use 3D Tiles or Streamed SOG when appropriate; do not force the entire campus into one GLB.
- Use meters, Y-up local ENU, and the approved CRS/world origin.
- Use KTX2/Basis PBR textures. Prefer Meshopt for animated/general GLB and use Draco for measured static-geometry wins.
- Render meshes do not serve as dynamic colliders. Keep simplified collision GLB and navmesh independent.
- Missing production assets produce an explicit error. Generic or procedural fallback is forbidden.

## Reality-capture and visual quality

- Do not model a real building without approved photos, scans, BIM/CAD, measurements, or equivalent evidence.
- Maintain source/processed/runtime separation. Preserve acquisition metadata and transformation history.
- Compare runtime checkpoints against reference photos at matching height, orientation, and focal length.
- Reject floaters, ghosting, stretched facades, visible capture people/cars, broken glass, scale drift, empty shells, generic rooms, and low-poly human substitutes along the required route.

## Gameplay

- Exterior and interior share one world coordinate frame; streaming never teleports the player.
- Player uses Rapier capsule character control with gravity, grounding, slope/step/ceiling handling and camera collision.
- Doors/elevators are kinematic interactive entities. Stairs have visible treads plus valid traversal collision.
- NPCs use navmesh, off-mesh links, activity states, and local avoidance.
- Bilingual UI/TTS follows the current guide point and interaction state.

## Validation

Before completion:

1. `node scripts/validate_repository.mjs`
2. `python3 scripts/validate_assets.py`
3. When manifest status reaches `vertical-slice`, install the reviewed lockfile and run reality-client typecheck/build.
4. Run the fixed walkthrough benchmark, visual checkpoint review, glTF inspect/validator, performance trace, and license review.
5. Report what is implemented, verified, blocked, and absent. Documents or empty directories are not implementation.

The legacy prototype under `legacy/procedural-prototype` is not a quality reference and its tests do not prove reality-campus completion.
