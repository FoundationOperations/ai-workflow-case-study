# Decision: Check the running artifact before declaring completion

**Status:** documented control model with an invented failure example.

## Context

Tests can pass while a different artifact reaches the environment being checked.
An apparently successful deployment command does not settle artifact identity or
user-visible behavior.

## Alternatives and decision

The model could stop at build success or require an artifact observation and a
separate behavior check. It chooses both checks, followed by a dated monitoring
observation. A mismatch holds promotion and records containment before retry.

## Tradeoff and failure mode

These observations require additional effort and may depend on external systems.
In the [synthetic trace](../samples/workflow.json), the first artifact check sees
the wrong revision. The operator retains the accepted version, corrects the
selection, and verifies the intended candidate. The lesson illustrated is to
keep build, deployment, and behavior evidence distinct; no historical incident
is claimed.

## Verification and current limitation

Tests reject a passing artifact check for the wrong revision and reject a retry
without containment. Monitoring is only an observation at a stated time. The
validator neither polls a system nor performs rollback; the diagram describes
responsibility, not a production recovery procedure.
