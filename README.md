# TrendLens MVP

TrendLens is a production-oriented MVP for detecting viral social trends, moderating them, transforming approved trends into parameterized AR creative packs, and delivering those packs to Snap Lens Studio and Camera Kit integrations.

## Monorepo layout

- `apps/admin-web`: Next.js admin dashboard
- `apps/api`: FastAPI API, auth, moderation, runtime delivery
- `services/ingestion`: connector architecture and ingestion jobs
- `services/enrichment`: text, media, and metadata enrichment
- `services/trend-engine`: clustering, scoring, snapshots, explanations
- `services/creative-pipeline`: trend-pack generation and asset manifests
- `packages/shared`: shared TS and Python schemas
- `packages/snap-integration`: Lens Studio and Camera Kit example consumers
- `infra`: docker-compose, Terraform baseline, SQL/bootstrap assets
- `docs`: architecture, data model, compliance, deployment, product decisions

## Quickstart

1. Install dependencies:

```bash
pnpm install
uv sync
```

2. Boot local infrastructure:

```bash
make infra-up
```

3. Run bootstrap and demo data:

```bash
make migrate
make seed
```

4. Start the services:

```bash
make api
make workers
make web
```

5. Run the test suite:

```bash
make test
```

See `docs/architecture.md` and `SHIP_READINESS.md` for the implementation details and remaining external-platform steps.

Default local admin credentials after seeding:

- email: `admin@trendlens.example.com`
- password: `changeme123`
