# F35 Validation

Tested revision: `d5703a29c6f688b27d93dc8cd93cdf34e26ab04c` on `skill/retire-operation-link-tag`, cut from `workspace` at `8294105986d2524f29eaa5df0c099cc557e3fa46`. Every check runs under the workspace sandbox with no network.

## T1

AC1. `git grep -n 'ƒ' -- skills` at the tested revision prints nothing and exits 1. At the base it prints 27 lines of `skills/test/test_check_skill_files.py` and two of `skills/scripts/check_skill_files.py`, its docstring and `ROLE_TITLES`; no skill document carries the title there.

Result: ✓.

## T2

AC2. `git grep -n 'operation link role' -- skills` prints nothing. `ROLE_TITLES` holds `○` and `●`; `link_roles` reports only command contract links; the HTML invocation loop checks every argument link against its Fields contract whatever its title; `KINDS` and `work-planner/rules.json` hold no operation link role. `operation_target` and `step_command` stay, used by the operation call verb and Fields execution checks.

The refusal of a titled call to a step's own command applied in the HTML command model alone, which no skill's Sections table declares: work-planner declares `span` for modes, protocols and artifacts, and workflow-canon and server-in-the-loop declare no `commands` row. In the span model, `operation_calls` refuses a call to a step's own command with or without a title; `test_operation_link_supplies_the_action_in_a_command_span_model` holds it for a bare link, a link after an action sentence, and an `Apply` link.

`python3 -m unittest discover -s test` in `skills`: 309 tests, OK. The base ran 314; the five removed tests asserted the operation link role alone.

Result: ✓.

## T3

AC3. `python3 skills/scripts/check_skill_files.py skills/work-planner`: 68 files checked, 0 findings.

`python3 -m unittest discover -s test` in `skills/work-planner`: 1319 tests, OK, 1 skipped (the optional live Development-link test).

Result: ✓.

## Review and Fixes

The first review, at `c7c5e6cf4dc300437d4fd2f865ef00dae67e3bda`, found two nonblocking points. Five blank lines the test deletions left between methods are removed, which moves the head to `d5703a29c`; the second review confirms the delta is those blank lines alone. A stray `ƒ` title in a span-model file is an ordinary title, which the check never reports, and stays so; the reviewer withdrew the point. The shared suite ran again at `d5703a29c`: 309 tests, OK. The skill suite and the check over `skills/work-planner` ran at `c7c5e6cf4`, whose files they read are identical at `d5703a29c`.
