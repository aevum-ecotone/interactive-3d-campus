# GitHub connector upload and Pages status — 2026-12-08

## Repository writes completed

The Pages-ready text project was written through the authorized GitHub connector to `reality-campus-rebuild`. The branch tip after upload is `636c441113059e5b1eda37fc4af8826e81764738`.

Connector commits on the branch:

1. `7fb6b87944e053a4bb8b9c8e99fc0cc518aa9107` — core repository files.
2. `715cda7bc9737788eb30f484c69026837036fea2` — automation, workflows, hooks, instructions, and agents.
3. `1fcb6e069d9d00ac4b26133a94ebf46c7bb214bc` — runtime scaffold, scripts, and schema.
4. `2e0c14c467b86450e6156cd56fe374ae4811a6ea` — asset governance and initial documentation.
5. `3db50d7eeb0b6677d4564cc3efc3035cf17e37b4` — remaining architecture and acceptance documents.
6. `8442dd5fd4edd8aeb920c65d2b3ebe13cec929e8` — historical deployment records and legacy plan.
7. `636c441113059e5b1eda37fc4af8826e81764738` — Playwright regression and continuous-world flow tests.

The following files were read back from the branch and inspected: root status `index.html`, Pages workflow, Pages builder, governed asset manifest, visual acceptance standard, and gameplay-flow test. The asset manifest reports `data-blocked`, disallows production fallback, and contains no production reality-base, building, character, or prop assets.

## Automatic deployment bootstrap

Commit `5a8c2a5aaffb44e8b0d135019ee054284400b74a` on `main` adds `.github/workflows/deploy-reality-campus-on-public.yml`.

The workflow listens to GitHub's `public` repository event. When the repository changes from private to public, it:

1. verifies public visibility;
2. checks out `reality-campus-rebuild`;
3. runs repository and governed-asset validation;
4. enables/configures GitHub Pages;
5. builds the `data-blocked` status artifact with the correct project base path;
6. deploys with GitHub Pages Actions;
7. verifies the public URL and HTML/JSON/GLB/KTX2/WASM responses;
8. uploads `pages-verification.json`.

This reduces the only capability-external operation to changing repository visibility to Public; no manual push or workflow setup is required by the prepared workflow.

## Current blocker and verification

Authenticated repository metadata reports:

```json
{
  "private": true,
  "visibility": "private",
  "default_branch": "main"
}
```

The available connector exposes repository content, branch, commit, pull-request, issue, and search operations, but not repository visibility, Pages settings, or Actions-run administration. Therefore it cannot perform the visibility mutation.

Unauthenticated checks currently return 404 for both:

- `https://github.com/aevum-ecotone/interactive-3d-campus`
- `https://aevum-ecotone.github.io/interactive-3d-campus/`

No public deployment is claimed. The single remaining non-substitutable action is changing the repository visibility to **Public**. After GitHub emits the `public` event, deployment and public verification are designed to continue automatically.
