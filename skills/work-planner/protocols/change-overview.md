# Change Overview

The published architecture overview, planning record and pull request link that explain one pull request's change.

Follow the [Procedure](#procedure), adhering to [Rules](../rules.md) and [Conventions](../conventions.md).

## Procedure

### 1. Prepare the Evidence

- [Read Pull Request State](../artifacts/pull-request.md#read-pull-request-state) for the supplied pull request to obtain its identity, title, base commit and verified head.
- [Create Pull Request Worktree](../artifacts/delivery-branches.md#create-pull-request-worktree) with the project checkout, pull request number and verified head.

#### Changed Head

- On a changed-head finding:
  - [Read Pull Request State](../artifacts/pull-request.md#read-pull-request-state) again for the same pull request.
  - [Create Pull Request Worktree](../artifacts/delivery-branches.md#create-pull-request-worktree) again with the project checkout, same pull request number and new verified head.

#### Matching Head

- Continue to measurement only when the worktree matches that head.
- [Read Pull Request State](../artifacts/pull-request.md#read-pull-request-state) for its changed paths.
- [Measure Repository Change](../artifacts/repository-graph.md#measure-repository-change) with the review checkout it returns, verified head and base commit.
- On stale index evidence, [Measure Repository Change](../artifacts/repository-graph.md#measure-repository-change) again with the review checkout, verified head and base commit after its index update.

#### Changed Revision

- On a changed revision:
  - [Read Pull Request State](../artifacts/pull-request.md#read-pull-request-state) again.
  - Rebuild the worktree evidence.

#### Freshness Result

- Provide any unresolved freshness blocker before writing the overview.

### 2. Write the Overview

- Locate any existing overview record for this pull request number before creating a record.

#### Existing Record

- When one exists:
  - Reuse its folder identity.
  - [Populate Architecture Overview](../artifacts/architecture-overview.md#populate-architecture-overview) with the graph measurements from [Prepare the Evidence](#1-prepare-the-evidence), the verified head and the record's overview file, which replaces its overview while preserving the record's other content.

#### New Record

- When none exists:
  - Choose a planning-folder identity whose reference is the pull request number and whose slug comes from its title.
  - [Populate Planning Record](../artifacts/planning-record.md#populate-planning-record) to prepare that folder.
  - [Populate Architecture Overview](../artifacts/architecture-overview.md#populate-architecture-overview) with the graph measurements from [Prepare the Evidence](#1-prepare-the-evidence), the verified head and an overview file in that folder.

#### Overview Result

- Retain the provided [Overview File](../artifacts/architecture-overview.md#overview-file) for registration in its planning record.

### 3. Register the Overview

[Populate Planning Record](../artifacts/planning-record.md#populate-planning-record) with the record identity, folder, overview file and pull request link. The overview is its one Artifacts row and the pull request is under Links.

### 4. Publish and Link

- [Publish Planning Record](../artifacts/planning-record.md#publish-planning-record) for the record's folder, so the overview resolves.
- Use the current body and published overview URL.

- Add [Overview URL](../artifacts/pull-request-body.md#overview-url) as the Architecture Overview reference in the References of [Current Body](../artifacts/pull-request-body.md#current-body), creating that section in its [Template](../artifacts/pull-request-body.md#template) position when absent and writing to [Output Body](../artifacts/pull-request-body.md#output-body).

- Preserve an existing row already naming the overview. The link uses the engineering-artifacts base URL so later files resolve from the same record.

```markdown
- **R1.** [Architecture Overview](https://github.com/{owner}/{repo}/tree/engineering/artifacts/planning/2026-10-08-950-queue-placement/architecture-overview.md) — the change's structure, its flows, and the order to read the diff.
```

- Retain the complete [updated body](../artifacts/pull-request-body.md#output-body) file for publication.
- [Publish Pull Request](../artifacts/pull-request.md#publish-pull-request) with the provided file.
- Provide the pull request, record folder, published overview, diagrams and References row to the caller.
