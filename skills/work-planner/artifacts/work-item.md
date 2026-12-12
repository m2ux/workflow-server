# Work Item

The local plan for one task's work.

## Operations

### Populate Work Item

One task's local implementation plan.

#### 1. Populate Work Item Files

- Write the [Template](#template) from [Task Context](#task-context) at the destination in [Work Item File](#work-item-file).
- Its name and content must meet [Identity](#identity) and [Sections](#sections).
- Write the supplied exact files to the adjacent [File Inventory](#file-inventory).
- The test row must meet [Test Coverage](pull-request-body.md#test-coverage), using the supplied criteria without copying them into the file.

#### 2. Provide Populated Work Item

Provide [Work Item File](#work-item-file) and [File Inventory](#file-inventory) for registration in the planning record.

## Fields

### Template

````markdown
## Overview

{{What this task delivers and why.}}

## Problem

{{The present friction.}}

## Proposal

{{The scene, then the design. Lists of distinct items use bullets.}}

## Work Breakdown

| Part | Description |
| --- | --- |
| Analysis | {{The evidence to gather}} |
| Plan | {{The decisions and design}} |
| Implementation | {{The work to perform}} |
| Review | {{The review of that work}} |
| Test | {{The checks required by the work, including the project's system test when applicable}} |
````

### Identity

One Markdown file per task, named for its id in lowercase, such as `w01.md`. The epic row links this name once its reservation is released. The file names no other task and carries no acceptance criteria, Coverage, dependency or Joins, which belong to the epic table.

### File Inventory

Each work item owns a UTF-8 JSON array of strings beside its Markdown file. The inventory name replaces `.md` with `.files.json`, so `w01.md` pairs with `w01.files.json`.

- The array must list each file Implementation changes or creates as one exact `<branch>:<path>` entry. The [long-lived branch](delivery-branches.md#branches) starts with a letter. The path is relative to its root, with no whitespace, directory or glob. For example, `["workspace:src/plan.py", "engineering:artifacts/planning/record/design.md"]`.
- Repeated strings count once in order of first occurrence. The [shared reader](../scripts/work_item_files.py) validates the array for the [dependency graph](dependency-graph.md#dependency-files) and the [delivery plan](delivery-plan.md#work-units).
- The Markdown and inventory each have a row in the planning record's [Artifacts](planning-record.md#artifacts). A task row links its work item only once both files are [published](planning-record.md#publication-result).

### Sections

- Overview opens the work item with what the task delivers and why.
- Problem and Proposal must meet [Problem and Proposal](issue-body.md#problem-and-proposal); the Proposal starts with the scene.
- Work Breakdown decomposes the work into parts, such as analysis, plan, implementation, review and test. Its columns are Part and Description. The test row names the checks required by the work.

### Task Context

The supplied task id and scope, epic context, design, declared files, criteria and test requirements.

### Work Item File

The supplied local output path and the populated work item at that path. The file is absent until populated.
