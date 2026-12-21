"""Run each collection's finite tests and compare the output to the recorded run."""
from difflib import unified_diff
from pathlib import Path
import subprocess
import sys


def run_checks():
    root = Path(__file__).resolve().parent
    checks = sorted(root.glob('0[1-4]-*/code/*.py'))
    if len(checks) != 33:
        raise SystemExit(f'Expected 33 checks, found {len(checks)}. Check the directory layout.')
    for script in checks:
        args = ['100000', '--check'] if script.name == 'batch.py' else []
        saved = script.with_suffix('.txt')
        if script.name == 'verify.py':
            saved = script.with_name('checks.txt')
        print('Checking', script.relative_to(root), flush=True)
        result = subprocess.run(
            [sys.executable, '-E', '-B', '-X', 'utf8', script.name, *args],
            cwd=script.parent, stdout=subprocess.PIPE, encoding='utf-8', check=True,
        )
        expected = saved.read_text(encoding='utf-8')
        if result.stdout.splitlines() != expected.splitlines():
            diff = unified_diff(expected.splitlines(), result.stdout.splitlines(),
                                fromfile=saved.name, tofile='new output', lineterm='')
            raise SystemExit('\n'.join(diff))
    print(f'All {len(checks)} check runs matched the recorded output.')


if __name__ == '__main__':
    run_checks()
