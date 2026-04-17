from __future__ import annotations

import re
from datetime import datetime
from uuid import uuid4

from event_aggregator.models import EventCandidate, RawItem

DATE_RE = re.compile(r"(\d{4}-\d{2}-\d{2})")
TIME_RE = re.compile(r"(\d{1,2}:\d{2})")
LOCATION_RE = re.compile(r"(?:at|location:)\s*([^\n,]+)", re.IGNORECASE)
CATEGORY_RE = re.compile(r"#(music|sports|career|tech|community)", re.IGNORECASE)


class DeterministicParser:
    def parse(self, raw_item: RawItem) -> EventCandidate:
        text = raw_item.original_text
        title = text.splitlines()[0][:120] if text else "Untitled Event"

        date_start = None
        date_match = DATE_RE.search(text)
        if date_match:
            time_match = TIME_RE.search(text)
            date_str = date_match.group(1)
            time_str = time_match.group(1) if time_match else "00:00"
            date_start = datetime.fromisoformat(f"{date_str}T{time_str}")

        location = None
        location_match = LOCATION_RE.search(text)
        if location_match:
            location = location_match.group(1).strip()

        category = None
        category_match = CATEGORY_RE.search(text)
        if category_match:
            category = category_match.group(1).lower()

        return EventCandidate(
            id=str(uuid4()),
            raw_item_id=raw_item.id,
            source_type=raw_item.source_type,
            source_id=raw_item.source_id,
            title=title,
            short_description=text[:140] if text else None,
            description=text,
            original_text=text,
            category=category,
            date_start=date_start,
            location=location,
            title_image=raw_item.title_image,
            images=raw_item.images,
            confidence=0.65 if date_start else 0.4,
        )
