# Contributing

## Start with reality evidence

Read the case-study findings, technical decision, data-acquisition plan, GLB standard, vertical-slice spec, visual acceptance, and performance budget. Do not start a building, interior, or character task without an approved source and license record.

## Asset changes

1. Add provenance and license data under `assets/sources/`.
2. Process the asset without overwriting immutable source evidence.
3. Add the runtime asset under its governed directory; use Git LFS for large binaries.
4. Add the manifest record with checksum, meters, ENU frame, LOD, materials, collision, animations, and review.
5. Run `python3 scripts/validate_assets.py`.
6. Attach glTF validator/inspect output, checkpoint images, performance evidence, and reviewer decision to the pull request.

GLB, KTX2, 3D Tiles, SOG, point clouds, and Blender source are allowed when licensed, manifested, reviewed, and stored in the proper layer. Generic assets and exports of the legacy procedural prototype are not accepted as reality content.

## Code changes

```bash
npm run validate
npm run hooks:install
```

When the manifest reaches `vertical-slice`, generate and review `apps/reality-client/package-lock.json`, install dependencies in an approved connected environment, then run typecheck, build, fixed walkthrough, visual review, and performance capture.

Every pull request must state: implemented, verified, blocked, missing source data, license impact, coordinate impact, and rollback plan.
