"""Stage reviewed Markdown in a clean GitHub Wiki checkout."""
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
# Initial matching pair, before automated publication.
INITIAL = 'd20c8d3449bb218884d29c57c4ba8c2c12baf41a'


def git(folder, *args):
    return subprocess.check_output(['git', *args], cwd=folder)


def stage(wiki):
    if not (wiki / '.git').is_dir() or git(wiki, 'status', '--porcelain'):
        raise ValueError('Provide a clean Wiki clone')
    log = git(wiki, 'log', '-1', '--grep=^Wiki-source: ', '--format=%B').decode()
    match = re.search(r'^Wiki-source: ([0-9a-f]{40})$', log, re.M)
    previous = match[1] if match else INITIAL
    old = git(ROOT, 'ls-tree', '--name-only', previous + ':docs/wiki').decode().splitlines()
    source = ROOT / 'docs/wiki'
    current = {p.name for p in source.iterdir()}
    if not {'Home.md', '_Footer.md', '_Sidebar.md'} <= current:
        raise ValueError('Missing required Wiki navigation')
    plan = {}
    for name in sorted(set(old) | current):
        if not re.fullmatch(r'[A-Za-z0-9_][A-Za-z0-9_-]*\.md', name):
            raise ValueError(f'Unsupported chapter name {name}')
        src, dst = source / name, wiki / name
        if src.is_symlink() or dst.is_symlink():
            raise ValueError('Wiki pages must be regular files')
        desired = src.read_bytes() if name in current else None
        actual = dst.read_bytes() if dst.exists() else None
        if actual == desired:
            continue
        baseline = git(ROOT, 'show', f'{previous}:docs/wiki/{name}') if name in old else None
        if actual != baseline:
            raise ValueError(f'Reconcile direct Wiki edits to {name} before publishing')
        plan[dst] = desired
    for dst, data in plan.items():
        if data is None:
            dst.unlink()
        else:
            dst.write_bytes(data)
        git(wiki, 'add', '--', dst.name)
        print(dst.name)


if __name__ == '__main__':
    stage(Path(sys.argv[1]).resolve())
