# F29 Validation

Tested revision: `3dcf61635eabd283f8ebf8976a512d391879dc00` on `f29-initiative-branches`, cut from `workspace` at `58e8c1e125f8cd2b1ea988d7ccf9095a955151c0`. Every check runs under the workspace sandbox with no network.

## T1

Full suite, `python3 -m unittest discover -s test` in `skills/work-planner`: 1279 tests, OK, 1 skipped (the optional live Development-link test). The base revision ran 1219 tests, OK, 1 skipped; no existing assertion changed other than the off-route reading, which names the initiative branch among the routes. An epic sync requires `--initiative` and an initiative sync `--prs`, so each existing sync call supplies them through `fixtures.parent` (an initiative declaring no branch) and `fixtures.no_pulls` (no pull requests); the command-contract tests supply them to Sync Epic, Tick Epic Criteria and Sync Initiative the same way. [Suite results](suite.txt). `skills/scripts/check_skill_files.py skills/work-planner`: 65 files checked, 0 findings. [Checker output](check.txt).

Result: ✓.

## T2

`test_deliver.Survey.test_a_base_of_an_initiative_declaring_a_branch_is_cut_from_it`: with the initiative on the board declaring `Branch: i07/main`, the unit line reads `base i07/e00/main from i07/main`; with no declaration it reads `base i07/e00/main`. `test_deliver.ProducerOutputs.test_a_consumer_without_a_base_reads_its_initiative_branch`: an output reaches a consumer with no base through `origin/i07/main` its initiative declares; `test_an_undeclared_initiative_branch_on_the_remote_is_not_read`: a stale undeclared `origin/i07/main` is not read, and the output on `main` is available. [Focused results](focused.txt).

Result: ✓.

## T3

The queue starts a dependent epic once its prerequisite is closed as completed (`board.epic_prerequisites_met`), and an epic sync allows that closure once the bases have merged. `test_sync.InitiativeBranch.test_an_epic_review_into_the_initiative_branch_delivers_the_epic`: an epic whose base merged into `i01/main`, with no merge into `main`, is closable; `test_an_open_epic_review_into_the_initiative_branch_is_named` and `test_an_open_epic_review_into_the_long_lived_branch_leaves_the_base_unmerged` hold it open otherwise. `test_a_prerequisite_merged_into_its_initiative_branch_lets_its_dependent_start` composes the two: the epic sync reports the prerequisite closable on its merge into `i01/main`, and the queue then moves its dependent Backlog → Ready. AC3 on #1748 names these epic sync tests as its instrument. [Focused results](focused.txt).

Result: ✓.

## T4

