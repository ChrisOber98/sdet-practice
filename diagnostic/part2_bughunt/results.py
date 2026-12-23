"""Aggregates results from a test run.

Spec
----
- A TestRun collects TestResult objects via add().
- A result's status must be one of VALID_STATUSES, otherwise add() raises ValueError.
- summary() returns a dict with a count for EVERY valid status (including zeros).
- pass_rate() returns the percentage of *executed* tests that passed,
  rounded to 2 decimal places. Skipped tests are not executed.
  If nothing was executed it returns 0.0.
- slowest(n) returns the n slowest results, slowest first.
- failures() returns every result that failed OR errored, in the order added.
- Every TestRun is independent of every other TestRun.
"""

from dataclasses import dataclass

VALID_STATUSES = ("passed", "failed", "skipped", "error")


@dataclass
class TestResult:
    name: str
    status: str
    duration: float


class TestRun:
    def __init__(self, name, results=None):
        self.name = name
        if results is None:
            self.results = []
        else:
            self.results = results

    def add(self, result):
        if result.status not in VALID_STATUSES:
            raise ValueError(f"invalid status: {result.status}")
        self.results.append(result)

    def summary(self):
        counts = {}

        for status in VALID_STATUSES:
            counts[status] = 0

        for r in self.results:
            counts[r.status] = counts.get(r.status, 0) + 1
        return counts

    def pass_rate(self):
        executed = [r for r in self.results if r.status != "skipped"]
        if len(executed) == 0:
            return 0.0
        passed = [r for r in executed if r.status == "passed"]
        return round(len(passed) / len(executed) * 100, 2)

    def slowest(self, n):
        return sorted(self.results, key=lambda r: r.duration, reverse=True)[:n]

    def failures(self):
        return [r for r in self.results if r.status == "failed" or r.status == "error"]
