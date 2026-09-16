# Decision: Separate proposal from authorization

**Status:** documented control model; illustrated with synthetic roles.

## Context

Permission to inspect inputs and propose a patch does not automatically authorize
external changes. An assistant's confidence is not an approval record.

## Alternatives and decision

Broad standing access reduces handoffs but makes task boundaries difficult to
audit. Scoped capabilities plus a candidate-specific operator approval add a
checkpoint. This model uses the checkpoint: the assistant proposes, a reviewer
assesses, and the operator authorizes the scope and release.

## Tradeoff and failure mode

Waiting for approval can slow delivery. An approval that names no candidate can
silently authorize a different patch after edits. The decision therefore binds
approval to the same candidate tested and reviewed.

## Verification and current limitation

The [tests](../tests/test_case_study.py) reject an assistant role substituted for
the operator's release approval and reject a missing approval event. Roles in
JSON are fictional labels; these tests do not implement authentication, access
control, or a tamper-resistant approval system.
