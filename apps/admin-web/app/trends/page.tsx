import { TrendCard } from "../../components/trend-card";
import { apiFetch } from "../../lib/api";
import type { TrendListResponse } from "../../lib/types";

export default async function TrendsPage() {
  const trends = await apiFetch<TrendListResponse>("/api/v1/trends");
  return (
    <section className="space-y-4">
      <h2 className="font-display text-2xl font-semibold">Trend feed</h2>
      <div className="grid gap-4">
        {trends.items.map((trend) => (
          <TrendCard key={trend.id} trend={trend} />
        ))}
      </div>
    </section>
  );
}
