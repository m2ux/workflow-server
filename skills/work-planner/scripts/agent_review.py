"""Validate published agent review evidence against a current integration pull request.

A record is current while it names the pull request's head and base SHAs, and every finding passes
only once fixed, with its evidence linked. On a pull request whose title opens with the tag of a kind
of work kinds.py registers, the kind's review rule decides which record fields hold a record current.
Either rule reads the head and base SHAs and the base branch only once
validated, so a pull request lacking any of them has no current record."""
import argparse
import json
import re
from pathlib import Path
from urllib.parse import urlparse

from initiative_branch import epic_base_of, merge_target
from title_tags import tags
from kinds import Review, Tips, interface, kind_of


def load_records(path):
    """Read a list of review records; absent evidence is an empty list."""
    if not path:
        return []
    records = json.loads(Path(path).read_text())
    if not isinstance(records, list):
        raise ValueError('agent reviews must be a JSON list')
    return records


def web_url(value):
    return isinstance(value, str) and urlparse(value).scheme == 'https' and bool(urlparse(value).netloc)


def rendered_markdown_lines(body):
    """The body outside comments and code blocks, with empty lines at block boundaries."""
    fence = None
    body = re.sub(r'<!--.*?-->', '', body or '', flags=re.S)
    for line in body.splitlines():
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line)
        if fence:
            if marker and marker[1][0] == fence[0] and len(marker[1]) >= len(fence) and not marker[2].strip():
                fence = None
            yield ''
        elif marker:
            fence = marker[1]
            yield ''
        elif line.startswith(('    ', '\t')):
            yield ''
        else:
            yield line


def linked_record(body, url):
    """Find a rendered Markdown link outside fenced and inline code examples."""
    for line in rendered_markdown_lines(body):
        line = re.sub(r'(`+).*?\1', '', line)
        if re.search(r'(?<!!)\[[^]\n]+\]\(' + re.escape(url) + r'\)', line):
            return True
    return False


def review(pr, tips):
    """The review rule of the pull request's registered kind, given the validated tips, or, when it has
    none, the general rule holding a record current for the validated head and base SHAs."""
    kind = kind_of(pr)
    if kind:
        return interface(kind).review(tips)
    return Review({'head': tips.head, 'base': tips.base})


def check(pr, records):
    """Return a finding unless one complete, published review matches both current tips."""
    identity = pr.get('html_url')
    if not web_url(identity) or not all(isinstance(pr.get(k), dict) for k in ('head', 'base')):
        return 'full REST pull request metadata required'
    matching = [r for r in records if isinstance(r, dict) and r.get('pull_request') == identity]
    if not matching:
        return 'missing agent review'
    head, base = (pr.get('head') or {}).get('sha'), (pr.get('base') or {}).get('sha')
    if not all(isinstance(s, str) and re.fullmatch(r'[0-9a-f]{40}', s) for s in (head, base)):
        return 'missing current integration head or target SHA'
    base_ref = pr['base'].get('ref')
    if not isinstance(base_ref, str) or not base_ref.strip():
        return 'missing current integration target branch'
    rule = review(pr, Tips(head, base, base_ref))
    current = [r for r in matching if all(r.get(name) == value for name, value in rule.current.items())]
    if not current:
        return 'stale agent review: integration head or target changed'
    # The last record for this revision is authoritative, including a later blocking finding.
    record = current[-1]
    for name in ('reviewer', 'reviewed_at', 'scope', 'criteria', 'validation'):
        if not isinstance(record.get(name), str) or not record[name].strip():
            return f'incomplete agent review: {name}'
    url = record.get('url')
    if not web_url(url) or not linked_record(pr.get('body'), url):
        return 'agent review record is not linked from the pull request'
    findings = record.get('findings')
    if not isinstance(findings, list):
        return 'incomplete agent review: findings'
    for finding in findings:
        if not isinstance(finding, dict) or not str(finding.get('description') or '').strip():
            return 'invalid agent review finding'
        severity, disposition = finding.get('severity'), finding.get('disposition')
        if severity not in ('blocking', 'nonblocking') or disposition not in ('open', 'fixed'):
            return 'invalid finding severity or disposition'
        if disposition != 'fixed':
            return 'unresolved agent review finding'
        if not web_url(finding.get('evidence')):
            return 'fixed finding lacks linked evidence'
    return None


def integration(pr, initiative, epic, declared):
    """Whether the pull request merges an epic base of Ixx:Eyy, i{xx}/e{yy}/<branch>, into its merge target,
    as initiative_branch.merge_target gives it from the initiative's declared branches, declared."""
    head, base = (pr.get('head') or {}).get('ref', ''), (pr.get('base') or {}).get('ref', '')
    return epic_base_of(head, initiative, epic) and base == merge_target(head, declared)


def epic_check(epic, prs, records, declared):
    """Require current evidence for every open integration pull request belonging to the epic, whose
    title tag title_tags.tags reads, its merge target read from its initiative's declared branches, declared."""
    tagged = tags(epic.get('title') or '')
    if not tagged or not tagged[1] or tagged[2]:
        return 'a task does not stand In Review'
    initiative, number, _ = tagged
    home = epic.get('html_url', '').split('/issues/')[0]
    reviews = [p for p in prs if p.get('state') == 'open'
               and p.get('html_url', '').startswith(home + '/pull/')
               and integration(p, initiative, number, declared)]
    if not reviews:
        return 'missing open epic integration pull request'
    for pr in reviews:
        if problem := check(pr, records):
            return f"#{pr['number']}: {problem}"
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pr', required=True, help='fresh REST pull request JSON')
    parser.add_argument('--agent-reviews', required=True, help='published review records as a JSON list')
    args = parser.parse_args()
    problem = check(json.loads(Path(args.pr).read_text()), load_records(args.agent_reviews))
    print(problem or 'current agent review: no unresolved findings')
    return bool(problem)


if __name__ == '__main__':
    raise SystemExit(main())
