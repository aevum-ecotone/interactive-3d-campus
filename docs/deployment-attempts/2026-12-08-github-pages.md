# GitHub Pages deployment attempt — 2026-12-08

Repository: `https://github.com/aevum-ecotone/interactive-3d-campus`
Branch: `reality-campus-rebuild`
Expected Pages URL: `https://aevum-ecotone.github.io/interactive-3d-campus/`
Expected base path: `/interactive-3d-campus/`
Published state if deployment succeeds: `data-blocked`

## Prepared and locally verified

- Pages workflow builds only the truthful status site, documents, schemas, and manifests.
- `legacy/procedural-prototype` is excluded from the Pages artifact.
- No production asset or completed reality-campus claim is published.
- Deployment artifact injects `<base href="/interactive-3d-campus/">`.
- Future Vite build uses `/interactive-3d-campus/` when `GITHUB_PAGES=true`.
- Generated MIME probes exist only under `__probes__/` and are explicitly non-production.
- Local HTTP verification returned:
  - HTML: `text/html`
  - JSON: `application/json`
  - GLB: `application/octet-stream` (browser-compatible Pages/static-host fallback)
  - KTX2: `application/octet-stream` (browser-compatible fetch/ArrayBuffer fallback)
  - WASM: `application/wasm`

## Push attempt

Command:

```text
git push -u origin reality-campus-rebuild
```

Result:

```text
remote: Request blocked by sandbox policy
fatal: unable to access 'https://github.com/aevum-ecotone/interactive-3d-campus.git/':
The requested URL returned error: 403
```

The failure happened before GitHub received the commit, so the Pages workflow could not be triggered.

## Public URL verification

The repository verifier attempted the expected URL 12 times.

Result:

```json
{
  "baseUrl": "https://aevum-ecotone.github.io/interactive-3d-campus/",
  "checks": [],
  "success": false,
  "error": "GET failed after 12 attempts: https://aevum-ecotone.github.io/interactive-3d-campus/: HTTP Error 403: Forbidden"
}
```

A separate web retrieval returned 404 for the same URL. These results are consistent with Pages not being deployed, Pages being disabled, or private Pages access controls. No successful deployment is claimed.

## Shortest user-side completion

1. Restore the supplied Git bundle or use the ZIP.
2. Push branch `reality-campus-rebuild` to the private repository.
3. In **Settings → Pages**, select **GitHub Actions** as the source.
4. In **Actions**, run **Deploy current project status to GitHub Pages** if the push did not start it automatically.
5. If the `github-pages` environment restricts branches, allow `reality-campus-rebuild`, or merge the branch to `main` and run again.
6. Confirm the owner plan and organization policy permit Pages for private repositories. If not, make the repository public, upgrade/use an eligible plan, or deploy the generated `_site` to an approved static host.
7. Review the workflow `verify` job and download `pages-verification.json`. It must show `success: true` before calling the site deployed.

If private Pages is configured for organization-only access, an unauthenticated public URL check will fail by design. In that case validate the URL while authenticated and change the workflow verifier to use an approved authenticated endpoint; do not describe it as publicly accessible.
