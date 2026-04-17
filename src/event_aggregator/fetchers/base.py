from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from typing import Protocol
from uuid import uuid4

from event_aggregator.models import RawItem, SourceType


@dataclass
class FetcherContext:
    source_id: str
    source_type: SourceType


class Fetcher(Protocol):
    def fetch(self) -> list[RawItem]: ...


def make_raw_item(context: FetcherContext, payload: dict, original_text: str) -> RawItem:
    return RawItem(
        id=str(uuid4()),
        source_type=context.source_type,
        source_id=context.source_id,
        fetched_at=datetime.utcnow(),
        payload=payload,
        original_text=original_text,
        title_image=payload.get("title_image"),
        images=payload.get("images", []),
    )
