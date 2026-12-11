# F29: Initiative Branches Optional Integration Branch for One-Merge Delivery — December 2026

> Hot-fix record · Created 2026-12-11

## Executive Summary

An initiative may declare one initiative branch for each long-lived branch it changes, named `iNN/<long-lived>` and cut from that branch. Its epic bases root in the initiative branch, its epic review pull requests target it, and one initiative review pull request carries the whole initiative into its long-lived branch. An initiative declaring none integrates each epic into the long-lived branch directly.

Every epic base merges straight into its long-lived branch, so an initiative of several epics ships in as many merges, and a dependent epic waits until its prerequisite reaches the long-lived branch. MarkSpec's Prosiform Studio Rebrand needs the whole rebrand to reach `develop` in one merge, and the term "initiative branch" is already read by Required Criteria without a definition.

## Artifacts

| Artifact | What it holds |
| --- | --- |
| [F29 work item](f29.md) | Declared files, design and test plan |
| [Agent Review](agent-review.json) | Exact-head review of PR #1749, its fixed findings and exclusions |
| [Validation](validation.md) | Tested revision and each test plan row's result |
| [Focused Results](focused.txt) | The criterion tests' verbose output |
| [Suite Results](suite.txt) | Complete Work Planner test result |
| [Checker Output](check.txt) | Skill file checker result |

## Plan Changes

| Change | State |
| --- | --- |
| Arising standalone issue [#1750](https://github.com/m2ux/workflow-server/issues/1750): cross-repository outputs through an initiative branch, and Branch: names checked against config/branches | Applied: saved on no board, as a standalone issue's Placement states |
| Hoisting #1750 into an initiative or epic | Held: no initiative on the planning board owns initiative-branch follow-up; left for Hoist mode |

## Links

| Resource | Link |
| --- | --- |
| Hot-fix issue | [F29 #1748](https://github.com/m2ux/workflow-server/issues/1748) |
| Pull request | [#1749](https://github.com/m2ux/workflow-server/pull/1749) |
| Arising issue | [#1750](https://github.com/m2ux/workflow-server/issues/1750) |
| Theme board | [Project 17 — Process: How Work Is Planned and Delivered](https://github.com/users/m2ux/projects/17) |