`test_sync.InitiativeBranch`: an epic review into `i01/main` delivers the epic and draws no target line; an open one into `main` is reported `target: … it targets i01/main` and leaves the base unmerged; an epic merged into `main` has merged whatever its merge target; an initiative declaring no branch keeps `main` as the target. The initiative stays open (`unmerged i01/main`) until its review pull request from `i01/main` into `main` merges, in every repository holding the branch (`test_every_repository_holding_the_initiative_branch_needs_its_review_merged`: `unmerged: o/other:i01/main` until `o/other`'s review merges; an epic review merged straight into `main` holds no initiative branch; a repository holding an epic none of whose given pull requests carries the initiative's prefix, a stray linked one or another initiative's [I010] aside, is unevaluable and the initiative not closable; a target finding names `o/other#991`), is not reported epicless, and one into another branch is reported target. A sync missing `--initiative` or `--prs` is refused. `test_agent_review.AgentReview.test_an_epic_review_into_its_initiative_branch_needs_review`: the handoff check accepts an epic review into its initiative branch and no other initiative's. [Focused results](focused.txt).

Result: ✓.

## T5

Inspection: `initiative-issue-body.md` Template carries `Branch: i{{NN}}/{{LONG_LIVED}}` in the Overview and its Initiative Branch field states the declaration; `delivery-branches.md` Initiative Branches defines the branch, its `i<initiative-number>/<long-lived branch>` name and declaration, Merge Target the branch an epic base takes and which merges count, Epic Bases roots each base in its merge target, and Branches names initiative branches among the evaluated names. `test_documents.InitiativeBranchHome` asserts each of these, that no other file heads the definitions, and that every file naming an initiative branch links Delivery Branches; `test_documents.EpicDeliveryCallers` asserts every Sync Epic call names the initiative record; `test_documents.InitiativeInputs` asserts every command block running `sync.py` for an epic passes `--initiative` and for an initiative `--prs`, derives from the documents every operation and protocol that reaches one, directly or through others, or reads its own Initiative Record field, and asserts every call to any of them names its input, a call scoped to a hot-fix or task issue (for the hot-fix, for the task issue) aside; `test_pull_request_body.Command` checks an initiative review body clean with `--review`; `test_format.InitiativeBranches` checks the declaration's form, and reports a line opening with the Branch: label, without its code span, with trailing text, bulleted, bold or indented, quoting it as written, while prose opening with the word branch is no declaration. [Focused results](focused.txt).

Result: ✓.

## T6

`test_board.RowPrerequisites.test_a_cross_repository_output_reaches_a_consumer_of_its_initiative_through_the_declared_branch`: a producer in `o/other` whose epic review merged `i02/e00/main` into `i02/main` lets a consumer row of initiative I02 start once I02 declares `Branch: i02/main`, naming the integration; with no declaration the row waits on `main`. The test fails against `e963df8`. `test_deliver.CrossRepositoryAgreement` shows `board.py` and `deliver.py --project` (a checkout of `o/r`) give one answer, the output available on `o/other i02/main`, whether the initiative issue lives in `o/r` or `o/other`; it fails against `206c81e`. `test_board.RowPrerequisites` also shows a consumer of another initiative reads its own declared branch alone, and a waiting consumer's reading names the route it waits on, `i02/main`. `test_a_consumer_outside_the_initiative_reads_the_output_once_the_initiative_review_merges`: a consumer of I01 reads an I02 output on `main` once I02's initiative review carries `i02/main` there, the reading naming each hop it waits on; it fails against `fa69fb3`. `test_an_initiative_review_merged_before_the_carry_does_not_carry_the_output`: an initiative review merged before the base reached `i02/main` carries nothing. [Focused results](focused.txt).

Result: ✓.

## T7

`test_format.InitiativeBranches.test_a_branch_for_an_undeclared_long_lived_branch_is_left_to_decide_with_the_project`: `format.py --project` on a checkout whose `config/branches` declares `main` and `workspace` reports `Branch: i07/mian` as naming no declared long-lived branch, leaves `i07/main` alone, and reports nothing without `--project`; a checkout of a repository holding no epic of the initiative is named and set aside, and the lines are unchecked naming each epic repository without a checkout. `test_a_branch_is_checked_against_every_repository_holding_an_epic`: with epics in `o/r` and `o/other`, `i07/develop`, declared in `o/other` alone, passes given both checkouts, `i07/mian` is faulted, a checkout of `o/r` alone leaves the lines unchecked naming `o/other`, and a Depends on link to `o/third` counts no repository. The test fails against `e963df8`. [Focused results](focused.txt).

Result: ✓.

## SOLID pass

`test_initiative_branch.MergeTarget`: `initiative_branch.merge_target` gives `i07/main` for the epic base `i07/e00/main` where I07 declares it and `main` otherwise, and the epic sync's target check, the handoff's integration match, the survey's base line, a consumer's producer-output reading and a cross-repository integration all agree with it in both cases; it fails against `4dfe8b8`. `test_agent_review.AgentReview.test_an_epic_review_targets_the_merge_target_its_initiative_declares`: the handoff counts the review into the declared target only. `test_format.InitiativeBranches`: declared branch lines with no `--project` are reported unchecked, and several `--project` checkouts are refused for any kind but an initiative. `test_initiative_branch.MergeTarget.test_a_task_branch_has_no_merge_target`: a task branch is its own target. `test_deliver.DispatchStatus`: an off-board initiative given with `--others` declares the merge target the handoff reads, and an epic whose initiative is given neither way blocks the handoff naming it. `test_initiative_branch.MergeTarget.test_a_pull_request_from_an_epic_base_is_never_task_work`: an open review from an epic base into main before adoption is no task delivery and no integration evidence. `test_format.InitiativeBranches.test_a_run_reads_and_names_the_declaration_its_kind_checks` and `test_pull_request_body.Command.test_a_lower_case_target_line_alone_is_reported` cover the per-kind reads and the hot-fix Target: case rule. `test_format.InitiativeBranches.test_the_refusal_holds_where_the_body_review_stops_early`: several `--project` checkouts are refused for an epic whose body follows another template and for a title of too many levels. The full suite and `check_skill_files.py` stay clean, AC1–AC7 still shown by T1–T7. [Focused results](focused.txt).

Result: ✓.

## Import graph

The reviewer's import-graph script, run at `4a6fc7c` with `body_text` added, finds no top-level cycle: `initiative_branch` imports `body_text`, `title_tags` and `tooling` alone, and `format` imports `body_text` and `initiative_branch` at load. The lazy cycles left all run through the kind registry loading `hotfix.py`, which predate this pull request. [Graph output](graph-out.txt). An initiative given neither on the board nor with `--others` declares no branch unless its pull requests use one (`initiative_branch.declared_for`): `test_deliver.Survey.test_an_initiative_not_given_declares_none_without_branch_evidence` offers the unit and `test_deliver.DispatchStatus.test_an_epic_whose_initiative_is_not_given_hands_off_without_branch_evidence` hands off, as without initiative branches; with a pull request of the initiative into or from `i07/<long-lived>`, `test_a_unit_whose_initiative_uses_a_branch_it_is_not_given_is_withheld` withholds the unit and `test_an_epic_whose_initiative_uses_a_branch_it_is_not_given_blocks_handoff` blocks the handoff. The deliver and dispatch tests run on their workspace inputs, unchanged from `59ec616`. `test_initiative_branch.DeclaredFor` pins what counts as evidence, and fails if the prefix boundary or the initiative-number check is dropped.
