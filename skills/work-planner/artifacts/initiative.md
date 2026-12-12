# Initiative

An initiative's epic delivery, criterion verification and completion state.

## Operations

### Check Initiative Completion

The initiative's completion as [Delivery State](#delivery-state) states it, from current epic, criterion and pull request evidence.

#### 1. Report Initiative Delivery

Apply [Sync Initiative](initiative-issue-body.md#sync-initiative "ƒ") with the [Initiative Record](#initiative-record), every linked epic's [Epic Records](#epic-records) and the initiative's [pull request records](initiative-issue-body.md#pull-request-records), omitting `--fix`.

#### 2. Identify Completion Blockers

- Take its closable result and [Delivery Findings](#delivery-findings) as the completion of every condition but the Development-linked pull requests, whose merges [Delivery Evidence](issue.md#delivery-evidence) gates at closure.
- Retain each condition the result names unmet, and each epic it reports unchanged, as a blocker. Missing evidence leaves completion unconfirmed.

#### 3. Provide Completion Result

Provide the completion result with its supporting issue identities, evidence revisions and blockers, or [Failure](#failure) when the report cannot be read.

## Fields

### Identity

An initiative is identified by its repository and issue number. It groups and tracks its epics. Its only branches are the [initiative branches](delivery-branches.md#initiative-branches) it declares, and its only pull requests their [initiative reviews](pull-request.md#initiative-review).

### Delivery State

The state records every linked epic's completion, each initiative criterion's verification and tick, and the complete Development-linked pull request set and merge states. Each finding retains its source identity and evidence revision.

When an epic is delivered is [Delivered Epic](epic.md#delivered-epic). An epic the run was not given is unchecked: its row's Done cell stands, the sync reports the row unchanged, and completion stays unconfirmed. Criterion readiness and premature ticks are [Delivery Findings](#delivery-findings); delivery alone does not verify a criterion.

Initiative completion requires every linked epic delivered, every criterion verified and ticked, every Development-linked pull request merged, and each [initiative branch](delivery-branches.md#initiative-branches) it declares merged into its long-lived branch by its [initiative review](pull-request.md#initiative-review) in every repository holding it. Incomplete evidence leaves completion unconfirmed. The result names each missing condition.

### Delivery Findings

| Finding | Condition in the Supplied Initiative, Epic and Pull Request Records |
| --- | --- |
| Ready to verify | The initiative criterion is unticked and every epic whose Coverage cites it is delivered. |
| Ticked early | The initiative criterion is ticked and an epic whose Coverage cites it is undelivered. |
| Unmerged | Once every epic is delivered and every criterion ticked, a declared [initiative branch](delivery-branches.md#initiative-branches), in a repository holding it, that its [initiative review](pull-request.md#initiative-review) there has not merged into its long-lived branch, naming the repository where it is not the initiative's own, as `o/other:i07/main`, and an open pull request that merges it. A draft pull request is named draft. |
| Target | An open or merged pull request from a declared initiative branch into anything but its long-lived branch, naming where it goes and where it belongs, and its repository where that is not the initiative's own, as `o/other#991`. |
| Unevaluable | Of an initiative declaring an [initiative branch](delivery-branches.md#initiative-branches), a repository other than the initiative's own holding one of its epics, none of whose pull requests the run was given carries the initiative's prefix, as [Fetch Initiative Pull Requests](pull-request.md#fetch-initiative-pull-requests "ƒ") fetches them, so its initiative branches are unread; the initiative is not closable. |
| No epic | A pull request [No epic](epic.md#delivery-findings) defines. |
| Retitle | A pull request naming an epic of the initiative by a task id, with the title [Retitle](epic.md#delivery-findings) gives it. |

Epic delivery must follow [Delivery State](#delivery-state). Each finding names the criterion and the supporting or missing epic evidence.

### Initiative Record

The supplied complete current issue JSON of an initiative, whose Overview declares its [initiative branches](initiative-issue-body.md#initiative-branch). eg `issue-936.json`

### Epic Records

Every linked epic's current JSON. eg `issue-943.json issue-937.json`

### Failure

The operation and error, or the missing evidence, that prevents a completion result.
