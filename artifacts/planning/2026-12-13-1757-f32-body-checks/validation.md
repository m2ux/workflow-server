# F32 Validation

Tested revision: `c60bade6b75a3a2c716706d3f53104249e225c08` on `skills/work-planner-body-checks`, cut from `workspace` at `8294105986d2524f29eaa5df0c099cc557e3fa46`. Every check runs under the workspace sandbox with no network, except the live run in T2.

## T1

AC1. `test_sync.TaskLinks`, four tests: a row linking an untagged, unlabelled issue is reported `unconverted: W01 links #3, whose title carries no [I01:E00:W01] prefix and whose labels carry no type:task`; one tagged for another row names the prefix alone; one tagged right and unlabelled names the label alone; a row linking its own task issue draws no finding. The rule reads the task kind's tag and type label through `kinds.interface`, and `test_kinds` passes, so `sync.py` names no kind.

Result: ✓.

## T2

AC2. `test_patch_body`, ten tests: an unchanged issue takes the new body; line endings alone do not change an issue; an issue changed since its read is refused with `changed:` and keeps its body; a failed fetch, an absent body file, and a record that is absent, not text, not JSON or of another issue each exit 1 with `failed:` and patch nothing; a failed patch is reported. The stand-in `gh` answers only the exact fetch and patch calls; with the body sent by `-f` instead of `-F` the tests fail.

Live, against `m2ux/workflow-server#1757` on 13 December 2026: `patch-body.py` with the record read moments before wrote the reworded body, which read back equal to the file; a second run with the same, now stale, record printed `changed:` and wrote nothing.

Result: ✓.

## T3

Full suites and the shared check at the tested revision:

- `python3 -m unittest discover -s .` in `skills/work-planner/test`: 1333 tests, OK, 1 skipped (the optional live Development-link test). The base ran 1319.
- `python3 -m unittest discover -s test` in `skills`: 314 tests, OK.
- `python3 skills/scripts/check_skill_files.py skills/work-planner`: 68 files checked, 0 findings.

Result: ✓.

## Review and Fixes

The first review, at `c186fc432`, found no blocking defect and nonblocking gaps. Fixed: an issue tagged for anything but its row goes to the user, a conflicting `type:` label is removed, and the task issue is read again before the next sync; `patch-body.py` refuses unusable inputs cleanly; the stand-in `gh` holds the exact calls; the step provides the identity the script prints.

Its finding that three procedures save one body twice from a single read was first answered by defining the record as the latest a read or a save provided. The second review, at `3f104cceb`, found that this lets a body derived before the first save overwrite it, and that commit was replaced: the record is the one the body was derived from. At those call sites, align-mode's tick then sync save, sync-mode's two delivery saves and its evidence then inspection saves, the second save is refused with `changed:` and recovered by reading again and deriving again, at the cost of one round trip each; the third review confirms the recovery can be followed at each.

Recorded, not changed: the registry always holds a kind whose tag names a task, as `test_kinds` pins; align mode carries no disposition for unconverted, note or uncited findings, which predates this change.
