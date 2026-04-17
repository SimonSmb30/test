import json
from datetime import datetime

from event_aggregator.models import Event
from event_aggregator.publishing import Publisher


def test_publish_exports_required_schema(tmp_path) -> None:
    event = Event(
        id="evt-1",
        title="Community Yoga",
        short_description="Morning yoga in the quad.",
        description="Bring your mat.",
        original_text="Community Yoga 2026-04-21",
        category="community",
        date_start=datetime.fromisoformat("2026-04-21T08:00:00"),
        date_end=None,
        location="Main Quad",
        title_image="images/yoga.jpg",
        images=["images/yoga.jpg"],
        source="website",
        university_id="uni-1",
        is_community=True,
    )

    output = Publisher(output_dir=str(tmp_path / "events")).publish([event])

    data = json.loads(output.read_text())
    row = data[0]
    assert set(row.keys()) == {
        "id",
        "title",
        "short_description",
        "description",
        "original_text",
        "category",
        "date_start",
        "date_end",
        "location",
        "title_image",
        "images",
        "source",
        "university_id",
        "is_community",
        "created_at",
    }
    assert (tmp_path / "events" / "images").exists()
