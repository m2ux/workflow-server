"""Check a proposal, initiative, epic, task, standalone issue or registered kind of work against its agent-engineering
template, and fix what is mechanical.

Usage:
  python3 format.py issue-943.json [--initiative issue-936.json] [--fix fixed-943.md]
  python3 format.py issue-936.json --epic issue-943.json --epic issue-937.json … [--fix fixed-936.md]
  python3 format.py issue-943.json --prs prs.json --files 950=changed-950.txt … --project <checkout>

An epic checked with --project is held to the criteria its project requires. They are the ones
config/required-criteria.json declares at the tooling branch's remote head, origin/workspace, in the
repository --project locates, whatever branch the epic's work reaches. Which worktree --project is, and
what its working files hold, choose nothing. The run prints the declaration path, the resolved commit
and the repository as its source. A missing or empty declaration, or an empty array, requires no
criterion. A tooling branch resolving to no commit, unreadable JSON, a value other than an array, or
an entry lacking a field leaves the required criteria unevaluable: the run reports that and names the fault, and reports no criterion
as lacking. Each declared criterion is required of an epic one of whose pull requests, from
--prs, reaches its branch through an epic base or initiative branch and changes a file at or under one
of its paths. --files gives each pull request's changed files, the path list the tracker returns for
it. A pull request reaching a declared branch without its changed files leaves that criterion
unevaluable, unless another one is known to change a declared path. An epic carries a criterion when
one of its acceptance criteria holds its phrase, in any case.

issue-943.json is the issue as `gh api repos/{owner}/{repo}/issues/943` returns it. The kind comes
from the title prefix: [P00] proposal, [I07] initiative, [I07:E00] epic, [I07:E00:W01] task, or the
tag of a kind of work the script registry, kinds.py, holds. A proposal also carries type:proposal; a
registered kind's tag alone selects that kind, which also carries type:<kind>, a theme:* label and the
labels its interface names. A type:task issue is a task whatever its prefix depth, so one whose
prefix has no task id is checked as a task and reported as missing it. No prefix, no registered tag
and no type:proposal is a standalone issue, which belongs to no initiative. A standalone issue and a
registered kind take artifacts/standalone-body.md. The format is read
from the Markdown template under Fields in each body artifact: its sections and their order, the sections it marks
optional ("delete the section", in any case), and its Work Breakdown columns.

Fixed in the body written to --fix, keeping the issue's wording:
  - template sections put in template order, each extra section moving with the one before it
  - Work Breakdown columns put in template order, and missing ones added empty, when every column
    present is a template column. A checkbox in Done is set to ✓ or cleared
  - table rows padded to the header's width
  - Work Breakdown references given colons (E01 W02 to E01:W02, I05 E00 to I05:E00), and each
    reference to an epic of the same initiative linked to that epic's issue. The epic issues come
    from the row-id links of the initiative's table: the issue's own, or --initiative's when the
    issue is an epic
  - an initiative row's Description set to its epic's title name, the part before the colon,
    for each epic given with --epic
  - prose Non-Goals made a bulleted list, one sentence per bullet
  - a Problem or Proposal item that opens with a bold statement given its body on the next line,
    indented under the bullet, except a bulleted item with sub-bullets, whose line introducing
    them stays on, or rejoins, its bold statement's line
  - acceptance criteria made checkboxes, labelled **ACn.** when none is labelled; references
    labelled **Rn.** when none is; plain ACn. or Rn. labels made bold in place, keeping their numbers
Printed as fixes to apply to the issue itself:
  - a title prefix that separates levels with spaces, with its colon form
  - a type:* label that does not match the issue's kind, a theme:* label on a proposal, any type:* label on
    a standalone issue, or a registered kind lacking a label its interface names or carrying another
    label of that label's scope, the text up to its first colon
  - an epic checked with --initiative whose row there does not carry the epic's title name
Left to decide, since each needs new content or a judgement:
  - a type:task issue whose title prefix has no task id, which its row in its epic's Work Breakdown supplies
  - a registered kind's type:* label on a title without that kind's tag, which is retitled or loses the label
  - each condition of a registered kind's body that no other kind carries, as its interface's faults
    reads it, prefixed with the kind's name
  - a body that follows another kind's template
  - a required section missing, an extra section, or text before the first section
  - prose in the Work Breakdown outside its table
  - an epic's task delivering more than three criteria, a candidate for splitting, and a criterion
    more than one task cites, which is imprecise and is split so each task covers at least one
    acceptance criterion
  - wording that narrates how the plan changed (moved to, was W06, renumbered, formerly,
    previously, no longer, discharged, superseded, subsumed, used to)
  - a Problem or Proposal that names an epic, task, or acceptance criterion of its own initiative
  - an initiative's acceptance criterion that may state several invariants (a colon or semicolon in
    its statement), that names an initiative, epic, task or issue, or that carries a count (a figure
    or a number word) that is not its own target
  - any other acceptance criterion that may state several invariants (a semicolon in its statement)
  - a Depends on cell holding anything but references, or, in an initiative, anything but epics
  - a populated Lane cell holding anything but a bare decimal index
  - a non-goal of more than one sentence, or one naming an initiative, epic, task or issue; a
    Non-Goals section in an epic or task, since non-goals belong to the initiative, or in a
    standalone issue or registered kind, whose Proposal states its boundary
  - a Work Breakdown column the template lacks, a Done cell that is neither empty nor a tick, or a row id of
    the wrong form
  - a Coverage cell that does not name the criteria the row delivers (AC2, AC5), complete or open,
    or cites one that does not exist, and a criterion no row delivers. An empty cell stands only on
    a complete row another row depends on, the further task that adopted its criteria
  - a Description cell over eight words or holding a semicolon, whose detail belongs in criteria
  - acceptance criteria partly labelled, or labels that repeat or descend (labels ascending with a
    gap stand), and references partly labelled or not numbered from R1 without a gap, whether the
    labels are bold or plain
  - a References section that links issues or pull requests on the same board
  - no theme:* label on an initiative, epic or registered kind, a title without "Name: Subtitle" (after the prefix,
    or whole for a standalone issue), or a title whose name is not two or three words or whose
    subtitle runs past ten
  - an issue several row ids link, which backs several tasks and so belongs under References
  - an unfilled {{...}} field or #E00 placeholder
  - an initiative Overview's Branch: label, plain, indented, bulleted or bold, on a line that does not
    read Branch: `i<its number>/<long-lived branch>` from its start, or one naming a long-lived branch
    another names; given a --project checkout of each repository holding an epic of the initiative, one
    naming a long-lived branch none of their config/branches declares, as sync.read_branches reads them;
    the check unchecked, naming each such repository without a readable checkout; and a checkout of
    another repository named and set aside
  - a Work Breakdown reference to an epic that cannot be linked: one of another initiative, one the
    initiative's table does not list, or any at all when an epic is checked without --initiative
  - an epic lacking a criterion its project requires, and required criteria that are unevaluable

With --fix, a diff of the body changes is printed. Exit status 1 when anything is left to decide.
"""
import argparse
import difflib
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import NamedTuple

from lane import read_lanes
from kinds import KINDS, interface, kind_of

