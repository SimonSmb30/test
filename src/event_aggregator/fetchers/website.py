from __future__ import annotations

from event_aggregator.fetchers.base import FetcherContext, make_raw_item
from event_aggregator.models import RawItem, SourceType


class WebsiteFetcher:
    def __init__(self, source_id: str, crawler_client) -> None:
        self.context = FetcherContext(source_id=source_id, source_type=SourceType.WEBSITE)
        self.crawler_client = crawler_client

    def fetch(self) -> list[RawItem]:
        pages = self.crawler_client.fetch_pages(self.context.source_id)
        return [
            make_raw_item(self.context, payload=page, original_text=page.get("text", ""))
            for page in pages
        ]
