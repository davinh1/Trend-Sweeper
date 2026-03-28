# Ship Readiness

## Done

- Monorepo structure and developer tooling
- FastAPI backend with trend, moderation, templates, trend-pack, analytics, auth, and health endpoints
- Shared schemas in TypeScript and Python
- Ingestion, enrichment, trend scoring, and creative pipeline modules
- Next.js admin dashboard for trend review and runtime inspection
- Snap integration examples and payload contracts

## Remaining manual external steps

- Provide real YouTube and X/Twitter credentials
- Implement Instagram/TikTok official connectors when access is available
- Connect Lens Studio templates to the runtime endpoint
- Integrate Camera Kit in a host mobile app
- Replace placeholder asset URLs with object-storage-backed generated assets

## Risk areas

- External API quota and approval variability
- Template tuning for high-quality AR experiences
- Need for stronger auth, rate limiting, and observability before production launch
