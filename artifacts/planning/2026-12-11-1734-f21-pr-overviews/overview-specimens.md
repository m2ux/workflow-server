# Pull request Overview specimens

These examples use fictional changes in Work Planner. Each scope describes what the example pull request delivers.

## Tiny correction

**Delivery scope.** Fix one misleading validation message. The check already reports the right location.

> The PR body checker reported a misplaced section as missing, so authors sometimes added a duplicate. The message now names the misplaced section and tells the author where it belongs.

**Review.** One paragraph gives the prior behavior, its consequence and the correction. The example needs no subdivisions.

## Substantial task

**Delivery scope.** Make delivery resolve task file inventories from planning metadata and report bad inputs before branch selection.

> Delivery read each task’s file list from its opening paragraph. That coupled branch selection to how the work item was written and made a missing list hard to distinguish from a task that changed only planning files. This change gives branch selection a consistent input and reports problems before a worktree is created.
>
> - **Branch selection.** Delivery reads each branch and file pair from the metadata beside the work item. A task with code on two target branches gets a worktree for each branch.
> - **Input errors.** The survey names the work item and its missing or malformed metadata. The author can repair the declaration before the task is offered again.

**Review.** A short opening gives the context. Two bullets separate the normal route from the error the reviewer can look for.

## Epic review

**Delivery scope.** Integrate queue calculation, approved board updates and direct readback into one reviewable result.

> The board could show tasks as Ready after a prerequisite changed. Operators had to compare issue rows and pull requests by hand before starting work. This change gives the queue one view of prerequisites and records the result on the board.
>
> ### Queue decisions
>
> The planner reads the current issue and pull request records and computes which tasks can start. A missing prerequisite is reported against the affected task, so it can be fixed without guessing which row failed.
>
> ### Board confirmation
>
> The board updater applies the queue’s status changes and reads the affected items back. The delivery report distinguishes a confirmed update from one GitHub did not save, giving the operator an accurate starting point for the next run.

**Review.** The two subsections describe distinct parts of the integrated result. The confirmation paragraph belongs in the overview once the merge delivering readback changes what the epic can promise.

## Initiative review

**Delivery scope.** Integrate task planning, dispatch and review across several epics into one delivery workflow.

> Teams used separate records for planned work, active delivery and review evidence. A handoff could lose the connection between an acceptance criterion, the work that implemented it and the result a reviewer needed. This initiative connects those stages so an operator can follow an item from its plan through approval.
>
> ### Planning and readiness
>
> The epic links each task to its work item, criteria and file inventory. The queue combines that plan with current delivery evidence to decide which tasks can start and to identify dependencies that still need work.
>
> ### Execution and recovery
>
> Dispatch records which session owns each selected unit before it starts. A resumed run reads those holds and recovers the original worktree and branch. That continuity lets the next session finish work already in progress.
>
> ### Review and closeout
>
> The delivering pull request links the tests for the criteria it covers. Review checks those results against the proposed revision. The board records the review handoff when the evidence is ready, and the issue closes when the approved merge and criteria are confirmed.

**Review.** Three subsections describe how the epics fit together across a delivery. They give reviewers enough context to connect readiness, recovery and closure without a task-by-task account.
