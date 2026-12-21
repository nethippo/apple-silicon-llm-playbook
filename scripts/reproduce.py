"""Offline recomputation of the fixed synthetic snapshot. No inference or HTTP."""
import argparse
import csv
import json
import math
from pathlib import Path
from statistics import median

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
    return m


def chart(m, mode, lang):
    ko = lang == 'ko'
    if mode == 'decoding':
        title = '가속 방식별 생성 속도' if ko else 'Generation by decoding method'
        sub = '공통 16쌍 · 엔진 중앙값 · 캐시 조건 다름' if ko else '16 pairs · engine medians · unequal cache evidence'
        bars = [('MTP', m['mtp']), ('DFlash2', m['dflash'])]
        ceil, fmt = 180, '.2f'
        note = '11쌍은 본문 없이 상한 종료' if ko else '11 pairs hit the cap without visible text'
        unit = 'tok/s'
    else:
        title = '같은 자료에 새 질문' if ko else 'New question, same document'
        sub = '두 쌍 · 5,636토큰 입력 · 4,096토큰 재사용' if ko else '2 pairs · 5,636 input tokens · 4,096 reused'
        bars = [('처음' if ko else 'First', m['first']), ('후속' if ko else 'Follow-up', m['changed'])]
        ceil, fmt = 4, '.3f'
        note = '같은 구성 내 완료 시간 중앙값' if ko else 'Median completion within one configuration'
        unit = 's'
    lines = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 860 296" width="860" height="296" role="img">',
             f'<title>{title}</title>', '<rect width="860" height="296" rx="16" fill="#eff5fa"/>',
             '<g fill="#102c48" font-family="system-ui, sans-serif" font-weight="600">',
             f'<text x="32" y="48" font-size="30">{title}</text>',
             f'<text x="32" y="84" font-size="20">{sub}</text>']
    for i, (label, value) in enumerate(bars):
        y, w = 109 + i*58, round(480*value/ceil, 1)
        color = ('#225597', '#006f66')[i]
        lines.extend([f'<text x="32" y="{y+28}" font-size="22">{label}</text>',
                      f'<rect x="176" y="{y}" width="480" height="38" rx="6" fill="#dbe5ee"/>',
                      f'<rect x="176" y="{y}" width="{w}" height="38" rx="6" fill="{color}"/>',
                      f'<text x="832" y="{y+28}" text-anchor="end" font-size="23">{value:{fmt}} {unit}</text>'])
    lines.append(f'<text x="32" y="259" font-size="20">{note}</text></g></svg>')
    return '\n'.join(lines)+'\n'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument('--check', action='store_true')
    mode.add_argument('--render', action='store_true', help='write four chart SVGs')
    args = parser.parse_args()
    rows = load()
    m = report(rows)
    print(json.dumps(m, indent=2, sort_keys=True))
    if args.check:
        require(m == json.loads((ROOT / 'data/summary.json').read_text(encoding='utf-8')), 'snapshot drift')
    for lang in ('ko', 'en'):
        for name in ('decoding', 'cache-latency'):
            path = ROOT / 'assets' / lang / (name+'.svg')
            text = chart(m, name, lang)
            if args.render:
                path.write_text(text, encoding='utf-8')
            if args.check:
                require(path.read_text(encoding='utf-8') == text, 'chart drift')


if __name__ == '__main__':
    main()
