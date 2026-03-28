import { apiFetch } from "../../../lib/api";
import type { Trend } from "@trendlens/shared";

export default async function TrendDetailPage({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params;
  const trend = await apiFetch<Trend>(`/api/v1/trends/${id}`);

  return (
    <section className="grid gap-6 lg:grid-cols-[1.2fr_0.8fr]">
      <div className="rounded-[2rem] border border-orange-100 bg-white p-6 shadow-sm">
        <p className="text-xs uppercase tracking-[0.3em] text-orange-500">{trend.status}</p>
        <h2 className="mt-2 font-display text-3xl font-bold">{trend.title}</h2>
        <div className="mt-6 grid grid-cols-2 gap-4 md:grid-cols-4">
          <Metric label="Velocity" value={trend.score_velocity} />
          <Metric label="Acceleration" value={trend.score_acceleration} />
          <Metric label="Persistence" value={trend.score_persistence} />
          <Metric label="AR Suitability" value={trend.score_ar_suitability} />
        </div>
        <div className="mt-6 rounded-3xl bg-orange-50 p-5">
          <h3 className="font-semibold text-slate-900">Ranking explanation</h3>
          <pre className="mt-3 overflow-auto text-sm text-slate-700">
            {JSON.stringify(trend.explanation_json, null, 2)}
          </pre>
        </div>
      </div>
      <div className="space-y-4">
        <div className="rounded-[2rem] border border-orange-100 bg-white p-6 shadow-sm">
          <h3 className="font-semibold">Evidence</h3>
          <p className="mt-3 text-sm text-slate-600">
            Representative posts: {trend.representative_post_ids.join(", ")}
          </p>
          <div className="mt-4 flex flex-wrap gap-2">
            {trend.canonical_hashtags.map((tag) => (
              <span key={tag} className="rounded-full bg-orange-100 px-3 py-1 text-sm text-orange-700">
                #{tag}
              </span>
            ))}
          </div>
        </div>
        <div className="rounded-[2rem] border border-slate-200 bg-slate-900 p-6 text-white shadow-sm">
          <h3 className="font-semibold">Template recommendation</h3>
          <p className="mt-3 text-sm text-slate-200">{trend.selected_template ?? "Unassigned"}</p>
        </div>
      </div>
    </section>
  );
}

function Metric({ label, value }: { label: string; value: number }) {
  return (
    <div className="rounded-2xl bg-slate-50 p-4">
      <div className="text-xs uppercase tracking-[0.2em] text-slate-400">{label}</div>
      <div className="mt-2 font-display text-2xl font-semibold">{value.toFixed(2)}</div>
    </div>
  );
}
