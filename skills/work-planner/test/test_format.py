"""format.py on standalone issues.
"""
import json
import re
import subprocess
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

from fixtures import SCRIPTS, hotfix_body, issue, pr, run, tooling

sys.path.insert(0, str(SCRIPTS))
import kinds  # noqa: E402
from format import Review  # noqa: E402
from kinds import interface  # noqa: E402
from title_tags import title_name  # noqa: E402

DEPENDENCY = {kind: interface(kind).dependency_form() for kind in ('epic', 'initiative')}
from tooling import DECLARATION, DECLARED_FIELDS, Required, required_criteria  # noqa: E402


def body(problem: str, proposal: str) -> str:
    return (f'## Overview\n\nWhy.\n\n## Problem\n\n{problem}\n\n## Proposal\n\n{proposal}\n\n'
            '## Acceptance Criteria\n\n- [ ] **AC1.** Holds.\n')


def review(problem: str, proposal: str = 'Design.') -> tuple[Review, str]:
    r = Review(issue(1, 'Key Validation: Reject Bad Keys', body=body(problem, proposal)))
    return r, r.run()


class BoldLeads(unittest.TestCase):
    def test_bullet_body_moves_to_the_next_line(self):
        r, fixed = review('- **Length is the only check.** The value is never checked.')
        self.assertIn('- **Length is the only check.**\n  The value is never checked.\n', fixed)
        self.assertIn('Problem: 1 bold leads given their body on the next line', r.fixed)

    def test_sub_bullet_keeps_its_indent(self):
        _, fixed = review('- **Facet.**\n  - **Part.** Detail.')
        self.assertIn('  - **Part.**\n    Detail.\n', fixed)

    def test_paragraph_body_moves_to_the_next_line(self):
        _, fixed = review('Gap.', '**Validate early.** Drop the key at the boundary.')
        self.assertIn('**Validate early.**\nDrop the key at the boundary.\n', fixed)

    def test_intro_to_sub_bullets_stays_on_the_lead_line(self):
        r, _ = review('- **Framing is undocumented.** Nothing describes:\n  - the extrinsic type;')
        self.assertEqual(r.fixed, [])

    def test_intro_to_sub_bullets_rejoins_the_lead_line(self):
        r, fixed = review('- **Framing is undocumented.**\n  Nothing describes:\n  - the extrinsic type;')
        self.assertIn('- **Framing is undocumented.** Nothing describes:\n  - the extrinsic type;\n', fixed)
        self.assertIn('Problem: 1 bold leads given back the line introducing their sub-bullets', r.fixed)

    def test_body_before_a_paragraph_moves_to_the_next_line(self):
        _, fixed = review('**Boundary.** It excludes:\n\n- the RPCs.')
        self.assertIn('**Boundary.**\nIt excludes:\n', fixed)

    def test_body_already_on_its_own_line_is_left(self):
        r, _ = review('- **Facet.**\n  Evidence.', '- **Move.**\n  Done.')
        self.assertEqual(r.fixed, [])

    def test_bold_inside_a_sentence_is_left(self):
        r, _ = review('- **Two** layouts exist.')
        self.assertEqual(r.fixed, [])

    def test_fenced_code_is_left(self):
        r, _ = review('- **Facet.**\n  ```\n  **Log.** line\n  ```')
        self.assertEqual(r.fixed, [])

    def test_other_sections_are_left(self):
        r, _ = review('Gap.')
        self.assertEqual(r.fixed, [])


class PlanIds(unittest.TestCase):
    def test_problem_naming_an_epic_is_a_finding(self):
        r, _ = review('The walk stops at E09.')
        self.assertIn('Problem: names E09;', ' '.join(r.decide))

    def test_proposal_naming_a_task_and_a_criterion_is_a_finding(self):
        r, _ = review('Gap.', 'W01 meets AC1.')
        self.assertIn('Proposal: names W01, AC1;', ' '.join(r.decide))

    def test_a_merged_pull_request_and_another_initiative_are_left(self):
        r, _ = review('See #440. I05:E00 holds the language.')
        self.assertFalse(any('names' in item for item in r.decide))

    def test_own_initiative_epic_is_a_finding(self):
        r = Review(issue(1, '[I00:E12] Tip Validation: Each Criterion Attested',
                         body=body('I00:E12 has not landed.', 'Design.'),
                         labels=('type:epic', 'theme:mechanical')))
        r.run()
        self.assertTrue(any('I00:E12' in item for item in r.decide))

    def test_the_table_may_name_a_task(self):
        text = ('## Overview\n\nWhy.\n\n## Problem\n\nGap.\n\n## Proposal\n\nDesign.\n\n'
                '## Work Breakdown\n\n| Task | Description | Coverage | Depends on | Joins | Done |\n'
                '| --- | --- | --- | --- | --- | --- |\n'
                '| W01 | Record the ledger | AC1 | | | |\n\n'
                '## Acceptance Criteria\n\n- [ ] **AC1.** Holds.\n')
        r = Review(issue(1, '[I00:E12] Tip Validation: Each Criterion Attested', body=text,
                         labels=('type:epic', 'theme:mechanical')))
        r.run()
        self.assertFalse(any(item.startswith('Problem:') or item.startswith('Proposal:') for item in r.decide))

    def test_an_open_row_names_its_coverage(self):
        text = ('## Overview\n\nWhy.\n\n## Problem\n\nGap.\n\n## Proposal\n\nDesign.\n\n'
                '## Work Breakdown\n\n| Task | Description | Coverage | Depends on | Joins | Done |\n'
                '| --- | --- | --- | --- | --- | --- |\n'
                '| W01 | Record the ledger | | | | |\n\n'
                '## Acceptance Criteria\n\n- [ ] **AC1.** The ledger names its source.\n')
        r = Review(issue(1, '[I00:E01] Ledger Record: The Source Named', body=text,
                         labels=('type:epic', 'theme:mechanical')))
        r.run()
        self.assertTrue(any(item.startswith('W01: Coverage does not name') for item in r.decide))


class OneRow(unittest.TestCase):
    def test_a_criterion_cited_by_two_tasks_is_imprecise(self):
        text = ('## Overview\n\nWhy.\n\n## Problem\n\nGap.\n\n## Proposal\n\nDesign.\n\n'
                '## Work Breakdown\n\n| Task | Description | Coverage | Depends on | Joins | Done |\n'
                '| --- | --- | --- | --- | --- | --- |\n'
                '| W01 | Record the ledger | AC1 | | | |\n'
                '| W02 | Read the ledger | AC1 | W01 | | |\n\n'
                '## Acceptance Criteria\n\n- [ ] **AC1.** The ledger names its source.\n')
        r = Review(issue(1, '[I00:E01] Ledger Record: The Source Named', body=text,
                         labels=('type:epic', 'theme:mechanical')))
        r.run()
        self.assertTrue(any(item.startswith('AC1 is cited by W01, W02') and
                            'at least one acceptance criterion' in item for item in r.decide))

    def test_one_task_citing_a_criterion_is_left(self):
        text = ('## Overview\n\nWhy.\n\n## Problem\n\nGap.\n\n## Proposal\n\nDesign.\n\n'
                '## Work Breakdown\n\n| Task | Description | Coverage | Depends on | Joins | Done |\n'
                '| --- | --- | --- | --- | --- | --- |\n'
                '| W01 | Record the ledger | AC1 | | | |\n'
                '| W02 | Read the ledger | AC2 | W01 | | |\n\n'
                '## Acceptance Criteria\n\n- [ ] **AC1.** The ledger names its source.\n'
                '- [ ] **AC2.** A reader sees that source.\n')
        r = Review(issue(1, '[I00:E01] Ledger Record: The Source Named', body=text,
                         labels=('type:epic', 'theme:mechanical')))
        r.run()
        self.assertFalse(any('cited by' in item for item in r.decide))

    def test_a_task_covering_two_criteria_is_left(self):
        text = ('## Overview\n\nWhy.\n\n## Problem\n\nGap.\n\n## Proposal\n\nDesign.\n\n'
                '## Work Breakdown\n\n| Task | Description | Coverage | Depends on | Joins | Done |\n'
                '| --- | --- | --- | --- | --- | --- |\n'
                '| W01 | Record the ledger | AC1, AC2 | | | |\n\n'
                '## Acceptance Criteria\n\n- [ ] **AC1.** The ledger names its source.\n'
                '- [ ] **AC2.** A reader sees that source.\n')
        r = Review(issue(1, '[I00:E01] Ledger Record: The Source Named', body=text,
                         labels=('type:epic', 'theme:mechanical')))
        r.run()
        self.assertFalse(any('cited by' in item or item.startswith('W01: delivers') for item in r.decide))


