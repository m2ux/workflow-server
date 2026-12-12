# F31 Validation

Tested revision: `a92e4052cd292f211f598d009df52b76f3920735` on `f31-work-planner-solid`, cut from `workspace` at `76ee5efb880d44c0509476f692f4b8ab6fa151e4`. Every check runs under the workspace sandbox with no network.

## T1

AC1. `test_kinds.RegistrationCoverage`: the six kinds Work Kind's Registration lists (Proposal, Initiative, Epic, Task, Standalone issue, Hot-fix) map one to one onto `KINDS`, each to its own module whose docstring names the kind; an AST scan of every script but the kind modules and `kinds.py` finds no comparison with a kind's name, no mapping keyed by one and no subscript by one (`test_the_scan_finds_each_form_of_branch` checks the scan finds each form); `hot-fix` is the only kind whose `unit` operation holds, every registered module states `unit` and a unit kind supplies each delivery operation, so `Defaults` answers only what a kind leaves to the general rule; `select` gives each sample issue the kind that claims it, a `type:task` label on an `[I07]` or `[I07:E02]` tag selecting the task kind and a four-level tag none. [Focused results](focused.txt).

Result: ✓.

## T2

AC2. `test_shared.OneImplementation`: each shared name (`issue_done`, `issue_key`, `links_issue`, `pr_repo`, `attach_links`, `records`, `completed`, `Key`, `PULL_REF`, `criteria_met`, `open_questions`, `table`, `Unreadable`, `TICKED`, `AC`, `LINK`, `row_id`, `REFERENCE`, `PREFIX`, `WRITTEN`, `PR_REF`, `title_name`, `untagged`, `epic_base`, `EPIC_BASE`, `landing`, `RECORDS_BRANCH`, `Template`) is defined in its home module alone; each predicate's body text (closed as completed, concatenated-page parsing, Open Questions, a ticked criterion, the title prefix, the epic-base pattern) appears in its home alone; every script importing one imports it from its home; `sync.py` defines none of them and no script imports `sync`. `test_sync_and_the_board_agree_on_an_epic_base_of_an_undeclared_branch`: `sync.for_epic` and `board.delivers` both set apart `i07/e01/undeclared` as an epic base and both count a task pull request into it. [Focused results](focused.txt).

Result: ✓.

## T3

AC3. `check_skill_files.py skills/work-planner`: 68 files checked, 0 findings ([checker output](check.txt)). `test_documents.ProtocolShapedOperations`: Hot-Fix Review (`protocols/hotfix-review.md`) and Task Pull Request Merge (`protocols/task-pull-request-merge.md`) exist and the merge protocol does the branch updates; no artifact holds the old operations or follows a protocol; `pull-request.md` updates no branch; Read Delivery Evidence and Inspect Epic Delivery call no write.

Inspection of every artifact operation for writes into another artifact's subject: Settle Hot-fix Board Status (the hot-fix's board item), Create Proposals Board (the board), Repair Issue Format and Plan Gap Task (their own issue) each change one subject. Produce Agent Review saves arising standalone issues besides writing its review record; moving that save changes when the record's scope names the saved issue across Review Pull Request and Hot-Fix Review, so it is raised as arising work in [#1754](https://github.com/m2ux/workflow-server/issues/1754).

Result: ✓ for the operations Problem names; one operation held as arising.

## T4

AC4. `test_documents.OneSpecificationPerInvocation`: each script invocation, keyed by script and first argument, has exactly one command specification, and `sync.py` for an epic is specified by Sync Epic alone, which Tick Epic Criteria and Inspect Epic Delivery run. `test_documents.OperationsOwnTheirOutput`: Change Overview applies Populate Architecture Overview and holds none of its content rules; Sync mode follows Issue Delivery and Review Pull Request; Align mode follows Review Pull Request; every line opening a draft review pull request in a mode or protocol links Review Pull Request; Propose applies Populate Proposal Body. [Focused results](focused.txt).

Result: ✓.

## T5

AC5. Inspection: `artifacts/delivery-branches.md` holds the rule under Planning-Records Branch; `rules.md` keeps one bullet linking it; no file links `rules.md#rules`; `scripts/deliver.py` and `scripts/tooling.py` name Planning-Records Branch in Delivery Branches as the rule's home. `test_documents.PlanningRecordsBranchHome` asserts each of these. [Focused results](focused.txt).

Result: ✓.

## T6

