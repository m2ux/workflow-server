"""The Markdown template under Fields / Template in an artifact: the one home of reading it, its sections,
the sections it marks optional and its Work Breakdown columns, for every script that checks a body
against its artifact. A kind's body follows the artifact its body_artifact operation names.
"""
import re
from pathlib import Path

from body_text import cells, split_sections
from kinds import KINDS, interface

ARTIFACTS = Path(__file__).resolve().parent.parent / 'artifacts'
# Each kind of work mapped to the artifact whose template its body follows.
BODY_ARTIFACTS = {kind: interface(kind).body_artifact() for kind in KINDS}


def template_body(kind: str) -> str:
    """The template of the kind's body artifact, as artifact_template reads it."""
    return artifact_template(interface(kind).body_artifact())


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
        _, sections = split_sections(artifact_template(artifact or interface(kind).body_artifact()))
        self.headings = [h for h, _ in sections]
        self.optional = {h for h, lines in sections if 'delete the section' in '\n'.join(lines).lower()}
        self.columns = next((cells(l) for h, lines in sections for l in lines
                             if h == 'Work Breakdown' and l.startswith('|')), None)
