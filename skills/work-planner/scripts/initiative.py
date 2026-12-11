"""The initiative kind, as artifacts/initiative.md and artifacts/initiative-issue-body.md state it.

An issue whose title opens with a plan tag naming an initiative alone, [I07], is an initiative. Its Work
Breakdown lists its epics, its acceptance criteria are local to it and carry no stale counts, and its
Overview may declare initiative branches, which a format run checks against config/branches. This module
supplies the initiative kind to the script registry, kinds.py; the registry imports it, and the proposal kind
reads its criteria rule.
"""
import re

from body_text import AC, LINK, REFERENCE
from title_tags import levels, plan_tag

_ROW = re.compile(r'E\d\d')
_DEPENDENCY = re.compile(r'E\d\d|I\d\d:E\d\d|#\d+')
_COUNT = re.compile(r'\d[\d,.]*|\b(?:two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|dozen|twenty|'
                    r'thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand)(?:-\w+)?\b', re.I)


def tag(item: dict) -> str | None:
    """The [I07] tag an initiative's title opens with."""
    return plan_tag(item, 0)


def unit() -> bool:
    """An initiative is delivered through its epics, never as a unit of its own."""
    return False


def claims(issue: dict) -> bool:
    """An issue whose plan tag names an initiative alone, the task kind claiming it first when its type:task
    label makes it a task."""
    return levels(issue.get('title') or '') == 0


def level() -> int | None:
    return 0


def rows() -> str | None:
    """An initiative's Work Breakdown rows deliver its epics."""
    return 'epics'


def body_artifact() -> str:
    return 'initiative-issue-body.md'


def plan_body() -> bool:
    return True


def themed() -> bool | None:
    return True


def non_goals() -> str:
    """An initiative's Non-Goals bound the whole initiative."""
    return ''


def title_rest(title: str) -> str | None:
    return None


def criteria_faults(lines: list[str]) -> list[str] | None:
    """An initiative's criteria are SMART, local, one invariant each, and carry no stale counts: each
    criterion that may state several invariants, carries a count that is not its own target, or names an
    initiative, epic, task or issue."""
    found = []
    for line in lines:
        criterion = AC.match(line)
        if not criterion:
            continue
        text = line[criterion.end():]
        statement = re.split(r',? (?:when|by|once) ', text, maxsplit=1)[0]
        if ';' in statement or ': ' in statement:
            found.append(f'AC{criterion[1]} may state several invariants; state one per criterion')
        figures = _COUNT.findall(re.sub(r'\b(?:AC|R|E|W|I)\d+\b|\bv\d+(?:\.\d+)*\b|#\d+\b', '', LINK.sub(r'\1', text)))
        if figures:
            found.append(f'AC{criterion[1]} carries a count ({", ".join(figures)}); counts go stale, so an '
                         "initiative's criterion measures against a named baseline or check, unless the "
                         'figure is its own target')
        named = sorted(set(REFERENCE.findall(text)))
        if named:
            found.append(f'AC{criterion[1]} names {", ".join(named)}; an initiative\'s criterion names no '
                         'initiative, epic, task or issue, and is local to this initiative')
    return found


def row_form() -> re.Pattern | None:
    """An initiative's row id names an epic: E00."""
    return _ROW


def dependency_form() -> re.Pattern | None:
    """An initiative's Depends on entry names an epic: E00, I07:E00 or #943."""
    return _DEPENDENCY


def project_reads() -> str:
    """An initiative's Branch: lines are checked against config/branches in each repository holding an epic."""
    return 'branches'
