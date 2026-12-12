"""Read the exact files declared beside each work item."""
import json
import re
from pathlib import Path

BRANCH = re.compile(r'^([^:/\s]+):(?=\S)')


def inventory_path(item: Path) -> Path:
    """The file inventory paired with a Markdown work item."""
    return item.with_suffix('.files.json')


def on_branch(entry: str) -> bool:
    """A branch-qualified, repository-relative path in its exact spelling."""
    branch = BRANCH.match(entry)
    if not branch or not branch[1][0].isalpha() or '\x00' in entry or any(char.isspace() for char in entry):
        return False
    path = entry[branch.end():]
    return not any(part in ('', '.', '..') for part in path.rstrip('/').split('/'))


def is_directory(entry: str) -> bool:
    """A directory spelling, glob, or existing directory in the project checkout."""
    _, _, path = entry.partition(':')
    return path.endswith('/') or '*' in path or Path(path).is_dir()


def read_inventory(item: Path) -> tuple[tuple[str, ...], list[str]]:
    """A work item's exact declared files, or actionable findings for an invalid inventory."""
    try:
        if not item.is_file():
            return (), [f'work item {item} is missing or unreadable']
    except OSError as error:
        return (), [f'work item {item} is unreadable ({error})']
    path = inventory_path(item)
    label = f'file inventory {path}'
    try:
        entries = json.loads(path.read_text(encoding='utf-8'))
    except FileNotFoundError:
        return (), [f'{label} is missing; add a JSON array of branch:path entries']
    except (OSError, UnicodeError) as error:
        return (), [f'{label} is unreadable ({error})']
    except (json.JSONDecodeError, RecursionError) as error:
        return (), [f'{label} is malformed JSON ({error})']
    if not isinstance(entries, list) or not all(isinstance(entry, str) for entry in entries):
        return (), [f'{label} must be a JSON array of branch:path strings']
    if not entries:
        return (), [f'{label} declares no file; list each file the task changes']

    declared = tuple(dict.fromkeys(entries))
    unbranched = [entry for entry in declared if not on_branch(entry)]
    if unbranched:
        return (), [f'{label}: file {entry!r} is no branch:path entry. Use an exact repository-relative path'
                    for entry in unbranched]
    try:
        directories = [entry for entry in declared if is_directory(entry)]
    except OSError as error:
        return (), [f'{label}: cannot check the declared paths ({error})']
    if directories:
        return (), [f'{label} declares directory {", ".join(directories)}. List exact files']
    return declared, []


def read_inventories(items: dict[str, Path]) -> tuple[dict[str, tuple[str, ...]], list[str]]:
    """The declared files and inventory findings for the supplied rows."""
    inventories, problems = {}, []
    for key, item in items.items():
        declared, findings = read_inventory(item)
        if declared:
            inventories[key] = declared
        problems.extend(f'{key}: {finding}' for finding in findings)
    return inventories, problems
