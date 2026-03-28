# Product Decisions

## Assumptions

- The MVP prioritizes explainability and operator trust over fully automated generative creativity.
- Trend packs are parameter bundles for reusable AR templates rather than one-off generated Lens projects.
- Admin login uses a simple email/password flow suitable for controlled internal operators.
- Local development uses synchronous worker scripts instead of a full Celery runtime to keep the repo runnable without hidden services.

## Why weighted scoring

Weighted scoring keeps moderation explainable. Reviewers can see which factors drove a trend upward and decide whether to trust the recommendation.

## Why deterministic creative generation

The creative pipeline emits reliable placeholder assets, remote manifests, and configurable runtime JSON so the product is usable immediately and safe to productionize later with stronger generation systems.

## Why official-first modular connectors

Platform access differs by policy and program eligibility. A plugin-like connector layer lets the team expand platform coverage without coupling the rest of the system to any one source.
