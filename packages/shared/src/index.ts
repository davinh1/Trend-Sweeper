import { z } from "zod";

export const PostSchema = z.object({
  id: z.string(),
  source_platform: z.enum(["youtube", "twitter", "instagram", "tiktok", "mock"]),
  external_post_id: z.string(),
  author_external_id: z.string(),
  author_handle: z.string(),
  text: z.string(),
  language: z.string().default("en"),
  created_at_source: z.string(),
  ingested_at: z.string(),
  like_count: z.number().int().nonnegative().default(0),
  comment_count: z.number().int().nonnegative().default(0),
  share_count: z.number().int().nonnegative().default(0),
  view_count: z.number().int().nonnegative().default(0),
  save_count: z.number().int().nonnegative().nullable().optional(),
  hashtags: z.array(z.string()).default([]),
  mentions: z.array(z.string()).default([]),
  audio_external_id: z.string().nullable().optional(),
  media_type: z.enum(["video", "image", "text", "mixed"]),
  media_urls: z.array(z.string()).default([]),
  thumbnail_url: z.string().nullable().optional(),
  raw_payload_url: z.string().nullable().optional(),
  geo: z.string().nullable().optional(),
  locale: z.string().nullable().optional()
});

export const TrendSchema = z.object({
  id: z.string(),
  title: z.string(),
  status: z.enum(["candidate", "approved", "rejected", "published"]),
  locale: z.string().nullable().optional(),
  first_seen_at: z.string(),
  last_seen_at: z.string(),
  score_total: z.number(),
  score_velocity: z.number(),
  score_acceleration: z.number(),
  score_persistence: z.number(),
  score_cross_platform: z.number(),
  score_creator_dispersion: z.number(),
  score_remixability: z.number(),
  score_ar_suitability: z.number(),
  explanation_json: z.record(z.any()),
  canonical_keywords: z.array(z.string()).default([]),
  canonical_hashtags: z.array(z.string()).default([]),
  representative_post_ids: z.array(z.string()).default([]),
  selected_template: z.string().nullable().optional()
});

export const TrendPackSchema = z.object({
  id: z.string(),
  trend_id: z.string(),
  template_id: z.string(),
  version: z.number().int().positive(),
  runtime_config_json: z.record(z.any()),
  asset_manifest_json: z.record(z.any()),
  status: z.enum(["draft", "published", "archived"]),
  published_at: z.string().nullable().optional()
});

export const ModerationActionSchema = z.object({
  id: z.string(),
  trend_id: z.string(),
  reviewer_id: z.string(),
  action: z.enum(["approve", "reject"]),
  notes: z.string().default(""),
  timestamp: z.string()
});

export const AnalyticsEventSchema = z.object({
  event_type: z.string(),
  trend_pack_id: z.string().optional(),
  template_id: z.string().optional(),
  locale: z.string().optional(),
  platform: z.enum(["lens_studio", "camera_kit", "admin_web", "api"]),
  session_id: z.string().optional(),
  properties: z.record(z.any()).default({}),
  timestamp: z.string()
});

export type Post = z.infer<typeof PostSchema>;
export type Trend = z.infer<typeof TrendSchema>;
export type TrendPack = z.infer<typeof TrendPackSchema>;
export type ModerationAction = z.infer<typeof ModerationActionSchema>;
export type AnalyticsEvent = z.infer<typeof AnalyticsEventSchema>;
