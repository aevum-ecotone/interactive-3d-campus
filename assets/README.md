# Asset intake area

Production assets are intentionally absent. Do not place untracked binaries here.

## Required flow

1. Acquire approved reality-capture, BIM, GLB, texture, character, or animation source.
2. Record source and license under `assets/sources/`.
3. Store immutable original outside the runtime tree; record its checksum.
4. Process into the appropriate reality-base or GLB output.
5. Add manifest entry with coordinate transform, units, LOD, collision, material, animation, compression, and approval status.
6. Run `python3 scripts/validate_assets.py`.
7. Only `production` assets may satisfy the vertical-slice acceptance gate.

Directories are reserved for:

- `reality-base/`: 3D Tiles or Streamed SOG, not GLB campus substitutes.
- `buildings/`: cleaned exterior GLB LODs.
- `interiors/`: interior-zone GLBs.
- `characters/`: skinned character GLBs and clips.
- `props/`: furniture, equipment, signs, and interactive objects.
- `colliders/`: simplified collision GLBs.
- `navmesh/`: navigation data and off-mesh links.