def initiative_with(criteria: tuple[int, ...], references: tuple[int, ...] = (1,)) -> Review:
    """An initiative whose rows cover the labelled criteria, the first row the first and the second the rest."""
    labels = [f'AC{n}' for n in criteria]
    text = ('## Overview\n\nWhy.\n\n## Problem\n\n- **Gap.**\n  Evidence.\n\n## Proposal\n\n- **Move.**\n  Design.\n\n'
            '## Work Breakdown\n\n| Epic | Description | Coverage | Depends on | Done |\n'
            '| --- | --- | --- | --- | --- |\n'
            f'| [E00](https://github.com/o/r/issues/2) | Ledger Record | {labels[0]} | | |\n'
            f'| [E01](https://github.com/o/r/issues/3) | Ledger Read | {", ".join(labels[1:])} | | |\n\n'
            '## Acceptance Criteria\n\n'
            + ''.join(f'- [ ] **{label}.** The ledger holds, as its check shows.\n' for label in labels)
            + '\n## Non-Goals\n\n- It leaves the runtime alone.\n\n## References\n\n'
            + ''.join(f'- **R{n}.** [Source](https://example.com/{n}) — background.\n' for n in references))
    r = Review(issue(1, '[I01] Ledger Work: The Source Named', body=text,
                     labels=('type:initiative', 'theme:mechanical')))
    r.run()
    return r


class CriterionLabels(unittest.TestCase):
    def test_labels_ascending_with_a_gap_stand(self):
        r = initiative_with((1, 3, 4))
        self.assertFalse(any('labels' in item for item in r.decide))

    def test_labels_starting_past_one_stand(self):
        r = initiative_with((2, 3))
        self.assertFalse(any('labels' in item for item in r.decide))

    def test_a_repeated_label_is_left_to_decide(self):
        r = initiative_with((1, 2, 2))
        self.assertIn('AC labels partly missing or out of sequence', r.decide)

    def test_a_descending_label_is_left_to_decide(self):
        r = initiative_with((1, 3, 2))
        self.assertIn('AC labels partly missing or out of sequence', r.decide)

    def test_a_reference_gap_is_left_to_decide(self):
        r = initiative_with((1, 2), references=(1, 3))
        self.assertIn('R labels partly missing or out of sequence', r.decide)


def labelled(criteria: str, references: str) -> tuple[Review, str]:
    """A standalone issue with the given Acceptance Criteria and References items, and its fixed body."""
    text = ('## Overview\n\nWhy.\n\n## Problem\n\n- **Gap.**\n  Evidence.\n\n## Proposal\n\n- **Move.**\n  Design.\n\n'
            f'## Acceptance Criteria\n\n{criteria}\n## References\n\n{references}')
    r = Review(issue(1, 'Key Validation: Reject Bad Keys', body=text))
    return r, r.run()


class PlainLabels(unittest.TestCase):
    def test_plain_criterion_labels_are_made_bold(self):
        r, fixed = labelled('- [ ] AC1. The key is checked.\n- [ ] AC2. A bad key is refused.\n'
                            '- [ ] AC4. The refusal names the key.\n', '- **R1.** [Source](https://example.com/1)\n')
        self.assertIn('- [ ] **AC1.** The key is checked.\n- [ ] **AC2.** A bad key is refused.\n'
                      '- [ ] **AC4.** The refusal names the key.\n', fixed)
        self.assertIn('3 plain AC labels made bold', r.fixed)
        self.assertFalse(any('labels' in item for item in r.decide))

    def test_plain_reference_labels_are_made_bold(self):
        r, fixed = labelled('- [ ] **AC1.** Holds.\n',
                            '- R1. [Source](https://example.com/1)\n- R2. [Other](https://example.com/2)\n')
        self.assertIn('- **R1.** [Source](https://example.com/1)\n- **R2.** [Other](https://example.com/2)\n', fixed)
        self.assertIn('2 plain R labels made bold', r.fixed)
        self.assertFalse(any('labels' in item for item in r.decide))

    def test_plain_criterion_labels_partly_missing_are_left_to_decide(self):
        items = '- [ ] AC1. The key is checked.\n- [ ] A bad key is refused.\n'
        r, fixed = labelled(items, '- **R1.** [Source](https://example.com/1)\n')
        self.assertIn('AC labels partly missing or out of sequence', r.decide)
        self.assertIn(items, fixed)

    def test_plain_criterion_labels_out_of_sequence_are_left_to_decide(self):
        items = '- [ ] AC2. The key is checked.\n- [ ] AC1. A bad key is refused.\n'
        r, fixed = labelled(items, '- **R1.** [Source](https://example.com/1)\n')
        self.assertIn('AC labels partly missing or out of sequence', r.decide)
        self.assertIn(items, fixed)

    def test_plain_reference_labels_with_a_gap_are_left_to_decide(self):
        items = '- R1. [Source](https://example.com/1)\n- R3. [Other](https://example.com/3)\n'
        r, fixed = labelled('- [ ] **AC1.** Holds.\n', items)
        self.assertIn('R labels partly missing or out of sequence', r.decide)
        self.assertIn(items, fixed)


INITIATIVE_GUIDE = SCRIPTS.parent / 'artifacts' / 'initiative-issue-body.md'


def initiative_section(heading: str) -> str:
    """One Fields subsection of the initiative guide, up to the next heading of its level."""
    return INITIATIVE_GUIDE.read_text().split(f'\n### {heading}\n', 1)[1].split('\n### ', 1)[0]


class NotPlannedEpic(unittest.TestCase):
    def test_its_row_leaves_with_the_criteria_only_it_covers(self):
        rule = next(line for line in initiative_section('Work Breakdown').splitlines()
                    if 'closed as not planned' in line)
        self.assertIn('leaves the table', rule)
        self.assertIn('Each criterion only that row covers leaves with it', rule)
        self.assertIn('another row also covers stays', rule)
        self.assertIn('issue-body.md#criterion-labels', rule)

    def test_references_name_where_its_work_went(self):
        self.assertTrue(any("not-planned epic's row" in line and 'takes' in line
                            for line in initiative_section('References').splitlines()))

    def test_the_label_rule_has_its_heading(self):
        self.assertIn('\n#### Criterion Labels\n', (SCRIPTS.parent / 'artifacts' / 'issue-body.md').read_text())


def proposal_body() -> str:
    return ('## Overview\n\nThe problem.\n\n## Problem\n\n- **Gap.**\n  Evidence.\n\n'
            '## Goal\n\n- The bad key is rejected.\n\n'
            '## Non-Goals\n\n- It leaves the runtime alone.\n\n'
            '## References\n\n- **R1.** [Note](https://example.com) — The note.\n')


class Proposal(unittest.TestCase):
    def test_a_proposal_needs_no_theme_and_no_work_breakdown(self):
        r = Review(issue(1, '[P00] Key Validation: Reject Bad Keys', body=proposal_body(),
                         labels=('type:proposal',)))
        r.run()
        self.assertEqual(r.decide, [])
        self.assertEqual(r.apply, [])

    def test_a_proposal_without_its_prefix_is_a_finding(self):
        r = Review(issue(1, 'Key Validation: Reject Bad Keys', body=proposal_body(),
                         labels=('type:proposal',)))
        r.run()
        self.assertIn('title has no [P00] prefix', r.decide)

    def test_an_unprefixed_issue_does_not_become_a_proposal(self):
        r = Review(issue(1, 'Key Validation: Reject Bad Keys', body=proposal_body()))
        r.run()
        self.assertNotIn('labels: add type:proposal', r.apply)

    def test_a_theme_label_is_removed(self):
        r = Review(issue(1, '[P00] Key Validation: Reject Bad Keys', body=proposal_body(),
                         labels=('type:proposal', 'theme:canon')))
        r.run()
        self.assertIn('labels: remove theme:canon', r.apply)
        self.assertFalse(any('theme' in item for item in r.decide))

    def test_a_work_breakdown_follows_the_initiative_template(self):
        text = proposal_body().replace(
            '## Non-Goals',
            '## Proposal\n\nMove.\n\n'
            '## Work Breakdown\n\n| Epic | Description | Coverage | Depends on | Done |\n'
            '| --- | --- | --- | --- | --- |\n| E00 | Work | AC1 | | |\n\n'
            '## Acceptance Criteria\n\n- [ ] **AC1.** Holds.\n\n## Non-Goals')
        r = Review(issue(1, '[P00] Key Validation: Reject Bad Keys', body=text, labels=('type:proposal',)))
        r.run()
        self.assertTrue(any('initiative template' in item for item in r.decide))


