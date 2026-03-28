import { apiFetch } from "../../lib/api";
import type { HealthResponse } from "../../lib/types";

export default async function HealthPage() {
  const health = await apiFetch<HealthResponse>("/api/v1/system/health");
  return (
    <section className="space-y-4">
      <h2 className="font-display text-2xl font-semibold">System health</h2>
      <div className="rounded-[2rem] border border-orange-100 bg-white p-6 shadow-sm">
        <pre className="overflow-auto text-sm text-slate-700">{JSON.stringify(health, null, 2)}</pre>
      </div>
    </section>
  );
}
