from __future__ import annotations

from event_aggregator.deduplication import deduplicate
from event_aggregator.enrichment import EventEnricher
from event_aggregator.fetchers.base import Fetcher
from event_aggregator.parsers.deterministic import DeterministicParser
from event_aggregator.parsers.fallback import AIFallbackParser
from event_aggregator.publishing import Publisher
from event_aggregator.repositories.memory import InMemoryLayerStore


class EventPipeline:
    def __init__(
        self,
        fetchers: list[Fetcher],
        ai_client,
        store: InMemoryLayerStore | None = None,
        publisher: Publisher | None = None,
    ) -> None:
        self.fetchers = fetchers
        self.store = store or InMemoryLayerStore()
        self.publisher = publisher or Publisher()
        self.deterministic_parser = DeterministicParser()
        self.fallback_parser = AIFallbackParser(ai_client)
        self.enricher = EventEnricher(ai_client)

    def run(self) -> list:
        raw_items = []
        for fetcher in self.fetchers:
            raw_items.extend(fetcher.fetch())
        self.store.add_raw_items(raw_items)

        candidates = []
        for item in raw_items:
            candidate = self.deterministic_parser.parse(item)
            candidate = self.fallback_parser.fill_missing(candidate)
            candidates.append(candidate)
        self.store.add_candidates(candidates)

        events = [self.enricher.enrich(event) for event in deduplicate(candidates)]
        self.store.set_events(events)
        self.publisher.publish(events)
        return events
