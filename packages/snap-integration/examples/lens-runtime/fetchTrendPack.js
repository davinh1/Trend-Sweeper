const API_BASE = "http://localhost:8000/api/v1";

async function fetchTrendPack(locale = "en-US") {
  const response = await fetch(`${API_BASE}/trend-packs/current?locale=${locale}`);
  if (!response.ok) {
    throw new Error(`Trend pack fetch failed: ${response.status}`);
  }
  const pack = await response.json();
  return {
    templateId: pack.template_id,
    runtime: pack.runtime_config_json,
    assets: pack.asset_manifest_json.assets
  };
}

export { fetchTrendPack };
