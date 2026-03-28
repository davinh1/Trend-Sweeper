# Architecture

TrendLens is organized as a monorepo with a Python backend plane, a React admin plane, shared contracts, and Snap-facing runtime examples.

## Major components

- `apps/api`
  - FastAPI control plane and public runtime API
  - SQLAlchemy persistence for posts, trends, moderation actions, templates, trend packs, and analytics events
  - Auth endpoint for admin login
- `services/ingestion`
  - Official-first connector abstraction
  - Real stubbed connectors for YouTube and X/Twitter
  - Optional mock connector representing isolated scrape-only adapters
- `services/enrichment`
  - Deterministic metadata extraction for hashtags, mentions, transcripts, OCR placeholders, and embedding references
- `services/trend_engine`
  - Cluster formation by topical hashtag/keyword
  - Interpretable weighted scoring and AR suitability heuristics
  - Trend snapshot generation with evidence JSON
- `services/creative_pipeline`
  - Reusable template registry
  - Trend-pack generation with runtime config and remote asset manifests
- `apps/admin-web`
  - Next.js admin dashboard for trend feed, moderation, templates, analytics, asset preview, and health
- `packages/shared`
  - Shared TS and Python schemas
- `packages/snap-integration`
  - Lens Studio and Camera Kit fetch examples

## Data flow

1. Connectors fetch source posts into a source-neutral batch model.
2. Ingestion normalizes posts into the canonical schema and persists raw payload references plus media records.
3. Enrichment workers attach deterministic metadata and mark posts ready for clustering.
4. Trend engine groups posts into candidate clusters, computes weighted scores, and stores snapshots with explanations.
5. Admin reviewers approve or reject candidates.
6. Approved trends run through the creative pipeline and become published trend packs.
7. Lens Studio or Camera Kit consumers fetch current trend packs through runtime endpoints and resolve remote assets.

## Local infra

- PostgreSQL: relational primary store
- Redis: reserved for queue/cache integration
- ClickHouse: reserved for analytics expansion
- MinIO: S3-compatible storage target for raw payloads and creative assets

## Production intent

The MVP keeps orchestration lightweight and deterministic locally, but the module boundaries are compatible with upgrading to Celery workers, object-storage-backed media processing, and managed cloud infrastructure without rewriting the core domain logic.
