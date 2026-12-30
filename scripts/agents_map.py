#!/usr/bin/env python3
"""Say which agent tool and which model or setting a tier means on this machine.

  agents_map.py tier <strong|light> [--root R]    print the binding of one tier
  agents_map.py check [--root R]                  print both tiers, and whether the personal file is safe

The agents map is two files in the project's `.orchard/` folder: `agents.md` (the project default) and
`agents.local.md` (the personal override, never tracked by git). A row of the personal file's "Tiers" table
replaces the project's row for the same tier. A tier is "not set" when neither file gives its model or setting:
the cell is empty, is still a `<placeholder>`, or only points to the personal file. A tier that is not set runs on
the model of the session that starts the agent, so the coordinator says so once and goes on; it is never a reason
to stop.

Exit codes:
  0   the tier is set (tier); both tiers are set (check)
  1   check: git tracks `.orchard/agents.local.md`, which holds personal settings
  2   no `.orchard/agents.md` under the root
  3   the tier is not set (tier); at least one tier is not set (check)
  64  wrong usage
"""
import argparse
import re
import subprocess
import sys
from pathlib import Path

TIERS = ('strong', 'light')
FALLBACK = "not set: agents run on the session's model"


class Parser(argparse.ArgumentParser):
    def error(self, message):
        self.print_usage(sys.stderr)
        print('%s: error: %s' % (self.prog, message), file=sys.stderr)
        sys.exit(64)


def tiers_of(path):
    """Rows of the "## Tiers" table: {tier: (tool, setting)}. HTML comments are ignored."""
    if not path.is_file():
        return {}
    text = re.sub(r'<!--.*?-->', '', path.read_text(encoding='utf-8'), flags=re.S)
    section = re.search(r'^## Tiers\s*\n(.*?)(?=^## |\Z)', text, re.S | re.M)
    rows = {}
    for line in (section.group(1) if section else '').splitlines():
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if len(cells) >= 3 and cells[0].lower() in TIERS:
            rows[cells[0].lower()] = (cells[1], cells[2])
    return rows


def unset(setting):
    return not setting or bool(re.search(r'<[^>]+>', setting)) or 'agents.local' in setting


def resolve(root):
    project, local = root / '.orchard' / 'agents.md', root / '.orchard' / 'agents.local.md'
    if not project.is_file():
        print('no agents map: %s is missing (the `adopt` skill writes it)' % project, file=sys.stderr)
        sys.exit(2)
    ours, theirs = tiers_of(local), tiers_of(project)
    found = {}
    for tier in TIERS:
        for name, rows in (('agents.local.md', ours), ('agents.md', theirs)):
            tool, setting = rows.get(tier, ('', ''))
            if not unset(setting):
                found[tier] = (tool, setting, name)
                break
        else:
            found[tier] = (theirs.get(tier, ('', ''))[0], None, None)
    return found, local


def line(tier, binding):
    tool, setting, source = binding
    if setting is None:
        return '%s: %s%s' % (tier, FALLBACK, ' (tool: %s)' % tool if tool and not unset(tool) else '')
    return '%s: %s, %s (from .orchard/%s)' % (tier, tool, setting, source)


def tracked(root, path):
    done = subprocess.run(['git', '-C', str(root), 'ls-files', '--error-unmatch', str(path.relative_to(root))],
                          capture_output=True, text=True)
    return done.returncode == 0


def main():
    parser = Parser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = parser.add_subparsers(dest='cmd', required=True, parser_class=Parser)
    one = sub.add_parser('tier')
    one.add_argument('tier', choices=TIERS)
    one.add_argument('--root', default='.')
    both = sub.add_parser('check')
    both.add_argument('--root', default='.')
    args = parser.parse_args()
    root = Path(args.root).resolve()
    found, local = resolve(root)
    if args.cmd == 'tier':
        print(line(args.tier, found[args.tier]))
        return 0 if found[args.tier][1] is not None else 3
    for tier in TIERS:
        print(line(tier, found[tier]))
    if not local.is_file():
        print('personal file: none (.orchard/agents.local.md; template in templates/agents.local.md)')
    elif tracked(root, local):
        print('personal file: TRACKED by git; it holds personal settings, remove it from git and add it to the exclude file')
        return 1
    else:
        print('personal file: .orchard/agents.local.md, not tracked')
    return 0 if all(found[t][1] is not None for t in TIERS) else 3


if __name__ == '__main__':
    sys.exit(main())
