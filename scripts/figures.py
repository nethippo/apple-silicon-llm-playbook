"""Static, self-contained SVG figures. Values come from reproduce.report()."""
from html import escape

NAMES = ('cache-latency', 'visible-text', 'decoding', 'first-token', 'editing')
NAVY, MUTED, BLUE, TEAL, LIGHT = '#102c45', '#415c72', '#2b55a2', '#00746c', '#e6eef3'
AMBER = '#a35113'


class Sheet:
    def __init__(self, number, title, subtitle, desc, height, accent=TEAL):
        self.height = height
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="{height}" '
            f'viewBox="0 0 1000 {height}" role="img" aria-labelledby="title desc">',
            f'<title id="title">{escape(title)}</title><desc id="desc">{escape(desc)}</desc>',
            '<g font-family="-apple-system, BlinkMacSystemFont, Segoe UI, Arial, sans-serif" '
            'style="font-variant-numeric:tabular-nums">',
            f'<rect x="1" y="1" width="998" height="{height-2}" rx="22" '
            'stroke="#c9d8e2" stroke-width="2" fill="#f9fbfd"/>']
        self.box(36, 31, 46, 34, accent, 7)
        self.text(59, 55, f'{number:02}', 19, '#fff', 750, 'middle')
        self.text(98, 57, title, 32, NAVY, 740)
        self.text(38, 101, subtitle, 21, MUTED)
        self.box(38, 124, 924, 2, LIGHT)

    def box(self, x, y, w, h, color, radius=0):
        self.parts.append(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" '
                          f'rx="{radius}" fill="{color}"/>')

    def dot(self, x, y, r, color):
        self.parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r}" fill="{color}"/>')

    def text(self, x, y, value, size=22, color=NAVY, weight=520, anchor='start'):
        self.parts.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
                          f'font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>')

    def bar(self, x, y, width, value, maximum, color, h=24):
        if not 0 <= value <= maximum:
            raise ValueError('scale exceeded')
        self.box(x, y, width, h, LIGHT, 5)
        self.box(x, y, width*value/maximum, h, color, 5)

    def end(self, note, source='runs.csv'):
        self.box(38, self.height-65, 924, 2, LIGHT)
        self.text(38, self.height-26, note, 19, MUTED, 550)
        self.text(962, self.height-26, source, 18, MUTED, 620, 'end')
        return '\n'.join(self.parts+['</g></svg>'])+'\n'


def follow(m, ko):
    labels = ('최초 요청', '후속 요청') if ko else ('First request', 'Follow-up')
    times = [m['first'], m['changed']]
    desc = ' · '.join(f'{k}: {t:.3f} s' for k, t in zip(labels, times))
    s = Sheet(1, '같은 문서의 후속 요청' if ko else 'Follow-up on the same document',
              '완료 시간 중앙값  ·  2쌍  ·  입력 5,636토큰 중 4,096토큰 재사용' if ko else
              'Median completion  ·  2 pairs  ·  4,096 of 5,636 input tokens reused', desc, 428)
    for i, (label, value, color) in enumerate(zip(labels, times, (BLUE, TEAL))):
        y = 158+i*67
        s.text(38, y+25, label, 23, NAVY, 650)
        s.bar(224, y, 456, value, 4, color, 34)
        s.text(814, y+26, f'{value:.3f} s', 25, color, 730, 'end')
    s.box(837, 149, 127, 123, '#dff2ee', 12)
    s.text(900, 203, f"−{m['saved_pct']:.1f}%", 27, TEAL, 740, 'middle')
    s.text(900, 235, '완료 시간' if ko else 'elapsed', 19, TEAL, 620, 'middle')
    for i, (a,b) in enumerate(m['follow_s']):
        label = ('문서' if ko else 'Doc')+f' {i+1}'
        s.text(39+i*470, 326, f'{label}    {a:.5f} s  →  {b:.5f} s', 21, MUTED, 600)
    return s.end('동일한 캐시 정책 안에서 비교한 결과입니다.' if ko else
                 'Both requests used the same cache policy.')


