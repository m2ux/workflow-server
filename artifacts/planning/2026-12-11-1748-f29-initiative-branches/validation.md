# F29 Validation

Tested revision: `05a6ab6bab9c4f1d7b9be754fd7e96f941e87b44` on `f29-initiative-branches`, cut from `workspace` at `58e8c1e125f8cd2b1ea988d7ccf9095a955151c0`. Every check runs under the workspace sandbox with no network.

## T1

Full suite, `python3 -m unittest discover -s test` in `skills/work-planner`: 1240 tests, OK, 1 skipped (the optional live Development-link test). The base revision ran 1219 tests, OK, 1 skipped; no existing assertion changed. Two command-contract tests supply the new documented arguments (`--initiative` to Sync Epic and Tick Epic Criteria, `--prs` to Sync Initiative) with an initiative declaring no branch and no pull requests. [Suite results](suite.txt). `skills/scripts/check_skill_files.py skills/work-planner`: 65 files checked, 0 findings. [Checker output](check.txt).

Result: ✓.

## T2

`test_deliver.Survey.test_a_base_of_an_initiative_declaring_a_branch_is_cut_from_it`: with the initiative on the board declaring `Branch: i07/main`, the unit line reads `base i07/e00/main from i07/main`; with no declaration it reads `base i07/e00/main`, as before. `test_deliver.ProducerOutputs.test_a_consumer_without_a_base_reads_its_initiative_branch`: an output reaches a consumer with no base through `origin/i07/main`. [Focused results](focused.txt).

Result: ✓.

## T3

`test_board_queue.Queue.test_a_prerequisite_merged_into_its_initiative_branch_lets_its_dependent_start`: a prerequisite closed on a review merged into `i01/main`, with no merge into `main`, moves its dependent Backlog → Ready. `test_sync.InitiativeBranch.test_an_epic_review_into_the_initiative_branch_delivers_the_epic`: an epic whose base merged into its initiative branch is closable, which is the closure the queue reads. [Focused results](focused.txt).

Result: ✓.

## T4

`test_sync.InitiativeBranch`: an epic review into `i01/main` delivers the epic and draws no target line; one into `main` is reported `target: … it targets i01/main` and leaves the base unmerged; an initiative declaring no branch keeps `main` as the target; an epic merged into `main` stays delivered once a branch is declared, and only an open review into `main` is reported target. The initiative stays open (`unmerged i01/main`) until its review pull request from `i01/main` into `main` merges, is not reported epicless, and one into another branch is reported target. `test_agent_review.AgentReview.test_an_epic_review_into_its_initiative_branch_needs_review`: the handoff check accepts an epic review into its initiative branch and no other initiative's. [Focused results](focused.txt).

Result: ✓.

## T5

Inspection: `initiative-issue-body.md` Template carries `Branch: i{{NN}}/{{LONG_LIVED}}` in the Overview and its Initiative Branch field states the declaration; `delivery-branches.md` Initiative Branches defines the branch, its `i<initiative-number>/<long-lived branch>` name and declaration, Merge Target the branch an epic base takes, Epic Bases roots each base in its merge target, and Branches names initiative branches among the evaluated names. `test_documents.InitiativeBranchHome` asserts each of these, that no other file heads the definitions, and that every file naming an initiative branch links Delivery Branches; `test_format.InitiativeBranches` checks the declaration's form. [Focused results](focused.txt).

Result: ✓.
