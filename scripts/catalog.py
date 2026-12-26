#!/usr/bin/env python3
"""Search the public corpus and check its local integrity. Python 3.9+, no network."""
import argparse
import csv
from datetime import date
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
SOURCES = {
    'law': ('instruments.csv', 'jurisdiction kind issuer status locator ai_relevance url'),
    'event': ('events.json', 'date jurisdiction event_type status url note'),
    'work': ('scholarship.json', 'source_type status note'),
    'case': ('scenarios.json', 'actor authorization action effect exception_or_remedy legal_basis limits source_urls status'),
    'log': ('retrieval-2026-12-21.json', 'retrieval_date source kind scope access note limit url'),
}
MARKER = '<!-- alexchlou/china-ai-law:public-research:v1 -->'


def read(filename):
    with (ROOT / 'data' / filename).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f)) if filename.endswith('.csv') else json.load(f)


def require(condition, message):
    if not condition:
        raise ValueError(message)


def validate_url(url, where):
    parsed = urlsplit(url)
    require(parsed.scheme in ('https', 'http') and parsed.hostname and not parsed.username
            and not re.search(r'\s', url), f'Invalid URL at {where}')


def check(data):
    ids = set()
    for group, rows in data.items():
        require(isinstance(rows, list) and rows, f'Empty collection {group}')
        fields = ['id', 'title'] + SOURCES[group][1].split()
        for row in rows:
            require(all(row.get(k) for k in fields), f'Incomplete {group} {row.get("id")}')
            key = row['id']
            require(key not in ids, f'Duplicate ID {key}')
            ids.add(key)
            for name in ('date', 'retrieval_date'):
                if row.get(name):
                    date.fromisoformat(row[name])
            for name in ('url', 'alternate_url'):
                if row.get(name):
                    validate_url(row[name], key)
            for name in ('source_urls', 'additional_urls'):
                urls = row.get(name, [])
                require(isinstance(urls, list), f'Bad list at {key}')
                for url in urls:
                    validate_url(url, key)
            if group == 'work':
                require('url' in row and (row['url'] or row['url'] is None), f'Need explicit URL/null at {key}')
            if group == 'law':
                require(None not in row and not any(v is None or v.lstrip().startswith(('=', '+', '@', '-')) for v in row.values()), f'Check CSV at {key}')
    require(MARKER in (ROOT / 'README.md').read_text(encoding='utf-8'), 'Missing project marker')
    for p in ROOT.rglob('*.md'):
        if '.git' in p.parts:
            continue
        for target in re.findall(r'\]\(([^)]+)\)', p.read_text(encoding='utf-8')):
            if target.startswith(('http://', 'https://')):
                validate_url(target, p)
            elif not target.startswith('#'):
                resolved = (p.parent / target.split('#')[0]).resolve()
                require(ROOT in resolved.parents and resolved.is_file(), f'{p}: broken {target}')
    for p in (ROOT / 'figures').glob('*.svg'):
        tree = ET.parse(p)
        for node in tree.iter():
            require(node.tag.split('}')[-1] not in {'script', 'image', 'foreignObject'}
                    and not any(a.lower().startswith('on') or a.endswith('href') for a in node.attrib),
                    f'Active or linked content in {p.name}')
    for d in ('data', 'docs', 'figures'):
        for p in (ROOT / d).rglob('*'):
            if p.is_file():
                require(not p.is_symlink() and p.suffix in ('.html', '.md', '.json', '.csv', '.svg'), f'Review unexpected file {p}')
                require(not re.search(r'(?i)libfile_[a-z0-9_]{6}|(?<![a-z0-9])/(agent_notes|mnt/data|workspace|home|Users)/|automation_[0-9a-f]{12}|github_pat_[a-z0-9_]{15}|gh[pousr]_[a-z0-9]{20}|@users.noreply', p.read_text(encoding='utf-8')), f'Review sensitive text in {p}')
    print('Local checks OK | ' + ' | '.join(f'{k}={len(v)}' for k, v in data.items()))


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('terms', nargs='*', help='All terms must match the same record')
    cli.add_argument('-c', '--collection', choices=list(SOURCES))
    cli.add_argument('--check', action='store_true', help='Check local structure, IDs and links')
    cli.add_argument('--json', action='store_true', help='Print full matching records as JSON')
    args = cli.parse_args()
    data = {key: read(spec[0]) for key, spec in SOURCES.items()}
    if args.check:
        check(data)
        return
    matches = []
    for group, rows in data.items():
        if args.collection and group != args.collection:
            continue
        for row in rows:
            haystack = ' '.join(str(v) for v in row.values() if v).casefold()
            if all(term.casefold() in haystack for term in args.terms):
                matches.append(dict(collection=group, **row))
    if args.json:
        print(json.dumps(matches, ensure_ascii=False, indent=2))
    else:
        for m in matches:
            info = m.get('status') or m.get('access', '')
            print(m['collection'], m['id'], m['title'], info, sep='\t')


if __name__ == '__main__':
    try:
        main()
    except (ValueError, TypeError, OSError, ET.ParseError, csv.Error) as err:
        sys.exit(str(err))
