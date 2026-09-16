# Provenance and exclusions

## Public material

This repository was newly authored for a sanitized case study in 2026.
Eric Diaz is the accountable public author. AI assistance contributed drafting
and verification code. The sample trace is synthetic, including its date and
the deliberately blocked deployment check. It is not a redacted production log.

| Material | Origin | Public disposition |
|---|---|---|
| Prose and decision records | New explanation of the requested control model | Original documentation, CC BY 4.0 |
| Mermaid diagram and adjacent text | New conceptual relationships | Original documentation, CC BY 4.0 |
| JSON trace | Invented scenario and evidence labels | Original sample, MIT |
| Trace validator and tests | New standard-library Python code | Original software, MIT |
| CI workflow | New workflow using an external checkout action | Original configuration, MIT; action remains upstream-owned |
| Screenshots | None included | No production images or image metadata included |

The only named external CI action is
[actions/checkout](https://github.com/actions/checkout), pinned to
`d23441a48e516b6c34aea4fa41551a30e30af803` (v6.1.0, Node 24). Its
implementation is not copied into
this repository and remains subject to its upstream license. Python and GitHub
Actions are runtime services/tools, not source material redistributed here.
There are no third-party Python dependencies or model SDKs.

## Excluded material

- Private source code, Git history, operational logs, and production fixtures.
- Third-party agent-framework code, including DeerFlow-derived implementations,
  and close paraphrases of their documentation or workflows.
- Vendor prompts, proprietary playbooks, licensed interface components, fonts,
  icons, logos, and production screenshots.
- Personal records, private identities, internal hosts or routes, account
  relationships, credentials, and instructions for reaching private systems.
- Unverified numeric outcomes or claims that controls covered all past work.

No private implementation is licensed or disclosed by these public samples.
The original author and company identity are intentional public attribution;
fixture actors are generic roles, not real people or accounts.

## What a reader may conclude

The repository demonstrates a reviewable control model and an executable check
of its synthetic trace. It does not establish deployment dates, business impact,
provider compliance, historical control coverage, or operational reliability.
Any future real-world claim needs separate evidence and disclosure review before
it enters this repository.

Publication approval, hosted CI, and any release tag are separate checkpoints.
Local tests alone do not establish those outcomes.
