# Deployment

## Local

1. Copy `.env.example` to `.env`.
2. Run `make infra-up`.
3. Run `make migrate`.
4. Run `make seed`.
5. Start `make api`, `make workers`, and `make web`.

## Cloud baseline

Terraform in `infra/terraform` provisions baseline S3 buckets and parameter-store configuration. For production, extend it with:

- managed PostgreSQL
- Redis
- ClickHouse
- object storage lifecycle rules
- container registry and compute runtime

## CI

GitHub Actions runs lint, typecheck, tests, and builds the frontend workspace. Add image publishing once the deployment target is finalized.
