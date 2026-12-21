"""Offline recomputation of the fixed synthetic snapshot. No inference or HTTP."""
import argparse
import csv
import json
import math
from pathlib import Path
from statistics import median

if __package__:
    from .figures import NAMES, chart
else:
    from figures import NAMES, chart

ROOT = Path(__file__).resolve().parents[1]
FIELDS = ('suite case_id condition api temperature input_tokens cached_tokens '
          'output_tokens cap finish first_s visible_s wall_s engine_tps native_tps quality_ok').split()
SHORT = ['short' + str(i) for i in range(5)]
PREFIX = ['prefix' + str(i) for i in range(3)]
COMPAT = ['compat' + str(i) for i in range(3)]
KO = ['korean0', 'korean1']
FOLLOW = ['follow0', 'follow1']
QUALITY = ['neg', 'call', 'long']
BASE = SHORT + PREFIX + COMPAT + QUALITY + KO


def load():
    with (ROOT / 'data/runs.csv').open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def require(ok, why):
    if not ok:
        raise ValueError(why)


def expected_keys():
    for group, conditions, names in [
        ('decode', ['mtp', 'dflash'], BASE), ('control', ['fresh'], SHORT + PREFIX),
        ('ram', ['first'], BASE + FOLLOW), ('ram', ['again'], SHORT + PREFIX + KO + ['long']),
        ('ram', ['changed'], FOLLOW)]:
        for condition in conditions:
            for name in names:
                yield group, name, condition


def validate(rows):
    found = set()
    for x in rows:
        require(list(x) == FIELDS and None not in x.values(), 'schema mismatch')
        name, side = x['case_id'], x['condition']
        key = x['suite'], name, side
        require(key not in found, 'duplicate key')
        found.add(key)
        group = 'quality' if name in QUALITY else 'compat' if name in COMPAT else 'native'
        require(x['api'] == group and int(x['temperature']) == int(group == 'compat'), 'protocol')
        n, cache, out, cap = (x[k] for k in ('input_tokens', 'cached_tokens', 'output_tokens', 'cap'))
        expected = 192 if name in SHORT + PREFIX + COMPAT else 160 if name in FOLLOW else 384
        require(int(n) > 0 and 0 < int(out) <= int(cap) == expected, 'token counts')
        hit = {'mtp': '', 'dflash': str(int(n)-4), 'fresh': '0', 'first': '0',
               'again': str(int(n)-4), 'changed': '4096'}[side]
        require(cache == hit and (not cache or 0 <= int(cache) <= int(n)), 'restored tokens')
        finish = 'length' if expected == 192 else 'tool_calls' if name == 'call' else 'stop'
        require(x['finish'] == finish and (finish != 'length' or out == cap), 'termination')
        require(x['quality_ok'] == ('1' if group == 'quality' else ''), 'task score')
        require(bool(x['native_tps']) == (group == 'native'), 'native rate')
        for k in ('wall_s', 'engine_tps', 'native_tps', 'first_s', 'visible_s'):
            if x[k] or k in ('wall_s', 'engine_tps'):
                require(math.isfinite(float(x[k])) and float(x[k]) > 0, 'nonpositive or nonfinite')
        if group == 'quality':
            require(not x['first_s'] and not x['visible_s'], 'non-streaming')
        else:
            require(0 < float(x['first_s']) <= float(x['visible_s'] or x['wall_s']) <= float(x['wall_s']), 'clock order')
    require(found == set(expected_keys()), 'incomplete or unexpected experiment')
    for name in BASE:
        a, b = [x for x in rows if x['case_id'] == name and x['suite'] == 'decode']
        require(all(a[k] == b[k] for k in ('api', 'input_tokens', 'cap', 'temperature', 'output_tokens')), 'unpaired')
    for name in FOLLOW + SHORT + PREFIX + KO + ['long']:
        subset = [r for r in rows if r['suite'] == 'ram' and r['case_id'] == name]
        require(len({r['input_tokens'] for r in subset}) == 1, 'unmatched prompt lengths')


