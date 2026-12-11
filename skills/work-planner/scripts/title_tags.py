"""The tags an agent-engineering title opens with, [I07], [I07:E00] or [I07:E00:W01], read into their
numbers: the one home of the title grammar. PREFIX reads a tag as declared and WRITTEN as a title may
write it, its levels separated by colons or spaces, which format.py checks and repairs; PR_REF reads
the [I07:E00] tag an epic's pull request title opens with. title_name and untagged read the name a title
gives its issue.
"""
import re

from issue_records import label_names
from kinds import interface, kind_of

PREFIX = re.compile(r'^\[I(\d\d)(?::E(\d\d))?(?::W(\d\d))?\]')
WRITTEN = re.compile(r'^\[(I\d\d)((?:[: ][EW]\d\d)*)\]')
PR_REF = re.compile(r'^\[I(\d\d):E(\d\d)\]')


def tags(title: str) -> tuple[str, str, str] | None:
    """The initiative, epic and task numbers an agent-engineering title opens with, each empty where
    the tag names none, or None for a title with no [I00:E00:W00] tag."""
    matched = PREFIX.match(title)
    return (matched[1], matched[2] or '', matched[3] or '') if matched else None


def is_initiative(issue: dict) -> bool:
    """Whether the title's tag names an initiative alone: [I00]."""
    parsed = tags(issue.get('title') or '')
    return bool(parsed) and not any(parsed[1:])


def untagged(title: str) -> str:
    """The title after the tag of the delivery-unit kind it opens with, or the whole title when it opens
    with none."""
    item = {'title': title}
    kind = kind_of(item)
    return title.removeprefix(f'[{interface(kind).tag(item)}]') if kind else title


def title_name(title: str) -> str:
    """The name a prefixed title gives its issue: the text between its [I07:E00] prefix or registered
    kind's tag and the first colon."""
    return untagged(WRITTEN.sub('', title)).strip().split(': ', 1)[0].strip()


def levels(title: str) -> int | None:
    """How many epic and task levels the plan tag a title opens with names, as WRITTEN reads it, [I07] 0
    and [I07:E00] 1, or None for a title opening with no plan tag."""
    written = WRITTEN.match(title)
    return len(re.findall(r'[EW]\d\d', written[2])) if written else None


def plan_level(issue: dict) -> int | None:
    """The level the issue's plan tag selects, 0 to 2: the levels its tag names, or 2 for an issue labelled
    type:task whose tag names fewer, since a task's type label selects it whatever the tag; None for an issue
    whose title opens with no plan tag, or with one naming more than two levels."""
    found = levels(issue.get('title') or '')
    if found is None or found > 2:
        return None
    return 2 if 'type:task' in label_names(issue) else found


def plan_tag(item: dict, level: int) -> str | None:
    """The plan tag the title opens with, such as I07:E00, when it names exactly level levels below its
    initiative, as declared with colons; else None."""
    parsed = tags(item.get('title') or '')
    if not parsed or sum(1 for part in parsed[1:] if part) != level:
        return None
    initiative, epic, task = parsed
    return ':'.join([f'I{initiative}'] + ([f'E{epic}'] if epic else []) + ([f'W{task}'] if task else []))
