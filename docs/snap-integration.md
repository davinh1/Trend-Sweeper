# Snap Integration

## Supported runtime pattern

TrendLens is designed around reusable Lens templates. Instead of generating a new Lens project per trend, the backend publishes trend packs containing:

- selected template id
- runtime parameter bundle
- remote asset manifest
- creative metadata such as palette, text treatment, and motifs

## Runtime endpoints

- `GET /api/v1/trend-packs/current?locale=en-US`
- `GET /api/v1/trend-packs/{id}`
- `POST /api/v1/analytics/events`

## Template classes

- `text-overlay`
- `face-accessory`
- `world-sticker`
- `particle-treatment`
- `tap-reveal`

## Lens Studio handoff

Implemented in repo:

- runtime payload contract
- example fetch client
- asset manifest shape
- sample payloads for three template classes

Manual steps still required:

1. Open Lens Studio and create or import reusable Lens templates matching the template ids above.
2. Add a remote fetch layer that requests the TrendLens runtime endpoint on lens initialization.
3. Bind fetched runtime parameters to text, material, particle, or interaction script inputs.
4. Publish the Lens through the Snap publishing workflow.

## Camera Kit handoff

Implemented in repo:

- host-app fetch helper
- translation layer from trend pack to runtime bindings

Manual steps still required:

1. Add the Camera Kit SDK to the host mobile app.
2. Resolve trend-pack assets through the app network layer.
3. Bind runtime configuration to the host app’s chosen Lens template or effect container.
4. Forward usage events back to `POST /api/v1/analytics/events`.
