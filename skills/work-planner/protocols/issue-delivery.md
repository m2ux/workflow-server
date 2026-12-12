# Issue Delivery

The task and epic bodies, or a hot-fix's body, brought to what one pull request's delivery establishes.

Follow the [Procedure](#procedure "ƒ"), adhering to [Rules](../rules.md) and [Conventions](../conventions.md).

## Procedure

### 1. Hot-Fix

- For a [hot-fix](../artifacts/hotfix.md), recorded as its [Delivery Record](../artifacts/hotfix.md#delivery-record) states:
  - Apply [Verify Selected Criteria](../artifacts/acceptance-criteria.md#verify-selected-criteria "ƒ") for the selected criterion ids against current delivery evidence in the project checkout.
  - Apply [Sync Hot-fix Issue](../artifacts/hotfix.md#sync-hot-fix-issue "ƒ") for the selected hot-fix and delivering pull request with the provided verified criterion ids.
  - Apply [Save Tracker Issue](../artifacts/issue.md#save-tracker-issue "ƒ") with the provided body.
  - Provide the saved identity and findings to the caller.
  - Return to the caller.

- For any other issue, continue at [Task Issues](#2-task-issues).

### 2. Task Issues

- Apply [Verify Selected Criteria](../artifacts/acceptance-criteria.md#verify-selected-criteria "ƒ") for the selected criterion ids against current delivery evidence in the project checkout.
- Apply [Sync Task Issue](../artifacts/task-body.md#sync-task-issue "ƒ") with the provided verified criterion ids.
- Supply the issue JSON, pull request records, complete issue-link snapshot, delivering pull request number, verified criterion ids, and output body file.

### 3. Epic Rows

- Apply [Sync Epic](../artifacts/epic-issue-body.md#sync-epic "ƒ") for the current epic in the project checkout with the fetched epic bases and the [initiative record](../artifacts/epic-issue-body.md#initiative-record), retaining the confirmed task-to-pull-request matches.
- Retain the provided epic body for criterion recording and publication.
- Interpret the provided [Delivery Findings](../artifacts/epic.md#delivery-findings).
- Apply [Populate Epic Issue Body](../artifacts/epic-issue-body.md#populate-epic-issue-body "ƒ") for a confirmed unplaced task.
- Apply [Sync Epic](../artifacts/epic-issue-body.md#sync-epic "ƒ") again for the refreshed epic evidence in the project checkout with the fetched epic bases and the [initiative record](../artifacts/epic-issue-body.md#initiative-record), retaining the confirmed task-to-pull-request matches.

### 4. Coverage Agreement

- Report the coverage disagreements provided in [Delivery Findings](../artifacts/epic.md#delivery-findings).
- Continue recording links, verified criteria and Done.

### 5. Criteria and Bodies

- Use the epic body provided by Sync Epic.

#### Remaining Criteria

- When verified criterion ids remain unticked in that body:
  - Apply [Tick Verified Criteria](../artifacts/acceptance-criteria.md#tick-verified-criteria "ƒ") for the provided verified criterion ids and the epic's [initiative record](../artifacts/acceptance-criteria.md#initiative-record).
  - Retain the body provided by that Tick Verified Criteria call.

#### Body Publication

- Apply [Save Tracker Issue](../artifacts/issue.md#save-tracker-issue "ƒ") with the retained epic body and each [task body](../artifacts/task-body.md#output-body) provided in [Task Issues](#2-task-issues).
- Provide the saved identities and findings to the caller.
