# Task Merge

What the task, epic, board and initiative records, or a hot-fix's issue, become after one confirmed task merge.

Follow the [Procedure](#procedure "ƒ"), adhering to [Rules](../rules.md) and [Conventions](../conventions.md).

## Procedure

### 1. Record a Hot-Fix

- For the merge of a [hot-fix](../artifacts/hotfix.md), recorded as its [Delivery Record](../artifacts/hotfix.md#delivery-record) states:
  - Follow [Issue Delivery](issue-delivery.md "ƒ") for the hot-fix, with the merge result and the complete issue-link snapshot as its evidence.
  - Follow [Issue Closure](issue-closure.md "ƒ") for the hot-fix issue when eligible.
  - Apply [Settle Hot-fix Board Status](../artifacts/hotfix.md#settle-hot-fix-board-status "ƒ") with the supplied board and the hot-fix issue.
  - Return to the caller.

- For any other merge, continue at [Read and Record](#2-read-and-record).

### 2. Read and Record

- Apply [Read Delivery Evidence](../artifacts/delivery-evidence.md#read-delivery-evidence "ƒ") with the fetched initiative, epic and task issue JSON. The fetched initiative is the epic's [initiative record](../artifacts/epic-issue-body.md#initiative-record) every later step supplies.
- When it provides a Retitle or Normalized [delivery finding](../artifacts/epic.md#delivery-findings):
  - Apply [Publish Pull Request](../artifacts/pull-request.md#publish-pull-request "ƒ") with each Retitle finding's pull request and required title.
  - Apply [Save Tracker Issue](../artifacts/issue.md#save-tracker-issue "ƒ") with each Normalized finding's corrected epic body.
  - Apply [Read Delivery Evidence](../artifacts/delivery-evidence.md#read-delivery-evidence "ƒ") again with the same scope and [initiative record](../artifacts/delivery-evidence.md#initiative-record), and use its refreshed evidence.
- Follow [Issue Delivery](issue-delivery.md "ƒ") for the delivered unit, with the [initiative record](../artifacts/epic-issue-body.md#initiative-record).
- Follow [Issue Closure](issue-closure.md "ƒ") for an eligible task issue.

### 3. Review

Follow [Review Pull Request](review-pull-request.md "ƒ") for the affected epic base, with the epic's issue, the [initiative record](../artifacts/epic-issue-body.md#initiative-record), the project checkout, the fetched epic bases and the repository setting confirmed for the session.

### 4. Complete When Ready

- When every task and criterion is complete:
  - Follow [Epic Integration](epic-integration.md "ƒ") with the epic identity and body, the [initiative record](../artifacts/epic-issue-body.md#initiative-record), review identity, project checkout, current delivery records, complete issue-link snapshot, criterion verification evidence and supplied board identity. An unmet delivery or handoff condition stays pending.

### 5. Close the Epic

- After every epic base has merged:
  - Refresh the evidence.
  - Run [Sync Epic](../artifacts/epic-issue-body.md#sync-epic "ƒ") for the current epic in the project checkout with the fetched epic bases and the [initiative record](../artifacts/epic-issue-body.md#initiative-record).
  - Follow [Issue Closure](issue-closure.md "ƒ") when eligible, with the [initiative record](../artifacts/epic-issue-body.md#initiative-record).
  - Run [Sync Initiative](../artifacts/initiative-issue-body.md#sync-initiative "ƒ") with the current initiative, every linked epic record and the initiative's [pull request records](../artifacts/initiative-issue-body.md#pull-request-records). Initiative completion does not gate the epic's closure. The epic entering review is the one board change a task merge makes, and the initiative is left to its own sync.
