# Work Item Inventories

> Hot-fix · Created 2026-12-12

## Executive Summary

Work items lead with the task. Each has an adjacent inventory of exact branch-qualified paths. Work Planner reads the inventory when it computes shared-file contention, candidate units, and delivery bases.

## Artifacts

| Artifact | What it holds |
| --- | --- |
| [F22 work item](f22.md) | The task scope and implementation plan |
| [F22 inventory](f22.files.json) | The exact files the task changes on its target branch |
| [Inventory comparison](inventory-comparison.md) | Equivalence with the original inventories and the W07 specimen |
| [Validation](validation.md) | Tests and review at the published head |
| [Agent review](agent-review.json) | Review evidence for pull request 1755 |

## Links

| Resource | Link |
| --- | --- |
| Hot-fix issue | [F22 on GitHub](https://github.com/m2ux/workflow-server/issues/1735) |
| Board | [Work Planner](https://github.com/users/m2ux/projects/17/views/4) |
