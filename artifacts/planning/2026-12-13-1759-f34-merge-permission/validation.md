# F34 Validation

Tested revision: `dad72cf3fbac70442b0153cd1fa3d02edca94ae4` on `skill/generic-merge-permission`, cut from `workspace` at `8294105986d2524f29eaa5df0c099cc557e3fa46`. Every check runs under the workspace sandbox with no network.

## T1

AC1. `git grep -n -i -e 'claude code' -e automode -e '~/.claude' -- skills/work-planner` at the tested revision prints nothing and exits 1. At the base it prints `skills/work-planner/artifacts/pull-request.md` lines 639 and 640, the removed bullet.

Result: ✓.

## T2

The diff against the base is three deleted lines in `skills/work-planner/artifacts/pull-request.md`: the bullet, its body and the blank line after it. The Merge Permission heading and its anchor stand, and each link to `#merge-permission` under `skills/` resolves, as the shared check in T3 reports.

Result: ✓.

## T3

Full suites and the shared check at the tested revision:

- `python3 -m unittest discover -s test` in `skills/work-planner`: 1319 tests, OK, 1 skipped (the optional live Development-link test).
- `python3 -m unittest discover -s test` in `skills`: 314 tests, OK.
- `python3 skills/scripts/check_skill_files.py skills/work-planner`: 68 files checked, 0 findings.

Result: ✓.