def task_body() -> str:
    return (f'{body("Friction.", "Design.")}\n## References\n\n- **R1.** [Guide](https://example.com) — What it says.\n')


class TaskPrefix(unittest.TestCase):
    """A type:task issue is a task whatever its prefix depth."""

    def test_a_task_without_its_task_id_is_reported_missing_it(self):
        r = Review(issue(1, '[I07:E01] Key Validation: Reject Bad Keys', body=task_body(),
                         labels=('type:task',)))
        r.run()
        self.assertEqual(r.kind, 'task')
        self.assertTrue(any('has no task id' in item for item in r.decide))

    def test_a_task_without_its_task_id_is_not_made_an_epic(self):
        r = Review(issue(1, '[I07:E01] Key Validation: Reject Bad Keys', body=task_body(),
                         labels=('type:task',)))
        r.run()
        self.assertFalse(any('type:epic' in item for item in r.apply))
        self.assertFalse(any('Work Breakdown' in item or 'epic template' in item for item in r.decide))

    def test_a_task_with_its_task_id_is_left(self):
        r = Review(issue(1, '[I07:E01:W02] Key Validation: Reject Bad Keys', body=task_body(),
                         labels=('type:task',)))
        r.run()
        self.assertFalse(any('task id' in item for item in r.decide))


class TaskRowDependencies(unittest.TestCase):
    """A task row names rows; the initiative row is the one that names epics."""

    def test_the_epic_kind_takes_only_row_references(self):
        accepted = ('W03', 'W04–W09', 'E01:W02', 'I05:E00:W02', '#750')
        for value in accepted:
            with self.subTest(value=value):
                self.assertTrue(DEPENDENCY['epic'].fullmatch(value))
        self.assertIsNone(DEPENDENCY['epic'].fullmatch('E01'))

    def test_the_initiative_kind_takes_epic_references(self):
        for value in ('E01', 'I05:E00', '#750'):
            with self.subTest(value=value):
                self.assertTrue(DEPENDENCY['initiative'].fullmatch(value))


class TaskRowLanes(unittest.TestCase):
    @staticmethod
    def review(table: str) -> tuple[Review, str]:
        body = ('## Overview\n\nWhy.\n\n## Problem\n\nGap.\n\n## Proposal\n\nMove.\n\n'
                f'## Work Breakdown\n\n{table}\n\n'
                '## Acceptance Criteria\n\n- [ ] **AC1.** Holds.\n- [ ] **AC2.** Also holds.\n')
        r = Review(issue(2, '[I01:E00] Lane Checks: Validate Row Assignments', body=body,
                         labels=('type:epic', 'theme:mechanical')))
        return r, r.run()

    def test_bare_indices_and_empty_cells_are_valid(self):
        table = ('| Task | Description | Coverage | Depends on | Joins | Lane | Done |\n'
                 '| --- | --- | --- | --- | --- | --- | --- |\n'
                 '| W01 | First work | AC1 | | | 2048 | |\n'
                 '| W02 | Other work | AC2 | | | | |')
        r, fixed = self.review(table)
        self.assertFalse(any('Lane' in item for item in r.decide), r.decide)
        self.assertIn(table, fixed)

    def test_malformed_populated_cells_name_their_row_and_keep_the_value(self):
        for lane in ('`2`', '[2](https://example.com/lane)', '**2**', 'lane 2', 'two', '-2', '2.0'):
            with self.subTest(lane=lane):
                table = ('| Task | Description | Coverage | Depends on | Joins | Lane | Done |\n'
                         '| --- | --- | --- | --- | --- | --- | --- |\n'
                         f'| W01 | First work | AC1 | | | {lane} | |\n'
                         '| W02 | Other work | AC2 | | | | |')
                r, fixed = self.review(table)
                findings = [item for item in r.decide if 'Lane' in item]
                self.assertEqual(len(findings), 1, r.decide)
                self.assertTrue(findings[0].startswith('W01:'), findings)
                self.assertIn('bare decimal index', findings[0])
                self.assertIn(f'| {lane} |', fixed)

    def test_normalization_preserves_lanes_by_task_with_done_last(self):
        table = ('| Done | Lane | Task | Joins | Depends on | Coverage | Description |\n'
                 '| --- | --- | --- | --- | --- | --- | --- |\n'
                 '| [x] | 12 | [W01](https://github.com/o/r/pull/950) | | | AC1 | First work |\n'
                 '| [ ] | | W02 | | | AC2 | Other work |')
        r, fixed = self.review(table)
        self.assertFalse(any('Lane' in item for item in r.decide), r.decide)
        self.assertIn('| Task | Description | Coverage | Depends on | Joins | Lane | Done |', fixed)
        self.assertIn('| [W01](https://github.com/o/r/pull/950) | First work | AC1 | | | 12 | ✓ |', fixed)
        self.assertIn('| W02 | Other work | AC2 | | | | |', fixed)
        second = Review(issue(2, '[I01:E00] Lane Checks: Validate Row Assignments', body=fixed,
                              labels=('type:epic', 'theme:mechanical')))
        self.assertEqual(second.run(), fixed)
        self.assertFalse(second.fixed, second.fixed)

    def test_missing_lane_column_is_added_empty(self):
        table = ('| Task | Description | Coverage | Depends on | Joins | Done |\n'
                 '| --- | --- | --- | --- | --- | --- |\n'
                 '| W01 | First work | AC1 | | | ✓ |\n'
                 '| W02 | Other work | AC2 | | | |')
        r, fixed = self.review(table)
        self.assertIn('Work Breakdown columns added: Lane', r.fixed)
        self.assertFalse(any('Lane' in item for item in r.decide), r.decide)
        self.assertIn('| W01 | First work | AC1 | | | | ✓ |', fixed)
        self.assertIn('| W02 | Other work | AC2 | | | | |', fixed)

    def test_malformed_cell_survives_table_normalization(self):
        table = ('| Done | Task | Lane | Description | Coverage | Depends on | Joins |\n'
                 '| --- | --- | --- | --- | --- | --- | --- |\n'
                 '| [x] | [W01](https://github.com/o/r/pull/950) | [2](https://example.com/lane) | First work | AC1 | | |\n'
                 '| | W02 | | Other work | AC2 | | |')
        r, fixed = self.review(table)
        self.assertTrue(any(item.startswith('W01: Lane') for item in r.decide), r.decide)
        self.assertIn('| [W01](https://github.com/o/r/pull/950) | First work | AC1 | | | '
                      '[2](https://example.com/lane) | ✓ |', fixed)


