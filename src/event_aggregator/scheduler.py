from __future__ import annotations

from collections.abc import Callable


class Scheduler:
    """Minimal scheduler abstraction; wire with cron/apscheduler externally."""

    def __init__(self) -> None:
        self.jobs: list[Callable[[], None]] = []

    def register(self, job: Callable[[], None]) -> None:
        self.jobs.append(job)

    def run_all(self) -> None:
        for job in self.jobs:
            job()
