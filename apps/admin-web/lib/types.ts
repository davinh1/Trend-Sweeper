import type { Trend, TrendPack } from "@trendlens/shared";

export type TrendListResponse = {
  items: Trend[];
  total: number;
};

export type Template = {
  id: string;
  name: string;
  template_class: string;
  description: string;
  config_schema: Record<string, unknown>;
  preview_asset_url?: string | null;
};

export type HealthResponse = {
  api: string;
  database: string;
  templates: number;
  trends: number;
  timestamp: string;
};

export type AnalyticsOverview = {
  topTrend?: Trend;
  publishedPack?: TrendPack;
};