class References(unittest.TestCase):
    def test_a_reference_naming_own_initiative_is_a_finding(self):
        body = ('## Overview\n\nWhy.\n\n## Problem\n\nGap.\n\n## Proposal\n\nMove.\n\n'
                '## Work Breakdown\n\n| Task | Description | Coverage | Depends on | Joins | Done |\n'
                '| --- | --- | --- | --- | --- | --- |\n'
                '| W01 | Work | AC1 | | | |\n\n'
                '## Acceptance Criteria\n\n- [ ] **AC1.** Holds.\n\n'
                '## References\n\n- **R1.** [Initiative](https://github.com/o/r/issues/10) — I01, the initiative.\n')
        r = Review(issue(2, '[I01:E00] First: Epic', body=body, labels=('type:epic', 'theme:mechanical')),
                   initiative=issue(10, '[I01] Main: Initiative'))
        r.run()
        self.assertTrue(any('References: names' in item and 'same board' in item for item in r.decide))

    def test_a_reference_naming_own_epic_is_a_finding(self):
        body = ('## Overview\n\nWhy.\n\n## Problem\n\nGap.\n\n## Proposal\n\nMove.\n\n'
                '## Work Breakdown\n\n| Task | Description | Coverage | Depends on | Joins | Done |\n'
                '| --- | --- | --- | --- | --- | --- |\n'
                '| W01 | Work | AC1 | | | |\n\n'
                '## Acceptance Criteria\n\n- [ ] **AC1.** Holds.\n\n'
                '## References\n\n- **R1.** [E00](https://github.com/o/r/issues/2) — earlier epic.\n')
        r = Review(issue(3, '[I01:E01] Second: Epic', body=body, labels=('type:epic', 'theme:mechanical')))
        r.run()
        self.assertTrue(any('References: names' in item and 'same board' in item for item in r.decide))

    def test_a_pull_request_on_the_issues_repository_is_a_finding(self):
        body = ('## Overview\n\nWhy.\n\n## Problem\n\nGap.\n\n## Proposal\n\nMove.\n\n'
                '## Work Breakdown\n\n| Task | Description | Coverage | Depends on | Joins | Done |\n'
                '| --- | --- | --- | --- | --- | --- |\n'
                '| W01 | Work | AC1 | | | |\n\n'
                '## Acceptance Criteria\n\n- [ ] **AC1.** Holds.\n\n'
                '## References\n\n- **R1.** [PR #950](https://github.com/o/r/pull/950) — pull request.\n')
        r = Review(issue(2, '[I01:E00] First: Epic', body=body, labels=('type:epic', 'theme:mechanical')))
        r.run()
        self.assertTrue(any('References: names' in item and 'same board' in item for item in r.decide))

    def test_a_pull_request_in_another_repository_is_left(self):
        body = ('## Overview\n\nWhy.\n\n## Problem\n\nGap.\n\n## Proposal\n\nMove.\n\n'
                '## Work Breakdown\n\n| Task | Description | Coverage | Depends on | Joins | Done |\n'
                '| --- | --- | --- | --- | --- | --- |\n'
                '| W01 | Work | AC1 | | | |\n\n'
                '## Acceptance Criteria\n\n- [ ] **AC1.** Holds.\n\n'
                '## References\n\n- **R1.** [Delivery](https://github.com/other/org/pull/1179) — the pull request.\n')
        r = Review(issue(2, '[I01:E00] First: Epic', body=body, labels=('type:epic', 'theme:mechanical')))
        r.run()
        self.assertFalse(any('References:' in item for item in r.decide))

    def test_an_epic_written_from_the_template_has_no_references_finding(self):
        from templates import template_body
        template = template_body('epic')
        filled = template
        for key, value in (('PLANNING_RECORD_URL',
                            'https://github.com/o/r/blob/workspace/.engineering/artifacts/planning/record'),
                           ('OWNER', 'o'), ('REPO', 'r'), ('INITIATIVE_ISSUE', '10'), ('NN', '01')):
            filled = filled.replace('{{' + key + '}}', value)
        filled = re.sub(r'\{\{[^}]*\}\}', 'note', filled)
        initiative = ('## Work Breakdown\n\n| Epic | Description | Coverage | Depends on | Done |\n'
                      '| --- | --- | --- | --- | --- |\n'
                      '| [E00](https://github.com/o/r/issues/2) | Queue Plan | AC1 | | |\n')
        r = Review(issue(2, '[I01:E00] Queue Plan: Hold The Work', body=filled,
                         labels=('type:epic', 'theme:mechanical')),
                   initiative=issue(10, '[I01] Board Work: Track The Queue', body=initiative))
        r.run()
        self.assertFalse(any(item.startswith('References:') for item in r.decide))

    def test_a_reference_to_an_external_doc_is_left(self):
        body = ('## Overview\n\nWhy.\n\n## Problem\n\nGap.\n\n## Proposal\n\nMove.\n\n'
                '## Work Breakdown\n\n| Task | Description | Coverage | Depends on | Joins | Done |\n'
                '| --- | --- | --- | --- | --- | --- |\n'
                '| W01 | Work | AC1 | | | |\n\n'
                '## Acceptance Criteria\n\n- [ ] **AC1.** Holds.\n\n'
                '## References\n\n- **R1.** [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110) — HTTP Semantics.\n')
        r = Review(issue(2, '[I01:E00] First: Epic', body=body, labels=('type:epic', 'theme:mechanical')))
        r.run()
        self.assertFalse(any('References:' in item for item in r.decide))

    def test_a_reference_to_a_planning_record_is_left(self):
        body = ('## Overview\n\nWhy.\n\n## Problem\n\nGap.\n\n## Proposal\n\nMove.\n\n'
                '## Work Breakdown\n\n| Task | Description | Coverage | Depends on | Joins | Done |\n'
                '| --- | --- | --- | --- | --- | --- |\n'
                '| W01 | Work | AC1 | | | |\n\n'
                '## Acceptance Criteria\n\n- [ ] **AC1.** Holds.\n\n'
                '## References\n\n- **R1.** [Planning record](https://github.com/o/r/blob/main/planning/w01.md) — The record.\n')
        r = Review(issue(2, '[I01:E00] First: Epic', body=body, labels=('type:epic', 'theme:mechanical')))
        r.run()
        self.assertFalse(any('References:' in item for item in r.decide))

    def test_a_reference_to_another_initiative_is_left(self):
        body = ('## Overview\n\nWhy.\n\n## Problem\n\nGap.\n\n## Proposal\n\nMove.\n\n'
                '## Work Breakdown\n\n| Task | Description | Coverage | Depends on | Joins | Done |\n'
                '| --- | --- | --- | --- | --- | --- |\n'
                '| W01 | Work | AC1 | | | |\n\n'
                '## Acceptance Criteria\n\n- [ ] **AC1.** Holds.\n\n'
                '## References\n\n- **R1.** [I05:E00 Language](https://github.com/o/r/issues/500) — Language spec.\n')
        r = Review(issue(2, '[I01:E00] First: Epic', body=body, labels=('type:epic', 'theme:mechanical')))
        r.run()
        self.assertFalse(any('References:' in item for item in r.decide))

    def test_an_initiative_check_with_its_epics_reads_their_numbers(self):
        body = ('## Overview\n\nWhy.\n\n## Problem\n\nGap.\n\n## Proposal\n\nMove.\n\n'
                '## Work Breakdown\n\n| Epic | Description | Coverage | Depends on | Done |\n'
                '| --- | --- | --- | --- | --- |\n'
                '| [E00](https://github.com/o/r/issues/2) | Work | AC1 | | |\n\n'
                '## Acceptance Criteria\n\n- [ ] **AC1.** Holds.\n\n'
                '## Non-Goals\n\n- Out.\n\n'
                '## References\n\n- **R1.** [Epic](https://github.com/o/r/issues/2) — the epic.\n')
        epic = issue(2, '[I01:E00] First: Epic')
        r = Review(issue(1, '[I01] Main: Initiative', body=body,
                         labels=('type:initiative', 'theme:mechanical')), epics=[epic])
        r.run()
        self.assertTrue(any('References: names' in item and '#2' in item for item in r.decide))


GUIDE = SCRIPTS.parent / 'artifacts' / 'epic-issue-body.md'


def guide_section(heading: str) -> str:
    """One Fields subsection of the epic guide, up to the next heading of its level."""
    text = GUIDE.read_text()
    return text.split(f'\n### {heading}\n', 1)[1].split('\n### ', 1)[0]


def guide_example() -> str:
    return re.search(r'\beg (`+)(.*?)\1', guide_section('Required Criteria'))[2]


AUDIT = Required(tuple(json.loads(guide_example())), 'the guide example')
LOAD_TEST = {'branch': 'main', 'paths': ['services/api'],
             'criterion': 'The service holds its load target, as the load test shows.',
             'phrase': 'load test', 'row': 'Load test of the changed service'}
WANTED = 'no criterion carries "canon audit"'
DEFINITION = 'corpus/meta/workflow.toon'


def epic_with(criterion: str, title: str = '[I01:E00] First: Epic') -> dict:
    body = ('## Work Breakdown\n\n| Task | Description | Coverage | Depends on | Joins | Done |\n'
            '| --- | --- | --- | --- | --- | --- |\n| W01 | Work | AC1 | | | |\n\n'
            f'## Acceptance Criteria\n\n- [ ] **AC1.** {criterion}\n')
    return issue(2, title, body=body, labels=('type:epic', 'theme:mechanical'))


def required_review(criterion: str, base: str, required: Required | None = AUDIT,
                    files: tuple[str, ...] | None = (DEFINITION,),
                    more: tuple[dict, ...] = (), more_files: dict[int, list[str]] | None = None) -> Review:
    """An epic whose pull request #950 targets base and changes files, None when they are not supplied,
    reviewed for the criteria its project requires."""
    changed = {} if files is None else {950: list(files)}
    changed.update(more_files or {})
    r = Review(epic_with(criterion), prs=[pr(950, '[I01:E00] Work', base=base), *more],
               required=required, files=changed)
    r.run()
    return r


