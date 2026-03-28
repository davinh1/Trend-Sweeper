import { render, screen } from "@testing-library/react";

import { TrendCard } from "../components/trend-card";

describe("TrendCard", () => {
  it("renders trend title and score", () => {
    render(
      <TrendCard
        trend={{
          id: "trend-1",
          title: "Glow Up",
          status: "candidate",
          locale: "en-US",
          first_seen_at: new Date().toISOString(),
          last_seen_at: new Date().toISOString(),
          score_total: 88,
          score_velocity: 0.8,
          score_acceleration: 0.7,
          score_persistence: 0.6,
          score_cross_platform: 0.5,
          score_creator_dispersion: 0.6,
          score_remixability: 0.7,
          score_ar_suitability: 0.9,
          explanation_json: {},
          canonical_keywords: ["glowup"],
          canonical_hashtags: ["glowup"],
          representative_post_ids: ["post-1"],
          selected_template: "face-accessory"
        }}
      />
    );
    expect(screen.getByText("Glow Up")).toBeInTheDocument();
    expect(screen.getByText("88.0")).toBeInTheDocument();
  });
});
