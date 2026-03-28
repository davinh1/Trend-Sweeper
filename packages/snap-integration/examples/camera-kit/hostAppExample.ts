type TrendPack = {
  template_id: string;
  runtime_config_json: Record<string, unknown>;
  asset_manifest_json: { assets: Array<{ kind: string; url: string }> };
};

export async function loadTrendPack(apiBase: string, locale = "en-US"): Promise<TrendPack> {
  const response = await fetch(`${apiBase}/api/v1/trend-packs/current?locale=${locale}`);
  if (!response.ok) {
    throw new Error("Unable to load current trend pack");
  }
  return response.json() as Promise<TrendPack>;
}

export function toCameraKitBindings(pack: TrendPack) {
  return {
    lensTemplate: pack.template_id,
    remoteAssets: pack.asset_manifest_json.assets,
    parameters: pack.runtime_config_json
  };
}
