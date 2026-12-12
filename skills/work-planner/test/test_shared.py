"""The body helpers body_text.py owns, the title tags title_tags.py owns, the completion and issue identity
issue_records.py owns, and the title-tag, pull-request home and epic pull-request title patterns every
script reaches through their one definition: each shared predicate and the epic-base parser has one
implementation, and sync.py holds only sync reporting.
"""
import ast
import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

from fixtures import parent, SCRIPTS, issue, links as held_links, pr, run

sys.path.insert(0, str(SCRIPTS))
import board  # noqa: E402
import issue_records  # noqa: E402
import sync  # noqa: E402
from board import Board  # noqa: E402
import title_tags  # noqa: E402
from title_tags import is_initiative, tags  # noqa: E402
from statuses import status_of  # noqa: E402
from body_text import Unreadable, cell, description, phrase  # noqa: E402
from issue_records import attach_links, issue_done, issue_key, links_issue  # noqa: E402


class LinksIssue(unittest.TestCase):
    key = ('o/r', 12)

    def attached(self, *held: dict) -> dict:
        """The pull request, given the issue links the file holds."""
        record = pr(1, 'T')
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp, 'links.json')
            path.write_text(json.dumps(list(held)))
            attach_links([record], str(path))
        return record

    def test_a_linked_issue_reads_as_linked(self):
        self.assertTrue(links_issue(self.attached(held_links(1, 12)), self.key))

    def test_another_repositorys_issue_of_that_number_links_nothing(self):
        self.assertFalse(links_issue(self.attached(held_links(1, 12, issue_repo='o/s')), self.key))

    def test_another_number_links_nothing(self):
        self.assertFalse(links_issue(self.attached(held_links(1, 120)), self.key))

    def test_a_pull_request_the_file_omits_links_nothing(self):
        self.assertFalse(links_issue(self.attached(), self.key))
        self.assertFalse(links_issue(self.attached(held_links(2, 12)), self.key))

    def test_repository_names_match_in_any_case(self):
        self.assertTrue(links_issue(self.attached(held_links(1, 12, repo='O/R', issue_repo='O/R')), self.key))


class Cells(unittest.TestCase):
    def test_cell_by_column_name(self):
        self.assertEqual(cell(['Task', 'Depends on'], ['W02', 'W01'], 'Depends on'), 'W01')

    def test_missing_column_or_short_row_is_empty(self):
        self.assertEqual(cell(['Task'], ['W02'], 'Depends on'), '')
        self.assertEqual(cell(['Task', 'Depends on'], ['W02'], 'Depends on'), '')

    def test_phrase_drops_the_criteria(self):
        self.assertEqual(phrase('Loader emits the tree → AC5, AC6'), 'Loader emits the tree')
        header = ['Task', 'Description', 'Coverage', 'Depends on', 'Joins', 'Done']
        self.assertEqual(description('| W01 | Loader emits the tree | AC5, AC6 | | | ✓ |', header),
                         'Loader emits the tree')
        self.assertEqual(description('| ✓ | W01 | Loader emits the tree | AC5 | | |',
                                     ['Done', 'Task', 'Description', 'Coverage', 'Depends on', 'Joins']),
                         'Loader emits the tree')

    def test_status_of_reads_either_name_shape(self):
        for name in ('Ready', {'raw': 'Ready', 'html': 'Ready'}):
            with self.subTest(name=name):
                self.assertEqual(status_of({'fields': [{'name': 'Status', 'value': {'name': name}}]}), 'Ready')
        self.assertIsNone(status_of({'fields': []}))