def visible(m, ko):
    labels = ('첫 토큰', '첫 본문', '응답 완료') if ko else ('First token', 'First text', 'Complete')
    cols = ('최초 요청', '동일 요청 반복') if ko else ('Initial request', 'Exact repeat')
    vals = [m['korean_s'][c] for c in ('first', 'again')]
    desc = ' / '.join(labels)+' · '+'; '.join(', '.join(f'{v:.4f} s' for v in row) for row in vals)
    s = Sheet(2, '한국어 응답의 세 시점' if ko else 'Three milestones in a Korean reply',
              '로컬 API  ·  한국어 문항 2쌍  ·  요청 시작부터 각 시점까지의 중앙값' if ko else
              'Local API  ·  2 Korean pairs  ·  medians measured from request start', desc, 472)
    for j, col in enumerate(cols):
        x, color = 235+j*380, (BLUE, TEAL)[j]
        s.text(x, 174, col, 23, color, 700)
        for i, v in enumerate(vals[j]):
            y = 202+i*70
            if not j:
                s.text(38, y+23, labels[i], 23, NAVY, 620)
            s.bar(x, y+3, 213, v, 2, color)
            s.text(x+346, y+24, f'{v:.4f} s', 23, color, 680, 'end')
    return s.end('같은 시간축의 관측값이며 각 시간을 합산하지 않습니다.' if ko else
                 'All three milestones start at dispatch. Do not add them.')


def decoding(m, ko):
    n = len(m['rates']['mtp'])
    desc = f"MTP {m['mtp']:.2f} tok/s · DFlash2 {m['dflash']:.2f} tok/s"
    s = Sheet(3, 'MTP와 DFlash2의 생성 속도' if ko else 'MTP and DFlash2 generation rates',
              f'엔진 속도  ·  {n}쌍  ·  점은 개별 요청, 세로선은 중앙값' if ko else
              f'Engine rate  ·  {n} pairs  ·  dots show requests, vertical marks show medians',
              desc, 466, BLUE)
    for tick in (100, 120, 140, 160, 180, 200):
        x = 190 + (tick-100)*5.8
        s.box(x, 155, 1.5, 165, '#d6e1e9')
        s.text(x, 349, tick, 19, MUTED, 560, 'middle')
    for i,(key,label,color) in enumerate([('mtp','MTP',BLUE),('dflash','DFlash2',TEAL)]):
        y = 195+i*84
        s.text(38,y+8,label,24,NAVY,680)
        vals = sorted(m['rates'][key])
        if min(vals) < 100 or max(vals) > 200:
            raise ValueError('rate outside axis')
        s.box(190+(min(vals)-100)*5.8, y-1, (max(vals)-min(vals))*5.8, 2, '#98adbf')
        last = [-1000]*5
        for value in vals:
            x = 190+(value-100)*5.8
            lane = next(i for i, prev in enumerate(last) if x-prev > 14)
            last[lane] = x
            s.dot(x, y+(0,-14,14,-28,28)[lane], 6, color)
        s.box(188+(m[key]-100)*5.8, y-34, 4, 68, NAVY, 2)
        s.text(962,y+8,f'{m[key]:.2f} tok/s',23,color,720,'end')
    s.text(38,384, f"DFlash2 우세 {m['dflash_faster']}/{n}쌍  ·  MTP의 캐시 복원량은 미확인입니다." if ko else
           f"DFlash2 led in {m['dflash_faster']}/{n} pairs. MTP cache restoration is unknown.",20,MUTED)
    return s.end(f"{m['empty_pairs']}쌍은 양쪽 모두 본문 없이 출력 한도에 도달했습니다." if ko else
                 f"In {m['empty_pairs']} pairs both runs hit the cap without visible prose.")


