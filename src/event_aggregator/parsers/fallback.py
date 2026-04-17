from __future__ import annotations

from event_aggregator.models import EventCandidate


class AIFallbackParser:
    """Fallback parser hook that can call any LLM extractor."""

    def __init__(self, ai_client) -> None:
        self.ai_client = ai_client

    def fill_missing(self, candidate: EventCandidate) -> EventCandidate:
        if candidate.confidence >= 0.6:
            return candidate
        fields = self.ai_client.extract_event_fields(candidate.original_text)
        updated = candidate.update(**fields)
        return updated.update(confidence=max(updated.confidence, 0.75))
