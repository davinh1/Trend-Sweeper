from __future__ import annotations

from collections import Counter
from math import tanh

from apps.api.app.models.entities import Post


WEIGHTS = {
    "velocity": 0.22,
    "acceleration": 0.14,
    "persistence": 0.10,
    "cross_platform": 0.12,
    "creator_dispersion": 0.10,
    "remixability": 0.12,
    "cohesion": 0.10,
    "ar_suitability": 0.10,
}


def ar_suitability(post_texts: list[str], hashtags: list[str]) -> tuple[float, str, dict]:
    text_blob = " ".join(post_texts).lower()
    features = {
        "text_meme": int(any(word in text_blob for word in ["caption", "meme", "quote", "text"])),
        "face_centric": int(any(word in text_blob for word in ["face", "glow", "makeup", "selfie"])),
        "object_centric": int(any(word in text_blob for word in ["outfit", "room", "desk", "object"])),
        "color_style": int(any(word in text_blob for word in ["color", "aesthetic", "neon", "filter"])),
        "audio_hook": int(any(word in text_blob for word in ["sound", "audio", "remix", "hook"])),
        "interaction_prompt": int(any(word in text_blob for word in ["tap", "choose", "reveal", "game"])),
    }
    ordered = sorted(features.items(), key=lambda item: item[1], reverse=True)
    template_map = {
        "text_meme": "text-overlay",
        "face_centric": "face-accessory",
        "object_centric": "world-sticker",
        "color_style": "particle-treatment",
        "audio_hook": "tap-reveal",
        "interaction_prompt": "tap-reveal",
    }
    dominant_feature = ordered[0][0] if ordered else "text_meme"
    score = min(1.0, sum(features.values()) / 3)
    return score, template_map[dominant_feature], {"features": features, "hashtags": hashtags[:5]}


def score_cluster(posts: list[Post]) -> dict:
    if not posts:
        return {name: 0.0 for name in list(WEIGHTS.keys()) + ["total"]}

    engagement = [
        (post.like_count + post.comment_count * 2 + post.share_count * 3 + post.view_count / 100)
        for post in posts
    ]
    velocity = tanh(sum(engagement) / max(len(posts) * 1000, 1))
    acceleration = tanh(max(engagement) - min(engagement) / max(len(posts), 1) / 1000)
    persistence = tanh(len(posts) / 10)
    cross_platform = len({post.source_platform for post in posts}) / 4
    creator_dispersion = tanh(len({post.author_external_id for post in posts}) / max(len(posts), 1) * 3)
    audio_reuse = sum(1 for post in posts if post.audio_external_id) / len(posts)
    hashtag_counts = Counter(tag for post in posts for tag in post.hashtags)
    remixability = min(1.0, audio_reuse + len([tag for tag, count in hashtag_counts.items() if count > 1]) / 5)
    cohesion = min(1.0, max(hashtag_counts.values(), default=1) / len(posts) + 0.2)
    ar_score, recommended_template, seed = ar_suitability(
        [post.text for post in posts], [tag for post in posts for tag in post.hashtags]
    )
    components = {
        "velocity": round(velocity, 4),
        "acceleration": round(acceleration, 4),
        "persistence": round(persistence, 4),
        "cross_platform": round(cross_platform, 4),
        "creator_dispersion": round(creator_dispersion, 4),
        "remixability": round(remixability, 4),
        "cohesion": round(cohesion, 4),
        "ar_suitability": round(ar_score, 4),
        "recommended_template": recommended_template,
        "template_parameters_seed": seed,
    }
    total = sum(components[name] * WEIGHTS[name] for name in WEIGHTS)
    components["total"] = round(total * 100, 2)
    return components
