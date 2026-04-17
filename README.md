# Event Aggregation Backend

A modular backend pipeline that aggregates events from multiple source types:

- Instagram API
- IMAP inboxes
- websites without RSS
- optional RSS feeds

## Architecture

The system is organized into explicit internal layers:

1. **raw_items**
   - Raw source payloads are fetched and stored untouched for traceability.
   - Model: `RawItem` with `payload` + `original_text`.

2. **event_candidates**
   - Deterministic parser first extracts event fields.
   - AI fallback parser fills missing/weak fields when confidence is low.
   - Model: `EventCandidate`.

3. **events**
   - Scoring-based deduplication merges candidates across sources using similarity over:
     - title
     - date
     - time
     - location
   - Final events allow multiple source records (`source_records`) for traceability.
   - Optional AI enrichment improves weak/incomplete fields before publishing.

## Modules

- `event_aggregator/fetchers/`
  - `InstagramFetcher`, `ImapFetcher`, `WebsiteFetcher`, `RSSFetcher`
- `event_aggregator/parsers/`
  - `DeterministicParser` (first pass)
  - `AIFallbackParser` (second pass)
- `event_aggregator/deduplication.py`
  - Similarity scoring and clustering into final events
- `event_aggregator/enrichment.py`
  - AI hook for event enrichment
- `event_aggregator/publishing.py`
  - Exports final `events/events.json` and ensures `events/images/`
- `event_aggregator/scheduler.py`
  - Minimal scheduler abstraction for periodic jobs
- `event_aggregator/pipeline.py`
  - Orchestrates end-to-end flow
- `event_aggregator/repositories/memory.py`
  - In-memory storage for layer data

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
pytest
```

## Usage sketch

```python
from event_aggregator.pipeline import EventPipeline
from event_aggregator.fetchers import InstagramFetcher, ImapFetcher, WebsiteFetcher, RSSFetcher

class DummyAI:
    def extract_event_fields(self, text: str):
        return {}

    def enrich_event(self, event: dict):
        return event

pipeline = EventPipeline(
    fetchers=[
        InstagramFetcher("insta-account", api_client=...),
        ImapFetcher("imap-inbox", imap_client=...),
        WebsiteFetcher("events-page", crawler_client=...),
        RSSFetcher("feed", rss_client=...),
    ],
    ai_client=DummyAI(),
)

pipeline.run()
```

`pipeline.run()` performs:

1. Fetch raw source content
2. Store raw items
3. Parse normalized event candidates
4. Deduplicate across sources
5. Enrich incomplete/weak records with AI hooks
6. Publish final events to `events/events.json`
