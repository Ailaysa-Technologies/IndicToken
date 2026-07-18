# IndicToken Governance

## Decision-Making Model

IndicToken follows a **benevolent dictator** governance model for early stages, transitioning to a **meritocratic** model as the project grows.

### Current Roles

| Role | Responsibility |
|---|---|
| **Project Lead** | Final say on architecture, releases, and disputes |
| **Maintainers** | Review and merge PRs, triage issues |
| **Contributors** | Submit PRs, participate in discussions |

### How Decisions Are Made

1. **Small changes** (bug fixes, docs): Any maintainer can approve and merge.
2. **Feature additions**: Requires at least 2 maintainer approvals and a 72-hour review window.
3. **Architecture changes**: Open RFC (Request for Comments) issue, minimum 7-day discussion period, final call by Project Lead.
4. **Breaking changes**: Must be discussed in an RFC and included in a major version bump.

### Becoming a Maintainer

Contributors who consistently submit high-quality contributions and help with code review may be nominated as maintainers. Nominations are discussed among existing maintainers, with a 2-week voting period.

### Code Ownership

The [`CODEOWNERS`](.github/CODEOWNERS) file defines who must review changes to specific parts of the codebase.

### Release Process

1. Releases follow [Semantic Versioning](https://semver.org/).
2. Release candidates are tagged and tested for at least 1 week.
3. The Project Lead or a designated maintainer publishes the release.

### Dispute Resolution

1. Discussion in the relevant GitHub issue or PR.
2. If unresolved, escalation to a private maintainer vote (majority wins).
3. Final arbitration by the Project Lead.