AC6. Full suite, `python3 -m unittest discover -s test` in `skills/work-planner`: 1308 tests, OK, 1 skipped (the optional live Development-link test); the base revision ran 1279. [Suite results](suite.txt).

Every existing assertion is kept. Changes to existing tests:

- **Imports and patch targets.** `test_shared`, `test_board_queue`, `test_progress`, `test_statuses`, `test_deliver` compare with `issue_records`, `title_tags` and `body_text` names in place of `sync` and `format`; `test_templates` imports `Template` and `template_body` from `templates`, iterates `kinds.KINDS` for each kind's template, and patches `templates.ARTIFACTS`; `test_format` imports `title_name` from `title_tags`, `template_body` from `templates`, and derives `DEPENDENCY` from each kind's `dependency_form`; `test_agent_review`, `test_review_scope`, `test_initiative_branch` import from `review_records` and patch `review_records.tags`; `test_lane` and `test_dispatch` import from `lanes`; `test_merge_outcomes` reads Task Pull Request Merge from its protocol file.
- **Registry assertions AC1 replaces.** `test_kinds.Registry.test_each_kind_maps_to_a_module_in_the_scripts_folder` asserted `KINDS == {'hot-fix': 'hotfix'}` and that `interface` returns the module; it asserts the six kinds and `interface(kind).module`. `test_a_name_the_registry_does_not_hold_has_no_interface` asked for `initiative`, now registered; it asks for `no-such-kind`.
- **Document inputs.** `test_documents.InitiativeInputs` counts two `sync.py` epic or initiative command blocks (one specification each) and reaches the merge protocol at `task-pull-request-merge.md`; its call check skips Work Kind's Registration lines, which declare what a kind supplies. `test_command_contracts` supplies the merged Sync Epic and Sync Initiative specifications' optional `--tick` as empty.
- **Names.** `test_shared`'s docstring and `test_board_reaches_the_single_implementations_in_issue_records` name `issue_records` as the home.

Result: ✓.

## Import Graph

`graph.py` over every script, with the registry's dynamic imports of the six kind modules: no module-load cycle ([graph output](graph-out.txt)). Each loop through `kinds` is the registry's dynamic import of a kind module that itself reads the registry, made at call time. `orphans.py` reads a title opening with a plan tag of any written form, such as `[I07:W01]`, as plan-tagged, as `format.py` selects its kind, so it is no hoist candidate. Every subject module imports subject modules alone: `epic.py` reads lanes from `lanes.py` and `hotfix.py` review records from `review_records.py`. Command scripts still serving other commands as libraries (`board`, `closure`, `deps`, `testplan`, and `format.Review` for a closed epic's table) predate this change and are raised as arising work in [#1754](https://github.com/m2ux/workflow-server/issues/1754).

## Agent Review

Independent read-only review of the complete diff, then of each fix round, to a clean check at `a92e405`: four nonblocking findings and their nits, each fixed. [Agent review record](agent-review.json).

## Review and fixes

**Pass 1.** F31 had 15 Markdown conflicts with the F00 changes already on `workspace`. The branch incorporates `21fc706b163db6429103ae296c94b9a61cd34723` and preserves both the operation ownership rules and the inline command format. The command checks exercise the reconciled syntax.

**Pass 2.** A blank first Open Questions section masked questions in a later section. The board readiness fixture reproduced the regression before the fix. The shared predicate examines every matching section. The hot-fix validator also reproduced the original rejection after the fix, and the acceptance-criteria reader still uses its first section.

**Pass 3.** At `1a068f377599eb3846bcb45f1febb51c4ca5485e`, the full Work Planner suite ran 1,309 tests with one opt-in live test skipped. All 314 shared skill tests passed. The scoped checker reported zero findings across 68 files. Repository-wide checking reported the same 16 Workflow Canon findings as the base. GitNexus confirmed the four direct Open Questions call sites in board, hot-fix and sync. The review covered the full diff and found no open issue against the current target.

## Integration after F21, F22 and F28

The `workspace` tree at `cf5817b3f8c08a8565c6113f5015343f38966a2f` matched the tested integration preview exactly. The resolved PR head `e839f9c13a97e25df2150097894d2eceabd23f0f` uses that live commit as a parent and matches the preview's conflict-free tree. The merge keeps F21's PR guidance, F22's file inventory and release checks, and F28's lane filter in the F31 module and document structure.

The Work Planner suite ran 1,319 tests at the resolved head with one optional live test skipped. All 314 shared skill tests passed. The scoped skill check found zero findings across 68 files. The plan inventory matches the PR's 78 changed files against the live target.
