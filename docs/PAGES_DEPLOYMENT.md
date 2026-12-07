# GitHub Pages deployment

## Published content

The current Pages site intentionally publishes only the `data-blocked` status, governance documents, schemas, and asset manifests. It does **not** publish the legacy procedural prototype and does not claim a completed reality campus.

Expected project URL:

```text
https://aevum-ecotone.github.io/interactive-3d-campus/
```

Expected base path:

```text
/interactive-3d-campus/
```

The Pages build injects this base into the deployed `index.html`. The future Vite client also uses `/interactive-3d-campus/` when `GITHUB_PAGES=true`; application asset URLs must use `import.meta.env.BASE_URL` rather than a leading slash.

## Workflow

`.github/workflows/pages.yml`:

1. checks out Git LFS;
2. runs repository and asset validation;
3. calls `actions/configure-pages` with enablement requested;
4. builds `_site` with the resolved Pages base path;
5. confirms that the artifact says `data-blocked`, excludes `legacy/`, and does not claim production assets;
6. uploads and deploys through `actions/deploy-pages`;
7. retrieves the resulting public URL and verifies HTML, JSON, base path, disclosure, GLB, KTX2, and WASM paths/MIME;
8. uploads `pages-verification.json` even when verification fails.

## MIME behavior

GitHub Pages controls response headers; repository `_headers` files are not supported. The verification accepts:

| Extension | Standards MIME | Browser-compatible Pages fallback |
|---|---|---|
| `.glb` | `model/gltf-binary` | `application/octet-stream` |
| `.ktx2` | `image/ktx2` | `application/octet-stream` |
| `.wasm` | `application/wasm` | none |

Three.js GLB/KTX2 loaders use fetch/ArrayBuffer and work with the binary fallback. WASM requires `application/wasm` for streaming compilation. The deployed workflow creates tiny files under `__probes__/` solely to check Pages behavior; they are not production assets and are not listed in the asset manifest.

If strict `model/gltf-binary` and `image/ktx2` headers are an organizational requirement, GitHub Pages alone cannot configure them. Place governed binaries on an approved CDN/object store with explicit MIME and CORS headers while retaining Pages for the application shell.

## Public repository requirement

This project is configured for a **public repository and public GitHub Pages site**. The workflow fails immediately unless GitHub reports both `private: false` and `visibility: public`.

The repository requires:

- repository **Settings → General → Danger Zone → Change repository visibility → Public**;
- repository **Settings → Pages → Build and deployment → Source: GitHub Actions**;
- Actions enabled for the repository;
- the `github-pages` environment allowing the deploying branch;
- workflow permissions for `pages: write` and `id-token: write`.

The deployment is not accepted until the unauthenticated verifier can load the public URL and returns `success: true`.
