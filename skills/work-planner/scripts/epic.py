"""The epic kind, as artifacts/epic.md and artifacts/epic-issue-body.md state it.

An issue whose title opens with a plan tag naming an epic, [I07:E00], is an epic. Its Work Breakdown lists
its tasks, each covering criteria one pull request can deliver, in lanes its Lane cells declare, and it
carries the criteria its project requires. This module supplies the epic kind to the script registry,
kinds.py, and only the registry imports it.
"""
import re

from lanes import read_lanes
from title_tags import levels, plan_tag

# The most criteria one task row delivers before it is a candidate for splitting.
MAX_CRITERIA = 3
_ROW = re.compile(r'W\d\d')
_DEPENDENCY = re.compile(r'W\d\d(?:[–-]W\d\d)?|E\d\d:W\d\d|I\d\d:E\d\d(?::W\d\d)?|#\d+')


def tag(item: dict) -> str | None:
    """The [I07:E00] tag an epic's title opens with."""
    return plan_tag(item, 1)


def unit() -> bool:
    """An epic is delivered through its tasks' units, never as a unit of its own."""
    return False


def claims(issue: dict) -> bool:
    """An issue whose plan tag names an epic, the task kind claiming it first when its type:task label makes
    it a task."""
    return levels(issue.get('title') or '') == 1


def level() -> int | None:
    return 1


def rows() -> str | None:
    """An epic's Work Breakdown rows deliver its tasks."""
    return 'tasks'


def body_artifact() -> str:
    return 'epic-issue-body.md'


def plan_body() -> bool:
    return True


def themed() -> bool | None:
    return True


def non_goals() -> str:
    """Non-goals belong to the initiative."""
    return ('Non-Goals belong to the initiative: lift any that bound it into the '
            "initiative's Non-Goals, then remove the section")


def title_rest(title: str) -> str | None:
    return None


def coverage_faults(cited: list[tuple[str, set[int]]]) -> list[str]:
    """Each criterion several task rows cite, which is imprecise, and each task row delivering more than
    MAX_CRITERIA criteria, a candidate for splitting."""
    found = []
    delivered = {n for _, numbers in cited for n in numbers}
    rows_citing = {n: [name for name, numbers in cited if n in numbers] for n in delivered}
    for n in sorted(rows_citing):
        if len(rows_citing[n]) > 1:
            found.append(f'AC{n} is cited by {", ".join(rows_citing[n])}; split it into the '
                         'invariant each task makes true, so each task covers at least one acceptance criterion')
    for name, numbers in cited:
        if len(numbers) > MAX_CRITERIA:
            found.append(f'{name}: delivers {len(numbers)} criteria; split it into '
                         'tasks one pull request each can deliver')
    return found


def table_faults(table: str) -> list[str]:
    """Each fault of the Lane cells, as lanes.read_lanes reads them."""
    return read_lanes(table)[1]


def row_form() -> re.Pattern | None:
    """An epic's row id names a task: W01."""
    return _ROW


def dependency_form() -> re.Pattern | None:
    """An epic's Depends on entry names a task, a range of its tasks, another epic's task, or an issue."""
    return _DEPENDENCY


def project_reads() -> str:
    """An epic is held to the criteria its project's config/required-criteria.json requires."""
    return 'criteria'
