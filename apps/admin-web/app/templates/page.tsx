import { apiFetch } from "../../lib/api";
import type { Template } from "../../lib/types";

export default async function TemplatesPage() {
  const templates = await apiFetch<Template[]>("/api/v1/templates");
  return (
    <section className="space-y-4">
      <h2 className="font-display text-2xl font-semibold">Trend-to-template mappings</h2>
      <div className="grid gap-4 md:grid-cols-2">
        {templates.map((template) => (
          <div key={template.id} className="rounded-3xl border border-orange-100 bg-white p-5 shadow-sm">
            <p className="text-xs uppercase tracking-[0.2em] text-orange-500">{template.template_class}</p>
            <h3 className="mt-2 font-display text-xl font-semibold">{template.name}</h3>
            <p className="mt-2 text-sm text-slate-600">{template.description}</p>
            <pre className="mt-4 overflow-auto rounded-2xl bg-slate-50 p-4 text-xs text-slate-700">
              {JSON.stringify(template.config_schema, null, 2)}
            </pre>
          </div>
        ))}
      </div>
    </section>
  );
}
