# F26 Validation

Tested revision: `8fed3b95ac638d92f1e54a7f9ad797cb030be026` on `f26-criteria-before-review`, cut from `workspace` at `d6993fd77abd2b8af2224a6fe6f2170151290f43`. Every check runs under the workspace sandbox with no network.

## T1

`test_hotfix`: ticked, partly ticked and unticked hot-fixes against draft and ready pull requests, with current, stale, blocked and absent review records. `hotfix.board_status` gives In Review only with every criterion ticked and current review evidence on each open delivering pull request, whatever the draft state. [Focused results](focused.txt).

Result: ✓.

## T2

`test_board_queue` and `test_board_status`: the queue moves a ticked, reviewed hot-fix In Review, and moves a ticked hot-fix with stale or missing review evidence, or an unticked one, to In Progress. `test_deliver`: a ready hot-fix pull request is a merge candidate only while its hot-fix stands In Review. `test_sync`: naming an already-ticked criterion again ticks without refusal. [Focused results](focused.txt).

Result: ✓.

## T3

Reading Review Hot-fix Before Merge (`hotfix.md`) and Epic Integration (`epic-integration.md`): verified criteria are ticked and In Review recorded before Mark Review Ready. Restore Draft settles the board item after the draft readback. An epic with no board or board item is still marked ready.

Result: ✓.

## T4

Full suite, `python3 -m pytest skills/work-planner/test`: 1218 passed, 1 skipped (the optional live Development-link test). [Suite results](suite.txt). `skills/scripts/check_skill_files.py skills/work-planner`: 65 files checked, 0 findings. The workspace branch runs no CI workflow; these are the checks it carries for skills.

Result: ✓.
