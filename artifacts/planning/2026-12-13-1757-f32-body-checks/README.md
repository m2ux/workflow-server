# F32: Body Checks, Unconverted Rows Reported and Concurrent Writes Refused — December 2026

> Hot-fix record · Created 2026-12-13

## Executive Summary

Sync Epic reports a Work Breakdown row whose linked issue was never made that row's task issue, and Sync mode settles it. Save Tracker Issue writes an existing issue's body only while the issue holds the body the change was read from, so a session cannot overwrite a body another session saved after it read the issue.

The pull request carrying both was raised on 20 October across seven commits, with a pull-request-body check that F08 has since delivered, and it conflicted with today's `workspace`. It is rebuilt as two commits. The unconverted-row finding reads the task kind's tag and type label through the kind registry, as F31 requires. The guard moves from `--expect` flags on `sync.py` and `deliver.py` to the one step every writer of an existing body runs (user, 13 December 2026), so `format.py`, `renumber.py` and hand edits are covered alike.

## Artifacts

| Artifact | What it holds |
| --- | --- |
| [F32 work item inventory](f32.files.json) | Exact branch-qualified files |
| [Validation](validation.md) | Tested revision and each test plan row's result |
| [Agent Review](agent-review.json) | Exact-head review of PR #1469 and its findings |

## Plan Changes

| Change | State |
| --- | --- |
| AC2 restated: the guard lives in Save Tracker Issue rather than in two scripts | Applied: the user's decision of 13 December 2026, saved on #1757 |

## Links

| Resource | Link |
| --- | --- |
| Hot-fix issue | [F32 #1757](https://github.com/m2ux/workflow-server/issues/1757) |
| Pull request | [#1469](https://github.com/m2ux/workflow-server/pull/1469) |
| Theme board | [Project 17 — Process: How Work Is Planned and Delivered](https://github.com/users/m2ux/projects/17) |
