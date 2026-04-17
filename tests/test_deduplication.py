from datetime import datetime

from event_aggregator.deduplication import deduplicate
from event_aggregator.models import EventCandidate, SourceType


def _candidate(identifier: str, source: SourceType, source_id: str) -> EventCandidate:
    return EventCandidate(
        id=identifier,
        raw_item_id=f"raw-{identifier}",
        source_type=source,
        source_id=source_id,
        title="Campus Innovation Summit",
        short_description="Join students and founders.",
        description="Campus Innovation Summit happens on campus.",
        original_text="Campus Innovation Summit 2026-04-20 10:00 at Union Hall",
        date_start=datetime.fromisoformat("2026-04-20T10:00:00"),
        location="Union Hall",
        confidence=0.8,
    )


def test_deduplication_merges_cross_source_matches() -> None:
    left = _candidate("1", SourceType.INSTAGRAM, "ig:u1")
    right = _candidate("2", SourceType.IMAP, "imap:inbox1")

    events = deduplicate([left, right])

    assert len(events) == 1
    assert events[0].source == "imap,instagram"
    assert len(events[0].source_records) == 2
