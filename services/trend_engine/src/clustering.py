from __future__ import annotations

from collections import defaultdict

from apps.api.app.models.entities import Post


def cluster_posts(posts: list[Post]) -> dict[str, list[Post]]:
    buckets: dict[str, list[Post]] = defaultdict(list)
    for post in posts:
        key = post.hashtags[0].lower() if post.hashtags else post.text.lower().split(" ")[0]
        buckets[key].append(post)
    return dict(buckets)