class RequiredReach(unittest.TestCase):
    def test_an_epic_reaching_the_branch_states_the_criterion(self):
        r = required_review('Holds.', 'i01/e00/workflows')
        found = [item for item in r.decide if WANTED in item]
        self.assertEqual(len(found), 1)
        self.assertIn('#950 change corpus on workflows', found[0])
        self.assertIn('Canon audit of the changed definitions', found[0])

    def test_an_epic_reaching_the_long_lived_branch_states_the_criterion(self):
        r = required_review('Holds.', 'workflows')
        self.assertTrue(any(WANTED in item for item in r.decide))

    def test_an_epic_reaching_through_an_initiative_branch_states_the_criterion(self):
        r = required_review('Holds.', 'i01/workflows')
        self.assertTrue(any(WANTED in item for item in r.decide))

    def test_the_phrase_in_any_case_answers_the_check(self):
        r = required_review("The definitions carry no finding, as the Canon Audit's coverage report shows.",
                            'i01/e00/workflows')
        self.assertFalse(any(WANTED in item for item in r.decide))

    def test_an_epic_off_the_branch_states_nothing(self):
        r = required_review('Holds.', 'i01/e00/main')
        self.assertFalse(any('no criterion carries' in item for item in r.decide))

    def test_the_declared_vocabulary_alone_is_matched(self):
        declared = Required((LOAD_TEST,), 'another project')
        both = (DEFINITION, 'services/api/handler.py')
        on_main = required_review('Holds.', 'i01/e00/main', declared, files=both)
        self.assertTrue(any('no criterion carries "load test"' in item and 'Load test of the changed service' in item
                            for item in on_main.decide))
        on_workflows = required_review('Holds.', 'i01/e00/workflows', declared, files=both)
        self.assertFalse(any('no criterion carries' in item for item in on_workflows.decide))

    def test_an_epic_checked_without_a_declaration_is_held_to_nothing(self):
        r = required_review('Holds.', 'i01/e00/workflows', required=None)
        self.assertFalse(any('required criteria' in item or 'no criterion carries' in item for item in r.decide))

    def test_unevaluable_criteria_are_reported_and_none_is_lacking(self):
        r = required_review('Holds.', 'i01/e00/workflows', Required((), 'nowhere', 'no declaration'))
        self.assertIn('required criteria unevaluable: no declaration', r.decide)
        self.assertFalse(any('no criterion carries' in item for item in r.decide))

    def test_an_epic_without_pull_requests_lacks_nothing(self):
        r = Review(epic_with('Holds.'), required=AUDIT)
        r.run()
        self.assertFalse(any('no criterion carries' in item for item in r.decide))


class RequiredPaths(unittest.TestCase):
    def test_a_change_touching_no_declared_path_is_held_to_nothing(self):
        r = required_review('Holds.', 'i01/e00/workflows', files=('config/branches',))
        self.assertFalse(any('no criterion carries' in item or 'required criteria' in item for item in r.decide))

    def test_a_change_touching_one_declared_path_is_held_to_its_criterion(self):
        r = required_review('Holds.', 'i01/e00/workflows', files=('config/branches', DEFINITION))
        self.assertTrue(any(WANTED in item for item in r.decide))

    def test_a_declared_path_names_itself_and_what_lies_under_it(self):
        declared = Required(({**AUDIT.criteria[0], 'paths': ['corpus/meta/', 'README.md']},), 'paths')
        for changed, held in (('corpus/meta', True), ('corpus/meta/workflow.toon', True), ('README.md', True),
                              ('corpus/metadata.toon', False), ('corpus/README.md', False), ('docs/README.md', False)):
            with self.subTest(changed=changed):
                r = required_review('Holds.', 'workflows', declared, files=(changed,))
                self.assertEqual(any(WANTED in item for item in r.decide), held)

    def test_a_change_to_a_declared_path_on_another_branch_is_held_to_nothing(self):
        r = required_review('Holds.', 'i01/e00/main')
        self.assertFalse(any('no criterion carries' in item or 'required criteria' in item for item in r.decide))

    def test_a_pull_request_without_its_changed_files_is_unevaluable(self):
        r = required_review('Holds.', 'i01/e00/workflows', files=None)
        self.assertIn('required criteria unevaluable: no changed files for #950, reaching workflows', r.decide)
        self.assertFalse(any(WANTED in item for item in r.decide))

    def test_a_known_change_to_a_declared_path_holds_the_epic_beside_an_unknown_one(self):
        r = required_review('Holds.', 'i01/e00/workflows', files=None,
                            more=(pr(951, '[I01:E00] More', base='workflows'),), more_files={951: [DEFINITION]})
        self.assertTrue(any(WANTED in item and '#951 change' in item for item in r.decide))
        self.assertFalse(any('unevaluable' in item for item in r.decide))

    def test_an_epic_carrying_the_criterion_needs_no_changed_files(self):
        r = required_review("Holds, as the canon audit's coverage report shows.", 'i01/e00/workflows', files=None)
        self.assertFalse(any('no criterion carries' in item or 'required criteria' in item for item in r.decide))


class ProjectVocabulary(unittest.TestCase):
    def test_a_projects_required_criterion_stands_only_in_the_guide_example(self):
        example = guide_example()
        terms = {term.casefold() for entry in AUDIT.criteria for term in (entry['phrase'], entry['row'])}
        skill = SCRIPTS.parent
        sources = [p for p in sorted(skill.rglob('*')) if p.suffix in ('.md', '.py', '.json') and 'test' not in p.parts]
        found = []
        for path in sources:
            text = path.read_text()
            if path == GUIDE:
                text = text.replace(example, '')
            found += [f'{path.relative_to(skill)}: {term}' for term in terms if term in text.casefold()]
        self.assertTrue(sources)
        self.assertEqual(found, [])


GIT = ('git', '-c', 'user.email=t@t', '-c', 'user.name=T', '-c', 'init.defaultBranch=main',
       '-c', 'commit.gpgsign=false', '-c', 'core.hooksPath=/dev/null')


def git(cwd: Path, *args: str) -> str:
    """Run git in cwd and return its output, failing the test on a git error."""
    done = subprocess.run([*GIT, *args], cwd=cwd, capture_output=True, text=True)
    assert done.returncode == 0, done.stderr
    return done.stdout.strip()


def commit_declaration(checkout: Path, text: str | None, message: str = 'declare') -> str:
    """Commit the declaration holding text, or its removal when text is None, returning the commit."""
    path = checkout / DECLARATION
    if text is None:
        path.unlink(missing_ok=True)
    else:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text)
    git(checkout, 'add', '--all')
    git(checkout, 'commit', '--allow-empty', '-m', message)
    return git(checkout, 'rev-parse', 'HEAD')


