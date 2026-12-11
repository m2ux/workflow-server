"""The proposal kind, as artifacts/proposal.md and artifacts/proposal-body.md state it.

An issue labelled type:proposal is a proposal: a problem and a goal, titled [P00] Name: Subtitle, on the
proposals board and no theme board. Its acceptance criteria follow an initiative's rules. This module
supplies the proposal kind to the script registry, kinds.py, and only the registry imports it.
"""
import re

from initiative import criteria_faults as initiative_criteria
from issue_records import label_names

_TAG = re.compile(r'^\[(P\d\d)\]')


def tag(item: dict) -> str | None:
    """The [P00] tag a proposal's title opens with."""
    matched = _TAG.match(item.get('title') or '')
    return matched[1] if matched else None


def unit() -> bool:
    """A proposal becomes an initiative's plan, never a unit of delivery."""
    return False


def claims(issue: dict) -> bool:
    """An issue labelled type:proposal, whatever its title."""
    return 'type:proposal' in label_names(issue)


def body_artifact() -> str:
    return 'proposal-body.md'


def plan_body() -> bool:
    return True


def themed() -> bool | None:
    """A proposal lives on the proposals board, so it carries no theme."""
    return False


def non_goals() -> str:
    """A proposal's Non-Goals bound the initiative it proposes."""
    return ''


def title_rest(title: str) -> str | None:
    return _TAG.sub('', title)


def title_faults(issue: dict) -> list[str]:
    """A proposal's title opens with its [P00] tag."""
    title = issue.get('title') or ''
    return ['title has no [P00] prefix'] if _TAG.sub('', title).strip() == title else []


def criteria_faults(lines: list[str]) -> list[str] | None:
    """A proposal's criteria are the initiative's it proposes, held to its rules."""
    return initiative_criteria(lines)
