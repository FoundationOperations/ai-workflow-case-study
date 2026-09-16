# Security and disclosure

This repository is documentation and an offline fixture validator. It contains
no production connector, credential loader, deployment command, or model client.
Running the documented example reads local JSON and prints a validation result.
It does not authorize or perform external actions.

Do not submit private records, credentials, internal system details, or production
screenshots in issues or contributions. Use GitHub private vulnerability reporting
when available. If unavailable, open a minimal issue requesting a private channel
without describing the sensitive finding publicly.

The validator checks structural consistency of a synthetic trace. It does not
authenticate actors, verify observations against a real system, or make an
untrusted trace authoritative. Public CI uses GitHub-hosted runners and read-only
repository permissions; it requires no supplied secrets and contacts no
production system. GitHub's runner and checkout infrastructure remain external
services, so CI is not an offline execution environment.

See [provenance and exclusions](PROVENANCE.md). Pattern checks are a regression
aid; a full-history secret scan and manual disclosure review remain release gates.
