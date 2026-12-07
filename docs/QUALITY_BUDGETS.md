# Legacy procedural prototype budgets

> Superseded for production by `HYBRID_PERFORMANCE_BUDGET.md`. These budgets apply only to `legacy/procedural-prototype` and cannot prove reality-campus quality.

## Runtime budgets

| Area | Budget |
|---|---:|
| Campus draw records | ≤ 2,500 |
| Active building interior draw records | ≤ 1,500 |
| Desktop device pixel ratio | ≤ 1.6 |
| Mobile device pixel ratio | ≤ 1.25 |
| Initial interactive target | ≤ 2.5 s on a typical laptop |
| Console errors | 0 |
| External runtime requests | 0 |
| External 3D model files | N/A — production now requires governed GLB/reality assets |

## Functional acceptance

- Exactly ten independently maintained building modules.
- Every module has a distinct exterior builder, typology metadata, room program, and interior signature.
- Every building can be selected, entered, changed by floor, and exited.
- Every active floor exposes named rooms plus accessibility/service facilities.
- Traditional Chinese and English cover primary navigation, building, room, route, control, state, and voice-guide content.
- Voice controls support play, pause/resume, stop, replay, previous, and next.
- Campus infrastructure is generated from facility data and placed in functional zones.
- Desktop and mobile smoke tests pass with zero browser errors.
