# Initiative

An initiative's epic delivery, criterion verification and completion state.

## Fields

### Identity

An initiative is identified by its repository and issue number. It groups and tracks its epics. Its only branches are the [initiative branches](delivery-branches.md#initiative-branches) it declares, and its only pull requests their [initiative reviews](pull-request.md#initiative-review).

### Delivery State

The state records every linked epic's completion, each initiative criterion's verification and tick, and the complete Development-linked pull request set and merge states. Each finding retains its source identity and evidence revision.

An epic is delivered when its issue is closed as completed. An open or cancelled epic remains undelivered, including when all initiative criteria are ticked. An epic the run was not given is unchecked: its row's Done cell stands, the sync reports the row unchanged, and completion stays unconfirmed. Criterion readiness and premature ticks are [Delivery Findings](#delivery-findings); delivery alone does not verify a criterion.

Initiative completion requires every linked epic to be closed as completed, every criterion verified and ticked, every Development-linked pull request merged, and each [initiative branch](delivery-branches.md#initiative-branches) it declares merged into its long-lived branch by its [initiative review](pull-request.md#initiative-review) in every repository holding it. Incomplete evidence leaves completion unconfirmed. The result names each missing condition.

### Delivery Findings

| Finding | Condition in the Supplied Initiative, Epic and Pull Request Records |
| --- | --- |
| Ready to verify | The initiative criterion is unticked and every epic whose Coverage cites it is delivered. |
| Ticked early | The initiative criterion is ticked and an epic whose Coverage cites it is undelivered. |
| Unmerged | Once every epic is delivered and every criterion ticked, a declared [initiative branch](delivery-branches.md#initiative-branches), in a repository holding it, that its [initiative review](pull-request.md#initiative-review) there has not merged into its long-lived branch, naming the repository where it is not the initiative's own, as `o/other:i07/main`, and an open pull request that merges it. A draft pull request is named draft. |
| Target | An open or merged pull request from a declared initiative branch into anything but its long-lived branch, naming where it goes and where it belongs, and its repository where that is not the initiative's own, as `o/other#991`. |
| Unevaluable | Of an initiative declaring an [initiative branch](delivery-branches.md#initiative-branches), a repository other than the initiative's own holding one of its epics, none of whose pull requests the run was given carries the initiative's prefix, as [Fetch Initiative Pull Requests](pull-request.md#fetch-initiative-pull-requests "ƒ") fetches them, so its initiative branches are unread; the initiative is not closable. |
| No epic | A pull request [No epic](epic.md#delivery-findings) defines. |
| Retitle | A pull request whose title names an epic of the initiative by a task id, `[I07:E00:W01]`, with the `[I07:E00]` title it takes. |

Epic delivery must follow [Delivery State](#delivery-state). Each finding names the criterion and the supporting or missing epic evidence.

### Initiative Record

The supplied current initiative JSON.

### Epic Records

Every linked epic's current JSON.

### Verification Evidence

The supplied criterion verification evidence and its delivery revisions.

### Development Evidence

The current complete Development-link and linked pull-request records, including merge states.
