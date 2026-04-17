from __future__ import annotations

from dataclasses import asdict, dataclass, field, replace
from datetime import datetime
from enum import Enum
from typing import Any


class SourceType(str, Enum):
    INSTAGRAM = "instagram"
    IMAP = "imap"
    WEBSITE = "website"
    RSS = "rss"


@dataclass
class RawItem:
    id: str
    source_type: SourceType
    source_id: str
    fetched_at: datetime
    payload: dict[str, Any]
    original_text: str
    title_image: str | None = None
    images: list[str] = field(default_factory=list)


@dataclass
class EventCandidate:
    id: str
    raw_item_id: str
    source_type: SourceType
    source_id: str
    title: str
    short_description: str | None = None
    description: str | None = None
    original_text: str = ""
    category: str | None = None
    date_start: datetime | None = None
    date_end: datetime | None = None
    location: str | None = None
    title_image: str | None = None
    images: list[str] = field(default_factory=list)
    university_id: str | None = None
    is_community: bool = False
    confidence: float = 0.0
    created_at: datetime = field(default_factory=datetime.utcnow)

    def update(self, **kwargs: Any) -> "EventCandidate":
        return replace(self, **kwargs)


@dataclass
class Event:
    id: str
    title: str
    short_description: str | None = None
    description: str | None = None
    original_text: str = ""
    category: str | None = None
    date_start: datetime | None = None
    date_end: datetime | None = None
    location: str | None = None
    title_image: str | None = None
    images: list[str] = field(default_factory=list)
    source: str = ""
    university_id: str | None = None
    is_community: bool = False
    created_at: datetime = field(default_factory=datetime.utcnow)
    source_records: list[dict[str, str]] = field(default_factory=list)

    def update(self, **kwargs: Any) -> "Event":
        return replace(self, **kwargs)

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    def export_record(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "title": self.title,
            "short_description": self.short_description,
            "description": self.description,
            "original_text": self.original_text,
            "category": self.category,
            "date_start": self.date_start.isoformat() if self.date_start else None,
            "date_end": self.date_end.isoformat() if self.date_end else None,
            "location": self.location,
            "title_image": self.title_image,
            "images": self.images,
            "source": self.source,
            "university_id": self.university_id,
            "is_community": self.is_community,
            "created_at": self.created_at.isoformat(),
        }
