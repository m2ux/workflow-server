# Validation

Head `88f9f5a1e03eb72660edd4e759c62e12e22010a3` against `workspace` at `21fc706b163db6429103ae296c94b9a61cd34723`.

## Work-item template

The embedded template and the [F22 work item](f22.md) start with Overview. The [W07 comparison](inventory-comparison.md#w07-specimen) confirms byte-for-byte preservation of its task narrative. Work Item defines the naming, file shape, registration and publication requirements. Plan, dispatch, delivery, release and sync link to that definition.

## Dependency selection

The focused dependency suite passed all 89 tests. It covers exact-file contention, joined candidate units, declared duplicates and derived epic priorities. The candidate and baseline dependency commands returned identical output and exit code 0 for the current I16 and I18 records.

## Delivery selection

The focused delivery suite passed all 128 tests. It covers single-base, multi-base, mixed planning-record and code work, planning-record-only work, and release of a held row to a registered work item. All 37 branch selections from the record comparison matched the baseline, including the mixed W07 specimen.

## Inventory diagnostics

The dependency and delivery tests cover missing and unreadable inventories, malformed JSON and array entries, empty inventories, unqualified files, directory values, and duplicate valid paths. A fixture with an original inline declaration and a missing inventory still produces a missing-inventory finding.

## Skill checks

The Work Planner suite ran 1,282 tests successfully with one skip. Its plan fixtures check the inventory registration, and its test catalogue maps the shared reader to its tests. The shared skill suite passed all 314 tests. The Work Planner checker inspected 66 files with zero findings. The repository-wide checker output matches the baseline byte for byte, including its 16 Workflow Canon findings. The reference audit found zero active consumers of the former declaration.

## Review

The review traced the shared reader through dependency checking, delivery-base selection and release. It checked the authoring template, its publication steps, the active records and W07. It found no remaining issue in the reviewed change.
