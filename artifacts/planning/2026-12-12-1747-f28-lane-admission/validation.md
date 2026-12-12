# Validation

Head `9d8be62d9e9ebcbb7bd1b6bd0015276b8137d416` against `workspace` at `21fc706b163db6429103ae296c94b9a61cd34723`.

## Survey order

All 126 delivery tests and 33 dispatch tests passed. The survey regression interleaves an unlaned row between rows in different lanes. With no lane requested, all three appear in survey order. Each named lane returns its own row and the unlaned row in the same relative order.

An independent fixture drove the real survey export into dispatch with one worker slot. With no lane it exported three free rows and an unlaned hot-fix. Each named-lane request exported two free rows and the hot-fix. In every case dispatch selected the first available unit and the survey reported its held row, blocked row and malformed assignment.

## Lane validation

All 13 lane tests passed. The direct command admits a valid joined unit with the lane argument omitted. It refuses a malformed assignment and inconsistent joined lanes with the same omitted argument. Named-lane tests cover exact matching, including distinct decimal spellings.

## Skill references

The Work Planner skill checker found zero findings across 66 files. A reference search found no surviving description of omission as unlaned-only. The repository-wide output matched the baseline, including its 16 Workflow Canon findings. Work Planner ran 1,280 tests with one skip, and all 314 shared skill tests passed.

## Review and fixes

**Pass 1.** The review checked both production callers of the admission predicate. Delivery evaluates current availability and assignment validity before lane admission. The lane command couples admission with its validated unit result. The dispatch consumer preserves the survey order and follows its capacity bound.

The mixed-state fixture exercised omission and two named lanes. All three cases retained held, blocked and invalid findings, and selected the first eligible unit within the worker limit. The full Work Planner suite reran 1,280 tests with one skip. GitNexus caller and impact queries succeeded. Its wider diff scan ran out of memory, so the full diff was reviewed directly. No findings required a code change.
