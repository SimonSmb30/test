from __future__ import annotations

from event_aggregator.models import Event


class EventEnricher:
    """AI enrichment hook for weak/incomplete events."""

    def __init__(self, ai_client) -> None:
        self.ai_client = ai_client

    def enrich(self, event: Event) -> Event:
        if event.short_description and event.description and event.category:
            return event
        fields = self.ai_client.enrich_event(event.to_dict())
        return event.update(**fields)