ARTIFACTS = Path(__file__).resolve().parent.parent / 'artifacts'
BODY_ARTIFACTS = {
    'proposal': 'proposal-body.md',
    'initiative': 'initiative-issue-body.md',
    'epic': 'epic-issue-body.md',
    'task': 'task-body.md',
    'issue': 'standalone-body.md',
}
PREFIX = re.compile(r'^\[(I\d\d)((?:[: ][EW]\d\d)*)\]')
PROPOSAL = re.compile(r'^\[P\d\d\]')
LEVELS = {0: 'initiative', 1: 'epic', 2: 'task'}
MAX_CRITERIA = 3
MAX_DESCRIPTION = 8
TITLE_NAME = (2, 3)
MAX_SUBTITLE = 10
REFERENCE = re.compile(r'github\.com/[^)\s]*/(?:issues|pull)/\d+|#\d+\b|\bI\d\d(?:[: ]E\d\d(?:[: ]W\d\d)?)?\b|'
                       r'(?<![\w:])E\d\d(?:[: ]W\d\d)?\b|(?<![\w:])W\d\d\b')
COUNT = re.compile(r'\d[\d,.]*|\b(?:two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|dozen|twenty|'
                   r'thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand)(?:-\w+)?\b', re.I)
HISTORY = re.compile(r'\bmoved to\b|\(was [EW]?\d|\bwas W\d\d|\brenumbered\b|\bformerly\b|\bpreviously\b|'
                     r'\bno longer\b|\bdischarged\b|\bsuperseded\b|\bsubsumed\b|\bused to\b', re.I)
PLAN_ID = re.compile(r'(?<![\w:])E\d\d(?:[: ]W\d\d)?\b|(?<![\w:])W\d\d\b|\bAC\d+\b')
ROW_ID = {'initiative': re.compile(r'E\d\d'), 'epic': re.compile(r'W\d\d')}
TICK = '✓'
CHECKBOX = {'[ ]': '', '[x]': TICK, '[X]': TICK}
AC = re.compile(r'^- \[[ xX]\] \*\*AC(\d+)\.\*\*')
REF = re.compile(r'^- \*\*R(\d+)\.\*\*')
LEAD = re.compile(r'^(\s*)(- )?(\*\*[^*]+?[.:!?]\*\*)[ \t]+(\S.*)$')
LEAD_ALONE = re.compile(r'^(\s*)- \*\*[^*]+?[.:!?]\*\*$')
BULLET = re.compile(r'^(\s*)[-*] ')
SENTENCE = re.compile(r'(?<=[.!?])\s+(?=[A-Z\[`#])')
OUTCOMES = re.compile(r'→ (AC\d+(?:, AC\d+)*)')
COVERAGE = re.compile(r'AC\d+(?:, AC\d+)*')
TASK_RANGE = re.compile(r'W(\d\d)[–-]W(\d\d)')
LINK = re.compile(r'\[([^\]]*)\]\(([^)]*)\)')
FENCE = re.compile(r'^ {0,3}(?:```|~~~)')
EPIC_REF = re.compile(r'(?<![\w:])(?:I(\d\d):)?E(\d\d)(?::W\d\d)?(?![\w:])')
DEPENDENCY = {
    'epic': re.compile(r'W\d\d(?:[–-]W\d\d)?|E\d\d:W\d\d|I\d\d:E\d\d(?::W\d\d)?|#\d+'),
    'initiative': re.compile(r'E\d\d|I\d\d:E\d\d|#\d+'),
}


def split_sections(text: str) -> tuple[list[str], list[list]]:
    """Return the lines before the first H2, and [heading, lines] for each H2 section."""
    preamble, sections, fence = [], [], False
    for line in text.split('\n'):
        if FENCE.match(line):
            fence = not fence
        m = None if fence else re.match(r'^## (.+?)\s*$', line)
        if m:
            sections.append([m[1], []])
        elif sections:
            sections[-1][1].append(line)
        else:
            preamble.append(line)
    return preamble, sections


def prose(lines: list[str]) -> list[str]:
    """A section's lines outside fenced code, a fence opening and closing as split_sections reads it."""
    kept, fence = [], False
    for line in lines:
        if FENCE.match(line):
            fence = not fence
        elif not fence:
            kept.append(line)
    return kept


def join_sections(preamble: list[str], sections: list[list]) -> str:
    parts = ['\n'.join(preamble).strip('\n')] if '\n'.join(preamble).strip() else []
    for heading, lines in sections:
        content = '\n'.join(lines).strip('\n')
        parts.append(f'## {heading}\n\n{content}' if content else f'## {heading}')
    return '\n\n'.join(parts) + '\n'


def cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip('|').split('|')]


def row(values: list[str]) -> str:
    return '|' + '|'.join(f' {v} ' if v else ' ' for v in values) + '|'


def template_body(kind: str) -> str:
    """The template of the kind's body artifact, as artifact_template reads it."""
    return artifact_template(BODY_ARTIFACTS[kind])


def artifact_template(name: str) -> str:
    """Read exactly one Markdown fence from Fields / Template in the named artifact.

    Match the closing fence's character and length so embedded examples stay
    inside the template. Missing, ambiguous or unclosed templates are errors.
    """
    path = ARTIFACTS / name
    fields = template = False
    fence = None
    body = []
    found = []
    for line in path.read_text().splitlines(keepends=True):
        if fence:
            marker, capture = fence
            if re.fullmatch(r' {0,3}' + re.escape(marker[0]) + '{' + str(len(marker)) + r',}\s*', line):
                if capture:
                    found.append(''.join(body))
                fence = None
            elif capture:
                body.append(line)
            continue
        opening = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)\s*$', line)
        if opening:
            capture = fields and template and opening[2].strip() == 'markdown'
            fence = opening[1], capture
            body = []
            continue
        heading = re.match(r'^(#{1,6})\s+(.+?)\s*$', line)
        if heading:
            level, title = len(heading[1]), heading[2]
            if level <= 2:
                fields = level == 2 and title == 'Fields'
                template = False
            elif level == 3:
                template = fields and title == 'Template'
    if fence or len(found) != 1 or not found[0].strip():
        raise ValueError(f'{path}: expected one closed Markdown template under Fields / Template')
    return found[0]


class Template:
    """A template's sections, those it marks optional, and its Work Breakdown columns: the template of
    the kind's body artifact, or of the named artifact."""

    def __init__(self, kind: str = '', artifact: str = ''):
        _, sections = split_sections(artifact_template(artifact or BODY_ARTIFACTS[kind]))
        self.headings = [h for h, _ in sections]
        self.optional = {h for h, lines in sections if 'delete the section' in '\n'.join(lines).lower()}
        self.columns = next((cells(l) for h, lines in sections for l in lines
                             if h == 'Work Breakdown' and l.startswith('|')), None)


def work_table(body: str) -> tuple[list[str], list[str]]:
    """An issue body's Work Breakdown header and its data rows."""
    _, sections = split_sections(body.replace('\r\n', '\n'))
    lines = next((l for h, l in sections if h == 'Work Breakdown'), [])
    table = [l for l in lines if l.startswith('|')]
    return (cells(table[0]), table[2:]) if len(table) >= 2 else ([], [])


def epic_issues(body: str) -> dict[str, int]:
    """Map each epic number in an initiative's Work Breakdown to the issue its row id links."""
    header, rows = work_table(body)
    found = {}
    for line in rows:
        epic = re.fullmatch(r'\[E(\d\d)\]\([^)]*/issues/(\d+)\)', id_cell(header, cells(line)))
        if epic:
            found[epic[1]] = int(epic[2])
    return found


def overview_lines(body: str) -> list[str]:
    """The lines of the body's Overview outside fenced code."""
    _, sections = split_sections((body or '').replace('\r\n', '\n'))
    return prose(next((lines for heading, lines in sections if heading == 'Overview'), []))


def overview_values(body: str, field: str) -> list[str]:
    """The value each `<field>: `<value>`` line of the body's Overview names, in order, outside fenced code."""
    pattern = re.compile(rf'^{re.escape(field)}: `([^`\s]+)`\s*$')
    return [found[1] for line in overview_lines(body) if (found := pattern.match(line))]


