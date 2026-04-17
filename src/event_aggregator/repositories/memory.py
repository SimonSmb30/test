from __future__ import annotations

from dataclasses import dataclass, field

from event_aggregator.models import Event, EventCandidate, RawItem


@dataclass
class InMemoryLayerStore:
    raw_items: list[RawItem] = field(default_factory=list)
    event_candidates: list[EventCandidate] = field(default_factory=list)
    events: list[Event] = field(default_factory=list)

    def add_raw_items(self, items: list[RawItem]) -> None:
        self.raw_items.extend(items)

    def add_candidates(self, candidates: list[EventCandidate]) -> None:
        self.event_candidates.extend(candidates)

    def set_events(self, events: list[Event]) -> None:
        self.events = events
