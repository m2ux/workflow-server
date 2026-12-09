# F26: Criteria Ticked Before In Review, Ready After — December 2026

> Hot-fix record · Created 2026-12-09

## Executive Summary

An issue stands In Review only once every acceptance criterion it carries is ticked, and an epic or hot-fix also only with current agent review evidence. A pull request leaves draft only once its issue stands In Review. One order holds for every issue: criteria ticked, then In Review, then ready for review.

Before this fix, a hot-fix reached In Review as soon as its pull request left draft, with no criterion ticked and no review checked, and was then offered for merge. Epic Integration marked its review ready before recording In Review.

## Decisions

| Decision | State |
| --- | --- |
| Where a hot-fix's review evidence is checked | In code: the kind interface's `board_status` takes the published review records, as epics already require. The user chose this over relying on the review procedure to tick criteria. |
| What withdraws a merge offer when In Review lapses | `deliver.ready_merges` offers a hot-fix pull request only while its hot-fix stands In Review. |

## Artifacts

| Artifact | What it holds |
| --- | --- |
| [Agent Review](agent-review.json) | Exact-head review of PR #1744, its fixed findings and rejected cases |
| [Validation](validation.md) | Tested revision and each test plan row's result |
| [Focused Results](focused.txt) | The criterion tests' verbose output |
| [Suite Results](suite.txt) | Complete Work Planner test result |

## Links

| Resource | Link |
| --- | --- |
| Hot-fix issue | [#1743](https://github.com/m2ux/workflow-server/issues/1743) |
| Pull request | [#1744](https://github.com/m2ux/workflow-server/pull/1744) |