# An initiative branch: i<initiative-number>/<long-lived branch>, as Initiative Branches in
# artifacts/delivery-branches.md names it.
INITIATIVE_BRANCH = re.compile(r'^i(\d\d)/(?!e\d\d$)([^/]+)$')
# A line opening with the label Branch:, capitalised as declared, plain, indented, bulleted or bold: one
# that does not read Branch: `<branch>` from its start declares nothing and is a fault.
BRANCH_FIELD = re.compile(r'^\s*(?:[-*+]\s+)?(?:\*\*|__)?Branch:')
DECLARED_BRANCH = re.compile(r'^Branch: `([^`\s]+)`\s*$')


def initiative_branches(initiative: dict) -> dict[str, str]:
    """Each long-lived branch the initiative declares an initiative branch for, mapped to that branch: every
    Branch: line of its Overview naming i<its number>/<long-lived>. A line of any other form declares nothing,
    and an initiative with none has no initiative branch."""
    number = PREFIX.match(initiative.get('title') or '')
    found = {}
    for value in overview_values(initiative.get('body') or '', 'Branch'):
        named = INITIATIVE_BRANCH.match(value)
        if number and named and f'I{named[1]}' == number[1]:
            found.setdefault(named[2], value)
    return found


def initiative_repositories(initiative: dict) -> set[str]:
    """The repositories, owner/name in lower case, holding an epic the Epic cell of an initiative's Work
    Breakdown row links, or the initiative's own while it links none: the repositories it changes."""
    header, rows = work_table(initiative.get('body') or '')
    found = {repo.lower() for line in rows
             for repo in re.findall(r'github\.com/([^/\s]+/[^/\s]+)/issues/\d+', id_cell(header, cells(line)))}
    return found or {(initiative.get('repository_url') or '').split('/repos/', 1)[-1].lower()} - {''}


def branch_faults(initiative: dict, lived: tuple[str, ...] | None = None) -> list[str]:
    """Each line of an initiative's Overview opening with the Branch: label, plain, indented, bulleted or
    bold, that declares no initiative branch, quoted as written; each long-lived branch two name; and,
    given the long-lived branches config/branches declares as lived, each branch named for one it does
    not declare, in the words deliver.py uses for an undeclared hot-fix target."""
    number = PREFIX.match(initiative.get('title') or '')
    own = number[1][1:] if number else 'NN'
    faults, seen = [], set()
    for line in overview_lines(initiative.get('body') or ''):
        if not BRANCH_FIELD.match(line):
            continue
        declared = DECLARED_BRANCH.match(line)
        if not declared:
            faults.append(f'{line!r} declares no initiative branch; '
                          f'it reads Branch: `i{own}/<long-lived branch>` at the start of a line')
            continue
        value = declared[1]
        named = INITIATIVE_BRANCH.match(value)
        if not named or named[1] != own:
            faults.append(f'Branch: `{value}` names no initiative branch; it is i{own}/<long-lived branch>')
        elif named[2] in seen:
            faults.append(f'Branch: `{value}` repeats {named[2]}; an initiative has one branch per long-lived branch')
        elif lived is not None and named[2] not in lived:
            faults.append(f'Branch: `{value}` names {named[2]}, '
                          'which is no long-lived branch config/branches declares')
        else:
            seen.add(named[2])
    return faults


def initiative_rows(body: str) -> list[str]:
    """The rows of an initiative's Work Breakdown table."""
    return work_table(body)[1]


def title_name(title: str) -> str:
    """The name a prefixed title gives its issue: the text between its [I07:E00] prefix or registered
    kind's tag and the first colon."""
    return untagged(PREFIX.sub('', title)).strip().split(': ', 1)[0].strip()


def untagged(title: str) -> str:
    """The title after the tag of the registered kind it opens with, or the whole title when it opens
    with none."""
    item = {'title': title}
    kind = kind_of(item)
    return title.removeprefix(f'[{interface(kind).tag(item)}]') if kind else title


def description(line: str, header: list[str]) -> str:
    """A row's Description phrase, without the criteria it cites."""
    return phrase(cell(header, cells(line), 'Description'))


def cell(header: list[str], r: list[str], column: str) -> str:
    """A table row's cell in the named column, empty where the table has none."""
    at = header.index(column) if column in header else None
    return r[at] if at is not None and at < len(r) else ''


def phrase(text: str) -> str:
    """A Description cell's phrase, without the criteria it cites."""
    return text.split(' →', 1)[0].strip()


def cited(text: str) -> list[int]:
    """The acceptance criteria a Coverage cell names."""
    return [int(n) for n in re.findall(r'\bAC(\d+)', text)]


def done_mark(value: str) -> str | None:
    """The Done cell as the table writes it: empty, or a tick. None when the cell is something else."""
    if value in ('', TICK):
        return value
    return CHECKBOX.get(value)


def id_cell(header: list[str], r: list[str]) -> str:
    """A row's id cell: the Task column, or the Epic column where the table has no Task."""
    name = 'Task' if 'Task' in header else 'Epic' if 'Epic' in header else ''
    return cell(header, r, name) if name else (r[0] if r else '')


def row_id(text: str) -> str:
    """The id a cell names: the text of its first link, or the cell itself where it has none."""
    found = LINK.search(text)
    return found[1] if found else text.strip()


def hrefs(ident: str) -> list[str]:
    """The targets an id cell links."""
    return [found[2] for found in LINK.finditer(ident)]


def reservation(ident: str) -> str | None:
    """The planning folder the id links, which holds the work. A file in a record is not one."""
    return next((href for href in hrefs(ident)
                 if '/artifacts/planning/' in href and not href.endswith('.md')), None)


def id_form(text: str) -> str:
    """The id a cell names once its links are read, where every link names that same id."""
    bare = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', text)
    parts = [p.strip() for p in bare.split(',') if p.strip()]
    return parts[0] if parts and all(p == parts[0] for p in parts) else bare


def depended_on(header: list[str], rows: list[list[str]]) -> set[str]:
    """The row ids of this table that another row's Depends on names, singly or within a range."""
    named: set[str] = set()
    for r in rows:
        for item in cell(header, r, 'Depends on').split(','):
            text = LINK.sub(r'\1', item).strip()
            if span := TASK_RANGE.fullmatch(text):
                named |= {f'W{n:02d}' for n in range(int(span[1]), int(span[2]) + 1)}
            elif re.fullmatch(r'W\d\d', text):
                named.add(text)
    return named


def colon_refs(text: str) -> str:
    text = re.sub(r'\bI(\d\d) E(\d\d)(?: W(\d\d))?\b',
                  lambda m: f'I{m[1]}:E{m[2]}' + (f':W{m[3]}' if m[3] else ''), text)
    return re.sub(r'\bE(\d\d) W(\d\d)\b', r'E\1:W\2', text)


# The tooling branch's remote head, where config/ holds every project's declarations: its long-lived
# branches and the criteria it requires of its epics.
TOOLING_BRANCH = 'origin/workspace'
DECLARATION = 'config/required-criteria.json'
DECLARED_FIELDS = ('branch', 'paths', 'criterion', 'phrase', 'row')


class Required(NamedTuple):
    """The criteria a project requires of its epics and the source they were read from.

    unevaluable names the fault when the declaration cannot be read, and then criteria is empty."""
    criteria: tuple[dict, ...]
    source: str
    unevaluable: str = ''


