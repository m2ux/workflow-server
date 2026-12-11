"""The standalone issue kind, as artifacts/standalone-body.md states it.

An issue whose title opens with no plan tag and no delivery-unit kind's tag, and that carries no
type:proposal label, is a standalone issue: work outside any initiative, titled Name: Subtitle, with no
type:* label. This module supplies the standalone issue kind to the script registry, kinds.py, and only
the registry imports it.
"""
from kinds import kind_of
from title_tags import levels


def tag(item: dict) -> str | None:
    """A standalone issue's title opens with no tag."""
    return None


def unit() -> bool:
    """A standalone issue is placed and delivered as its Placement states, never selected by a tag."""
    return False


def claims(issue: dict) -> bool:
    """An issue whose title opens with neither a plan tag nor a delivery-unit kind's tag."""
    return levels(issue.get('title') or '') is None and kind_of(issue) is None


def type_label() -> str | None:
    """A standalone issue carries no type:* label."""
    return None


def themed() -> bool | None:
    return None


def non_goals() -> str:
    return 'Non-Goals: a standalone issue states its boundary in the Proposal'


def title_rest(title: str) -> str | None:
    return title
