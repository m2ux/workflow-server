# F35: Call Links Identified by Their Verb and Target — December 2026

> Hot-fix record · Created 2026-12-13

## Executive Summary

A call in a skill's prose is identified by its verb, Apply, Run or Follow, and its target. The shared skill-file check recognises the command input and output link titles alone, and no test specimen carries the operation title that repeated a call's verb and target.

The pull request retiring that title was raised on 13 November across 55 files and conflicted with today's `workspace`. Since then `workspace` has itself removed the title from every skill document and dropped the link-role rule from the prose, so the rebuilt change holds what remains: the check's operation role, its finding kind, and the tests of both.

## Artifacts

| Artifact | What it holds |
| --- | --- |
| [F35 work item inventory](f35.files.json) | Exact branch-qualified files |
| [Validation](validation.md) | Tested revision and each test plan row's result |
| [Agent Review](agent-review.json) | Exact-head review of PR #1720 and its findings |

## Links

| Resource | Link |
| --- | --- |
| Hot-fix issue | [F35 #1760](https://github.com/m2ux/workflow-server/issues/1760) |
| Pull request | [#1720](https://github.com/m2ux/workflow-server/pull/1720) |
| Theme board | [Project 17 — Process: How Work Is Planned and Delivered](https://github.com/users/m2ux/projects/17) |
