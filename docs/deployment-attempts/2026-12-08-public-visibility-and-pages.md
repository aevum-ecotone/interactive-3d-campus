# Public repository conversion and Pages deployment attempt — 2026-12-08

Repository: `https://github.com/aevum-ecotone/interactive-3d-campus`
Target visibility: `public`
Branch: `reality-campus-rebuild`
Expected public Pages URL: `https://aevum-ecotone.github.io/interactive-3d-campus/`

## 1. Visibility change attempt

The requested GitHub REST mutation was executed:

```http
PATCH https://api.github.com/repos/aevum-ecotone/interactive-3d-campus
Accept: application/vnd.github+json
X-GitHub-Api-Version: 2022-11-28

{"private": false, "visibility": "public"}
```

Actual result:

```text
HTTP 403
Request blocked by sandbox policy
```

No GitHub token, authenticated GitHub CLI session, or usable credential helper is available in the execution environment. A public unauthenticated lookup of the repository returns 404, so the visibility change cannot be confirmed and is not claimed.

## 2. Public-only Pages workflow

The Pages workflow now refuses to deploy unless the GitHub event reports:

```text
repository.private == false
repository.visibility == public
```

It then:

1. validates repository and governed assets;
2. configures Pages with GitHub Actions;
3. builds the truthful `data-blocked` status site using `/interactive-3d-campus/`;
4. excludes `legacy/procedural-prototype`;
5. deploys with `actions/deploy-pages`;
6. performs unauthenticated public verification of HTML, deployment metadata, manifest, GLB, KTX2, and WASM paths/MIME.

## 3. Push attempt

```text
git push -u origin reality-campus-rebuild
```

Actual result:

```text
remote: Request blocked by sandbox policy
fatal: unable to access 'https://github.com/aevum-ecotone/interactive-3d-campus.git/':
The requested URL returned error: 403
```

The commit did not reach GitHub, so no workflow run was triggered.

## 4. Public URL check

Unauthenticated checks of the repository and expected Pages URL returned 404 via web retrieval. Direct scripted Pages verification returned 403 after retries. No successful public deployment is claimed.

## 5. Required human-side actions

1. In GitHub, open **Settings → General → Danger Zone → Change repository visibility → Public**, type the repository name, and confirm.
2. Push `reality-campus-rebuild` from the supplied bundle or a local authenticated clone.
3. Open **Settings → Pages** and select **GitHub Actions** as the source if it is not already selected.
4. Run **Deploy current project status to GitHub Pages** from Actions, branch `reality-campus-rebuild`.
5. Confirm `build`, `deploy`, and `verify` all pass. The `verify` job must produce `pages-verification.json` with `success: true`.

Until those actions complete, the repository is not confirmed public and Pages is not deployed.