def git(project: str, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run(['git', '-C', project, *args], capture_output=True, text=True)


def filled(value, field: str) -> bool:
    """A declared field holds a non-empty string, and paths a non-empty list of them."""
    if field == 'paths':
        return isinstance(value, list) and bool(value) and all(filled(v, 'path') for v in value)
    return isinstance(value, str) and bool(value.strip())


def names(paths: list[str], changed: str) -> bool:
    """A changed file is one of the declared paths, or lies under one."""
    return any(changed == p.strip('/') or changed.startswith(p.strip('/') + '/') for p in paths)


def refs(numbers: list[int]) -> str:
    return ', '.join(f'#{n}' for n in numbers)


def required_criteria(project: str) -> Required:
    """The required criteria config/required-criteria.json declares at the commit TOOLING_BRANCH resolves to.

    The checkout locates the repository and nothing more: its working files, and which of the
    repository's worktrees it is, do not choose the criteria. The source names the declaration path,
    the resolved commit and the repository's shared git directory, which every worktree of it
    resolves to. A missing or empty declaration at that commit, or an empty array, requires no
    criterion. A tooling branch that resolves to no commit, unreadable JSON, a value other than an
    array, or an entry lacking a field leaves the criteria unevaluable."""
    resolved = git(project, 'rev-parse', '--verify', '--quiet', '--end-of-options', f'{TOOLING_BRANCH}^{{commit}}')
    if resolved.returncode != 0:
        source = f'{DECLARATION} at {TOOLING_BRANCH} in {project}'
        return Required((), source, f'{TOOLING_BRANCH} resolves to no commit in {project}')
    commit = resolved.stdout.strip()
    repository = git(project, 'rev-parse', '--path-format=absolute', '--git-common-dir').stdout.strip()
    source = f'{DECLARATION} at {commit} in {repository}'
    stated = git(project, 'cat-file', 'blob', f'{commit}:{DECLARATION}')
    if stated.returncode != 0 or not stated.stdout.strip():
        return Required((), source)
    try:
        entries = json.loads(stated.stdout)
    except json.JSONDecodeError:
        return Required((), source, f'{source} is not JSON')
    if not isinstance(entries, list):
        return Required((), source, f'{source} is not an array')
    for entry in entries:
        missing = [f for f in DECLARED_FIELDS if not isinstance(entry, dict) or not filled(entry.get(f), f)]
        if missing:
            return Required((), source, f'an entry in {source} lacks {", ".join(missing)}')
    return Required(tuple(entries), source)


class Review:
    def __init__(self, issue: dict, initiative: dict | None = None, epics: list[dict] | None = None,
                 prs: list[dict] | None = None, required: Required | None = None,
                 files: dict[int, list[str]] | None = None, branches: list | None = None):
        self.issue = issue
        self.initiative = initiative
        self.epics = {e['number']: title_name(e['title']) for e in epics or []}
        self.prs = prs or []
        self.required = required
        # For each --project checkout, the long-lived branches its config/branches declares, as
        # sync.read_branches reads them, and the repository its origin names; empty without --project.
        self.branches = branches or []
        self.files = files or {}
        self.fixed: list[str] = []
        self.apply: list[str] = []
        self.decide: list[str] = []

    def run(self) -> str | None:
        title = self.issue['title']
        if 'type:proposal' in self.labels():
            rest = PROPOSAL.sub('', title)
            if rest.strip() == title:
                self.decide.append('title has no [P00] prefix')
            return self.run_standalone_kind('proposal', rest)
        kind = kind_of(self.issue)
        if kind:
            fixed = self.run_standalone_kind(kind, untagged(title))
            self.decide.extend(f'{kind}: {fault}' for fault in interface(kind).faults(self.issue))
            return fixed
        m = PREFIX.match(title)
        if not m:
            self.kind, self.number = 'issue', None
            name, colon, subtitle = title.partition(': ')
            if colon:
                self.check_title_shape(name, subtitle)
            else:
                self.decide.append('title has no "Name: Subtitle"')
            registered = {f'type:{k}': k for k in KINDS}
            typed = [l for l in self.labels() if l.startswith('type:') and l not in registered]
            if typed:
                self.apply.append('labels: ' + ', '.join(f'remove {l}' for l in typed))
            for label in self.labels():
                if label in registered:
                    self.decide.append(f'{label} on a title without the {registered[label]} tag: retitle it as a '
                                       f'{registered[label]}, or remove the label')
            return self.check_body()
        parts = re.findall(r'[EW]\d\d', m[2])
        self.number = m[1][1:]
        self.kind = LEVELS.get(len(parts))
        if self.kind is None:
            self.decide.append(f'title prefix has too many levels: {m[0]}')
            return None
        if self.kind != 'task' and 'type:task' in self.labels():
            self.kind = 'task'
            self.decide.append(f'title prefix {m[0]} has no task id; a task is titled '
                               '[I07:E00:W01] Name: Subtitle, from its row in its epic')
        self.check_title(m, parts)
        self.check_labels()
        return self.check_body()

    def run_standalone_kind(self, kind: str, rest: str) -> str:
        """Check a kind that belongs to no initiative, whose title after its own prefix is rest."""
        self.kind, self.number = kind, None
        rest = rest.strip()
        if ': ' not in rest:
            self.decide.append('title has no "Name: Subtitle"')
        else:
            name, _, subtitle = rest.partition(': ')
            self.check_title_shape(name, subtitle)
        self.check_labels()
        return self.check_body()

    def check_title(self, m: re.Match, parts: list[str]) -> None:
        title = self.issue['title']
        if ' ' in m[2]:
            fixed = '[' + ':'.join([m[1], *parts]) + ']' + title[m.end():]
            self.apply.append(f'title: {fixed}')
        name = title_name(title)
        if ': ' not in title[m.end():]:
            self.decide.append('title has no "Name: Subtitle" after the prefix')
        else:
            self.check_title_shape(name, PREFIX.sub('', title).partition(': ')[2])
        if self.kind == 'epic' and self.initiative:
            header, rows = work_table(self.initiative['body'] or '')
            for line in rows:
                epic = re.fullmatch(r'\[(E\d\d)\]\([^)]*/issues/(\d+)\)', id_cell(header, cells(line)))
                if epic and int(epic[2]) == self.issue.get('number') and description(line, header) != name:
                    self.apply.append(f"initiative row {epic[1]}: Description {name}, the epic's title name")

    def check_title_shape(self, name: str, subtitle: str) -> None:
        """A title's name is two or three words, and its subtitle a succinct summary."""
        if not TITLE_NAME[0] <= len(name.split()) <= TITLE_NAME[1]:
            self.decide.append(f'title name runs to {len(name.split())} words; a name is '
                               f'{TITLE_NAME[0]} or {TITLE_NAME[1]}')
        if len(subtitle.split()) > MAX_SUBTITLE:
            self.decide.append(f'title subtitle runs to {len(subtitle.split())} words; it is a succinct summary '
                               f'of at most {MAX_SUBTITLE}')

    def labels(self) -> list[str]:
        return [l['name'] if isinstance(l, dict) else l for l in self.issue.get('labels', [])]

    def check_labels(self) -> None:
        labels = self.labels()
        named = interface(self.kind).labels(self.issue) if self.kind in KINDS else []
        wanted = [f'type:{self.kind}'] + named
        themes = [l for l in labels if l.startswith('theme:')]
        wrong = [l for l in labels if l.startswith('type:') and l not in wanted]
        if self.kind == 'proposal':
            wrong += themes
        scopes = {n.partition(':')[0] + ':' for n in named}
        wrong += [l for l in labels if l.partition(':')[0] + ':' in scopes and l not in wanted]
        missing = [l for l in wanted if l not in labels]
        if wrong or missing:
            self.apply.append('labels: ' + ', '.join([f'remove {l}' for l in wrong] +
                                                      [f'add {l}' for l in missing]))
        if (self.kind in ('initiative', 'epic') or self.kind in KINDS) and not themes:
            self.decide.append('no theme:* label')

    def check_body(self) -> str:
        body = (self.issue.get('body') or '').replace('\r\n', '\n')
        preamble, sections = split_sections(body)
        standalone = self.kind == 'issue' or self.kind in KINDS
        template = Template('issue' if standalone else self.kind)
        names = [h for h, _ in sections]
        own = sum(h in template.headings for h in names)
        for other in LEVELS.values() if not standalone else ():
            if other != self.kind and sum(h in Template(other).headings for h in names) > own:
                self.decide.append(f'body follows the {other} template, not the {self.kind} one')
                return body

        if '\n'.join(preamble).strip():
            self.decide.append('text before the first section')
        for h in template.headings:
            if h not in names and h not in template.optional:
                self.decide.append(f'required section missing: {h}')
        for h in names:
            if h == 'Non-Goals' and standalone:
                self.decide.append(f'Non-Goals: a {"standalone issue" if self.kind == "issue" else self.kind} '
                                   'states its boundary in the Proposal')
            elif h == 'Non-Goals' and self.kind not in ('initiative', 'proposal'):
                self.decide.append('Non-Goals belong to the initiative: lift any that bound it into the '
                                   "initiative's Non-Goals, then remove the section")
            elif h not in template.headings:
                self.decide.append(f'extra section: {h}')

        sections = self.reorder(sections, template)
        for section in sections:
            h = section[0]
            if h == 'Work Breakdown' and template.columns:
                self.check_prose(section[1])
                section[1] = self.fix_table(section[1], template.columns)
                if self.kind == 'epic':
                    _, problems = read_lanes('\n'.join(section[1]))
                    self.decide.extend(problems)
                section[1] = self.fix_names(self.fix_references(section[1]))
                self.check_dependencies(section[1])
                self.check_shared(section[1])
            elif h in ('Problem', 'Proposal'):
                section[1] = self.fix_leads(section[1], h)
            elif h == 'Non-Goals':
                section[1] = self.fix_bullets(section[1], h)
                self.check_non_goals(section[1])
            elif h == 'Acceptance Criteria':
                section[1] = self.fix_list(section[1], 'AC', checkbox=True)
                if self.kind in ('initiative', 'proposal'):
                    self.check_initiative_criteria(section[1])
                else:
                    self.check_criteria(section[1])
            elif h == 'References':
                section[1] = self.fix_list(section[1], 'R', checkbox=False)
                self.check_references(section[1])

        self.check_outcomes(sections)
        if self.kind == 'initiative':
            lived = None
            if self.branches and overview_values(self.issue.get('body') or '', 'Branch'):
                lived = self.declared_names()
            self.decide.extend(branch_faults(self.issue, lived))
        if self.kind == 'epic':
            self.check_required({h: lines for h, lines in sections}.get('Acceptance Criteria', []))
        self.check_history(sections)
        self.check_plan_ids(sections)
        fixed = join_sections(preamble, sections) if self.fixed else body
        if '{{' in fixed:
            self.decide.append('unfilled {{…}} field')
        if re.search(r'#E\d\d\b', fixed):
            self.decide.append('unreplaced #Exx placeholder')
        return fixed

    def declared_names(self) -> tuple[str, ...] | None:
        """The long-lived branches the --project checkouts declare between them, one checkout for each
        repository holding an epic of the initiative, or None, with why, while any such repository has no
        readable checkout: a Branch: line applies only where the initiative's epics change its long-lived
        branch, so a name is checked only against every repository it could apply in. A checkout of
        another repository is named and set aside."""
        changed = initiative_repositories(self.issue)
        supplied = {}
        for branches, checkout in self.branches:
            if checkout.lower() in changed:
                supplied[checkout.lower()] = branches
            else:
                self.decide.append(f'initiative branches: --project is a checkout of '
                                   f'{checkout or "no GitHub repository"}, which holds no epic of the initiative')
        missing = sorted(changed - set(supplied))
        unread = [f'{branches.source} {branches.problem}' for branches in supplied.values() if branches.problem]
        if missing or unread:
            why = [f"no --project checkout of {', '.join(missing)}"] if missing else []
            self.decide.append(f"initiative branches unchecked: {'; '.join(why + unread)}")
            return None
        return tuple(sorted({name for branches in supplied.values() for name in branches.names}))

    def check_initiative_criteria(self, lines: list[str]) -> None:
        """An initiative's criteria are SMART, local, one invariant each, and carry no stale counts."""
        for line in lines:
            criterion = AC.match(line)
            if not criterion:
                continue
            text = line[criterion.end():]
            statement = re.split(r',? (?:when|by|once) ', text, maxsplit=1)[0]
            if ';' in statement or ': ' in statement:
                self.decide.append(f'AC{criterion[1]} may state several invariants; state one per criterion')
            figures = COUNT.findall(re.sub(r'\b(?:AC|R|E|W|I)\d+\b|\bv\d+(?:\.\d+)*\b|#\d+\b', '', LINK.sub(r'\1', text)))
            if figures:
                self.decide.append(f'AC{criterion[1]} carries a count ({", ".join(figures)}); counts go stale, so an '
                                   "initiative's criterion measures against a named baseline or check, unless the "
                                   'figure is its own target')
            named = sorted(set(REFERENCE.findall(text)))
            if named:
                self.decide.append(f'AC{criterion[1]} names {", ".join(named)}; an initiative\'s criterion names no '
                                   'initiative, epic, task or issue, and is local to this initiative')

    def check_references(self, lines: list[str]) -> None:
        """The References section does not link issues or pull requests on the same board."""
        if self.kind not in ('initiative', 'epic', 'task') or not self.number:
            return
        same_nums: set[str] = set()
        if self.issue.get('number'):
            same_nums.add(str(self.issue['number']))
        if self.initiative:
            if self.initiative.get('number'):
                same_nums.add(str(self.initiative['number']))
            same_nums.update(str(n) for n in epic_issues(self.initiative.get('body') or '').values())
        elif self.kind == 'initiative':
            same_nums.update(str(n) for n in epic_issues(self.issue.get('body') or '').values())
        same_nums.update(str(n) for n in self.epics)

        own_ref = re.compile(rf'\bI{self.number}(?:[: ]E\d\d(?:[: ]W\d\d)?)?\b|'
                             r'(?<![\w:])E\d\d(?:[: ]W\d\d)?\b|(?<![\w:])W\d\d\b')
        issue_or_pr = re.compile(r'github\.com/[^)\s]*/(?:issues|pull)/(\d+)|#(\d+)\b')
        repository = (self.issue.get('repository_url') or '').split('/repos/', 1)
        home = repository[1] if len(repository) == 2 else ''

        found: list[str] = []
        for line in lines:
            if not line.startswith('- '):
                continue
            text_without_urls = LINK.sub(r'\1', line)
            for m in own_ref.finditer(text_without_urls):
                found.append(m.group(0))
            for m in LINK.finditer(line):
                url = m.group(2)
                pr_m = re.search(r'github\.com/([^)\s]+/[^)\s]+)/pull/(\d+)', url)
                if pr_m and pr_m.group(1) == home:
                    found.append(f'#{pr_m.group(2)}')
                iss_m = re.search(r'github\.com/[^)\s]*/issues/(\d+)', url)
                if iss_m and iss_m.group(1) in same_nums:
                    found.append(f'#{iss_m.group(1)}')
            for m in issue_or_pr.finditer(text_without_urls):
                num = m.group(1) or m.group(2)
                if num in same_nums:
                    found.append(f'#{num}')

        if found:
            names = ', '.join(dict.fromkeys(found))
            self.decide.append(f'References: names {names}; the References section does not link issues or '
                               'pull requests on the same board')

    def check_plan_ids(self, sections: list[list]) -> None:
        """A Problem or Proposal names no epic, task, or acceptance criterion of its own initiative."""
        own = re.compile(rf'\bI{self.number}[: ]E\d\d(?:[: ]W\d\d)?\b') if self.number else None
        for heading, lines in sections:
            if heading not in ('Problem', 'Proposal'):
                continue
            found: list[str] = []
            for line in lines:
                text = LINK.sub(r'\1', line)
                found += PLAN_ID.findall(text)
                if own:
                    found += own.findall(text)
            if found:
                names = ', '.join(dict.fromkeys(found))
                self.decide.append(f'{heading}: names {names}; a Problem or Proposal names no epic, task, or '
                                   'acceptance criterion of its own initiative')

    def check_history(self, sections: list[list]) -> None:
        """A body states the plan as it is: report wording that narrates how it changed."""
        for heading, lines in sections:
            for line in lines:
                text = LINK.sub(r'\1', line)
                hit = HISTORY.search(text)
                if hit:
                    start = max(0, hit.start() - 40)
                    self.decide.append(f'{heading}: change narrative "{text[start:hit.end() + 30].strip()}"; '
                                       'state the plan as it is')

    def check_criteria(self, lines: list[str]) -> None:
        """Each acceptance criterion states one invariant."""
        for line in lines:
            criterion = AC.match(line)
            if criterion and ';' in LINK.sub(r'\1', line[criterion.end():]):
                self.decide.append(f'AC{criterion[1]} may state several invariants; state one per criterion')

    def check_outcomes(self, sections: list[list]) -> None:
        by_name = {h: lines for h, lines in sections}
        table = [l for l in by_name.get('Work Breakdown', []) if l.startswith('|')]
        if len(table) < 3 or 'Coverage' not in cells(table[0]):
            return
        header = cells(table[0])
        described = header.index('Description') if 'Description' in header else None
        covered = header.index('Coverage')
        wanted = {int(m[1]) for l in by_name.get('Acceptance Criteria', []) if (m := AC.match(l))}
        delivered: set[int] = set()
        cited: list[tuple[str, set[int]]] = []
        adopted = depended_on(header, [cells(line) for line in table[2:]])
        for line in table[2:]:
            r = cells(line)
            name = row_id(id_cell(header, r))
            if described is not None:
                phrase = LINK.sub(r'\1', r[described] if described < len(r) else '').strip()
                if len(phrase.split()) > MAX_DESCRIPTION or ';' in phrase:
                    self.decide.append(f'{name}: Description runs to {len(phrase.split())} words; shorten it to a '
                                       f'phrase of at most {MAX_DESCRIPTION}, and state its detail as criteria of '
                                       'one invariant each')
            listed = (r[covered] if covered < len(r) else '').strip()
            done_at = header.index('Done') if 'Done' in header else None
            done = r[done_at].strip() if done_at is not None and done_at < len(r) else ''
            if listed == '' and done == TICK and name in adopted:
                continue
            if not COVERAGE.fullmatch(listed):
                self.decide.append(f'{name}: Coverage does not name the criteria it delivers')
                continue
            numbers = {int(n) for n in re.findall(r'\bAC(\d+)', listed)}
            for n in sorted(numbers - wanted):
                self.decide.append(f'{name}: Coverage cites AC{n}, which is not a criterion')
            delivered |= numbers
            cited.append((name, numbers))
        if self.kind == 'epic':
            rows_citing = {n: [name for name, c in cited if n in c] for n in delivered}
            for n in sorted(rows_citing):
                if len(rows_citing[n]) > 1:
                    self.decide.append(f'AC{n} is cited by {", ".join(rows_citing[n])}; split it into the '
                                       'invariant each task makes true, so each task covers at least one acceptance criterion')
            for name, numbers in cited:
                if len(numbers) > MAX_CRITERIA:
                    self.decide.append(f'{name}: delivers {len(numbers)} criteria; split it into '
                                       'tasks one pull request each can deliver')
        for n in sorted(wanted - delivered):
            self.decide.append(f'AC{n} is delivered by no Work Breakdown row')

    def check_required(self, criteria: list[str]) -> None:
        """An epic whose pull requests change a required criterion's paths on its branch carries it.

        Unevaluable required criteria are reported, and then no criterion is reported as lacking. The
        reach is measured from the pull requests naming this epic; without them nothing is lacking. A
        pull request reaching the branch whose changed files are unknown leaves the criterion
        unevaluable while no other is known to change a declared path."""
        if self.required is None:
            return
        if self.required.unevaluable:
            self.decide.append(f'required criteria unevaluable: {self.required.unevaluable}')
            return
        found = PREFIX.match(self.issue['title'])
        parts = re.findall(r'[EW]\d\d', found[2]) if found else []
        if not found or len(parts) != 1:
            return
        prefix = f'[{found[1]}:{parts[0]}]'
        reached: dict[str, list[int]] = {}
        for pr in self.prs:
            if not (pr.get('title') or '').startswith(prefix):
                continue
            ref = (pr.get('base') or {}).get('ref') or ''
            base = re.fullmatch(r'i\d\d/(?:e\d\d/)?(.+)', ref)
            reached.setdefault(base[1] if base else ref, []).append(pr['number'])
        text = '\n'.join(criteria).casefold()
        for entry in self.required.criteria:
            if entry['phrase'].casefold() in text:
                continue
            numbers = reached.get(entry['branch'], [])
            changing = [n for n in numbers if any(names(entry['paths'], f) for f in self.files.get(n, ()))]
            unknown = [n for n in numbers if n not in self.files]
            if changing:
                self.decide.append(f'{refs(changing)} change {", ".join(entry["paths"])} on {entry["branch"]} and '
                                   f'no criterion carries "{entry["phrase"]}"; add "{entry["criterion"]}" '
                                   f'with the task row "{entry["row"]}"')
            elif unknown:
                self.decide.append(f'required criteria unevaluable: no changed files for {refs(unknown)}, '
                                   f'reaching {entry["branch"]}')

    def reorder(self, sections: list[list], template: Template) -> list[list]:
        groups: list[list[list]] = []
        for section in sections:
            if section[0] in template.headings or not groups:
                groups.append([section])
            else:
                groups[-1].append(section)

        def rank(group: list[list]) -> int:
            h = group[0][0]
            return template.headings.index(h) if h in template.headings else -1

        ordered = sorted(groups, key=rank)
        if ordered != groups:
            self.fixed.append('sections put in template order')
        return [s for g in ordered for s in g]

    def fix_table(self, lines: list[str], columns: list[str]) -> list[str]:
        """Rewrite the table, or leave it whole and report no table fix when a finding stops it."""
        mark = len(self.fixed)
        out = self.rewrite_table(lines, columns)
        if out is lines:
            del self.fixed[mark:]
        return out

    def rewrite_table(self, lines: list[str], columns: list[str]) -> list[str]:
        start = next((i for i, l in enumerate(lines) if l.startswith('|')), None)
        if start is None:
            self.decide.append('Work Breakdown has no table')
            return lines
        end = start
        while end < len(lines) and lines[end].startswith('|'):
            end += 1
        header, rows = cells(lines[start]), [cells(l) for l in lines[start + 2:end]]
        unknown = [c for c in header if c not in columns]
        if unknown:
            self.decide.append(f'Work Breakdown column not in the template: {", ".join(unknown)}')
            return lines
        if 'Task' in header:
            for r in rows:
                ident = id_cell(header, r)
                found = LINK.findall(ident)
                if len({text for text, _ in found}) > 1:
                    self.decide.append(
                        f'{row_id(ident)}: every link on a task row names that row; resolve the others')
                if len({href for _, href in found}) < len(found):
                    self.decide.append(
                        f'{row_id(ident)}: a task row links each delivery once; resolve the repeated links')
        if 'Done' in header:
            at = header.index('Done')
            for r in rows:
                value = r[at] if at < len(r) else ''
                if done_mark(value) is None:
                    self.decide.append(f'{row_id(id_cell(header, r))}: Done holds more than a tick: {value}')
                    return lines

        width = len(header)
        for r in rows:
            if len(r) > width:
                self.decide.append(f'Work Breakdown row wider than its header: {row_id(id_cell(header, r))}')
                return lines
        padded = [r + [''] * (width - len(r)) for r in rows]
        if padded != rows:
            self.fixed.append('Work Breakdown rows padded to the header width')
        if header != columns:
            missing = [c for c in columns if c not in header]
            if missing:
                self.fixed.append('Work Breakdown columns added: ' + ', '.join(missing))
            if [c for c in columns if c in header] != header:
                self.fixed.append('Work Breakdown columns put in template order')
            padded = [[r[header.index(c)] if c in header else '' for c in columns] for r in padded]
        if 'Done' in columns:
            at = columns.index('Done')
            ticks = cleared = False
            for r in padded:
                mark = done_mark(r[at])
                if mark is None or mark == r[at]:
                    continue
                r[at] = mark
                ticks = ticks or mark == TICK
                cleared = cleared or mark == ''
            if ticks:
                self.fixed.append('Done set to a tick')
            if cleared:
                self.fixed.append('Done cleared')
        if 'Coverage' in columns and 'Description' in columns:
            desc_at = columns.index('Description')
            covered = columns.index('Coverage')
            for r in padded:
                text = r[desc_at] if desc_at < len(r) else ''
                found = OUTCOMES.search(text)
                if found and r[covered] and r[covered] != found[1]:
                    self.decide.append(f'{row_id(id_cell(columns, r))}: Description and Coverage '
                                       'name different criteria')
                    return lines
            moved = False
            for r in padded:
                text = r[desc_at] if desc_at < len(r) else ''
                found = OUTCOMES.search(text)
                if not found:
                    continue
                r[covered] = found[1]
                phrase = text[:found.start()].strip()
                rest = text[found.end():].strip()
                r[desc_at] = f'{phrase} {rest}'.strip() if rest else phrase
                moved = True
            if moved:
                self.fixed.append('Coverage filled from the Description')
        pattern = ROW_ID[self.kind]
        for r in padded:
            ident = id_cell(columns, r)
            if not pattern.fullmatch(id_form(ident)):
                self.decide.append(f'Work Breakdown row id not of the form {pattern.pattern}: {row_id(ident)}')
        table = [row(columns), row(['---'] * len(columns))] + [row(r) for r in padded]
        if header == columns and padded == rows:
            return lines
        return lines[:start] + table + lines[end:]

    def check_prose(self, lines: list[str]) -> None:
        """The Work Breakdown holds its table and nothing else."""
        other = [l.strip()[:60] for l in lines if l.strip() and not l.startswith('|')]
        if other:
            self.decide.append('Work Breakdown holds prose outside its table: ' + ' / '.join(other))

    def check_dependencies(self, lines: list[str]) -> None:
        table = [l for l in lines if l.startswith('|')]
        if len(table) < 3 or 'Depends on' not in cells(table[0]):
            return
        header = cells(table[0])
        at = header.index('Depends on')
        for line in table[2:]:
            r = cells(line)
            items = [LINK.sub(r'\1', x).strip() for x in (r[at] if at < len(r) else '').split(',')]
            prose = [x for x in items if x and not DEPENDENCY[self.kind].fullmatch(x)]
            if prose:
                what = 'epics' if self.kind == 'initiative' else 'references'
                self.decide.append(f'{row_id(id_cell(header, r))}: Depends on holds more than '
                                   f'{what}: {", ".join(prose)}')

    def fix_names(self, lines: list[str]) -> list[str]:
        """Give each initiative row whose epic was given the Description its epic's title names."""
        if self.kind != 'initiative' or not self.epics:
            return lines
        out, named = list(lines), []
        table = [i for i, l in enumerate(lines) if l.startswith('|')]
        if len(table) < 3:
            return lines
        header = cells(lines[table[0]])
        id_at = header.index('Epic') if 'Epic' in header else 0
        desc_at = header.index('Description') if 'Description' in header else 1
        for i in table[2:]:
            r = cells(lines[i])
            epic = re.fullmatch(r'\[(E\d\d)\]\([^)]*/issues/(\d+)\)', r[id_at] if id_at < len(r) else '')
            name = self.epics.get(int(epic[2])) if epic else None
            if name is None or description(lines[i], header) == name:
                continue
            while len(r) <= desc_at:
                r.append('')
            r[desc_at] = name
            out[i] = row(r)
            named.append(epic[1])
        if named:
            self.fixed.append("Description set to the epic's title name: " + ', '.join(named))
        return out

    def check_shared(self, lines: list[str]) -> None:
        """An issue several row ids link backs several tasks, so it is a reference, not a task's own."""
        table = [l for l in lines if l.startswith('|')]
        if len(table) < 3:
            return
        header = cells(table[0])
        linked: dict[str, list[str]] = {}
        for line in table[2:]:
            m = re.fullmatch(r'\[([EW]\d\d)\]\([^)]*/issues/(\d+)\)', id_cell(header, cells(line)))
            if m:
                linked.setdefault(m[2], []).append(m[1])
        for issue, rows in linked.items():
            if len(rows) > 1:
                self.decide.append(f'{", ".join(rows)} all link #{issue}: an issue backing several tasks is a '
                                   'reference, cited under References with the ids unlinked')

    def fix_references(self, lines: list[str]) -> list[str]:
        """Give table references colons, and link each epic reference to its issue."""
        if self.kind == 'initiative':
            issues = epic_issues('\n'.join(['## Work Breakdown', *lines]))
        else:
            issues = epic_issues(self.initiative['body'] or '') if self.initiative else None
        base = self.issue.get('html_url', '').rsplit('/issues/', 1)[0]
        colons, linked, unlinked = False, [], []

        def link(m: re.Match) -> str:
            same = m[1] is None or m[1] == self.number
            if not same or issues is None or m[2] not in issues:
                unlinked.append(m[0])
                return m[0]
            linked.append(m[0])
            return f'[{m[0]}]({base}/issues/{issues[m[2]]})'

        out = list(lines)
        rows = [i for i, l in enumerate(lines) if l.startswith('|')][2:]
        for i in rows:
            parts = re.split(r'(\[[^\]]*\]\([^)]*\))', lines[i])
            for j, part in enumerate(parts):
                converted = colon_refs(part) if not LINK.fullmatch(part) else \
                    LINK.sub(lambda m: f'[{colon_refs(m[1])}]({m[2]})', part)
                colons |= converted != part
                parts[j] = converted if LINK.fullmatch(part) else EPIC_REF.sub(link, converted)
            out[i] = ''.join(parts)
        if colons:
            self.fixed.append('Work Breakdown references given colons')
        if linked:
            self.fixed.append('Work Breakdown epic references linked: ' + ', '.join(dict.fromkeys(linked)))
        if unlinked:
            why = 'give --initiative to link them' if issues is None else \
                'another initiative, or not in the initiative table'
            self.decide.append(f'Work Breakdown epic references unlinked ({why}): ' +
                               ', '.join(dict.fromkeys(unlinked)))
        return out

    def fix_leads(self, lines: list[str], heading: str) -> list[str]:
        """Put the body of each item that opens with a bold statement on the line after it, except
        a bulleted item's line introducing its sub-bullets, which stays on the bold statement's."""
        out, fence, split, joined = [], False, 0, 0
        for i, line in enumerate(lines):
            if line.lstrip().startswith('```'):
                fence = not fence
            m = None if fence else LEAD.match(line)
            alone = None if fence or not i else LEAD_ALONE.match(lines[i - 1])
            if m and not (m.group(2) and self.opens_sub_bullets(lines, i, m.group(1))):
                indent, bullet, lead, rest = m.groups()
                out += [f'{indent}{bullet or ""}{lead}', f'{indent}{"  " if bullet else ""}{rest}']
                split += 1
            elif (alone and line.startswith(f'{alone.group(1)}  ') and not BULLET.match(line)
                  and self.opens_sub_bullets(lines, i, alone.group(1))):
                out[-1] += f' {line.strip()}'
                joined += 1
            else:
                out.append(line)
        if split:
            self.fixed.append(f'{heading}: {split} bold leads given their body on the next line')
        if joined:
            self.fixed.append(f'{heading}: {joined} bold leads given back the line introducing their sub-bullets')
        return out

    @staticmethod
    def opens_sub_bullets(lines: list[str], i: int, indent: str) -> bool:
        """Whether the line after lines[i] is a bullet nested deeper than indent."""
        m = BULLET.match(lines[i + 1]) if i + 1 < len(lines) else None
        return bool(m) and len(m.group(1)) > len(indent)

    def fix_bullets(self, lines: list[str], heading: str) -> list[str]:
        """Make a prose section a bulleted list, one sentence per bullet."""
        prose = ' '.join(l.strip() for l in lines if l.strip() and not l.startswith('- '))
        if not prose:
            return lines
        bullets = [l for l in lines if l.startswith('- ')]
        bullets += [f'- {s}' for s in SENTENCE.split(prose)]
        self.fixed.append(f'{heading} made a bulleted list, one sentence per bullet')
        return bullets

    def check_non_goals(self, lines: list[str]) -> None:
        """Each non-goal is one sentence and names no initiative, epic, task or issue."""
        for line in lines:
            if not line.startswith('- '):
                continue
            text = LINK.sub(r'\1', line[2:])
            words = ' '.join(text.split()[:6])
            if len(SENTENCE.split(text.strip())) > 1:
                self.decide.append(f'Non-Goals: not one sentence: "{words}…"')
            named = sorted(set(REFERENCE.findall(line)))
            if named:
                self.decide.append(f'Non-Goals: names {", ".join(named)}; a non-goal names no initiative, epic, '
                                   f'task or issue: "{words}…"')

    def fix_list(self, lines: list[str], tag: str, checkbox: bool) -> list[str]:
        """Checkbox and label a list's items; tag is AC or R."""
        items = [i for i, l in enumerate(lines) if l.startswith('- ')]
        if not items:
            return lines
        lines = list(lines)
        if checkbox:
            plain = [i for i in items if not re.match(r'^- \[[ xX]\] ', lines[i])]
            for i in plain:
                lines[i] = '- [ ] ' + lines[i][2:]
            if plain:
                self.fixed.append(f'{len(plain)} {tag} items made checkboxes')
        box = 6 if checkbox else 2
        label = {'AC': AC, 'R': REF}[tag]
        numbers = [label.match(lines[i]) for i in items]
        if not any(numbers):
            bare = re.compile(rf'{tag}(\d+)\. ')
            numbers = [bare.match(lines[i], box) for i in items]
            if not any(numbers):
                for n, i in enumerate(items, 1):
                    lines[i] = f'{lines[i][:box]}**{tag}{n}.** ' + lines[i][box:]
                self.fixed.append(f'{len(items)} items labelled {tag}1–{tag}{len(items)}')
                return lines
            if all(numbers) and self.in_sequence(tag, [int(m[1]) for m in numbers]):
                for i, m in zip(items, numbers):
                    lines[i] = f'{lines[i][:box]}**{tag}{m[1]}.** ' + lines[i][m.end():]
                self.fixed.append(f'{len(items)} plain {tag} labels made bold')
                return lines
        if not all(numbers) or not self.in_sequence(tag, [int(m[1]) for m in numbers]):
            self.decide.append(f'{tag} labels partly missing or out of sequence')
        return lines

    @staticmethod
    def in_sequence(tag: str, numbers: list[int]) -> bool:
        """Criterion labels ascend, keeping the gap a removed criterion leaves; references count from one."""
        if tag == 'AC':
            return numbers[0] >= 1 and all(a < b for a, b in zip(numbers, numbers[1:]))
        return numbers == list(range(1, len(numbers) + 1))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument('issue', help='issue JSON as the REST API returns it')
    parser.add_argument('--initiative', help="epic: its initiative's issue JSON, for epic links")
    parser.add_argument('--epic', action='append', help="initiative: an epic's issue JSON, whose title "
                        'names its row; repeat for each epic')
    parser.add_argument('--fix', help='write the mechanically fixed body here')
    parser.add_argument('--prs', help='epic: pull requests as JSON lines, for the required criteria check')
    parser.add_argument('--files', action='append', default=[], metavar='NUMBER=FILE',
                        help='epic: a pull request\'s changed files, one path per line; repeat for each '
                        'pull request reaching a declared branch')
    parser.add_argument('--project', action='append', default=[], help='epic: any checkout of the repository '
                        'whose config/required-criteria.json declares the required criteria; initiative: a '
                        'checkout of each repository holding one of its epics, repeated, whose config/branches '
                        'between them its Branch: lines are checked against')
    args = parser.parse_args()

    issue = json.loads(Path(args.issue).read_text())
    initiative = json.loads(Path(args.initiative).read_text()) if args.initiative else None
    epics = [json.loads(Path(e).read_text()) for e in args.epic or []]
    prs = [json.loads(l) for l in Path(args.prs).read_text().splitlines() if l.strip()] if args.prs else None
    required = required_criteria(args.project[0]) if args.project else None
    branches = None
    if args.project:
        from sync import origin_repository, read_branches  # sync imports this module
        branches = [(read_branches(project), origin_repository(project)) for project in args.project]
    files = {}
    for given in args.files:
        number, _, path = given.partition('=')
        if not number.isdigit() or not path:
            sys.exit(f'--files {given}: expected NUMBER=FILE')
        files[int(number)] = [l.strip() for l in Path(path).read_text().splitlines() if l.strip()]
    review = Review(issue, initiative, epics, prs, required, files, branches)
    fixed = review.run()
    kind = getattr(review, 'kind', None) or 'unknown kind'
    print(f"#{issue.get('number')} {kind} ({issue.get('state')}): {len(review.fixed)} fixed, "
          f"{len(review.apply)} to apply, {len(review.decide)} to decide")
    if required:
        print(f'  source: {required.source}')
    for name, items in (('fixed', review.fixed), ('apply', review.apply), ('decide', review.decide)):
        for item in items:
            print(f'  {name}: {item}')
    if args.fix and fixed is not None:
        Path(args.fix).write_text(fixed)
        original = (issue.get('body') or '').replace('\r\n', '\n')
        sys.stdout.writelines(difflib.unified_diff(original.splitlines(True), fixed.splitlines(True),
                                                   'body', args.fix, n=1))
    return 1 if review.decide else 0


if __name__ == '__main__':
    sys.exit(main())