class DeclarationAtToolingBranch(unittest.TestCase):
    """The required criteria are the ones config/required-criteria.json states at origin/workspace."""

    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.checkout = self.root / 'checkout'
        self.checkout.mkdir()
        git(self.checkout, 'init')

    def declare(self, text: str | None, message: str = 'declare') -> str:
        """Commit the declaration and point the tooling branch at that commit."""
        commit = commit_declaration(self.checkout, text, message)
        tooling(self.checkout, commit)
        return commit

    def read(self, checkout: Path | None = None) -> Required:
        return required_criteria(str(checkout or self.checkout))

    def test_the_guide_names_the_declaration_its_home_and_its_fields(self):
        section = guide_section('Required Criteria')
        self.assertIn(f'`{DECLARATION}` on its [tooling branch](delivery-branches.md#tooling-branch)', section)
        self.assertEqual(tuple(re.findall(r'^\| `(\w+)` \|', section, re.MULTILINE)), DECLARED_FIELDS)

    def test_the_guide_requires_nothing_of_a_project_declaring_nothing(self):
        section = guide_section('Required Criteria')
        nothing = re.search(r'^- \*\*A project declaring nothing requires nothing\.\*\*\n(.*)$', section, re.MULTILINE)
        malformed = re.search(r'^- \*\*A malformed statement is no declaration\.\*\*\n(.*)$', section, re.MULTILINE)
        self.assertIsNotNone(nothing)
        self.assertIsNotNone(malformed)
        for absent in ('missing', 'empty file', 'empty array'):
            with self.subTest(absent=absent):
                self.assertIn(absent, nothing[1])
                self.assertNotIn(absent, malformed[1])
        for fault in ('Unreadable JSON', 'other than an array', 'lacking a field'):
            with self.subTest(fault=fault):
                self.assertIn(fault, malformed[1])

    def test_the_criteria_and_their_source_come_from_the_tooling_commit(self):
        commit = self.declare(guide_example())
        read = self.read()
        self.assertEqual(read.unevaluable, '')
        self.assertEqual(read.criteria, AUDIT.criteria)
        common = git(self.checkout, 'rev-parse', '--path-format=absolute', '--git-common-dir')
        self.assertEqual(read.source, f'{DECLARATION} at {commit} in {common}')

    def test_the_branch_checked_out_chooses_nothing(self):
        audit = self.declare(guide_example())
        git(self.checkout, 'switch', '-c', 'i01/e00/workflows')
        commit_declaration(self.checkout, json.dumps([LOAD_TEST]))
        self.assertEqual(self.read().criteria, AUDIT.criteria)
        self.assertIn(audit, self.read().source)

    def test_an_epic_base_without_the_declaration_reads_the_tooling_branch(self):
        self.declare(guide_example())
        git(self.checkout, 'switch', '-c', 'i01/e00/workflows')
        commit_declaration(self.checkout, None, 'remove')
        read = self.read()
        self.assertEqual((read.criteria, read.unevaluable), (AUDIT.criteria, ''))

    def test_working_files_choose_nothing(self):
        self.declare(guide_example())
        (self.checkout / DECLARATION).write_text(json.dumps([LOAD_TEST]))
        self.assertEqual(self.read().criteria, AUDIT.criteria)

    def test_every_worktree_reads_the_tooling_branch_alike(self):
        self.declare(guide_example())
        linked = self.root / 'linked'
        git(self.checkout, 'worktree', 'add', '-b', 'side', str(linked))
        commit_declaration(linked, json.dumps([LOAD_TEST]))
        self.assertEqual(self.read(linked), self.read())
        self.assertEqual(self.read().criteria, AUDIT.criteria)

    def test_a_local_tooling_branch_chooses_nothing(self):
        commit_declaration(self.checkout, guide_example())
        git(self.checkout, 'branch', 'workspace')
        read = self.read()
        self.assertIn('origin/workspace resolves to no commit', read.unevaluable)
        self.assertEqual(read.criteria, ())

    def test_a_repository_without_the_tooling_branch_is_unevaluable(self):
        commit_declaration(self.checkout, guide_example())
        read = self.read()
        self.assertEqual(read.source, f'{DECLARATION} at origin/workspace in {self.checkout}')
        self.assertIn('origin/workspace resolves to no commit', read.unevaluable)
        self.assertEqual(read.criteria, ())

    def test_a_project_declaring_none_requires_nothing(self):
        commit = self.declare(None)
        read = self.read()
        self.assertEqual((read.criteria, read.unevaluable), ((), ''))
        self.assertIn(f'{DECLARATION} at {commit}', read.source)

    def test_a_declaration_the_tooling_branch_lacks_supplies_nothing(self):
        commit_declaration(self.checkout, guide_example())
        removed = self.declare(None, 'remove')
        self.assertIn(f'{DECLARATION} at {removed}', self.read().source)
        (self.checkout / DECLARATION).write_text(guide_example())
        self.assertEqual((self.read().criteria, self.read().unevaluable), ((), ''))

    def test_an_empty_declaration_requires_nothing(self):
        for text in ('', ' \n', '[]'):
            with self.subTest(text=text):
                self.declare(text)
                read = self.read()
                self.assertEqual((read.criteria, read.unevaluable), ((), ''))

    def test_a_declaration_other_than_an_array_is_unevaluable(self):
        for text in ('{}', 'null', '"canon audit"', json.dumps(LOAD_TEST)):
            with self.subTest(text=text):
                self.declare(text)
                read = self.read()
                self.assertEqual(read.unevaluable, f'{read.source} is not an array')
                self.assertEqual(read.criteria, ())

    def test_an_unreadable_declaration_is_unevaluable(self):
        self.declare('branch: workflows')
        read = self.read()
        self.assertEqual(read.unevaluable, f'{read.source} is not JSON')
        self.assertEqual(read.criteria, ())

    def test_an_entry_lacking_a_field_is_unevaluable(self):
        entry = {'branch': 'workflows', 'criterion': 'Holds.', 'phrase': ''}
        self.declare(json.dumps([entry]))
        self.assertTrue(self.read().unevaluable.endswith('lacks paths, phrase, row'))

    def test_paths_other_than_a_list_of_paths_are_unevaluable(self):
        for paths in ('corpus', [], [''], ['corpus', 3]):
            with self.subTest(paths=paths):
                self.declare(json.dumps([{**LOAD_TEST, 'paths': paths}]))
                read = self.read()
                self.assertTrue(read.unevaluable.endswith('lacks paths'))
                self.assertEqual(read.criteria, ())


class CheckFormat(unittest.TestCase):
    def setUp(self):
        self.root = Path(self.enterContext(tempfile.TemporaryDirectory()))
        self.checkout = self.root / 'checkout'
        self.checkout.mkdir()
        git(self.checkout, 'init')
        self.epic = self.root / 'epic.json'
        self.epic.write_text(json.dumps(epic_with('Holds.')))
        self.prs = self.root / 'prs.json'
        self.prs.write_text(json.dumps(pr(950, '[I01:E00] Work', base='i01/e00/workflows')) + '\n')
        self.files = self.root / 'changed-950.txt'
        self.files.write_text(f'config/branches\n{DEFINITION}\n')

    def declare(self, text: str | None) -> str:
        commit = commit_declaration(self.checkout, text)
        tooling(self.checkout, commit)
        return commit

    def check(self, *args: str):
        return run('format.py', str(self.epic), '--prs', str(self.prs), '--files', f'950={self.files}', *args)

    def test_the_run_names_its_source_and_the_lacking_criterion(self):
        commit = self.declare(guide_example())
        done = self.check('--project', str(self.checkout))
        self.assertEqual(done.returncode, 1)
        self.assertIn(f'source: {DECLARATION} at {commit} in ', done.stdout)
        self.assertIn(WANTED, done.stdout)

    def test_an_epic_base_without_the_declaration_is_held_to_the_tooling_branch(self):
        """The epic's base carries no config/required-criteria.json; origin/workspace does."""
        commit = self.declare(guide_example())
        git(self.checkout, 'switch', '--orphan', 'i01/e00/workflows')
        git(self.checkout, 'commit', '--allow-empty', '-m', 'epic base')
        self.assertFalse((self.checkout / DECLARATION).exists())
        done = self.check('--project', str(self.checkout))
        self.assertEqual(done.returncode, 1)
        self.assertIn(f'source: {DECLARATION} at {commit} in ', done.stdout)
        self.assertIn(WANTED, done.stdout)
        self.assertNotIn('unevaluable', done.stdout)

    def test_a_project_declaring_nothing_is_held_to_nothing(self):
        for text in (None, '', '[]'):
            with self.subTest(text=text):
                commit = self.declare(text)
                (self.checkout / DECLARATION).parent.mkdir(exist_ok=True)
                (self.checkout / DECLARATION).write_text(guide_example())
                done = self.check('--project', str(self.checkout))
                self.assertIn(f'source: {DECLARATION} at {commit} in ', done.stdout)
                self.assertNotIn('required criteria', done.stdout)
                self.assertNotIn('no criterion carries', done.stdout)

    def test_an_unreadable_declaration_is_reported_with_its_fault(self):
        for text, fault in (('{}', 'is not an array'), ('branch: workflows', 'is not JSON')):
            with self.subTest(text=text):
                self.declare(text)
                done = self.check('--project', str(self.checkout))
                self.assertEqual(done.returncode, 1)
                self.assertIn(f'required criteria unevaluable: {DECLARATION} at ', done.stdout)
                self.assertIn(fault, done.stdout)
                self.assertNotIn('no criterion carries', done.stdout)

    def test_a_project_without_the_tooling_branch_is_unevaluable(self):
        commit_declaration(self.checkout, guide_example())
        done = self.check('--project', str(self.checkout))
        self.assertEqual(done.returncode, 1)
        self.assertIn('required criteria unevaluable: origin/workspace resolves to no commit', done.stdout)
        self.assertNotIn('no criterion carries', done.stdout)

    def test_changed_files_touching_no_declared_path_bring_nothing(self):
        self.declare(guide_example())
        self.files.write_text('config/branches\n')
        done = self.check('--project', str(self.checkout))
        self.assertNotIn('no criterion carries', done.stdout)
        self.assertNotIn('unevaluable', done.stdout)

    def test_files_name_their_pull_request(self):
        done = run('format.py', str(self.epic), '--files', str(self.files))
        self.assertNotEqual(done.returncode, 0)
        self.assertIn('expected NUMBER=FILE', done.stderr)

    def test_the_declaration_takes_no_revision(self):
        done = self.check('--project', str(self.checkout), '--revision', 'HEAD')
        self.assertNotEqual(done.returncode, 0)
        self.assertIn('unrecognized arguments: --revision', done.stderr)


