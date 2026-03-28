import { apiFetch } from "../lib/api";
import type { HealthResponse, Template, TrendListResponse } from "../lib/types";
import { TrendCard } from "../components/trend-card";

export default async function HomePage() {
  const [trends, templates, health] = await Promise.all([
    apiFetch<TrendListResponse>("/api/v1/trends"),
    apiFetch<Template[]>("/api/v1/templates"),
    apiFetch<HealthResponse>("/api/v1/system/health")
  ]);

  const topTrends = trends.items.slice(0, 3);

  return (
    <div className="space-y-8">
      <section className="grid gap-4 md:grid-cols-4">
        <Stat title="Candidate trends" value={String(trends.total)} />
        <Stat title="Templates" value={String(templates.length)} />
        <Stat title="Database" value={health.database} />
        <Stat title="API" value={health.api} />
      </section>

      <section className="grid gap-6 lg:grid-cols-[1.5fr_1fr]">
        <div className="space-y-4">
          <h2 className="font-display text-2xl font-semibold">High-signal trend feed</h2>
          {topTrends.map((trend) => (
            <TrendCard key={trend.id} trend={trend} />
          ))}
        </div>
        <div className="rounded-[2rem] border border-orange-100 bg-slate-900 p-6 text-white shadow-xl">
          <p className="text-xs uppercase tracking-[0.3em] text-orange-200">Moderation lane</p>
          <h2 className="mt-2 font-display text-2xl font-semibold">Approve reusable Lens packs, not one-off effects</h2>
          <p className="mt-4 text-sm leading-6 text-slate-200">
            Each approved trend is mapped to a reusable template class with runtime config and remote
            assets for Lens Studio and Camera Kit delivery.
          </p>
          <div className="mt-6 space-y-3 text-sm">
            {templates.slice(0, 5).map((template) => (
              <div key={template.id} className="rounded-2xl bg-white/10 p-3">
                <div className="font-semibold">{template.name}</div>
                <div className="text-slate-300">{template.template_class}</div>
              </div>
            ))}
          </div>
        </div>
      </section>
    </div>
  );
}

function Stat({ title, value }: { title: string; value: string }) {
  return (
    <div className="rounded-3xl border border-orange-100 bg-white p-5 shadow-sm">
      <div className="text-xs uppercase tracking-[0.2em] text-slate-400">{title}</div>
      <div className="mt-2 font-display text-3xl font-bold">{value}</div>
    </div>
  );
}
