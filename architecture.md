# Workflow architecture

This is a conceptual model. It does not reveal where private services run,
how they are reached, or which permissions a real account possesses.

```mermaid
flowchart TD
    R[Requirement and bounded scope] --> P[Assistant proposal]
    P --> V[Versioned candidate]
    V --> Q[Reviewer and behavior tests]
    Q --> A[Operator release approval]
    A --> D[Deployment artifact check]
    D -->|candidate matches| L[Live behavior check]
    D -->|mismatch or missing evidence| H[Hold promotion and retain accepted version]
    H --> Q
    L --> M[Monitoring observation]
    M -->|unexpected behavior| H
```

Text equivalent: the requirement constrains an assistant's proposal. The proposal
becomes a versioned candidate, which a reviewer and behavior tests assess. The
operator authorizes release of that candidate. An artifact check compares the
observed deployment with the approved candidate before live behavior is checked.
Missing evidence or a mismatch holds promotion and returns the work for review.
A later monitoring observation can also trigger a hold. Correcting an artifact
selection mistake may reuse review evidence only while the candidate is unchanged.

## Sources of truth

| Question | Authoritative record in the model | What it does not prove |
|---|---|---|
| What work is allowed? | Requirement plus operator-approved scope | That a proposed patch is correct |
| What is being reviewed? | Exact candidate revision | That this revision is deployed |
| What passed? | Test evidence bound to that candidate | That an external system behaves identically |
| What may be released? | Operator approval bound to the candidate | That deployment succeeded |
| What is running? | Artifact observation plus behavior check | That it will remain healthy indefinitely |

The assistant's narrative is an explanation, not a replacement for these records.
In the public fixture, JSON supplies all records and is explicitly fictional.
In a real workflow, trustworthy collection and storage of evidence would require
independent implementation and review.

## Tool and provider boundaries

Read permission, patch-writing permission, and external-action permission are
different capabilities. A scoped task should expose only the tools and data
needed for that task. Approval for one candidate is not continuing authority to
change another candidate or contact additional systems.

A model provider may contribute suggestions through an assistant. It does not
become the owner of the requirement or the release decision. Provider retention,
data-processing terms, and tool permission enforcement must be reviewed for each
actual integration. This repository connects to no model provider and sends no
fixture content to one.

## Containment and visibility

A failed artifact check leaves the candidate unverified. The operator can hold
promotion while the last accepted version remains the reference point. This is
a decision boundary, not an automated recovery recipe. Monitoring observations
refer to a specific candidate and time; gaps or silence are not success evidence.

See the [synthetic trace](samples/workflow.json) for the example and
[verification decision](decisions/003-verification-and-containment.md) for its limits.