class CoverageNamesDelivery(unittest.TestCase):
    """A row's Coverage names the criteria it delivers, complete or open."""

    def findings(self, rows: str) -> list[str]:
        text = ('## Overview\n\nWhy.\n\n## Problem\n\nGap.\n\n## Proposal\n\nDesign.\n\n'
                '## Work Breakdown\n\n| Task | Description | Coverage | Depends on | Joins | Done |\n'
                '| --- | --- | --- | --- | --- | --- |\n' + rows + '\n'
                '## Acceptance Criteria\n\n- [x] **AC1.** The ledger names its source.\n'
                '- [ ] **AC2.** A reader sees that source.\n')
        r = Review(issue(1, '[I00:E01] Ledger Record: The Source Named', body=text,
                         labels=('type:epic', 'theme:mechanical')))
        r.run()
        return r.decide

    def test_a_complete_row_with_an_empty_cell_is_reported(self):
        decide = self.findings('| W01 | Record the ledger | | | | ✓ |\n'
                               '| W02 | Read the ledger | AC1, AC2 | | | |\n')
        self.assertIn('W01: Coverage does not name the criteria it delivers', decide)

    def test_a_complete_row_naming_its_criteria_is_left(self):
        decide = self.findings('| W01 | Record the ledger | AC1 | | | ✓ |\n'
                               '| W02 | Read the ledger | AC2 | W01 | | |\n')
        self.assertFalse(any('Coverage' in item for item in decide))

    def test_a_complete_row_whose_criteria_a_further_task_adopts_is_left(self):
        decide = self.findings('| W01 | Record the ledger | | | | ✓ |\n'
                               '| W02 | Read the ledger | AC1, AC2 | W01 | | |\n')
        self.assertFalse(any('Coverage' in item for item in decide))

    def test_a_further_task_naming_a_range_adopts_each_row_in_it(self):
        decide = self.findings('| [W01](https://example.com/w01) | Record the ledger | | | | ✓ |\n'
                               '| W02 | Read the ledger | AC1, AC2 | [W01–W01](https://example.com) | | |\n')
        self.assertFalse(any('Coverage' in item for item in decide))

    def test_an_open_row_with_an_empty_cell_is_reported(self):
        decide = self.findings('| W01 | Record the ledger | | | | |\n'
                               '| W02 | Read the ledger | AC1, AC2 | W01 | | |\n')
        self.assertIn('W01: Coverage does not name the criteria it delivers', decide)

    def test_a_complete_row_citing_a_missing_criterion_is_reported(self):
        decide = self.findings('| W01 | Record the ledger | AC1, AC7 | | | ✓ |\n'
                               '| W02 | Read the ledger | AC2 | W01 | | |\n')
        self.assertIn('W01: Coverage cites AC7, which is not a criterion', decide)


class HotFixes(unittest.TestCase):
    """A hot-fix takes the standalone template under an [F00] title, type:hot-fix and a theme, and its
    Overview names its target branch in one Target: line."""

    def check(self, title: str, labels: tuple[str, ...], text: str | None = None) -> Review:
        r = Review(issue(1, title, labels=labels, body=text or hotfix_body('workspace')))
        r.run()
        return r

    def test_a_titled_and_labelled_hot_fix_passes(self):
        r = self.check('[F00] Key Validation: Reject Bad Keys', ('type:hot-fix', 'theme:canon', 'priority: 10'))
        self.assertEqual(r.kind, 'hot-fix')
        self.assertEqual((r.apply, r.decide), ([], []))

    def test_the_prefix_alone_makes_a_hot_fix_that_lacks_its_label(self):
        r = self.check('[F03] Key Validation: Reject Bad Keys', ('theme:canon', 'priority: 10'))
        self.assertEqual(r.kind, 'hot-fix')
        self.assertEqual(r.apply, ['labels: add type:hot-fix'])

    def test_a_hot_fix_carries_priority_ten_alone(self):
        r = self.check('[F00] Key Validation: Reject Bad Keys', ('type:hot-fix', 'theme:canon', 'priority: 3'))
        self.assertEqual(r.apply, ['labels: remove priority: 3, add priority: 10'])

    def test_the_label_without_the_prefix_is_a_finding_on_a_standalone_issue(self):
        r = self.check('Key Validation: Reject Bad Keys', ('type:hot-fix', 'theme:canon'))
        self.assertEqual(r.kind, 'issue')
        self.assertIn('type:hot-fix on a title without the hot-fix tag: retitle it as a hot-fix, '
                      'or remove the label', r.decide)

    def test_a_hot_fix_needs_a_theme(self):
        r = self.check('[F00] Key Validation: Reject Bad Keys', ('type:hot-fix',))
        self.assertIn('no theme:* label', r.decide)

    def test_a_hot_fix_states_its_boundary_in_the_proposal(self):
        text = hotfix_body() + '\n## Non-Goals\n\n- Nothing else.\n'
        r = self.check('[F00] Key Validation: Reject Bad Keys', ('type:hot-fix', 'theme:canon'), text)
        self.assertIn('Non-Goals: a hot-fix states its boundary in the Proposal', r.decide)

    def test_a_hot_fix_names_its_target(self):
        r = self.check('[F00] Key Validation: Reject Bad Keys', ('type:hot-fix', 'theme:canon', 'priority: 10'),
                       hotfix_body(None))
        self.assertEqual(r.decide, ['hot-fix: no Target: lines in the Overview; it names one target branch'])

    def test_a_hot_fix_names_one_target(self):
        text = hotfix_body().replace('Target: `main`', 'Target: `main`\n\nTarget: `workspace`')
        r = self.check('[F00] Key Validation: Reject Bad Keys', ('type:hot-fix', 'theme:canon', 'priority: 10'), text)
        self.assertEqual(r.decide, ['hot-fix: 2 Target: lines in the Overview; it names one target branch'])

    def test_each_hot_fix_fault_is_reported_once(self):
        r = self.check('[F00] Key Validation: Reject Bad Keys', ('type:hot-fix',), hotfix_body(None))
        self.assertEqual(r.apply, ['labels: add priority: 10'])
        self.assertEqual(r.decide, ['no theme:* label',
                                    'hot-fix: no Target: lines in the Overview; it names one target branch'])

    def test_a_hot_fix_title_name_follows_its_tag(self):
        r = self.check('[F00] Key Validation: Reject Bad Keys', ('type:hot-fix', 'theme:canon', 'priority: 10'))
        self.assertEqual(title_name(r.issue['title']), 'Key Validation')

    def test_a_standalone_issue_needs_no_target(self):
        r = self.check('Key Validation: Reject Bad Keys', (), body('Gap.', 'Design.'))
        self.assertEqual(r.decide, [])


class RegisteredKinds(unittest.TestCase):
    """format.py reaches each kind of work the script registry holds through its interface, and names
    none of them itself."""

    def stand_in(self) -> types.ModuleType:
        module = types.ModuleType('stand_in')
        module.tag = lambda item: 'Z01' if (item.get('title') or '').startswith('[Z01]') else None
        module.labels = lambda issue: ['severity: high']
        module.faults = lambda issue: ['no stand-in field']
        return module

    def check(self, title: str, labels: tuple[str, ...], text: str | None = None) -> Review:
        with mock.patch.dict(sys.modules, {'stand_in': self.stand_in()}), \
                mock.patch.dict(kinds.KINDS, {'stand-in': 'stand_in'}):
            r = Review(issue(1, title, labels=labels, body=text or body('Gap.', 'Design.')))
            r.run()
            self.assertEqual(title_name(title), 'Key Validation')
        return r

    def test_a_registered_kind_is_checked_through_its_interface(self):
        r = self.check('[Z01] Key Validation: Reject Bad Keys', ('type:stand-in', 'theme:canon', 'severity: high'))
        self.assertEqual(r.kind, 'stand-in')
        self.assertEqual((r.apply, r.decide), ([], ['stand-in: no stand-in field']))

    def test_its_interface_names_its_labels_and_their_scopes(self):
        r = self.check('[Z01] Key Validation: Reject Bad Keys', ('theme:canon', 'severity: low'))
        self.assertEqual(r.apply, ['labels: remove severity: low, add type:stand-in, add severity: high'])

    def test_it_takes_the_standalone_template_with_a_theme(self):
        text = body('Gap.', 'Design.') + '\n## Non-Goals\n\n- Nothing else.\n'
        r = self.check('[Z01] Key Validation: Reject Bad Keys', ('type:stand-in', 'severity: high'), text)
        self.assertEqual(r.decide, ['no theme:* label', 'Non-Goals: a stand-in states its boundary in the Proposal',
                                    'stand-in: no stand-in field'])

    def test_its_type_label_on_an_untagged_title_is_a_finding(self):
        r = self.check('Key Validation: Reject Bad Keys', ('type:stand-in',))
        self.assertEqual(r.kind, 'issue')
        self.assertEqual(r.apply, [])
        self.assertIn('type:stand-in on a title without the stand-in tag: retitle it as a stand-in, '
                      'or remove the label', r.decide)


