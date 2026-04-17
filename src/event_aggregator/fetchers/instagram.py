from __future__ import annotations

from event_aggregator.fetchers.base import FetcherContext, make_raw_item
from event_aggregator.models import RawItem, SourceType


class InstagramFetcher:
    """Adapter around an Instagram API client (injectable)."""

    def __init__(self, source_id: str, api_client) -> None:
        self.context = FetcherContext(source_id=source_id, source_type=SourceType.INSTAGRAM)
        self.api_client = api_client

    def fetch(self) -> list[RawItem]:
        posts = self.api_client.fetch_posts(self.context.source_id)
        return [
            make_raw_item(self.context, payload=post, original_text=post.get("caption", ""))
            for post in posts
        ]
