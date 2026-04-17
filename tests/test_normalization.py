from datetime import datetime

from event_aggregator.models import RawItem, SourceType
from event_aggregator.parsers.deterministic import DeterministicParser


def test_deterministic_parser_normalizes_basic_fields() -> None:
    raw = RawItem(
        id="raw-1",
        source_type=SourceType.WEBSITE,
        source_id="uni-site",
        fetched_at=datetime.utcnow(),
        payload={"url": "https://example.edu/events/1"},
        original_text="Spring Hack Night\n2026-05-10 18:30 at Engineering Hall #tech",
    )

    candidate = DeterministicParser().parse(raw)

    assert candidate.title == "Spring Hack Night"
    assert candidate.date_start and candidate.date_start.isoformat().startswith("2026-05-10T18:30")
    assert candidate.location == "Engineering Hall #tech"
    assert candidate.category == "tech"
