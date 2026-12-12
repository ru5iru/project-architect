# Release 1.1.0

## Decision

Version 1.1.0, a minor release. It adds capabilities and keeps existing plans, records and generated projects valid: the new `surface` and `wiredBy` task fields, the three extra record sections and the document freshness script are opt-in for older projects, and `Integration gate` lines in old records still pass. New projects (`--baseline`) now must declare a `surface` on feature tasks, which only affects plans written from this version on. The owner chose 1.1.0 over 1.0.1 because of the new capabilities.

## What the release contains

Everything under "1.1.0" in [CHANGELOG.md](../../CHANGELOG.md): agent-neutral structure (capability tiers, adapters, compatibility matrix), documentation rewrite, 20 new templates and a golden example, front matter and template validation, vertical slices with use-before-done records, the freshness script, and evaluation cases E01 to E22.

## What the release does not show

- **No agent client has been run.** The compatibility matrix and all 22 evaluation cases are NOT RUN. The earlier plan was to release after at least one real result; the owner decided to release without one. The release notes must say so, and `README.md` already links the status to `VERIFICATION.md`.
- **The new rules are evidenced by one project**, read but not built (see [vertical-slices-and-living-docs.md](vertical-slices-and-living-docs.md)).
- **Hosted CI** passed on the feature branch for Python 3.11 and 3.13; it has not run on the release commit.

## Steps left for the owner

1. Merge the feature pull request, then this release pull request, into `master`.
2. On the merged `master` commit, create the annotated tag `v1.1.0` and build the verified ZIP as in [MAINTENANCE.md](../MAINTENANCE.md). A tag on an unmerged commit would point at history `master` never contains.
3. Push the tag, and create a GitHub Release only with the owner's authorization, using the `1.1.0` changelog section and stating that no agent client has been tested.
