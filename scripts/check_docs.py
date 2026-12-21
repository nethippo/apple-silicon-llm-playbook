"""Check bilingual parity, cross-links and selected claims. Read-only, offline."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def pair_names(a, b):
    if a != b:
        raise ValueError('language files differ')


def parity(a, b):
    for pattern in (r'```[^\n]*\n[\s\S]*?```', r'(?<!`)`[^`\n]+`(?!`)',
                    r'(?<![\da-z.])[-+−]?\d+\.\d+%?', r'\[\d+\] https://[^\s]+'):
        if Counter(re.findall(pattern, a)) != Counter(re.findall(pattern, b)):
            raise ValueError('sample, command, metric or reference mismatch: '+pattern)


def links(file, text):
    for link in re.findall(r'\]\(([^)\s]+)\)', text):
        if link.startswith('https://'):
            continue
        path = (file.parent / link.split('#', 1)[0]).resolve()
        if not path.is_relative_to(ROOT) or not path.is_file():
            raise ValueError('bad relative link: '+link)


def check():
    ko, en = (ROOT / 'docs' / lang for lang in ('ko', 'en'))
    pair_names({q.name for q in ko.glob('*.md')}, {q.name for q in en.glob('*.md')})
    pairs = [(ROOT/'README.ko.md', ROOT/'README.md')]
    pairs.extend((q, en/q.name) for q in sorted(ko.glob('*.md')))
    if len(pairs) != 13:
        raise ValueError('expected two entry pages, nine chapters and three appendices per language')
    metrics = json.loads((ROOT/'data/summary.json').read_text(encoding='utf-8'))
    claims = {'05': [f"{metrics['mtp']:.2f}", f"{metrics['dflash']:.2f}", str(metrics['peak_native'])],
              '06': [str(metrics[k]) for k in ('first','changed','saved_pct','korean_again','korean_dflash')]}
    for left, right in pairs:
        a, b = (q.read_text(encoding='utf-8') for q in (left, right))
        try:
            parity(a, b)
            for q, peer, text in ((left,right,a), (right,left,b)):
                links(q, text)
                if not any((q.parent/u).resolve() == peer for u in re.findall(r'\]\(([^)\s]+)\)', text)):
                    raise ValueError('missing language switch')
                if not all(value in text for value in claims.get(q.name[:2], [])):
                    raise ValueError('published metric mismatch')
        except ValueError as exc:
            raise ValueError(f'{left.name}: {exc}') from exc
    return 2*len(pairs)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', required=True)
    parser.parse_args()
    print('Verified', check(), 'Markdown files')
