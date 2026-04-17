from __future__ import annotations

from difflib import SequenceMatcher
from uuid import uuid4

from event_aggregator.models import Event, EventCandidate


def _ratio(a: str | None, b: str | None) -> float:
    if not a or not b:
        return 0.0
    return SequenceMatcher(None, a.lower(), b.lower()).ratio()


def score_similarity(left: EventCandidate, right: EventCandidate) -> float:
    title_score = _ratio(left.title, right.title)
    date_score = 1.0 if left.date_start and right.date_start and left.date_start.date() == right.date_start.date() else 0.0
    time_score = (
        1.0
        if left.date_start and right.date_start and left.date_start.time().hour == right.date_start.time().hour
        else 0.0
    )
    location_score = _ratio(left.location, right.location)
    return (title_score * 0.45) + (date_score * 0.25) + (time_score * 0.15) + (location_score * 0.15)


def deduplicate(candidates: list[EventCandidate], threshold: float = 0.72) -> list[Event]:
    clusters: list[list[EventCandidate]] = []
    for candidate in candidates:
        placed = False
        for cluster in clusters:
            if max(score_similarity(candidate, existing) for existing in cluster) >= threshold:
                cluster.append(candidate)
                placed = True
                break
        if not placed:
            clusters.append([candidate])

    events: list[Event] = []
    for cluster in clusters:
        best = max(cluster, key=lambda item: item.confidence)
        sources = [
            {"source_type": c.source_type.value, "source_id": c.source_id, "raw_item_id": c.raw_item_id}
            for c in cluster
        ]
        events.append(
            Event(
                id=str(uuid4()),
                title=best.title,
                short_description=best.short_description,
                description=best.description,
                original_text=best.original_text,
                category=best.category,
                date_start=best.date_start,
                date_end=best.date_end,
                location=best.location,
                title_image=best.title_image,
                images=best.images,
                source=",".join(sorted({c.source_type.value for c in cluster})),
                university_id=best.university_id,
                is_community=best.is_community,
                source_records=sources,
            )
        )
    return events
