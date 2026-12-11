# F31: Work Planner SOLID One Home for Each Rule, Kind and Change — December 2026

> Hot-fix record · Created 2026-12-11

## Executive Summary

Work Planner's scripts and prose meet the SOLID rules its own guidelines define. Every registered kind has its own module, reached through `kinds.py`. Shared primitives such as title grammar, issue records, Work Breakdown parsing and epic-base parsing each have one implementation, held in a module named for its subject. Protocol-shaped operations are protocols, each script invocation has one command specification, and each rule has one home.

A SOLID audit of the skill found nine structural defects in `workspace`: rules with several homes, general scripts holding kind logic, and artifacts doing protocol work. Each one means a change to one rule has to be made in several places, which drift apart, as the F29 review cycle showed repeatedly.

## Artifacts

| Artifact | What it holds |
| --- | --- |

## Links

| Resource | Link |
| --- | --- |
| Hot-fix issue | [F31 #1751](https://github.com/m2ux/workflow-server/issues/1751) |
| Source audit | [F29 #1748](https://github.com/m2ux/workflow-server/issues/1748) |
| Theme board | [Project 17 — Process: How Work Is Planned and Delivered](https://github.com/users/m2ux/projects/17) |