def report(rows):
    validate(rows)
    def select(side, names):
        return [r for r in rows if r['condition'] == side and r['case_id'] in names]

    def med(side, names, field='wall_s'):
        return median(float(x[field]) for x in select(side, names))

    a, b = (med(c, FOLLOW) for c in ('first', 'changed'))
    ram = [x for x in rows if x['suite'] == 'ram']
    m = dict(first=round(a, 3), changed=round(b, 3), saved_pct=round(100*(1-b/a), 1),
             pairs=len(FOLLOW), capped_ram=sum(x['finish'] == 'length' for x in ram),
             peak_native=max(float(x['native_tps']) for x in ram if x['native_tps']),
             empty_pairs=sum(all(not r['visible_s'] and r['finish'] == 'length'
                                 for r in rows if r['case_id'] == k and r['suite'] == 'decode') for k in BASE))
    for c in ('mtp', 'dflash'):
        m[c] = round(med(c, BASE, 'engine_tps'), 2)
        m[c+'_tokens'] = sum(int(x['output_tokens']) for x in select(c, BASE))
    m['decode_change_pct'] = round(100*(m['dflash']/m['mtp']-1), 2)
    for c in ('dflash', 'again'):
        m['korean_'+c] = round(med(c, KO), 3)
    for names, key in ((SHORT, 'short'), (PREFIX, 'prefix')):
        m[key+'_pct'] = round(100*(med('first', names, 'native_tps')/med('fresh', names, 'native_tps')-1), 2)
    # Compute medians before rounding. Only compare matched cases within each suite.
    by_id = {(v['condition'], v['case_id']): v for v in rows}
    m['dflash_faster'] = sum(float(by_id['dflash', k]['engine_tps']) >
                              float(by_id['mtp', k]['engine_tps']) for k in BASE)
    m['rates'] = {c: [float(by_id[c, k]['engine_tps']) for k in BASE]
                  for c in ('mtp', 'dflash')}
    m['latency_ms'] = {}
    for label, keys, length in [('short', SHORT, 72), ('prefix', PREFIX, 2205)]:
        for c in ('first', 'again'):
            for v in select(c, keys):
                require(int(v['input_tokens']) == length and v['finish'] == 'length', 'latency cohort')
        left, right = (med(c, keys, 'first_s') for c in ('first', 'again'))
        m['latency_ms'][label] = dict(tokens=length, pairs=len(keys),
                                      first=round(left*1000, 2), again=round(right*1000, 2),
                                      reduction_pct=round(100*(1-right/left), 1))
    m['korean_s'] = {}
    for c in ('first', 'again'):
        require(all(v['finish'] == 'stop' and v['visible_s'] for v in select(c, KO)), 'missing prose')
        m['korean_s'][c] = [round(med(c, KO, k), 6) for k in ('first_s', 'visible_s', 'wall_s')]
    m['korean_pairs'] = len(KO)
    require(all(v['input_tokens'] == '5636' and v['visible_s'] for c in ('first', 'changed')
                for v in select(c, FOLLOW)), 'follow-up cohort')
    m['follow_s'] = [[float(by_id[c, k]['wall_s']) for c in ('first', 'changed')] for k in FOLLOW]
    # The separate editor tests are not part of the inference corpus.
    edits = json.loads((ROOT / 'data/editing.json').read_text(encoding='utf-8'))
    budget, local, delays = edits['budget_s'], edits['local_s'], edits['delays_s']
    require(budget == 4 and len(local) == 3 and all(0 < x < budget for x in local), 'edit samples')
    require(set(delays) == {'late', 'catalog', 'shared', 'trickle'} and
            all(budget <= x < 4.5 for x in delays.values()) and edits['retained'] == len(delays),
            'isolated timeout samples')
    m['editing_median_s'] = median(local)
    m['editing'] = edits
    return m


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--render', action='store_true', help='write all charts in both languages')
    args = parser.parse_args()
    rows = load()
    m = report(rows)
    payload = json.dumps(m, indent=2, sort_keys=True)
    print(payload)
    if args.render:
        (ROOT / 'data/summary.json').write_text(payload+'\n', encoding='utf-8')
    if args.check:
        require(m == json.loads((ROOT / 'data/summary.json').read_text(encoding='utf-8')), 'snapshot drift')
    for lang in ('ko', 'en'):
        for name in NAMES:
            path = ROOT / 'assets' / lang / (name+'.svg')
            text = chart(m, name, lang)
            if args.render:
                path.write_text(text, encoding='utf-8')
            if args.check:
                require(path.read_text(encoding='utf-8') == text, 'chart drift')


if __name__ == '__main__':
    main()
