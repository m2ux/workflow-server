# Sync Mode

Records delivery on an initiative, its epics, and their task issues. Each task that has a pull request is linked to that pull request, open or merged. Criteria that now hold are recorded, complete rows are marked done, complete issues are closed, and the initiative's theme board is brought up to date.

Follow the [Procedure](#procedure "ƒ"), adhering to [Rules](../rules.md) and [Conventions](../conventions.md) and ensure all [Outcomes](#outcomes) are met.

## Procedure

### 1. Select

- Select an initiative with its open epics, or the epics the user names.

- Apply [Read Tracker Issue](../artifacts/issue.md#read-tracker-issue "ƒ") for each selected issue before inspecting its Open Questions or format.
- Use the provided current JSON and body in the following checks.

- For an epic with Open Questions:
  - Obtain the user's decision on each question.
  - Apply [Apply Body Corrections](../artifacts/issue-body.md#apply-body-corrections "ƒ") with confirmed resolutions with the epic template and field conditions.
  - Apply [Save Tracker Issue](../artifacts/issue.md#save-tracker-issue "ƒ") with the provided body.
  - Fetch the saved epic.
  - Continue only when its Open Questions section is resolved; otherwise provide the unresolved questions as blockers.

- Apply [Validate Issue Body](../artifacts/issue-body.md#validate-issue-body "ƒ"). For a rejected issue:
  - Apply [Repair Issue Format](../artifacts/issue-body.md#repair-issue-format "ƒ") for the selected issue against its kind’s template and field conditions.
  - When it returns, fetch the saved body again.
  - Validate that saved body before continuing to [Fetch](#2-fetch).
  - Provide a remaining format failure as a blocker.

### 2. Fetch

- Apply [Read Tracker Issue](../artifacts/issue.md#read-tracker-issue "ƒ") for each issue, including each task issue under an epic being synced, titled as [Titles](../artifacts/task-body.md#titles) states.
- Apply [Read Delivery Evidence](../artifacts/delivery-evidence.md#read-delivery-evidence "ƒ") for the selected repositories and the selected initiative as its [initiative record](../artifacts/delivery-evidence.md#initiative-record), against current issue records.
- When it provides a Retitle or Normalized [delivery finding](../artifacts/epic.md#delivery-findings):
  - Apply [Publish Pull Request](../artifacts/pull-request.md#publish-pull-request "ƒ") with each Retitle finding's pull request and required title.
  - Apply [Save Tracker Issue](../artifacts/issue.md#save-tracker-issue "ƒ") with each Normalized finding's corrected epic body.
  - Apply [Read Delivery Evidence](../artifacts/delivery-evidence.md#read-delivery-evidence "ƒ") again with the same scope and [initiative record](../artifacts/delivery-evidence.md#initiative-record), and use its refreshed evidence.
- Use its provided pull request records, complete issue-link snapshot and findings in the following steps.
- Apply [Confirm Repository Auto-Close](../artifacts/issue.md#confirm-repository-auto-close "ƒ") for the repository holding the issues, which gates every link, merge and closure this run makes.
- Capture each issue's Development links.

### 3. Unnamed Deliveries

- When the user says work has landed but no pull request names its epic:
  - Find the pull request.
  - Confirm it with the user.
  - Apply [Publish Pull Request](../artifacts/pull-request.md#publish-pull-request "ƒ") with the epic's reference, `[I07:E00] Purpose`.
  - Apply [Read Initiative Pull Requests](../artifacts/pull-request.md#read-initiative-pull-requests "ƒ") again, with the fetched issue files.
  - Apply [Fetch Pull Request Issue Links](../artifacts/pull-request.md#fetch-pull-request-issue-links "ƒ") again.

### 4. Match Pull Requests to Tasks

- Apply [Inspect Epic Delivery](../artifacts/epic.md#inspect-epic-delivery "ƒ") for each epic with the selected initiative as its [initiative record](../artifacts/epic.md#initiative-record) and the fetched epic bases.
- For a Normalized finding:
  - Apply [Save Tracker Issue](../artifacts/issue.md#save-tracker-issue "ƒ") with the provided output body.
  - Apply [Inspect Epic Delivery](../artifacts/epic.md#inspect-epic-delivery "ƒ") again for the saved epic with the same [initiative record](../artifacts/epic.md#initiative-record) and epic bases.

- Use the unmatched and in-flight results defined in [Delivery Findings](../artifacts/epic.md#delivery-findings).
- Read its changes and description against the tasks' Descriptions.
- Name the tasks it works on: one task, or tasks that name each other in Joins.
- Put any match that is not clear to the user.

### 5. Sync Each Task Issue

- For a task with a delivering pull request, open or merged, Follow [Issue Delivery](../protocols/issue-delivery.md "ƒ") with that pull request, the task's selected criterion ids, the project checkout, the fetched epic bases and the epic's [initiative record](../artifacts/epic-issue-body.md#initiative-record).
- Once the pull request has merged, Apply [Comment on Issue](../artifacts/issue.md#comment-on-issue "ƒ") to record it: `Delivered by #950.`
- Follow [Issue Closure](../protocols/issue-closure.md "ƒ") for the task issue when it reports closable.

### 6. Sync Each Epic

- Run [Sync Epic](../artifacts/epic-issue-body.md#sync-epic "ƒ"), linking every match from [Match Pull Requests to Tasks](#4-match-pull-requests-to-tasks), open or merged, with the task issues, the project checkout and the fetched epic bases and the [initiative record](../artifacts/epic-issue-body.md#initiative-record). Linking a pull request replaces the planning-record link on that task.

- Handle the provided delivery findings:
  - **Normalized.**
    - [Patch](#9-patch) publishes the corrected table.
  - **Retitle.**
    - Apply [Publish Pull Request](../artifacts/pull-request.md#publish-pull-request "ƒ") with the pull request and the title it names.
  - **Conflict.**
    - Put it to the user.
  - **Unmatched.**
    - Match them as in [Match Pull Requests to Tasks](#4-match-pull-requests-to-tasks).
  - **In flight.**
    - Match them as in [Match Pull Requests to Tasks](#4-match-pull-requests-to-tasks).
  - **Draft.**
    - Follow [Review Pull Request](../protocols/review-pull-request.md "ƒ") for the epic base it names, with the epic's issue, the task pull requests merged into that base, the project checkout, the fetched epic bases, the [initiative record](../artifacts/epic-issue-body.md#initiative-record) and the confirmed auto-close setting, which opens its draft review pull request.
    - Leave the epic open while its delivery is incomplete.
  - **Unmerged.**
    - [Close](#10-close) opens its review pull request where none exists and carries it through Epic Integration to the user, who merges it.
  - **Target.**
    - Confirm the base it names against its work item's [Component](../artifacts/work-item.md#component): the confirmed bases are the epic bases of the long-lived branches its declared files name, whether the finding names one of them, another base, or several.
    - A unit whose work items name several long-lived branches takes each task branch's base from the long-lived branch its last slug word names.
    - Apply [Publish Pull Request](../artifacts/pull-request.md#publish-pull-request "ƒ") with an open pull request and the confirmed base.
    - Put a merged one to the user, since its merge cannot be moved.
  - **References.**
    - Follow [Review Pull Request](../protocols/review-pull-request.md "ƒ") to bring the body up to the merges, with the project checkout, the fetched epic bases and the [initiative record](../artifacts/epic-issue-body.md#initiative-record).
  - **Changes.**
    - Follow [Review Pull Request](../protocols/review-pull-request.md "ƒ") to restate the bullet naming the absent path, with the project checkout, the fetched epic bases and the [initiative record](../artifacts/epic-issue-body.md#initiative-record).
  - **No epic.**
    - Give it the epic it works on as [Unnamed Deliveries](#3-unnamed-deliveries) does, once the user confirms which.
  - **Uncited.**
    - Apply [Link Pull Request to Issue](../artifacts/pull-request.md#link-pull-request-to-issue "ƒ") with the link.
    - Apply [Fetch Pull Request Issue Links](../artifacts/pull-request.md#fetch-pull-request-issue-links "ƒ") again.
  - **Note.**
    - Link the pull request as in [Match Pull Requests to Tasks](#4-match-pull-requests-to-tasks).
  - **Unplaced.**
    - Draft the missing task row against [Work Breakdown](../artifacts/epic-issue-body.md#work-breakdown).
    - Apply [Check Plan Change Autonomy](../artifacts/plan-change.md#check-plan-change-autonomy "ƒ") for the row, which is a task creation, with the allowance the caller supplied.
    - Confirm an automatic row as drafted and Apply [Record Plan Change](../artifacts/plan-change.md#record-plan-change "ƒ") with that row.
    - A held row is settled as [Held Change](../artifacts/plan-change.md#held-change) states; an unanswered placement stays pending.
    - Apply [Revise Epic Rows](../artifacts/epic-issue-body.md#revise-epic-rows "ƒ") with the confirmed row.
    - Apply [Save Tracker Issue](../artifacts/issue.md#save-tracker-issue "ƒ") with the provided body.
    - Run [Sync Epic](../artifacts/epic-issue-body.md#sync-epic "ƒ") again with the saved epic, refreshed task records and the same epic bases and the [initiative record](../artifacts/epic-issue-body.md#initiative-record). An unanswered placement stays pending.
  - **Open questions.**
    - Return to [Select](#1-select) for this epic.
    - Resolve the questions there.
    - Fetch the saved body, then Run [Sync Epic](../artifacts/epic-issue-body.md#sync-epic "ƒ") again with the same epic bases and the [initiative record](../artifacts/epic-issue-body.md#initiative-record).
  - **Ready to verify.**
    - [Verify](#7-verify) settles them.
  - **Unmet.**
    - [Verify](#7-verify) settles the unticked criteria, planning a gap task for any that need further work.
  - **Ticked early.**
    - Untick them, or link the missing delivery.
  - **Disagreement.**
    - Continue recording links, verified criteria and Done despite the reported coverage disagreement.
  - **Unevaluable.**
    - Report each source and why to the user, with each check the run names not checked.
    - Leave an unmatched or in-flight pull request whose head is an epic base unmatched, since the run could not tell it from a task delivery.
    - Fetch each branch or head the run names unread, and Run [Sync Epic](../artifacts/epic-issue-body.md#sync-epic "ƒ") again with the same epic bases and the [initiative record](../artifacts/epic-issue-body.md#initiative-record).
  - **Source.**
    - Report it with the results.
  - **Not checked.**
    - Report each check with the unevaluable sources that left it unread.

- After applying the provided findings, Run [Sync Epic](../artifacts/epic-issue-body.md#sync-epic "ƒ") again for the refreshed epic evidence in the project checkout with the fetched epic bases and the [initiative record](../artifacts/epic-issue-body.md#initiative-record). Recording the epic's delivery is finished when unmatched, in flight, uncited, note, unchanged, and unplaced are clear, apart from a pull request the user leaves unmatched.

### 7. Verify

- Apply [Verify Selected Criteria](../artifacts/acceptance-criteria.md#verify-selected-criteria "ƒ") for the selected criterion ids against current delivery evidence in the project checkout.

- Retain the provided verified criterion ids and evidence for [Tick](#8-tick).

- For an unresolved epic criterion requiring further work:
  - Apply [Plan Gap Task](../artifacts/epic-issue-body.md#plan-gap-task "ƒ") for the delivered row and unmet criterion ids, using the project checkout, fetched epic bases and the [initiative record](../artifacts/epic-issue-body.md#initiative-record).
  - For each criterion it returns as already holding, Apply [Verify Selected Criteria](../artifacts/acceptance-criteria.md#verify-selected-criteria "ƒ") for the selected criterion ids against current delivery evidence in the project checkout.
  - Apply [Tick Verified Criteria](../artifacts/acceptance-criteria.md#tick-verified-criteria "ƒ") with the provided verified ids, the current epic JSON, its [initiative record](../artifacts/acceptance-criteria.md#initiative-record), pull request records, complete issue-link snapshot and output body path, and Apply [Save Tracker Issue](../artifacts/issue.md#save-tracker-issue "ƒ") with the provided body.
  - Resume with its recorded disposition; a criterion that cannot be confirmed stays unticked.

### 8. Tick

Apply [Tick Verified Criteria](../artifacts/acceptance-criteria.md#tick-verified-criteria "ƒ") with the confirmed criteria and each epic's [initiative record](../artifacts/acceptance-criteria.md#initiative-record).

### 9. Patch

Apply [Save Tracker Issue](../artifacts/issue.md#save-tracker-issue "ƒ") with each changed body from its output body file.

### 10. Close

- Apply [Select Project Board](../artifacts/board.md#select-project-board "ƒ") for the initiative theme when the caller supplied no board identity. Report an absent board; integration still follows its own evidence gates.
- When the preceding Sync Epic call reports an epic base unmerged and names no open pull request:
  - Follow [Review Pull Request](../protocols/review-pull-request.md "ƒ") for that base, with the epic's issue, the task pull requests merged into that base, the project checkout, the fetched epic bases, the [initiative record](../artifacts/epic-issue-body.md#initiative-record) and the confirmed auto-close setting, which opens its draft review pull request.
  - Leave the epic open. Epic Integration establishes readiness from the completed delivery evidence.

- For each open epic pull request:
  - Follow [Epic Integration](../protocols/epic-integration.md "ƒ") with the epic identity and body, its [initiative record](../artifacts/epic-issue-body.md#initiative-record), review identity, project checkout, current delivery records, complete issue-link snapshot, criterion verification evidence and selected board identity or its confirmed absence.
  - Report incomplete delivery, each handoff blocker and each review pull request handed to the user.

- Fetch the pull requests again, so an epic base the user has merged reads as merged.

- Run [Sync Epic](../artifacts/epic-issue-body.md#sync-epic "ƒ") again with the refreshed records, the same project checkout and the same epic bases and the [initiative record](../artifacts/epic-issue-body.md#initiative-record).
- Follow [Issue Closure](../protocols/issue-closure.md "ƒ") each epic the re-run reports closable, with its [initiative record](../artifacts/epic-issue-body.md#initiative-record).

### 11. Sync the Initiative

- Run [Sync Initiative](../artifacts/initiative-issue-body.md#sync-initiative "ƒ") with the epic JSON fetched after closing and the initiative's [pull request records](../artifacts/initiative-issue-body.md#pull-request-records).

- For provided criteria ready to verify:
  - Apply [Verify Selected Criteria](../artifacts/acceptance-criteria.md#verify-selected-criteria "ƒ") for the selected criterion ids against current delivery evidence in the project checkout.
  - Apply [Tick Verified Criteria](../artifacts/acceptance-criteria.md#tick-verified-criteria "ƒ") with provided verified ids, the initiative JSON, every linked epic record, its [pull request records](../artifacts/acceptance-criteria.md#pull-request-records) and output body file.
  - Report the remaining findings as pending.

#### Save Verified Initiative

- When a tick changed the initiative, Apply [Save Tracker Issue](../artifacts/issue.md#save-tracker-issue "ƒ") with its output body file, so the board sync reads every criterion ticked.

#### Open the Initiative Review

- For each [initiative branch](../artifacts/delivery-branches.md#initiative-branches) it reports unmerged:
  - Follow [Review Pull Request](../protocols/review-pull-request.md "ƒ") for its [initiative review](../artifacts/pull-request.md#initiative-review), with the open pull request the finding names when there is one, the initiative JSON, every linked epic record, the initiative's [pull request records](../artifacts/initiative-issue-body.md#pull-request-records), the project checkout, the confirmed auto-close setting and the provided delivery findings, requesting handoff.
  - Retain the confirmed review evidence for [Initiative Review Handoff](#initiative-review-handoff), and report a blocker it returns to the user.
  - The review's merge is a condition of the initiative's completion, as [Delivery State](../artifacts/initiative.md#delivery-state) states.

#### Close Complete Initiative

- Apply [Check Initiative Completion](../artifacts/initiative.md#check-initiative-completion "ƒ") with the initiative's current JSON as its [Initiative Record](../artifacts/initiative.md#initiative-record), every linked epic record fetched after closing and its [pull request records](../artifacts/initiative-issue-body.md#pull-request-records), refreshed after any initiative review merge.
- When its result is complete, Follow [Issue Closure](../protocols/issue-closure.md "ƒ") for the initiative with the same [Initiative Record](../artifacts/initiative.md#initiative-record) and [pull request records](../artifacts/initiative-issue-body.md#pull-request-records).
- Report each blocker it names otherwise.

### 12. Sync the Board

- Apply [Select Project Board](../artifacts/board.md#select-project-board "ƒ") for the initiative's theme, or Apply [Select Proposals Board](../artifacts/proposals-board.md#select-proposals-board "ƒ") when the board synced is the [proposals board](../artifacts/proposals-board.md).

- When the board is absent:
  - Apply [Read Tracker Issue](../artifacts/issue.md#read-tracker-issue "ƒ") for the originating proposal identified in the initiative's [References](../artifacts/initiative-issue-body.md#references); provide unresolved provenance before board creation for a proposal-derived initiative.

#### Missing Board

- When the selected board is absent, use the owner, repository, theme title and originating proposal record when applicable.

##### 1. Create Absent Proposals Board

When the absent board is the [proposals board](../artifacts/proposals-board.md), Apply [Create Proposals Board](../artifacts/proposals-board.md#create-proposals-board "ƒ").

##### 2. Create Absent Theme Board

- When the selected theme board is absent:
  - Use the owner, [repository](../artifacts/board.md#repository), theme title and originating proposal record when applicable.
  - Require the originating proposal record in [Theme Provenance](../artifacts/board.md#theme-provenance) for a proposal-derived board; provide a missing-input finding when its designator is unavailable.
  - Run [Find Board Template](../artifacts/board.md#find-board-template "ƒ") under [Board Owner](../artifacts/board.md#board-owner) with the exact [theme-template title](../configuration.md#theme-boards).
  - Use the provided number as the copy source.
  - Run [Copy Board Template](../artifacts/board.md#copy-board-template "ƒ") with that template number, the owner and the title required by [Theme Board Title](../artifacts/board.md#theme-board-title).
  - Retain the new board number. The copy carries the [theme-board fields](../configuration.md#theme-boards).
  - Run [Link Board to Repository](../artifacts/board.md#link-board-to-repository "ƒ") with the owner, new board number and [repository](../artifacts/board.md#repository).
  - Retain the [Copied Board](../artifacts/board.md#copied-board) after linking succeeds.
  - Require the new theme's label and board before an initiative takes that theme.

- The theme board must hold the theme's initiatives, epics, task issues and [hot-fixes](../artifacts/hotfix.md#board-status).

##### 3. Retain Copied Board

Retain the [Copied Board](../artifacts/board.md#copied-board) after the selected creation path succeeds.

#### Saved Board Delivery

- After the issue bodies and closures are saved:

##### 1. Read Current Delivery Evidence

- Read the issues, the board and its delivery records.
- Apply [Read Tracker Issue](../artifacts/issue.md#read-tracker-issue "ƒ") for the [Saved Identities](../artifacts/board-delivery.md#saved-identities).
- Apply [Read Board State](../artifacts/board.md#read-board-state "ƒ") for the selected board.
- Apply [Fetch All Delivery Pull Requests](../artifacts/pull-request.md#fetch-all-delivery-pull-requests "ƒ") for its repositories and items.
- Apply [Fetch Pull Request Issue Links](../artifacts/pull-request.md#fetch-pull-request-issue-links "ƒ") for those records.
- Fetch the published agent review records linked from each open epic integration pull request, retaining absent or unreadable evidence as a handoff blocker.
- Apply [Read Board Configuration](../artifacts/board.md#read-board-configuration "ƒ").
- Run [Find User](../artifacts/board.md#find-user "ƒ").
- Retain these provided snapshots for the following computation.

##### 2. Plan Delivery Changes

- Run [Compute Board Changes](../artifacts/board-status.md#compute-board-changes "ƒ") to the captured evidence.
- Fetch each unresolved issue.
- Run [Compute Board Changes](../artifacts/board-status.md#compute-board-changes "ƒ") again, adding the fetched off-board issue records to the retained evidence.

##### 3. Apply and Confirm Calls

- Run each emitted call, including the assignee calls, which act on the issue rather than the board item.
- Apply [Read Board Configuration](../artifacts/board.md#read-board-configuration "ƒ") for each changed item to confirm its current status.

- If that item still shows the preceding status:
  - Repeat its emitted write call.
  - Apply [Read Board Configuration](../artifacts/board.md#read-board-configuration "ƒ") again for the same item. The item list can lag a write.

##### 4. Recompute Refreshed Board

- Fetch the issues and items again.
- Refresh the pull request metadata and linked published agent review records before recomputing statuses; either tip may have changed during the writes.
- Run [Compute Board Changes](../artifacts/board-status.md#compute-board-changes "ƒ") to the refreshed evidence, retaining every resolved off-board issue record.
- Stop when it emits no further call and every changed item has been confirmed. An issue added in one pass gets its status in the next.

##### 5. Retain Confirmed Board Statuses

Retain [Confirmed Statuses](../artifacts/board-delivery.md#confirmed-statuses) after every changed item has been confirmed, retaining any unresolved discrepancy.

#### Initiative Review Handoff

- For each initiative review with confirmed review evidence whose initiative the board confirms In Review, or whose board is confirmed absent:
  - Apply [Read Pull Request State](../artifacts/pull-request.md#read-pull-request-state "ƒ") for its fresh metadata.
  - Run [Validate Agent Review](../artifacts/agent-review.md#validate-agent-review "ƒ") with that metadata and its [Published Reviews](../artifacts/pull-request.md#published-reviews). On a finding, report it and leave the review draft.
  - For a draft with passing evidence, Run [Mark Review Ready](../artifacts/pull-request.md#mark-review-ready "ƒ") with its node id, as [State](../artifacts/pull-request.md#state) orders the two.
  - Provide the ready review to the user, who reviews and merges it, as [Merge Permission](../artifacts/pull-request.md#merge-permission) states.

### 13. Explain Each Change Entering Review

- For each epic newly confirmed In Review by [Sync the Board](#12-sync-the-board), and each initiative review [Initiative Review Handoff](#initiative-review-handoff) marked ready:
  - Follow [Understand Mode](understand-mode.md "ƒ") with each epic review pull request, one run per base, and with each initiative review, one run per repository.
  - Complete each overview before continuing. An issue already In Review when the sync began keeps the overview it has: the pull request it explains is the one already reviewed. A reviewer meets the overview on the pull request it explains. The run that integrates an epic base owns that epic's overview; this step writes one only where [Sync the Board](#12-sync-the-board) confirms an epic In Review that integration did not already explain.

### 14. Report

- Provide saved delivery results and unresolved findings to the caller, or present them to the user for a direct request.

- Report queue decisions unevaluated by this run.

#### Closure Evidence Audit

- Select the repository holding the issues and the initiative, epics and tasks this run touched as [Audit Selection](../artifacts/issue.md#audit-selection).

- Fetch only the closed issues in [Audit Selection](../artifacts/issue.md#audit-selection) using [Authenticated Access](../artifacts/issue.md#authenticated-access), saving evidence to [Output Files](../artifacts/issue.md#output-files):
  - For named issues, Run [Fetch Selected Closed Issues](../artifacts/issue.md#fetch-selected-closed-issues "ƒ") with their numbers.
  - For the whole [repository](../artifacts/issue.md#repository), Run [Fetch Closed Issues](../artifacts/issue.md#fetch-closed-issues "ƒ").

- An empty collection means none of the named issues is closed; retain an empty audit result and continue to the per-issue report.

- Run [Capture Issue Links](../artifacts/issue.md#capture-issue-links "ƒ") with that collection; an unreadable relation is provided as a blocker and the sweep does not run.

- Run [Sweep Closure Evidence](../artifacts/issue.md#sweep-closure-evidence "ƒ") with the collection and the issue-links file.

- Retain [Closure Findings](../artifacts/issue.md#closure-findings) with each unsupported issue’s state reason and findings, and each unevaluable issue as missing evidence. List not-planned closures separately for reference. The audit changes no issue.

#### Per-Issue Report

- Report per issue: tasks linked, criteria ticked, rows marked done, criteria left unticked and why, conflicts, [test plan](../artifacts/test-plan.md) disagreements, what was closed, each board and assignee change, and each overview written. What the report names about criteria is [Coverage Reports](../artifacts/issue-body.md#coverage-reports).

## Outcomes

- **Delivery recorded.**
  The user has each landed task tied to the pull request that delivered it, and has what now holds recorded on the initiative and its epics.
- **Complete work closed.**
  Work that is complete is closed.
- **The board is current.**
  The theme board shows where the initiative and its epics stand, including what a reviewer can take up.
- **A change entering review is explained.**
  Each epic or initiative that enters review has an overview on the pull request a reviewer reads.
- **The queue stays undecided.**
  A sync on its own leaves the choice of what to start next undecided.
