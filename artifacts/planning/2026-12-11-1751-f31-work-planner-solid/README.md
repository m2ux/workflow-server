# F31: Work Planner SOLID One Home for Each Rule, Kind and Change — December 2026

> Hot-fix record · Created 2026-12-11

## Executive Summary

Work Planner's scripts and prose meet the SOLID rules its own guidelines define. Every registered kind has its own module, reached through `kinds.py`. Shared primitives such as title grammar, issue records, Work Breakdown parsing and epic-base parsing each have one implementation, held in a module named for its subject. Protocol-shaped operations are protocols, each script invocation has one command specification, and each rule has one home.

A SOLID audit of the skill found nine structural defects in `workspace`: rules with several homes, general scripts holding kind logic, and artifacts doing protocol work. Each one means a change to one rule has to be made in several places, which drift apart, as the F29 review cycle showed repeatedly.

## Artifacts

| Artifact | What it holds |
| --- | --- |
| [F31 work item](f31.md) | Declared files, design and test plan |
| [F31 work item inventory](f31.files.json) | Exact branch-qualified files |
| [Agent Review](agent-review.json) | Exact-head review of PR #1753, its fixed findings and exclusions |
| [Validation](validation.md) | Tested revision and each test plan row's result |
| [Focused Results](focused.txt) | The criterion tests' verbose output |
| [Suite Results](suite.txt) | Complete Work Planner test result |
| [Checker Output](check.txt) | Skill file checker result |
| [Import Graph](graph-out.txt) | The scripts' import graph and layer edges at the tested head |

## Plan Changes

| Change | State |
| --- | --- |
| Arising standalone issue [#1754](https://github.com/m2ux/workflow-server/issues/1754): command-script library edges, the epic and initiative sync flows in sync.py, and four prose writes outside their subject | Applied: saved on no board, as a standalone issue's Placement states |

## Links

| Resource | Link |
| --- | --- |
| Hot-fix issue | [F31 #1751](https://github.com/m2ux/workflow-server/issues/1751) |
| Source audit | [F29 #1748](https://github.com/m2ux/workflow-server/issues/1748) |
| Pull request | [#1753](https://github.com/m2ux/workflow-server/pull/1753) |
| Arising issue | [#1754](https://github.com/m2ux/workflow-server/issues/1754) |
| Theme board | [Project 17 — Process: How Work Is Planned and Delivered](https://github.com/users/m2ux/projects/17) |