class UnreadableTable(unittest.TestCase):
    broken = issue(19, '[I02:E08] Broken: Epic', body='## Work Breakdown\n\nTBD\n')

    def test_board_raises_unreadable(self):
        board = Board({('o/r', 19): self.broken}, [], 'o/r')
        with self.assertRaises(Unreadable):
            board.table(('o/r', 19))

    def test_sync_exits_with_the_message(self):
        with tempfile.TemporaryDirectory() as tmp:
            path, prs, held = Path(tmp, 'issue.json'), Path(tmp, 'prs.json'), Path(tmp, 'links.json')
            path.write_text(json.dumps(self.broken))
            prs.write_text('')
            held.write_text('[]')
            done = run('sync.py', str(path), *parent(path), '--prs', str(prs), '--links', str(held))
        self.assertNotEqual(done.returncode, 0)
        self.assertEqual(done.stderr.strip(), 'Work Breakdown has no table')


class TitleTags(unittest.TestCase):
    def test_each_level_reads_its_numbers(self):
        for title, parsed in (('[I17] Separation: Skills split', ('17', '', '')),
                              ('[I17:E02] Skill Separation', ('17', '02', '')),
                              ('[I17:E02:W17] Board script owns title tag parsing', ('17', '02', '17'))):
            with self.subTest(title=title):
                self.assertEqual(tags(title), parsed)

    def test_a_hotfix_or_plain_title_has_no_tags(self):
        for title in ('[F03] Reject bad keys', 'Reject bad keys', '', 'Fix [I17:E02] later'):
            with self.subTest(title=title):
                self.assertIsNone(tags(title))

    def test_only_an_initiative_tag_names_an_initiative(self):
        self.assertTrue(is_initiative(issue(1, '[I17] Separation')))
        for title in ('[I17:E02] Skill Separation', '[I17:E02:W17] Board', '[F03] Fix', 'Plain'):
            with self.subTest(title=title):
                self.assertFalse(is_initiative(issue(1, title)))

    def test_the_queue_reaches_the_initiative_test_title_tags_owns(self):
        queue = loaded(SCRIPTS / 'board-queue.py')
        self.assertIs(queue.is_initiative, title_tags.is_initiative)
        self.assertFalse(queue.is_initiative(issue(1, '[I01:W02] Malformed')))


class CompletionAndIdentity(unittest.TestCase):
    def test_board_reaches_the_single_implementations_in_issue_records(self):
        self.assertIs(board.issue_done, issue_records.issue_done)
        self.assertIs(board.issue_key, issue_records.issue_key)
        for copy in ('completed', 'key_of'):
            with self.subTest(copy=copy):
                self.assertFalse(hasattr(board, copy))

    def test_only_closed_as_completed_is_done(self):
        self.assertTrue(issue_done(issue(1, 'T', state='closed')))
        self.assertFalse(issue_done(issue(1, 'T')))
        self.assertFalse(issue_done({**issue(1, 'T', state='closed'), 'state_reason': 'not_planned'}))

    def test_identity_is_repository_and_number(self):
        self.assertEqual(issue_key(issue(12, 'T', repo='o/s')), ('o/s', 12))
        self.assertNotEqual(issue_key(issue(12, 'T', repo='o/s')), issue_key(issue(12, 'T')))


