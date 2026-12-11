"""The tags an agent-engineering title opens with, [I07], [I07:E00] or [I07:E00:W01], read into their
numbers: tags and is_initiative, and the pattern sync.py and board-reading scripts take. format.py checks a
title's shape with a pattern of its own.
"""
import re

PREFIX = re.compile(r'^\[I(\d\d)(?::E(\d\d))?(?::W(\d\d))?\]')


def tags(title: str) -> tuple[str, str, str] | None:
    """The initiative, epic and task numbers an agent-engineering title opens with, each empty where
    the tag names none, or None for a title with no [I00:E00:W00] tag."""
    matched = PREFIX.match(title)
    return (matched[1], matched[2] or '', matched[3] or '') if matched else None


def is_initiative(issue: dict) -> bool:
    """Whether the title's tag names an initiative alone: [I00]."""
    parsed = tags(issue.get('title') or '')
    return bool(parsed) and not any(parsed[1:])
