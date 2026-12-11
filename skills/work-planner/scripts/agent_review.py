"""Validate published agent review evidence against a current integration pull request, printing the
problem review_records.check finds, or that the current record holds no unresolved finding.
"""
import argparse
import json
from pathlib import Path

from review_records import check, load_records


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
