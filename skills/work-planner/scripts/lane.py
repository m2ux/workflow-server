"""Lane assignments, joined-unit consistency and request admission.

Indices are opaque decimal strings; an empty cell supplies None.
"""
import argparse
import json
from pathlib import Path

from lanes import admits, assign_lanes, check_unit, read_lanes


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('operation', choices=('read', 'assign', 'check', 'admit'))
    parser.add_argument('body', type=Path)
    parser.add_argument('--map', type=Path)
    parser.add_argument('--out', type=Path)
    parser.add_argument('--unit', help='comma-separated task ids')
    parser.add_argument('--lane')
    args = parser.parse_args(argv)
    try:
        with args.body.open(newline='') as source:
            body = source.read()
        if args.operation == 'assign':
            if args.map is None or args.out is None:
                parser.error('assign requires --map and --out')
            assignments = json.loads(args.map.read_text())
            if not isinstance(assignments, dict):
                raise ValueError('lane map must be a JSON object')
            updated = assign_lanes(body, assignments)
            args.out.write_text(updated, newline='')
            return 0
        assignments, problems = read_lanes(body)
        result = {'assignments': assignments, 'problems': problems}
        if args.operation in ('check', 'admit'):
            if not args.unit:
                parser.error('check and admit require --unit')
            lane, finding = check_unit(args.unit.split(','), assignments)
            if finding:
                problems.append(finding)
            result['lane'] = lane
            if args.operation == 'admit':
                malformed = {problem.partition(':')[0] for problem in problems}
                valid = finding is None and not malformed.intersection(args.unit.split(','))
                result['admitted'] = admits(lane, args.lane) and valid
        print(json.dumps(result))
        return int(bool(problems))
    except (OSError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    raise SystemExit(main())
