"""Validate a fictional evidence sequence; never authorize external actions."""

import argparse
from datetime import datetime
import json
from pathlib import Path
import sys


PHASES = (
    "requirement", "scope_approval", "review", "tests", "release_approval",
    "deployment_verification", "live_verification", "monitoring",
)
ACTORS = {
    "requirement": "operator", "scope_approval": "operator",
    "review": "reviewer", "tests": "verifier", "release_approval": "operator",
    "deployment_verification": "verifier", "live_verification": "verifier",
    "monitoring": "verifier", "containment": "operator",
}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate(trace):
    """Raise ValueError for incomplete or inconsistent synthetic evidence.

    Role and evidence strings are assertions, not authenticated attestations.
    A blocked artifact check cannot advance the sequence until containment and
    a later successful check for the same candidate have been recorded.
    """
    require(isinstance(trace, dict), "trace must be an object")
    require(trace.get("synthetic") is True, "only synthetic traces are accepted")
    candidate = trace.get("candidate")
    require(isinstance(candidate, str) and candidate.startswith("synthetic-"),
            "candidate must have an explicit synthetic label")
    scope = trace.get("scope")
    require(isinstance(scope, list) and bool(scope)
            and all(isinstance(item, str) and item.strip() for item in scope),
            "scope must contain explicit descriptions")
    events = trace.get("events")
    require(isinstance(events, list) and bool(events), "events must be a nonempty list")
    next_phase = 0
    needs_containment = False
    previous_time = None
    for index, event in enumerate(events):
        require(isinstance(event, dict), f"event {index} must be an object")
        require(event.get("candidate") == candidate, f"event {index} has candidate drift")
        evidence = event.get("evidence")
        require(isinstance(evidence, str) and bool(evidence.strip()),
                f"event {index} is missing evidence")
        timestamp = event.get("at")
        require(isinstance(timestamp, str), f"event {index} is missing its date")
        try:
            observed_time = datetime.fromisoformat(timestamp)
        except ValueError as error:
            raise ValueError(f"event {index} has an invalid date") from error
        require(observed_time.utcoffset() is not None, f"event {index} needs a timezone")
        require(previous_time is None or observed_time > previous_time,
                f"event {index} is not in chronological order")
        previous_time = observed_time
        phase = event.get("phase")
        require(isinstance(phase, str) and phase in ACTORS, f"event {index} has an unknown phase")
        require(event.get("actor") == ACTORS[phase], f"event {index} has the wrong actor role")
        if needs_containment:
            require(phase == "containment" and event.get("status") == "passed",
                    "a blocked attempt requires containment before continuing")
            needs_containment = False
            continue
        require(next_phase < len(PHASES) and phase == PHASES[next_phase],
                f"event {index} has a missing, repeated, or reordered gate")
        if event.get("status") == "blocked":
            require(phase == "deployment_verification", "only artifact checks may block in this example")
            observed_revision = event.get("observed_revision")
            require(isinstance(observed_revision, str)
                    and observed_revision.startswith("synthetic-")
                    and observed_revision != candidate, "blocked check must record its artifact mismatch")
            needs_containment = True
            continue
        require(event.get("status") == "passed", f"event {index} has not passed")
        if phase == "deployment_verification":
            require(event.get("observed_revision") == candidate,
                    "a passing artifact check must observe the approved candidate")
        next_phase += 1
    require(not needs_containment and next_phase == len(PHASES), "trace is incomplete")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", nargs="?", type=Path,
                        default=Path(__file__).with_name("workflow.json"))
    arguments = parser.parse_args()
    try:
        validate(json.loads(arguments.trace.read_text(encoding="utf-8")))
    except (OSError, UnicodeError, ValueError) as error:
        print(f"Synthetic trace rejected: {error}", file=sys.stderr)
        return 1
    print("Synthetic trace valid: ordered gates, candidate continuity, and containment checked.")
    print("No production deployment or live system was verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
