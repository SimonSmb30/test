from __future__ import annotations

from event_aggregator.fetchers.base import FetcherContext, make_raw_item
from event_aggregator.models import RawItem, SourceType


class ImapFetcher:
    def __init__(self, source_id: str, imap_client) -> None:
        self.context = FetcherContext(source_id=source_id, source_type=SourceType.IMAP)
        self.imap_client = imap_client

    def fetch(self) -> list[RawItem]:
        messages = self.imap_client.fetch_messages(self.context.source_id)
        return [
            make_raw_item(
                self.context,
                payload=message,
                original_text=message.get("subject", "") + "\n" + message.get("body", ""),
            )
            for message in messages
        ]
