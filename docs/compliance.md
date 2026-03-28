# Compliance

## API policy

- Official APIs are preferred first.
- Connector implementations are modular so each platform can be enabled only when program access and terms allow it.
- The optional mock connector represents a scrape-isolated adapter and is disabled by default.

## Credentials and secrets

- Credentials are environment-variable driven.
- No secrets are hardcoded in the repo.

## Moderation and audit

- Admin write actions require a bearer token.
- Moderation decisions are recorded in `moderation_actions`.

## Platform caveats

- YouTube and X/Twitter access still depends on valid developer credentials and approved scopes.
- Instagram, TikTok, Lens Studio publishing, and Camera Kit release steps require external platform access and are documented as manual handoff tasks.