def first_token(m, ko):
    groups = list(m['latency_ms'][k] for k in ('short', 'prefix'))
    desc = '; '.join(f"{g['tokens']}: {g['first']:.2f} ms → {g['again']:.2f} ms" for g in groups)
    s = Sheet(4, '입력 길이별 첫 토큰 대기 시간' if ko else 'First-token latency by input length',
              '동일 입력 반복  ·  중앙값  ·  밀리초  ·  짧을수록 빠릅니다.' if ko else
              'Exact repeats  ·  median milliseconds  ·  lower is faster', desc, 490)
    for j,label in enumerate(('최초 요청','동일 반복') if ko else ('First request','Exact repeat')):
        s.box(38+j*225,150,23,17,(BLUE,TEAL)[j],3)
        s.text(71+j*225,166,label,21,NAVY,640)
    for i,g in enumerate(groups):
        y=199+i*116
        s.text(38,y+25,format(g['tokens'],',')+('토큰' if ko else ' tokens'),23,NAVY,670)
        s.text(38,y+60,str(g['pairs'])+('쌍' if ko else ' pairs'),20,MUTED)
        for j,key in enumerate(('first','again')):
            value=g[key]
            s.bar(221,y+37*j,441,value,1300,(BLUE,TEAL)[j],23)
            s.text(820,y+20+37*j,f'{value:,.2f} ms',22,(BLUE,TEAL)[j],670,'end')
        s.text(960,y+41,f"−{g['reduction_pct']:.1f}%",25,TEAL,720,'end')
    return s.end('모든 요청은 192토큰에서 종료됐습니다. 첫 본문과 구분합니다.' if ko else
                 'All runs hit the 192-token cap. First token is not first visible text.')


def editing(m, ko):
    v=m['editing']
    delay=v['delays_s']
    names=('모델 목록 지연','교정 응답 지연','두 단계 누적','분할 수신') if ko else (
           'Model lookup','Edit response','Combined wait','Slow chunks')
    pairs = [(('실측 ' if ko else 'Sample ')+str(i+1), k) for i,k in enumerate(v['local_s'])]
    pairs += list(zip(names,[delay[k] for k in ('catalog','late','shared','trickle')]))
    desc='; '.join(f'{label}: {value} s' for label,value in pairs)
    s=Sheet(5, '한국어 교정과 시간 초과' if ko else 'Korean editing under a shared wait limit',
            '교정 대기 한도 4초  ·  막대는 후처리까지 포함한 경과 시간입니다.' if ko else
            '4 s wait limit  ·  durations include callback overhead', desc, 716, AMBER)
    for i,(label,value) in enumerate(pairs):
        y=190+i*48+(57 if i>=3 else 0)
        if i in (0,3):
            tag = (('로컬 교정 성공  ·  3건' if ko else 'Successful local edits  ·  3 trials') if i==0 else
                   ('격리 HTTP 지연 시험  ·  4건' if ko else 'Isolated HTTP delays  ·  4 trials'))
            s.text(38,y-19,tag,21,TEAL if i==0 else AMBER,700)
        s.text(38,y+20,label,21,NAVY,620)
        s.bar(257,y,546,value,4.5,TEAL if i<3 else AMBER,23)
        s.text(962,y+20,format(value,'.3f' if i<3 else '.4f')+' s',22,NAVY,680,'end')
    limit=257+546*v['budget_s']/4.5
    s.box(limit-1.5,180,3,390,NAVY)
    s.text(round(limit),164,'4 s',20,NAVY,700,'middle')
    s.text(38,616,f"로컬 중앙값 {m['editing_median_s']:.3f}초   ·   지연 시험 원문 보존 {v['retained']}/4건" if ko else
           f"Local median {m['editing_median_s']:.3f} s   ·   Draft preserved in {v['retained']}/4 delay tests",20,NAVY,650)
    return s.end('기록용 어댑터 기준입니다. 단말 수신 시간은 측정하지 않았습니다.' if ko else
                 'Recording adapter only. Device delivery was not measured.', 'editing.json')


def chart(m, mode, lang):
    builders = dict(zip(NAMES, (follow, visible, decoding, first_token, editing)))
    if lang not in ('ko', 'en'):
        raise ValueError('unsupported language')
    return builders[mode](m, lang == 'ko')
