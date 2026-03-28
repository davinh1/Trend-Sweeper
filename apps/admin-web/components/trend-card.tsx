import Link from "next/link";

import type { Trend } from "@trendlens/shared";

export function TrendCard({ trend }: { trend: Trend }) {
  return (
    <Link
      href={`/trends/${trend.id}`}
      className="block rounded-3xl border border-orange-100 bg-white p-5 shadow-sm transition hover:-translate-y-0.5 hover:shadow-md"
    >
      <div className="flex items-start justify-between gap-3">
        <div>
          <p className="text-xs uppercase tracking-[0.2em] text-orange-500">{trend.status}</p>
          <h3 className="mt-2 font-display text-xl font-semibold">{trend.title}</h3>
        </div>
        <div className="rounded-2xl bg-slate-900 px-3 py-2 text-right text-white">
          <div className="text-xs uppercase tracking-[0.2em] text-orange-200">Score</div>
          <div className="text-lg font-semibold">{trend.score_total.toFixed(1)}</div>
        </div>
      </div>
      <div className="mt-4 flex flex-wrap gap-2">
        {trend.canonical_hashtags.slice(0, 4).map((tag) => (
          <span key={tag} className="rounded-full bg-orange-50 px-3 py-1 text-sm text-orange-700">
            #{tag}
          </span>
        ))}
      </div>
      <div className="mt-4 grid grid-cols-2 gap-3 text-sm text-slate-600 md:grid-cols-4">
        <Metric label="Velocity" value={trend.score_velocity} />
        <Metric label="Acceleration" value={trend.score_acceleration} />
        <Metric label="Remix" value={trend.score_remixability} />
        <Metric label="AR Fit" value={trend.score_ar_suitability} />
      </div>
    </Link>
  );
}

function Metric({ label, value }: { label: string; value: number }) {
  return (
    <div>
      <div className="text-xs uppercase tracking-[0.2em] text-slate-400">{label}</div>
      <div className="font-semibold text-slate-800">{value.toFixed(2)}</div>
    </div>
  );
}
