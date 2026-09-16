# Contributing

Keep changes focused on making the documented control model easier to inspect.
Preserve the synthetic labels and separate local verification from any claim of
production use. Do not add real system details, vendor implementations, copied
private code, or unsupported measured outcomes.

Before requesting review, run the example and offline tests documented in the
[README](README.md). Update behavior tests when changing the validator. Check
relative links, diagram text equivalents, attribution, and publication boundaries.
Examples should use fictional roles and reserved example domains if an address
is necessary; prefer no address at all.

Workflow changes must retain GitHub-hosted runners, read-only permissions,
immutable action pins, and no supplied secrets. Passing CI does not waive manual
provenance or disclosure review. Contributions use the applicable repository
license: [MIT for software](LICENSE) or [CC BY 4.0 for documentation](LICENSE-DOCS).