class InitiativeBranches(unittest.TestCase):
    """An initiative declares an initiative branch, i<its number>/<long-lived branch>, in a Branch: line of its
    Overview, one per long-lived branch."""

    def initiative(self, *declarations: str) -> dict:
        lines = '\n\n'.join(declarations)
        return issue(1, '[I07] Queue Plan: Initiative',
                     body=f'## Overview\n\nOne merge.\n\n{lines}\n\n## Problem\n\n- **Gap.**\n  Evidence.\n')

    def test_each_branch_line_maps_its_long_lived_branch(self):
        from initiative_branch import branches as initiative_branches
        found = initiative_branches(self.initiative('Branch: `i07/main`', 'Branch: `i07/workflows`'))
        self.assertEqual(found, {'main': 'i07/main', 'workflows': 'i07/workflows'})
        self.assertEqual(initiative_branches(self.initiative()), {})

    def test_a_line_of_another_form_declares_nothing_and_is_left_to_decide(self):
        from initiative_branch import branches as initiative_branches
        for value in ('i08/main', 'main', 'i07/e00/main', 'i07/e01'):
            with self.subTest(value=value):
                given = self.initiative(f'Branch: `{value}`')
                self.assertEqual(initiative_branches(given), {})
                r = Review(given)
                r.run()
                self.assertIn(f'Branch: `{value}` names no initiative branch; it is i07/<long-lived branch>',
                              r.decide)

    def test_a_branch_line_in_another_form_is_left_to_decide(self):
        from initiative_branch import branches as initiative_branches
        for line in ('Branch: i07/main', 'Branch: `i07/main` (main)', '- Branch: `i07/main`', '**Branch:** `i07/main`',
                     '- **Branch:** `i07/main`', '  Branch: `i07/main`'):
            with self.subTest(line=line):
                given = self.initiative(line)
                self.assertEqual(initiative_branches(given), {})
                r = Review(given)
                r.run()
                self.assertIn(f'{line!r} declares no initiative branch; '
                              'it reads Branch: `i07/<long-lived branch>` at the start of a line', r.decide)

    def test_a_branch_for_an_undeclared_long_lived_branch_is_left_to_decide_with_the_project(self):
        """With no epic linked, the initiative's own o/r is the repository holding it: a checkout of o/r checks
        the lines against its config/branches, no --project checks nothing, and a checkout of o/elsewhere is set
        aside, leaving the lines unchecked for want of a checkout of o/r."""
        from fixtures import declared, git
        given = self.initiative('Branch: `i07/main`', 'Branch: `i07/mian`')
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / 'issue.json'
            path.write_text(json.dumps(given))
            project = declared(root, 'main', 'workspace')
            git(Path(project[1]), 'remote', 'add', 'origin', 'https://github.com/o/r.git')
            checked = run('format.py', str(path), *project)
            unchecked = run('format.py', str(path))
            git(Path(project[1]), 'remote', 'set-url', 'origin', 'https://github.com/o/elsewhere.git')
            elsewhere = run('format.py', str(path), *project)
        self.assertIn('Branch: `i07/mian`: mian is no long-lived branch config/branches declares',
                      checked.stdout)
        self.assertNotIn('Branch: `i07/main` names', checked.stdout)
        self.assertNotIn('config/branches declares', unchecked.stdout)
        self.assertIn('initiative branches unchecked: no --project checkout of o/r', unchecked.stdout)
        self.assertIn('initiative branches: --project is a checkout of o/elsewhere, which holds no epic of the '
                      'initiative', elsewhere.stdout)
        self.assertIn('initiative branches unchecked: no --project checkout of o/r', elsewhere.stdout)
        self.assertNotIn('config/branches declares', elsewhere.stdout)

    def test_a_branch_is_checked_against_every_repository_holding_an_epic(self):
        """The epics live in o/r and o/other, and a Depends on cell links o/third, which holds none: i07/develop
        applies where o/other declares develop, so it is a fault only when no supplied checkout declares it, and
        unchecked while a repository holding an epic has no checkout."""
        from fixtures import declared, git
        table = ('## Work Breakdown\n\n| Epic | Description | Coverage | Depends on | Done |\n'
                 '| --- | --- | --- | --- | --- |\n'
                 '| [E00](https://github.com/o/r/issues/2) | Work | AC1 | | |\n'
                 '| [E01](https://github.com/o/other/issues/3) | Work | AC1 | '
                 '[I05:E00](https://github.com/o/third/issues/9) | |\n')
        given = self.initiative('Branch: `i07/develop`', 'Branch: `i07/mian`')
        given['body'] += '\n' + table
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / 'issue.json'
            path.write_text(json.dumps(given))
            projects = []
            for name, origin, lived in (('r', 'o/r', ('main',)), ('other', 'o/other', ('main', 'develop'))):
                project = declared(root / name, *lived)
                git(Path(project[1]), 'remote', 'add', 'origin', f'https://github.com/{origin}.git')
                projects.append(project)
            partial = run('format.py', str(path), *projects[0])
            both = run('format.py', str(path), *projects[0], *projects[1])
        self.assertIn('initiative branches unchecked: no --project checkout of o/other', partial.stdout)
        self.assertNotIn('config/branches declares', partial.stdout)
        self.assertNotIn('unchecked', both.stdout)
        self.assertNotIn('Branch: `i07/develop` names', both.stdout)
        self.assertIn('Branch: `i07/mian`: mian is no long-lived branch config/branches declares',
                      both.stdout)

    def test_only_an_initiative_takes_several_project_checkouts(self):
        from fixtures import declared
        epic = issue(2, '[I07:E00] Queue Plan: Epic', body='## Overview\n\nWork.\n')
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            path = root / 'issue.json'
            path.write_text(json.dumps(epic))
            done = run('format.py', str(path), *declared(root / 'a', 'main'), *declared(root / 'b', 'main'))
        self.assertEqual(done.returncode, 1)
        self.assertIn('--project repeats for an initiative only, one checkout per repository holding an epic; '
                      'the epic takes one', done.stderr)

    def test_the_refusal_holds_where_the_body_review_stops_early(self):
        """An epic whose body follows the initiative template, and a title prefix of too many levels, both stop
        the body review early; several --project checkouts are still refused."""
        from fixtures import declared, initiative_body
        records = {'other template': issue(2, '[I07:E00] Queue Plan: Epic', body=initiative_body(('E00', ''))),
                   'too many levels': issue(3, '[I07:E00:W01:W02] Queue Plan: Task', body='## Overview\n\nWork.\n')}
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            projects = [*declared(root / 'a', 'main'), *declared(root / 'b', 'main')]
            for case, record in records.items():
                with self.subTest(case=case):
                    path = root / 'issue.json'
                    path.write_text(json.dumps(record))
                    done = run('format.py', str(path), *projects)
                    self.assertEqual(done.returncode, 1)
                    self.assertIn('--project repeats for an initiative only', done.stderr)

    def test_a_run_reads_and_names_the_declaration_its_kind_checks(self):
        """An initiative run reads config/branches and names that source alone; an epic run names the required
        criteria alone."""
        from fixtures import declared, git
        given = self.initiative('Branch: `i07/main`')
        epic = issue(2, '[I07:E00] Queue Plan: Epic', body='## Overview\n\nWork.\n')
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            project = declared(root, 'main')
            git(Path(project[1]), 'remote', 'add', 'origin', 'https://github.com/o/r.git')
            outputs = {}
            for name, record in (('initiative', given), ('epic', epic)):
                path = root / f'{name}.json'
                path.write_text(json.dumps(record))
                outputs[name] = run('format.py', str(path), *project).stdout
        self.assertIn('source: config/branches at', outputs['initiative'])
        self.assertNotIn('config/required-criteria.json', outputs['initiative'])
        self.assertIn('source: config/required-criteria.json at', outputs['epic'])
        self.assertNotIn('source: config/branches', outputs['epic'])

    def test_prose_opening_with_the_word_branch_is_no_declaration(self):
        r = Review(self.initiative('One merge reaches\nbranch: develop gets it once the review merges.'))
        r.run()
        self.assertFalse([d for d in r.decide if 'initiative branch' in d], r.decide)

    def test_one_branch_per_long_lived_branch(self):
        r = Review(self.initiative('Branch: `i07/main`', 'Branch: `i07/main`'))
        r.run()
        self.assertIn('Branch: `i07/main` repeats main; an initiative has one branch per long-lived branch',
                      r.decide)
        r = Review(self.initiative('Branch: `i07/main`'))
        r.run()
        self.assertFalse([d for d in r.decide if d.startswith('Branch:')])
