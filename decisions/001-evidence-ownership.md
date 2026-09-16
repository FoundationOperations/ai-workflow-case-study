# Decision: Keep evidence attached to its source

**Status:** documented control model; illustrated with synthetic records.

## Context

A conversational summary can blur the requirement, candidate revision, test
result, and deployed state. Each answers a different operational question.

## Alternatives and decision

One option is to treat the assistant's final message as the completion record.
Another is to attach every decision and observation to the candidate it concerns.
This model chooses the latter. The work item owns scope, source control identifies
the candidate, and review, tests, approval, and observations refer to that identity.

## Tradeoff and failure mode

Explicit references cost time to collect and keep current. Reusing a test report
after the candidate changes can make the record internally consistent but wrong.
Evidence freshness and authenticity require more than matching labels.

## Verification and current limitation

The [offline validator](../samples/validate_trace.py) rejects candidate drift
between trace events and missing gates. It does not authenticate the evidence
or connect to any source-control or deployment service. The [provenance record](../PROVENANCE.md)
limits what the synthetic example can support.
