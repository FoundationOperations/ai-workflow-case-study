# AI-assisted delivery with accountable review

A sanitized engineering case study about keeping AI-assisted changes tied to
explicit scope, reviewable evidence, and an accountable operator.

**Public case study.** The production source remains private.
The walkthrough below is entirely synthetic: its dates, revisions, actors,
results, and failure are illustrative, not a record of a production deployment.
No measured business, reliability, or productivity outcome is claimed.

## Walkthrough · Catching the wrong revision

A reviewer approves revision 02 of a fictional status card. The verifier
sees revision 01. Even if the card looks right, testing it would tell us
nothing about the approved change.

```mermaid
flowchart TD
    A[Approved revision 02] --> B{Observed revision?}
    B -->|01| C[Hold promotion]
    C --> D[Correct artifact selection]
    D --> B
    B -->|02| E[Check fresh, stale and unknown labels]
```

The operator keeps the prior version in place and corrects the selection.
Only after the verifier sees revision 02 can the label checks count toward
that release. Run the [synthetic trace](samples/workflow.json) locally:

```console
$ python3 samples/validate_trace.py
Synthetic trace valid: ordered gates, candidate continuity, and containment checked.
No production deployment or live system was verified.
```

## The operational problem

An assistant can produce a plausible patch and a persuasive explanation without
proving that the right change was approved, that its tests exercised the intended
behavior, or that the reviewed revision reached the running application. These
are separate questions. Treating a successful command as proof of all of them
leaves important gaps in a delivery decision.

The workflow described here makes each question explicit. A work item defines
the requirement; versioned source identifies the candidate; a reviewer checks
the change; the operator authorizes release; and independent observations check
the deployed artifact and its visible behavior. Monitoring can reveal later
problems but cannot replace these checks.

## Eric's role and the evidence boundary

Eric Diaz is accountable for the scope and review of this public case study.
AI assistance was used to draft its original prose, diagrams, synthetic fixture,
and verification code. Responsibility for publication stays with the operator.
Model providers and external tooling have their own behavior and ownership; no
vendor implementation or private repository history is reproduced here.

This describes a control model and the practices being documented today.
**Current controls do not describe every historical change.** The synthetic
example is executable evidence about this repository's fixture validator only.
It cannot establish whether any private deployment followed the workflow.
See [provenance and exclusions](PROVENANCE.md).

## A dated synthetic requirement-to-verification trace

The [fixture](samples/workflow.json) is dated **2026-09-15** for illustration.
The fictional change adds a visible freshness label to a status card. The
assistant may inspect synthetic inputs and propose a patch; it cannot approve
its own release or broaden the tool scope.

| Stage | Synthetic evidence | Decision |
|---|---|---|
| Requirement | Status card must distinguish fresh and stale input | Keep the change limited to the freshness label |
| Scope approval | Operator approves fixture reads and a candidate patch | No external system access is needed for this example |
| Source review | Reviewer examines the candidate and expected behavior | Candidate is ready for tests |
| Tests | Fresh, stale, and absent timestamps have explicit expectations | Attach results to the same candidate |
| Release approval | Operator approves the reviewed candidate | Deployment remains a separate action |
| Artifact check | Observed revision differs from the approved candidate | Hold promotion and record the mismatch |
| Containment | Operator retains the prior accepted version | Do not claim the candidate is live |
| Corrected artifact check | Observed revision matches the candidate | Proceed to behavior verification |
| Live behavior check | Freshness label matches the synthetic expectations | Record a bounded successful check |
| Monitoring | Follow-up observation is recorded for that candidate | Completion does not imply indefinite health |

The blocked attempt is intentional. It shows why build success alone is an
insufficient release signal. The validator requires containment after a blocked
artifact check and refuses a trace that marks the wrong revision as verified.
These checks read local JSON; they do not deploy or monitor anything.

## Architecture and decisions

Read the [architecture and text equivalent](architecture.md), then the decisions:

- [Evidence ownership and sources of truth](decisions/001-evidence-ownership.md)
- [Separate proposal from approval](decisions/002-approval-boundary.md)
- [Verify the artifact and contain failure](decisions/003-verification-and-containment.md)

The tradeoff is deliberate: explicit checkpoints add review effort and can delay
delivery. They make uncertainty visible. A real system must decide who supplies
each observation, how long it remains useful, and who acts when evidence is
missing. This repository does not prescribe an access topology or recovery
procedure.

## Run the offline example

Python 3.11 or newer is required. No packages, credentials, model service, or
network connection are needed for these commands:

```bash
python3 samples/validate_trace.py
PYTHONDONTWRITEBYTECODE=1 python3 -m unittest discover -s tests -v
```

Expected example output:

```text
Synthetic trace valid: ordered gates, candidate continuity, and containment checked.
No production deployment or live system was verified.
```

The tests remove required gates, replace approval actors, substitute revisions,
and disturb event timing. Additional checks cover local Markdown links,
publication structure, common disclosure patterns, and CI configuration.
These are regression checks, not a complete secret scanner or publication audit.

## Limitations and maintenance

The fixture's approvals and observations are assertions in a file, not signed
attestations. Passing validation does not authenticate them, establish their
independence, or authorize any action. No automatic rollback, production
connector, model client, or monitoring agent is included. No production screenshot
is needed; [image policy](screenshots/README.md) records that choice.

[Support](SUPPORT.md) describes maintenance and verification limits.
[Security](SECURITY.md) explains disclosure boundaries.
[Contributing](CONTRIBUTING.md) sets the review requirements.
Original samples, tests, and CI configuration use the [MIT License](LICENSE);
documentation and diagrams use [CC BY 4.0](LICENSE-DOCS).
