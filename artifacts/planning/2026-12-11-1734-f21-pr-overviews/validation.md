# F21 validation

Reviewed revision [8885c6826](https://github.com/m2ux/workflow-server/commit/8885c6826e095a42aed321546d56dfaaa67c4ac6) against [workspace at 76ee5efb8](https://github.com/m2ux/workflow-server/commit/76ee5efb880d44c0509476f692f4b8ab6fa151e4).

## T1 Guidance and callers

AC1–AC3 pass. The [Overview field](https://github.com/m2ux/workflow-server/blob/8885c6826e095a42aed321546d56dfaaa67c4ac6/skills/work-planner/artifacts/pull-request-body.md#L89-L93) asks for the prior state, reason and result in plain language. It allows a short paragraph for a tiny PR and uses delivery level to guide context. It reserves headings for longer overviews with distinct concerns, and uses bullets and bold where they aid scanning.

AC4 passes. The [review-body operation](https://github.com/m2ux/workflow-server/blob/8885c6826e095a42aed321546d56dfaaa67c4ac6/skills/work-planner/artifacts/pull-request-body.md#L19-L38) refreshes the Overview when a merge changes the integrated result. The [review publication protocol](https://github.com/m2ux/workflow-server/blob/8885c6826e095a42aed321546d56dfaaa67c4ac6/skills/work-planner/protocols/review-pull-request.md#L23-L31) calls that operation for task and epic review merges.

AC5 passes. The task template and Review Body link the same field. Deliver Mode uses those entry points, and the review protocol reuses the same operation for existing bodies. A search of Work Planner guidance found no fixed paragraph or sentence limit on PR Overviews and no instruction to keep them fixed as work merges.

## T2 Overview specimens

AC6 passes. The [four reviewed specimens](overview-specimens.md) use fictional changes at four delivery scopes. Their overviews contain 30, 111, 120 and 176 words. The tiny overview is one paragraph, the substantial task uses bullets, and the two review examples use headings to explain the integrated result. Embedding the four examples in complete task and review bodies produced zero findings from the PR body checker.

## T3 Scope and regression checks

AC7 passes. The entire target diff affects `skills/work-planner/artifacts/pull-request-body.md` only. `git diff --check` passed. The Work Planner suite ran 1,279 tests with one skip and zero failures. The skill-file checker inspected 66 Work Planner files and reported zero findings.

## Review and fixes

**Pass 1.** The review-body operation directed authors to the task template. An epic or initiative body carrying that template's Test Plan fails validation with `extra section: Test Plan`. The review-body operation names its own document form at `994a14374c4c207af6e520facaa14b7b829a06f2`.

**Pass 2.** The four published specimens passed the correct body validator. The epic and initiative specimens were also checked with a task Test Plan and rejected. The complete Work Planner suite ran 1,279 tests with one skip on the prospective merge with `workspace` at `21fc706b163db6429103ae296c94b9a61cd34723`. The scoped checker reported zero findings in 66 files. The diff still affects one PR authoring artifact. No findings remain.