def loaded(path: Path):
    """The script loaded as a module under a name of its own."""
    spec = importlib.util.spec_from_file_location('shared_' + path.stem.replace('-', '_'), path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class SharedPatterns(unittest.TestCase):
    def test_tag_parsing_and_pull_request_homes_import_the_definitions(self):
        for script, name, home in (('sync.py', 'PREFIX', title_tags), ('progress.py', 'PREFIX', title_tags),
                                   ('progress.py', 'PULL_REF', issue_records), ('board-queue.py', 'PULL_REF', issue_records),
                                   ('deliver.py', 'PR_REF', title_tags), ('renumber.py', 'PR_REF', title_tags)):
            with self.subTest(script=script, name=name):
                self.assertIs(getattr(loaded(SCRIPTS / script), name), getattr(home, name))


# Each shared predicate, pattern and parser, mapped to the one module that defines it.
HOMES = {
    'issue_done': 'issue_records', 'issue_key': 'issue_records', 'links_issue': 'issue_records',
    'pr_repo': 'issue_records', 'attach_links': 'issue_records', 'records': 'issue_records',
    'completed': 'issue_records', 'Key': 'issue_records', 'PULL_REF': 'issue_records',
    'criteria_met': 'body_text', 'open_questions': 'body_text', 'table': 'body_text', 'Unreadable': 'body_text',
    'TICKED': 'body_text', 'AC': 'body_text', 'LINK': 'body_text', 'row_id': 'body_text', 'REFERENCE': 'body_text',
    'PREFIX': 'title_tags', 'WRITTEN': 'title_tags', 'PR_REF': 'title_tags', 'title_name': 'title_tags',
    'untagged': 'title_tags', 'epic_base': 'initiative_branch', 'EPIC_BASE': 'initiative_branch',
    'landing': 'initiative_branch', 'RECORDS_BRANCH': 'tooling', 'Template': 'templates',
}
# The text only each predicate's home holds: its implementation, which no other script repeats.
BODIES = {
    "== 'completed'": 'issue_records', 'raw_decode': 'issue_records', "'Open Questions'": 'body_text',
    r"r'^- \[[xX]\] '": 'body_text', r"r'^\[I(\d\d)": 'title_tags', r"r'^\[(I\d\d)": 'title_tags',
    r"/e\d\d/": 'initiative_branch',
}


def definitions(path: Path) -> set[str]:
    """The names a script defines at its top level."""
    found = set()
    for node in ast.parse(path.read_text()).body:
        if isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            found.add(node.name)
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            targets = node.targets if isinstance(node, ast.Assign) else [node.target]
            found |= {target.id for target in targets if isinstance(target, ast.Name)}
    return found


def imports(path: Path) -> set[str]:
    """The modules a script imports from."""
    found = set()
    for node in ast.walk(ast.parse(path.read_text())):
        if isinstance(node, ast.ImportFrom):
            found.add(node.module)
        elif isinstance(node, ast.Import):
            found |= {alias.name for alias in node.names}
    return found


class OneImplementation(unittest.TestCase):
    """Each shared predicate and the epic-base parser has one implementation every script imports, and
    sync.py holds only sync reporting."""

    scripts = sorted(SCRIPTS.glob('*.py'))

    def test_each_shared_name_is_defined_in_its_home_alone(self):
        for name, home in HOMES.items():
            with self.subTest(name=name):
                self.assertEqual([p.stem for p in self.scripts if name in definitions(p)], [home])

    def test_each_predicates_implementation_appears_in_its_home_alone(self):
        for text, home in BODIES.items():
            with self.subTest(text=text):
                self.assertEqual([p.stem for p in self.scripts if text in p.read_text()], [home])

    def test_every_script_using_a_shared_name_imports_it_from_its_home(self):
        for path in self.scripts:
            tree = ast.parse(path.read_text())
            for node in tree.body:
                if isinstance(node, ast.ImportFrom):
                    for alias in node.names:
                        if alias.name in HOMES:
                            with self.subTest(script=path.name, name=alias.name):
                                self.assertEqual(node.module, HOMES[alias.name])

    def test_sync_holds_only_sync_reporting(self):
        held = definitions(SCRIPTS / 'sync.py')
        self.assertEqual(held & set(HOMES), set())
        self.assertEqual([p.name for p in self.scripts if 'sync' in imports(p)], [])

    def test_sync_and_the_board_agree_on_an_epic_base_of_an_undeclared_branch(self):
        base = pr(951, '[I07:E01] Integrate', head='i07/e01/undeclared', base='main')
        self.assertTrue(board.delivers(base, '07', '01') is False)
        self.assertEqual(sync.for_epic([base], '07', '01'), {})
        task = pr(952, '[I07:E01] Work', head='i07/e01/w01-work', base='i07/e01/undeclared')
        self.assertTrue(board.delivers(task, '07', '01'))
        self.assertEqual(list(sync.for_epic([task], '07', '01')), [952])


if __name__ == '__main__':
    unittest.main()
