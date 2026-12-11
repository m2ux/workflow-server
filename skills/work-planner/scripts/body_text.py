"""The sections, prose, Work Breakdown table and labelled Overview lines of an issue or pull request body:
the one home of reading them, below format.py and initiative_branch.py, which import it at load, as the
scripts reading a body's sections or table cells do.
"""
import re

FENCE = re.compile(r'^ {0,3}(?:```|~~~)')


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


def cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip('|').split('|')]


def cell(header: list[str], r: list[str], column: str) -> str:
    """A table row's cell in the named column, empty where the table has none."""
    at = header.index(column) if column in header else None
    return r[at] if at is not None and at < len(r) else ''


def id_cell(header: list[str], r: list[str]) -> str:
    """A row's id cell: the Task column, or the Epic column where the table has no Task."""
    name = 'Task' if 'Task' in header else 'Epic' if 'Epic' in header else ''
    return cell(header, r, name) if name else (r[0] if r else '')


def work_table(body: str) -> tuple[list[str], list[str]]:
    """An issue body's Work Breakdown header and its data rows."""
    _, sections = split_sections(body.replace('\r\n', '\n'))
    lines = next((l for h, l in sections if h == 'Work Breakdown'), [])
    table = [l for l in lines if l.startswith('|')]
    return (cells(table[0]), table[2:]) if len(table) >= 2 else ([], [])


def overview_lines(body: str) -> list[str]:
    """The lines of the body's Overview outside fenced code."""
    _, sections = split_sections((body or '').replace('\r\n', '\n'))
    return prose(next((lines for heading, lines in sections if heading == 'Overview'), []))


def label_field(label: str, any_case: bool = False) -> re.Pattern:
    """A line opening with label and a colon: plain, indented, bulleted or bold, and capitalised as declared,
    or in any case where any_case holds, as the field's own definition states its case."""
    return re.compile(rf'^\s*(?:[-*+]\s+)?(?:\*\*|__)?{re.escape(label)}:', re.I if any_case else 0)


def label_lines(body: str, label: str, any_case: bool = False) -> tuple[list[str], list[str]]:
    """The value each `<label>: `<value>`` line of the body's Overview names, in order, outside fenced code,
    and each other Overview line opening with the label, which declares nothing, as label_field finds it."""
    declared = re.compile(rf'^{re.escape(label)}: `([^`\s]+)`\s*$')
    field = label_field(label, any_case)
    values, malformed = [], []
    for line in overview_lines(body):
        if found := declared.match(line):
            values.append(found[1])
        elif field.match(line):
            malformed.append(line)
    return values, malformed


def malformed_label(line: str, label: str, noun: str, form: str) -> str:
    """The fault of a line opening with label that declares nothing, quoted as written."""
    return f'{line!r} declares no {noun}; it reads {label}: `{form}` at the start of a line'
