import { apiFetch, API_BASE } from "../../lib/api";
import { ModerationActions } from "../../components/moderation-actions";
import type { TrendListResponse } from "../../lib/types";

export default async function ModerationPage() {
  const trends = await apiFetch<TrendListResponse>("/api/v1/trends?status=candidate");

  return (
    <section className="space-y-4">
      <h2 className="font-display text-2xl font-semibold">Moderation queue</h2>
      <p className="text-sm text-slate-600">
        Approve or reject candidate trends via the API. This page shows the live queue and the exact
        moderation endpoints used by the dashboard integrations.
      </p>
      <div className="grid gap-4">
        {trends.items.map((trend) => (
          <div key={trend.id} className="rounded-3xl border border-orange-100 bg-white p-5 shadow-sm">
            <div className="flex items-center justify-between gap-4">
              <div>
                <h3 className="font-display text-xl font-semibold">{trend.title}</h3>
                <p className="text-sm text-slate-500">Recommended template: {trend.selected_template}</p>
              </div>
              <div className="text-right text-sm text-slate-500">Score {trend.score_total.toFixed(1)}</div>
            </div>
            <div className="mt-4 grid gap-2 text-sm text-slate-700">
              <code className="rounded-xl bg-slate-50 p-3">{`POST ${API_BASE}/api/v1/trends/${trend.id}/approve`}</code>
              <code className="rounded-xl bg-slate-50 p-3">{`POST ${API_BASE}/api/v1/trends/${trend.id}/reject`}</code>
            </div>
            <div className="mt-4">
              <ModerationActions trendId={trend.id} />
            </div>
          </div>
        ))}
      </div>
    </section>
  );
}
