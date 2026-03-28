import { apiFetch } from "../../lib/api";
import type { TrendPack } from "@trendlens/shared";

export default async function AssetsPage() {
  let currentPack: TrendPack | null = null;
  try {
    currentPack = await apiFetch<TrendPack>("/api/v1/trend-packs/current?locale=en-US");
  } catch {
    currentPack = null;
  }

  return (
    <section className="space-y-4">
      <h2 className="font-display text-2xl font-semibold">Asset preview and rollout view</h2>
      {currentPack ? (
        <div className="grid gap-6 lg:grid-cols-[1fr_1fr]">
          <div className="rounded-[2rem] border border-orange-100 bg-white p-6 shadow-sm">
            <h3 className="font-semibold">Asset manifest</h3>
            <pre className="mt-4 overflow-auto text-sm text-slate-700">
              {JSON.stringify(currentPack.asset_manifest_json, null, 2)}
            </pre>
          </div>
          <div className="rounded-[2rem] border border-orange-100 bg-white p-6 shadow-sm">
            <h3 className="font-semibold">Runtime config</h3>
            <pre className="mt-4 overflow-auto text-sm text-slate-700">
              {JSON.stringify(currentPack.runtime_config_json, null, 2)}
            </pre>
          </div>
        </div>
      ) : (
        <div className="rounded-[2rem] border border-orange-100 bg-white p-6 shadow-sm text-sm text-slate-600">
          Publish a trend pack to preview its remote assets and rollout contract.
        </div>
      )}
    </section>
  );
}
