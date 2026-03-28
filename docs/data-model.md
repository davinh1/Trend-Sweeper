# Data Model

## Canonical tables

- `posts`
  - normalized social post metadata and top-level metrics
- `media_assets`
  - media-level enrichment fields such as transcript, OCR text, and embedding reference
- `trends`
  - candidate and approved trends, scores, explanations, and template recommendation
- `trend_snapshots`
  - time-windowed evidence and growth metrics
- `moderation_actions`
  - reviewer decisions and audit trail
- `templates`
  - reusable Lens template classes and config schemas
- `trend_packs`
  - runtime configs and asset manifests generated for approved trends
- `analytics_events`
  - Lens Studio, Camera Kit, admin web, or API event ingestion

## Modeling notes

- Arrays and flexible metadata are JSON-backed for MVP speed and future migration safety.
- Trend explanations are stored as JSON to support evolving scoring transparency without churn in relational columns.
- Template config schemas are persisted so both the admin UI and Snap runtime consumers can understand the expected parameter contract.
