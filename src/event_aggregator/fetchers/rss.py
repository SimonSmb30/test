from __future__ import annotations

from event_aggregator.fetchers.base import FetcherContext, make_raw_item
from event_aggregator.models import RawItem, SourceType


class RSSFetcher:
    def __init__(self, source_id: str, rss_client) -> None:
        self.context = FetcherContext(source_id=source_id, source_type=SourceType.RSS)
        self.rss_client = rss_client

    def fetch(self) -> list[RawItem]:
        entries = self.rss_client.fetch_entries(self.context.source_id)
        return [
            make_raw_item(self.context, payload=entry, original_text=entry.get("summary", ""))
            for entry in entries
        ]
