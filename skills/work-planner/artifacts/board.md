# Board

A project board, its membership and each item's status.

## Operations

### Select Project Board

The theme board the request names.

#### 1. Find Requested Board

Find Theme Board for the [Theme Name](#theme-name) under [Board Owner](#board-owner). The theme must meet [Themes](#themes).

Print the number of the open board matching the theme name after any proposal designator and provide [Selected Board](#selected-board) to the requester.

`gh api --paginate "users/[<owner>](#board-owner)/projectsV2?per_page=100" --jq '.[] | select(.closed | not) | select(.title | sub("^\\[P[0-9]+\\] "; "") | startswith("[<theme-name>](#theme-name): ")) | .number'`

#### 2. Provide Missing Selection

Provide a missing-selection result when no theme is specified; the caller obtains that choice.

#### 3. Provide Selected Board

Provide the [selected board](#selected-board) number, or an absent-board result for the caller’s creation path. Work one board at a time.

### Place Issue on Board

One issue's membership and initial status.

#### 1. Read Status Options

Apply [Fetch Board Fields](#fetch-board-fields) for the Status options at [Board Coordinates](#board-coordinates), using the supplied issue identity.

#### 2. Add Supplied Issue

Add Issue to Board with the [issue id](#issue-id).

Add the caller-supplied issue to a board, print the new item's id, and provide [Membership Result](#membership-result) to the requester.

Command values follow [owner](#board-owner), [board number](#board-coordinates).

`gh api --method POST users/[<owner>](#board-owner)/projectsV2/[<board-number>](#board-coordinates)/items -f type=Issue -F id=[<issue-id>](#issue-id) --jq .id`

#### 3. Set Initial Status

Set Item Status with [Initial Status](#initial-status) and the matching field and option ids.

Set one board item's Status and provide [Membership Result](#membership-result) to the requester.

Command values follow [owner](#board-owner), [board number](#board-coordinates), [item id](#item-coordinates), [status input file](#status-input-file).

`gh api --method PATCH users/[<owner>](#board-owner)/projectsV2/[<board-number>](#board-coordinates)/items/[<item-id>](#item-coordinates) --input '[<status-input-file>](#status-input-file)' --jq .id`

#### 4. Read Saved Item

Apply [Fetch Board Item](#fetch-board-item) for the saved item.

#### 5. Provide Place Issue on Board

Provide [Board Configuration](#board-configuration) with the confirmed saved item and Status options.

### Read Board State

The selected board's items and status fields.

#### 1. Locate Board Status Field

Print the board's [Status field ID](#status-field).

Command values follow [board owner](#board-owner) and [board coordinates](#board-coordinates).

`gh api --paginate "users/[<owner>](#board-owner)/projectsV2/[<board-number>](#board-coordinates)/fields?per_page=100" --jq '.[] | select(.name == "Status") | .id'`

#### 2. Fetch Complete Board Items

Fetch Board Items with Status, passing that field id and board number.

Save a board's items with their Status and complete issues and provide [Board State](#board-state) to the requester.

Command values follow [owner](#board-owner), [board number](#board-coordinates), [status field id](#status-field), [board items file](#board-items-file).

`gh api --paginate "users/[<owner>](#board-owner)/projectsV2/[<board-number>](#board-coordinates)/items?per_page=100&fields=[<status-field-id>](#status-field)" > '[<board-items-file>](#board-items-file)'`

#### 3. Provide Board State

Provide [Board State](#board-state) with the items, Status field, item ids and the board’s [Repositories](#repositories).

### Read Board Configuration

One board's field definitions and requested item state.

#### 1. Read Board Fields

Apply [Fetch Board Fields](#fetch-board-fields) for [Board Coordinates](#board-coordinates), saving the records at [Output Files](#output-files).

#### 2. Read Requested Item

When [Optional Item](#optional-item) requests a single item for write confirmation, Apply [Fetch Board Item](#fetch-board-item). A list snapshot may lag a write.

#### 3. Provide Current Configuration

Provide [Board Configuration](#board-configuration) with the field definitions and requested current item.

### Find Board Template

Print the number of the open board with the supplied exact template title and provide [Template Selection](#template-selection) to the requester.

Command values follow [owner](#board-owner).

`gh api --paginate "users/[<owner>](#board-owner)/projectsV2?per_page=100" --jq '.[] | select(.closed | not) | select(.title == "[<template-title>](#template-selection)") | .number'`

### Copy Board Template

Copy the supplied template into a new open board with the supplied title, print its number, and provide [Copied Board](#copied-board) to the requester.

The copy's JSON is one project; `.number` identifies the new board.

Command values follow [template number](#template-selection), [owner](#board-owner), [board title](#copy-title).

`gh project copy [<template-number>](#template-selection) --source-owner [<owner>](#board-owner) --target-owner [<owner>](#board-owner) --title '[<board-title>](#copy-title)' --format json --jq .number`

### Link Board to Repository

Link one board to the supplied repository and provide [Link Result](#link-result) to the requester.

Command values follow [board number](#board-coordinates), [owner](#board-owner), [repo](#repository).

`gh project link [<board-number>](#board-coordinates) --owner [<owner>](#board-owner) --repo [<repo>](#repository)`

### Remove Board Item

Remove one item from a board and provide [Membership Result](#membership-result) to the requester. Leave its issue as it stands.

Command values follow [owner](#board-owner), [board number](#board-coordinates), [item id](#item-coordinates).

`gh api --method DELETE users/[<owner>](#board-owner)/projectsV2/[<board-number>](#board-coordinates)/items/[<item-id>](#item-coordinates)`

### Fetch Board Fields

Save a board's fields and provide [Board Configuration](#board-configuration) to the requester.

Command values follow [owner](#board-owner), [board number](#board-coordinates), [board fields file](#board-fields-file).

`gh api --paginate "users/[<owner>](#board-owner)/projectsV2/[<board-number>](#board-coordinates)/fields?per_page=100" > '[<board-fields-file>](#board-fields-file)'`

### Fetch Board Item

Read one board item with its current Status and provide [Board Configuration](#board-configuration) to the requester.

Command values follow [owner](#board-owner), [board number](#board-coordinates), [item id](#item-coordinates), [status field id](#status-field).

`gh api "users/[<owner>](#board-owner)/projectsV2/[<board-number>](#board-coordinates)/items/[<item-id>](#item-coordinates)?fields=[<status-field-id>](#status-field)"`

### Find User

Print the authenticated `gh` login and provide [Assignee Login](#assignee-login) to the requester. This user is assigned to work from Ready on.

Require [Authenticated Access](#authenticated-access) before executing the command.

`gh api user --jq .login`

## Fields

### Themes

The project's named themes and their board associations. Each initiative has exactly one theme, and each theme has one project board. An initiative carries one `theme:*` label, and each of its epics carries the same one.

Project examples are in [Themes](../configuration.md#themes).

### Theme Board Title

A proposal-derived board title is the originating proposal's exact `[Pxx]` designator, a space, the theme name, a colon, and its description: `[P03] Canon: Definitions Checked Against the Design Canon`. Preserve the proposal's digits exactly. A board with no originating proposal uses `Name: Description`.

### Repositories

A board's repositories are those its items' issues live in, read from each item's issue, deduplicated and ordered with the board's own repository first. An item whose issue is unreadable leaves the list incomplete, which is reported rather than filled by assumption.

### Board Owner

The supplied board owner.

### Board Coordinates

The supplied existing board owner and number. eg `owner: m2ux`, `board-number: 13`

### Repository

The supplied repository name for the board link.

### Theme Provenance

The supplied theme title and originating proposal record when applicable.

### Template Selection

The supplied exact board-template title and its provided template number. The number is absent until the lookup succeeds.

### Copy Title

The supplied title for the copied board.

### Selected Board

The selected board number, an absent-board result or a missing-selection result.

### Copied Board

The new board owner and number. The number is absent until the copy succeeds.

### Issue Id

The supplied numeric issue id; it is distinct from the issue number. eg `3040123456`

### Initial Status

The initial Status selected by the caller.

### Item Coordinates

The supplied board item id and board coordinates. eg `board: users/m2ux/projectsV2/13`, `item-id: 1001`

### Status Field

The supplied Status field id and its option ids. eg `field-id: 419167630`, `option-id: OPTION`

### Status Input File

The local input file containing the selected Status field id as a JSON integer and option id as a JSON string, from the fetched board fields. eg `status-backlog.json`, `{"fields": [{"id": 419167630, "value": "OPTION"}]}`

### Output Files

The supplied local destinations for board-field or item snapshots.

### Board State

The provided items with their complete issues and Status, field and item ids, and repositories, retaining unreadable-issue findings.

### Board Configuration

The provided board-field definitions and requested current item state.

### Authenticated Access

The authenticated repository access supplied for the operation.

### Assignee Login

The authenticated login available for issue assignments.

### Membership Result

The added or removed board item id, or the saved Status provided for the item.

### Optional Item

The optional board item identity requested for write confirmation.

### Link Result

The repository link operation result for the supplied board.

### Board Fields File

The supplied local output path for the complete board-field definitions. eg `fields.json`

### Board Items File

The supplied local output path for the board items with Status and their complete issues. eg `items.json`

### Theme Name

The supplied theme name, excluding any originating proposal designator. eg `Canon`

## Guidance

### Assignees

An issue at Ready, In Progress, In Review or Done is assigned to the user; one in Backlog has no assignee. An assignee is set on the issue, not on the board item, so the call that changes one acts on the issue.

### Membership

A hot-fix's item is placed, moved and removed by [Settle Hot-fix Board Status](hotfix.md#settle-hot-fix-board-status), which reads and writes the board with this artifact's operations and commands. A standalone issue has no item, as its [Placement](standalone-body.md#placement) states. Every other item takes the Status [Item Status](board-status.md#item-status) gives it.
