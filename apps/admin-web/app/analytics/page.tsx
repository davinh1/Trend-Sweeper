import { apiFetch } from "../../lib/api";
import type { TrendPack } from "@trendlens/shared";
import type { TrendListResponse } from "../../lib/types";

export default async function AnalyticsPage() {
  const trends = await apiFetch<TrendListResponse>("/api/v1/trends");
  let currentPack: TrendPack | null = null;
  try {
    currentPack = await apiFetch<TrendPack>("/api/v1/trend-packs/current?locale=en-US");
  } catch {
    currentPack = null;
  }
  const top = trends.items[0];
  return (
    <section className="grid gap-6 lg:grid-cols-2">
      <div className="rounded-[2rem] border border-orange-100 bg-white p-6 shadow-sm">
        <p className="text-xs uppercase tracking-[0.3em] text-orange-500">Analytics overview</p>
        <h2 className="mt-2 font-display text-3xl font-bold">Top ranked candidate</h2>
        {top ? (
          <div className="mt-4 space-y-2 text-sm text-slate-700">
            <div>Title: {top.title}</div>
            <div>Score: {top.score_total.toFixed(1)}</div>
            <div>Platforms score: {top.score_cross_platform.toFixed(2)}</div>
            <div>AR fit: {top.score_ar_suitability.toFixed(2)}</div>
          </div>
        ) : (
          <p className="mt-4 text-sm text-slate-500">No trends available yet.</p>
        )}
      </div>
      <div className="rounded-[2rem] border border-orange-100 bg-white p-6 shadow-sm">
        <p className="text-xs uppercase tracking-[0.3em] text-orange-500">Published runtime pack</p>
        {currentPack ? (
          <pre className="mt-4 overflow-auto text-sm text-slate-700">
            {JSON.stringify(currentPack.runtime_config_json, null, 2)}
          </pre>
        ) : (
          <p className="mt-4 text-sm text-slate-500">No published pack yet.</p>
        )}
      </div>
    </section>
  );
}
