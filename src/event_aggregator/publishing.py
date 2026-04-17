from __future__ import annotations

import json
from pathlib import Path

from event_aggregator.models import Event


class Publisher:
    def __init__(self, output_dir: str = "events") -> None:
        self.output_dir = Path(output_dir)
        self.images_dir = self.output_dir / "images"

    def publish(self, events: list[Event]) -> Path:
        self.output_dir.mkdir(parents=True, exist_ok=True)
        self.images_dir.mkdir(parents=True, exist_ok=True)
        output = self.output_dir / "events.json"

        with output.open("w", encoding="utf-8") as handle:
            json.dump([event.export_record() for event in events], handle, indent=2)

        return output
