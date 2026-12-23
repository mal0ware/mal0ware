# Builds the profile README: assets/*.svg (a print copy and a safelight copy of each image),
# README.md and preview.html.
#
#   python tools/build.py            writes into the folder above tools/
#   python tools/build.py <folder>   writes somewhere else
#
# It needs Python 3.12 with fontTools, and the site's four font files (see engine.py).
# To change a number or a sentence, edit the DATA block below and run it again.
# The same block feeds the images, their alt text and the text table, so they cannot drift apart.
import sys, os, math, random, shutil, html, re
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from engine import *

OUT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.path.dirname(HERE)
ASSETS = os.path.join(OUT, 'assets')
os.makedirs(ASSETS, exist_ok=True)
# The hero is never redrawn. It is assets/banner.gif. Set MAL0_BANNER to copy it in from somewhere else.
BANNER_SRC = os.environ.get('MAL0_BANNER') or os.path.join(ASSETS, 'banner.gif')
if not os.path.isfile(BANNER_SRC):
    raise SystemExit('No hero found. Put banner.gif in assets/ or set MAL0_BANNER to its path.')

# ====================================================================== DATA
# Every number on the page is here. "src" is what the reader sees in the text table.
# "seen" is the commit the number was read from, for whoever edits this file next.

PERSON = dict(
    name='Mal', handle='mal0ware',
    school='NJIT, B.S. Computer Science, expected May 2029',
    place='Wood-Ridge, NJ',
    statement='I\u2019m very good at solving problems with AI tools.',
    builds='AI agents, MCP servers, evals, and the systems under them.',
    stamp_big='AVAILABLE', stamp_small='SUMMER 2027 \u00b7 AI ENGINEERING INTERN',
)
ROUTES = [('01', 'SITE', 'mal0ss.com', 'https://mal0ss.com/'),
          ('02', 'RESUME', 'mal0ss.com/resume', 'https://mal0ss.com/resume'),
          ('03', 'LINKEDIN', 'in/mal0ware', 'https://linkedin.com/in/mal0ware'),
          ('04', 'EMAIL', 'mal0ss.network@gmail.com', 'mailto:mal0ss.network@gmail.com')]

# Part 1. Four public repos, half width each.
AGENTS = [
    dict(key='orpheus', name='Orpheus', kind='MCP SERVER \u00b7 PYTHON, LUA',
         what='AI agents inside a live REAPER session.',
         num='80', unit=['tools an agent', 'can call'], mark='circle',
         desc='An MCP server for REAPER, a digital audio workstation. It reads the project, analyzes audio '
              '(tempo, key, chords, stems, lyrics) and writes tracks, MIDI and effects back.',
         foot=('fact', '1,500+ PYTHON TESTS \u00b7 750+ LUA CHECKS', '1,500+ Python tests and 750+ Lua checks.'),
         link='github.com/mal0ware/Orpheus', url='https://github.com/mal0ware/Orpheus',
         fig='orpheus', cap='80 TOOLS, ONE CELL EACH',
         nums='80 tools in the default profile. 1,500+ Python tests and 750+ Lua checks.',
         src='README status block: 80 tools, 1,681 Python tests and 758 Lua checks, re-checked 2026-12-16.',
         seen='Orpheus main f930e61, README lines 24 to 26, read 2026-12-23'),
    dict(key='kaizen', name='Kaizen', kind='AI AGENT \u00b7 PYTHON',
         what='A personal AI agent with an approval gate.',
         num='425', unit=['tests, plus a', 'scenario eval suite'], mark='underline',
         desc='It learns my preferences from conversation and proposes changes to itself. Nothing changes '
              'until I approve it. Each message goes to a local, cheap or frontier model.',
         foot=('note', 'built and tested. not deployed yet.', 'Built and tested. Not deployed yet.'),
         link='github.com/mal0ware/Kaizen', url='https://github.com/mal0ware/Kaizen',
         fig='kaizen', cap='THE APPROVAL GATE',
         nums='425 tests, plus scenario evals that read the agent\u2019s state after a short conversation.',
         src='README, Status: 425 tests, of which 422 need no infrastructure and run in CI. README, Evals: 55 scenarios pass in CI, with 1 known gap listed.',
         seen='Kaizen master d055760, README lines 154 and 207, read 2026-12-23'),
    dict(key='agon', name='agon', kind='LLM EVAL \u00b7 PYTHON',
         what='Do debating AI agents beat a simple vote?',
         stamp='MOSTLY NO', unit=['at the same', 'token budget'], mark='stamp',
         desc='On 250 true-or-false claims about SEC filings, debate led a majority vote by 1.0 to 2.8 points '
              'and no gap survived correction. Five-line answers beat two-line ones by 16 to 24 points.',
         foot=('note', 'I published the null result.', 'I published the null result.'),
         about='Do debating AI agents beat a simple vote? A study on two small local models, at the same budget of generated tokens.',
         link='github.com/mal0ware/agon', url='https://github.com/mal0ware/agon',
         fig='agon', cap='ACCURACY, GEMMA4 E4B',
         bars=[('VOTE OF 6', 77.2), ('DEBATE', 80.0), ('DEBATE, 5 LINES', 97.6)],
         nums='A two-round debate of three agents against a majority vote of six answers, on 250 claims. '
              'Debate led by 1.0 to 2.8 points, and no gap survived a multiple-testing correction. '
              'Five-line answers scored 16 to 24 points above two-line ones.',
         src='README tables and results/comparisons.md. `uv run python scripts/reproduce.py` replays the logged model calls and rebuilds every table.',
         seen='agon main e8e0812, README lines 7 to 21, read 2026-12-23. The figure uses the gemma4 e4b row.'),
    dict(key='oneiros', name='Oneiros', kind='WORLD MODEL \u00b7 PYTORCH, MCP',
         what='A small world model, exposed as MCP tools.',
         num='95%', unit=['of goals reached.', 'Random actions: 20%.'], mark='box',
         desc='It learns how a small 2D test world moves, predicts the next latent state with no pixel '
              'reconstruction, and plans in latent space.',
         foot=('fact', 'TRAINS IN ABOUT 20 S ON A CPU', 'It trains in about 20 seconds on a CPU.'),
         link='github.com/mal0ware/Oneiros', url='https://github.com/mal0ware/Oneiros',
         fig='oneiros', cap='20 SEEDED RUNS, ONE CELL EACH', cells=(19, 4, 20),
         nums='The planner reached the goal in 19 of 20 seeded runs (95%). Random actions reached it in 4 of 20 (20%). '
              'The test world is a small 2D one. Training takes about 20 seconds on a CPU.',
         src='README, Verified results. `python -m oneiros.demo_agent --seed 0 --k 20` prints both rates.',
         seen='Oneiros main 1f86ea7, README, read 2026-12-23. The demo command was re-run the same night: 95% and 20%.'),
]

# Part 2. The flagship, full width. Private repo, so the card opens the site.
HERMES = dict(
    key='hermes', name='Hermes',
    sub='Event-driven trading platform. Python asyncio, Rust, TypeScript.',
    num='9,900', unit='automated tests', unit2='across about 670 files, on a 3-version CI matrix',
    note='recounted 2026-11-27',
    method='I built it alone with multi-agent AI workflows: 19-agent audit programs and adversarial review gates.',
    strip=[('260+', ['EVENT TYPES ON', 'A TYPED BUS']),
           ('~90', ['SERVICES']),
           ('0.95', ['DEFLATED SHARPE RATIO', 'A STRATEGY MUST CLEAR']),
           ('+9.2%', ['ONE LIVE IPO TRADE.', 'ENTRY AUTOMATED, EXIT BY HAND.'])],
    margin='one trade. it shows the execution works and nothing more.',
    url='https://mal0ss.com/markets', link='mal0ss.com/markets',
    nums='About 9,900 automated tests across about 670 files. 260+ event types, about 90 services. '
         'A strategy must clear a Deflated Sharpe ratio of 0.95 before it may trade real money by itself. '
         'One live IPO trade closed 9.2% above the opening cross.',
    src='Private repo. Counted on 2026-11-27: 9,987 test functions in 670 files, 265 event classes, 88 service modules.',
    seen='Private repo, count of 2026-11-27. The trade is the one described in the profile README of 2026-11-26.')
# Shown as text under the Hermes card. His own sentences from the profile README that is live today.
HERMES_STORY = ('It has made money once. On 12 June 2026 it bought 41 shares of the SpaceX IPO at $150 in Nasdaq\'s opening '
                'auction, and I sold them by hand at about $163.80, a gain of $566. That is one trade, so it shows the '
                'execution works and nothing more. No strategy has yet passed the tests Hermes requires before it may trade '
                'real money by itself, and that lane is locked in code until one does.')

# Part 3. Three public repos, a third of the width each.
SYSTEMS = [
    dict(key='singularity', name='Singularity', kind='RENDERER \u00b7 C++20',
         what='A black hole, rendered in real time.',
         rows=[('4', ['GPU backends: Metal,', 'Vulkan, WebGPU, CUDA'])],
         desc='One light ray per pixel through Schwarzschild and Kerr spacetime.',
         link='RUN IT IN YOUR BROWSER', url='https://mal0ware.github.io/Singularity/', where='mal0ware.github.io/Singularity',
         fig='singularity', cap='ONE LIGHT RAY PER PIXEL',
         nums='4 GPU backends: Metal, Vulkan, WebGPU and CUDA. The WebGPU build runs in the browser.',
         src='README, backends table. The demo is the card\u2019s link.',
         seen='Singularity main aa94eb4, README lines 7, 11 and 38, read 2026-12-23. Three backends share the C++ core and WebGPU is a hand port, so the card does not say one shared core.'),
    dict(key='agora', name='agora', kind='MATCHING ENGINE \u00b7 RUST',
         what='An order book that replays a Nasdaq day.',
         rows=[('7.9M', ['messages a second,', 'on one core'])],
         desc='268.7 million messages for 8,906 stocks. The share ledger balances exactly at the close.',
         link='github.com/mal0ware/agora', url='https://github.com/mal0ware/agora', where='github.com/mal0ware/agora',
         fig='agora', cap='THIS BAR FILLS IN 34.2 S, THE REAL RUN TIME', seconds=34.2,
         nums='268.7 million ITCH 5.0 messages for 8,906 stocks in 34.2 seconds on one core, the median of ten runs. '
              'That is 7.9 million messages a second.',
         src='README, first paragraph, and results/*.csv.',
         seen='agora main 20a4974, README line 13, read 2026-12-23'),
    dict(key='procrustes', name='procrustes', kind='STATISTICS \u00b7 PYTHON',
         what='Tests a backtest for overfitting.',
         rows=[('0.7%', ['false passes when', 'no rule has an edge']),
               ('11%', ['of planted Sharpe', 'ratios of 1 caught'])],
         desc=None,
         about='Tools that check whether a backtest was stretched to fit: the deflated Sharpe ratio, the probability of backtest overfitting, purged cross-validation and multiple-testing adjustments.',
         link='github.com/mal0ware/procrustes', url='https://github.com/mal0ware/procrustes', where='github.com/mal0ware/procrustes',
         fig='procrustes', cap='118 RULES, NO EDGE \u00b7 SCHEMATIC', rules=118,
         nums='On 118 correlated trend rules with no real edge, the deflated Sharpe ratio passed a winner 0.7% of the time. '
              'It caught a planted Sharpe ratio of 1 only 11% of the time.',
         src='README, The result, and results/family.md.',
         seen='procrustes main fc64dfb, README lines 11 to 13, read 2026-12-23'),
]

# Real text under the buttons, in his voice.
INTRO = ('Hi, I\'m Mal (mal0ware), a computer science student at NJIT. I\'m looking for an AI engineering internship '
         'for summer 2027. Everything below is a solo project, and every card is a link.')
# Short list at the bottom. Only things whose one-line description was checked tonight.
ALSO = [
    ('anansi', 'https://github.com/mal0ware/anansi', 'a Claude Code plugin and CLI that fetches YouTube transcripts'),
    ('Kiroku', 'https://github.com/mal0ware/Kiroku', 'a concurrent C++20 YouTube transcript CLI with a local web UI'),
]
ALSO_TAIL = ('At the SocialX Lab at NJIT in spring 2026 I ran participant interviews, coded the data and co-wrote '
             'sections of a paper submitted to CHI PLAY.')

# Page order. Move 'flagship' to the front to open with Hermes. Letters follow the order.
ORDER = ['agents', 'flagship', 'systems']
PARTS = dict(
    agents=('AGENTS AND EVALS', 'FOUR PUBLIC REPOS \u00b7 EACH CARD OPENS ITS REPO'),
    flagship=('THE FLAGSHIP', 'PRIVATE REPO \u00b7 THE CARD OPENS MY SITE'),
    systems=('SYSTEMS AND PROOF', 'THREE PUBLIC REPOS'),
)

_letters = iter('ABCDEFGHIJ')
for part in ORDER:
    for e in (AGENTS if part == 'agents' else [HERMES] if part == 'flagship' else SYSTEMS):
        e['k'] = next(_letters)
ALL = sorted(AGENTS + [HERMES] + SYSTEMS, key=lambda e: e['k'])

# ====================================================================== the two lights
TH = {
 'light': dict(id='light', paper='#F4EFE4', paper2='#E7DFCF', ink='#221B3D', ink2='#564B6B', ink3='#857C94',
               rule_o='0.2', accent='#7800F0', tab='#7800F0', tabtext='#F8F3EA', pencil='#E0521F', redact='#221B3D',
               stamp='#7800F0', copy='COPY 1 OF 2, PRINT', grain='#221B3D', grain_o=0.13, edge='#221B3D', edge_o='0.28'),
 'dark': dict(id='dark', paper='#130C20', paper2='#0B0714', ink='#F0EAFB', ink2='#BDB1D4', ink3='#8C7EAA',
              rule_o='0.26', accent='#B985FF', tab='#7800F0', tabtext='#F6F0FF', pencil='#FFB347', redact='#000000',
              stamp='#C77DFF', copy='COPY 2 OF 2, SAFELIGHT', grain='#C77DFF', grain_o=0.2, edge='#A855F7', edge_o='0.55'),
}
# The figures are the same in both lights. They are photographs clipped into the file.
FIG = dict(bg='#0B0713', line='#C77DFF', dim='#6B46B5', faint='#342058', amber='#FFB347', white='#F2ECFF')

# ====================================================================== components
def back_sheet(x, y, w, h, th, rot=-0.6):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" fill="{th["paper2"]}" stroke="{th["edge"]}" '
            f'stroke-opacity="{th["edge_o"]}" transform="rotate({rot} {x+w/2} {y+h/2})"/>')

def paper(d, th):
    return f'<path d="{d}" fill="{th["paper"]}" fill-rule="evenodd" stroke="{th["edge"]}" stroke-opacity="{th["edge_o"]}"/>'

def tab(doc, x, y, w, h, label_, th):
    d = f'M{x} {y+h}V{y+4}Q{x} {y} {x+4} {y}H{x+w-13}L{x+w} {y+h}Z'
    return (f'<path d="{d}" fill="{th["tab"]}"/>'
            + doc.text(x + 12, y + h/2 + 3.6, label_, 'M6', 9.5, th['tabtext'], track=0.16))

def tab_w(label_):
    return measure(label_, 'M6', 9.5, 0.16) + 12 + 24

def rule(x1, y, x2, th, dash=None, o=None):
    da = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<path d="M{fmt(x1)} {fmt(y)}H{fmt(x2)}" stroke="{th["ink"]}" stroke-opacity="{o or th["rule_o"]}"{da}/>'

def label(doc, x, y, s, th, color=None, size=8.5, anchor='start', face='M6', track=0.16):
    return doc.text(x, y, s, face, size, color or th['ink3'], anchor=anchor, track=track)

def stamp(doc, cx, cy, w, h, big, small, th, rot, delay, seed, bmax=36):
    """rubber stamp: double border, worn ink, lands once when the image loads"""
    mid = doc.uid('m')
    r = random.Random(seed)
    sp = ''.join(f'M{fmt(cx - w/2 - 6 + r.random()*(w+12))} {fmt(cy - h/2 - 6 + r.random()*(h+12))}h{fmt(0.4 + r.random()*2.2)}'
                 for _ in range(int(150 * w * h / 17760) + 30))
    sc = ''.join(f'M{fmt(cx - w/2 + r.random()*w)} {fmt(cy - h/2 + r.random()*h)}l{fmt(6 + r.random()*16)} {fmt(-2 + r.random()*4)}'
                 for _ in range(7))
    doc.defs.append(f'<mask id="{mid}" maskUnits="userSpaceOnUse" x="{fmt(cx-w/2-10)}" y="{fmt(cy-h/2-10)}" width="{fmt(w+20)}" height="{fmt(h+20)}">'
                    f'<rect x="{fmt(cx-w/2-10)}" y="{fmt(cy-h/2-10)}" width="{fmt(w+20)}" height="{fmt(h+20)}" fill="#fff"/>'
                    f'<path d="{sp}" stroke="#000" stroke-width="1.15" stroke-linecap="round" fill="none"/>'
                    f'<path d="{sc}" stroke="#000" stroke-width="0.7" stroke-linecap="round" fill="none"/></mask>')
    c = th['stamp']
    k = h / 80
    bsz = bmax
    bw = measure(big, 'D8', bsz, 0.05)
    pad = 34 * max(k, 0.6)
    if bw > w - pad: bsz *= (w - pad) / bw
    inner = (f'<rect x="{fmt(cx-w/2)}" y="{fmt(cy-h/2)}" width="{w}" height="{h}" rx="{fmt(7*k+1)}" fill="none" stroke="{c}" stroke-width="{fmt(2.2+k)}"/>'
             f'<rect x="{fmt(cx-w/2+4+2*k)}" y="{fmt(cy-h/2+4+2*k)}" width="{fmt(w-8-4*k)}" height="{fmt(h-8-4*k)}" rx="{fmt(3.5*k+.5)}" fill="none" stroke="{c}" stroke-width="1.1"/>')
    if small:
        ssz = 8.2
        smw = measure(small, 'M6', ssz, 0.12)
        if smw > w - 30: ssz *= (w - 30) / smw
        inner += (doc.text(cx, cy + 7, big, 'D8', bsz, c, anchor='middle', track=0.05)
                  + doc.text(cx, cy + h/2 - 13.5, small, 'M6', ssz, c, anchor='middle', track=0.12))
    else:
        inner += doc.text(cx, cy + bsz * 0.36, big, 'D8', bsz, c, anchor='middle', track=0.05)
    doc.css.append(f'.slam{{transform-box:fill-box;transform-origin:center;animation:slam .5s {fmt(delay)}s cubic-bezier(.2,1.4,.4,1) backwards}}'
                   '@keyframes slam{from{opacity:0;transform:scale(2.1)}55%{opacity:1}to{opacity:1;transform:scale(1)}}')
    return f'<g class="slam"><g transform="rotate({rot} {fmt(cx)} {fmt(cy)})" opacity="0.92"><g mask="url(#{mid})">{inner}</g></g></g>'

def drawn(doc, d, color, sw, delay=1.0, period=22, op=0.95, cap='round'):
    """a pencil stroke that draws itself, rests, and is drawn again every `period` seconds"""
    cls = doc.uid('pc')
    doc.css.append(f'.{cls}{{animation:{cls} {period}s {fmt(delay)}s ease-in-out infinite backwards}}'
                   f'@keyframes {cls}{{0%{{stroke-dasharray:100 100;stroke-dashoffset:100;opacity:0}}'
                   f'0.4%{{stroke-dasharray:100 100;stroke-dashoffset:99;opacity:{op}}}'
                   f'5%{{stroke-dasharray:100 100;stroke-dashoffset:0;opacity:{op}}}'
                   f'95%{{stroke-dasharray:100 100;stroke-dashoffset:0;opacity:{op}}}'
                   f'100%{{stroke-dasharray:100 100;stroke-dashoffset:0;opacity:0}}}}')
    return (f'<path class="{cls}" pathLength="100" d="{d}" fill="none" stroke="{color}" stroke-width="{sw}" '
            f'stroke-linecap="{cap}" stroke-linejoin="round" opacity="{op}"/>')

def pencil(doc, cx, cy, rx, ry, th, seed, delay=1.0, period=22, sw=2.3):
    return drawn(doc, pencil_loop(cx, cy, rx, ry, seed), th['pencil'], sw, delay, period)

def _smooth(pts):
    d = f'M{fmt(pts[0][0])} {fmt(pts[0][1])}'
    for i in range(len(pts) - 1):
        p0 = pts[max(i - 1, 0)]; p1 = pts[i]; p2 = pts[i + 1]; p3 = pts[min(i + 2, len(pts) - 1)]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f'C{fmt(c1[0])} {fmt(c1[1])} {fmt(c2[0])} {fmt(c2[1])} {fmt(p2[0])} {fmt(p2[1])}'
    return d

def underline2(doc, x1, x2, y, th, seed, delay=1.0, period=22, sw=2.3):
    """a quick double underline: out, and back a little lower"""
    r = random.Random(seed); n = 5
    out = [(x1 + (x2 - x1) * i / n, y + r.uniform(-1.1, 1.1) - 1.6 * i / n) for i in range(n + 1)]
    back = [(x2 - 6 - (x2 - x1 - 14) * i / n, y + 5.2 + r.uniform(-1.0, 1.0) - 1.2 * (1 - i / n)) for i in range(n + 1)]
    return drawn(doc, _smooth(out + back), th['pencil'], sw, delay, period)

def boxed(doc, x1, y1, x2, y2, th, seed, delay=1.0, period=22, sw=2.2):
    """a quick pencil box drawn in one go, ending a little past where it started"""
    r = random.Random(seed); j = lambda a=1.4: r.uniform(-a, a)
    d = (f'M{fmt(x1-4)} {fmt(y1+j())}L{fmt(x2+j())} {fmt(y1-1.5+j())}L{fmt(x2+1.5+j())} {fmt(y2+j())}'
         f'L{fmt(x1+j())} {fmt(y2+1.5+j())}L{fmt(x1-1+j())} {fmt(y1-5)}')
    return drawn(doc, d, th['pencil'], sw, delay, period)

def hand(doc, x, y, s, th, size=12, anchor='start', rot=-1.6):
    """a note in his handwriting"""
    return f'<g transform="rotate({rot} {fmt(x)} {fmt(y)})">' + doc.text(x, y, s, 'PM', size, th['pencil'], anchor=anchor) + '</g>'

def photo(doc, x, y, w, h, th, inner, cap):
    cid = doc.uid('c')
    doc.defs.append(f'<clipPath id="{cid}"><rect width="{w}" height="{h}"/></clipPath>')
    k = 10
    corner = lambda px, py, sx, sy: (f'<path d="M{px} {py}h{sx*k}L{px} {py+sy*k}Z" fill="{th["paper2"]}" stroke="{th["edge"]}" '
                                     f'stroke-opacity="{th["edge_o"]}" stroke-width="0.8"/>')
    csz = min(7, 7 * (w - 2) / measure(cap, 'M4', 7, 0.14))
    return (f'<g transform="translate({x} {y})"><rect width="{w}" height="{h}" fill="{FIG["bg"]}"/>'
            f'<g clip-path="url(#{cid})">{inner}</g>'
            f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" fill="none" stroke="{FIG["dim"]}" stroke-opacity="0.7"/>'
            + corner(-2, -2, 1, 1) + corner(w + 2, -2, -1, 1) + corner(-2, h + 2, 1, -1) + corner(w + 2, h + 2, -1, -1)
            + '</g>' + label(doc, x, y + h + 13, cap, th, size=csz, track=0.14, face='M4'))

def paperclip(x, y, th):
    c = '#9A93A8' if th['id'] == 'light' else '#8E82AA'
    return (f'<path d="M{x+6} {y+50}V{y+12}a7 7 0 0 1 14 0V{y+58}a4.5 4.5 0 0 1 -9 0V{y+20}" fill="none" stroke="{c}" stroke-width="2.4" stroke-linecap="round"/>')

# ====================================================================== figures
def fig_orpheus(doc, w, h):
    """80 tools, one cell each. Cells flash as if an agent were calling them."""
    F = FIG; cols, rows = 10, 8; mx, my, gap = 7, 7, 2.4
    cw = (w - 2 * mx - (cols - 1) * gap) / cols; ch = (h - 2 * my - (rows - 1) * gap) / rows
    r = random.Random(80)
    doc.css.append(f'.tc{{animation:tc 7s linear infinite}}'
                   f'@keyframes tc{{0%,100%{{fill:{F["dim"]}}}2%{{fill:{F["amber"]}}}9%{{fill:{F["line"]}}}22%{{fill:{F["dim"]}}}}}')
    out = []
    for j in range(rows):
        for i in range(cols):
            out.append(f'<rect class="tc" style="animation-delay:{fmt(-r.random()*7)}s" x="{fmt(mx+i*(cw+gap))}" y="{fmt(my+j*(ch+gap))}" '
                       f'width="{fmt(cw)}" height="{fmt(ch)}" rx="1" fill="{F["dim"]}"/>')
    return ''.join(out)

def fig_kaizen(doc, w, h):
    F = FIG; y = h / 2 - 3; xa, xg, xb = 20, w / 2, w - 20
    out = [f'<path d="M{xa} {y}H{xb}" stroke="{F["dim"]}" stroke-width="1.4" stroke-dasharray="3 3"/>',
           f'<circle cx="{xa}" cy="{y}" r="7" fill="{F["bg"]}" stroke="{F["line"]}" stroke-width="1.4"/>',
           f'<rect x="{xb-7}" y="{y-7}" width="14" height="14" rx="2" fill="{F["bg"]}" stroke="{F["line"]}" stroke-width="1.4"/>',
           f'<path d="M{xg-9} {y+16}V{y-18}M{xg+9} {y+16}V{y-18}" stroke="{F["line"]}" stroke-width="1.6"/>']
    doc.css.append(f'.kb{{transform-box:fill-box;transform-origin:left center;animation:kb 8s ease-in-out infinite}}'
                   '@keyframes kb{0%,46%{transform:rotate(0deg)}54%,84%{transform:rotate(-72deg)}94%,100%{transform:rotate(0deg)}}'
                   '.kd{animation:kd 8s ease-in-out infinite}'
                   f'@keyframes kd{{0%{{transform:translateX(-38px);opacity:0}}5%{{transform:translateX(-38px);opacity:1}}26%{{transform:translateX(0)}}56%{{transform:translateX(0)}}80%{{transform:translateX(56px);opacity:1}}92%,100%{{transform:translateX(56px);opacity:0}}}}'
                   '.kt{animation:kt 8s linear infinite}@keyframes kt{0%,34%{opacity:0}40%,86%{opacity:1}94%,100%{opacity:0}}'
                   f'.ka{{animation:ka 8s linear infinite}}@keyframes ka{{0%,78%{{fill:{F["bg"]}}}82%,92%{{fill:{F["line"]}}}100%{{fill:{F["bg"]}}}}}')
    out.append(f'<rect class="ka" x="{xb-4}" y="{y-4}" width="8" height="8" rx="1" fill="{F["bg"]}"/>')
    out.append(f'<rect class="kb" x="{xg-9}" y="{y-2}" width="18" height="4" fill="{F["amber"]}"/>')
    out.append(f'<circle class="kd" cx="{xg-17}" cy="{y}" r="3.6" fill="{F["white"]}"/>')
    out.append(f'<path class="kt" d="M{xg-6} {y-27}l4 4.5l8 -9" fill="none" stroke="{F["amber"]}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>')
    for x, s in ((xa, 'PROPOSE'), (xg, 'APPROVE?'), (xb, 'APPLY')):
        out.append(doc.text(x, y + 34, s, 'M6', 6.4, F['line'], anchor='middle', track=0.1))
    return ''.join(out)

def fig_agon(doc, w, h, bars):
    """three measured accuracies as bars from zero"""
    F = FIG; out = []; x0, x1 = 8, w - 8; span = x1 - x0
    rowh = (h - 12) / len(bars)
    doc.css.append('.gb{transform-box:fill-box;transform-origin:left center;animation:gb 1.1s cubic-bezier(.2,.7,.2,1) backwards}'
                   '@keyframes gb{from{transform:scaleX(0)}to{transform:scaleX(1)}}')
    for i, (name, v) in enumerate(bars):
        y = 7 + i * rowh
        last = i == len(bars) - 1
        col = F['amber'] if last else F['line']
        out.append(doc.text(x0, y + 6.2, name, 'M6', 6.2, F['white'] if last else F['line'], track=0.1))
        out.append(doc.text(x1, y + 6.2, f'{v:.1f}%', 'M6', 6.2, col, anchor='end', track=0.06))
        out.append(f'<rect x="{x0}" y="{fmt(y+10)}" width="{span}" height="8" fill="{F["faint"]}"/>')
        out.append(f'<rect class="gb" style="animation-delay:{fmt(0.5+i*0.35)}s" x="{x0}" y="{fmt(y+10)}" width="{fmt(span*v/100)}" height="8" fill="{col}" opacity="{1 if last else 0.6 + 0.2*i}"/>')
    return ''.join(out)

def fig_oneiros(doc, w, h, cells):
    """the seeded runs, one cell each: planner on top, random actions below"""
    F = FIG; hit_p, hit_r, n = cells
    per = n // 2; gap = 2; mx = 7
    cw = (w - 2 * mx - (per - 1) * gap) / per
    out = []
    doc.css.append('.cf{animation:cf 12s linear infinite backwards}@keyframes cf{0%,3%{opacity:0}4%,94%{opacity:1}100%{opacity:0}}')
    def block(y, hits, name, col, tcol):
        out.append(doc.text(mx, y - 4, name, 'M6', 6.2, tcol, track=0.1))
        out.append(doc.text(w - mx, y - 4, f'{hits} / {n}', 'M6', 6.2, tcol, anchor='end', track=0.06))
        for k in range(n):
            cx = mx + (k % per) * (cw + gap); cy = y + (k // per) * (cw + gap)
            out.append(f'<rect x="{fmt(cx)}" y="{fmt(cy)}" width="{fmt(cw)}" height="{fmt(cw)}" rx="1.2" fill="{F["faint"]}"/>')
            if k < hits:
                out.append(f'<rect class="cf" style="animation-delay:{fmt(0.6+k*0.16)}s" x="{fmt(cx)}" y="{fmt(cy)}" width="{fmt(cw)}" height="{fmt(cw)}" rx="1.2" fill="{col}"/>')
    bh = 2 * cw + gap
    y1 = 15; y2 = y1 + bh + 16
    block(y1, hit_p, 'PLANNER', F['amber'], F['white'])
    block(y2, hit_r, 'RANDOM', F['line'], F['line'])
    return ''.join(out)

def fig_hermes(doc, w, h):
    """the typed bus on the left, the promotion gate, and the two lanes after it"""
    F = FIG; y0 = h / 2 - 4; x1 = 20; xg = w * 0.63; out = []
    r = random.Random(7)
    span = xg - x1
    out += [f'<path d="M{x1} {y0}H{fmt(xg)}" stroke="{F["line"]}" stroke-width="1.6"/>',
            f'<circle cx="{x1}" cy="{y0}" r="6.5" fill="{F["bg"]}" stroke="{F["line"]}" stroke-width="1.6"/>',
            f'<circle cx="{x1}" cy="{y0}" r="2.2" fill="{F["line"]}"/>']
    xe = w - 58
    L1 = span; L2 = 10 + 20 + (xe - xg - 10); tot = L1 + L2
    P = 6.3; gap = P / 3; n = 10          # three events on the bus at any time, P seconds from end to end
    k1 = L1 / tot * 86; k2 = (L1 + 10) / tot * 86; k3 = (L1 + 30) / tot * 86
    doc.css.append(f'.sv{{animation:sv {fmt(gap)}s linear infinite}}@keyframes sv{{0%{{fill:{F["white"]};opacity:1}}30%{{fill:{F["line"]};opacity:.38}}100%{{fill:{F["line"]};opacity:.38}}}}')
    for i in range(n):
        x = x1 + 20 + i * (span - 34) / (n - 1)
        for side in (-1, 1):
            if r.random() < 0.12: continue
            ln = 18 + r.choice([0, 0, 6])
            ty = y0 + side * ln
            out.append(f'<path d="M{fmt(x)} {y0}V{fmt(ty)}" stroke="{F["dim"]}" stroke-width="1"/>')
            live = r.random() < 0.62
            dl = ((x - x1) / span * k1 / 100 * P) % gap      # a service lights up when an event reaches it
            cls = f' class="sv" style="animation-delay:{fmt(dl)}s"' if live else ''
            sy = ty - 7 if side < 0 else ty
            out.append(f'<rect x="{fmt(x-3.5)}" y="{fmt(sy)}" width="7" height="7" fill="{F["line"]}" opacity="{0.38 if live else 0.2}"{cls}/>')
    # the gate: a bar across the bus with a padlock over it
    out.append(f'<path d="M{fmt(xg)} {y0-24}V{y0+24}" stroke="{F["amber"]}" stroke-width="2.6" stroke-linecap="round"/>')
    # lanes
    yl = y0 - 20; yp = y0 + 20
    out.append(f'<path d="M{fmt(xg)} {y0}h10V{yl}H{fmt(xe)}" fill="none" stroke="{F["dim"]}" stroke-width="1.3" stroke-dasharray="3 3"/>')
    out.append(f'<path d="M{fmt(xg)} {y0}h10V{yp}H{fmt(xe)}" fill="none" stroke="{F["line"]}" stroke-width="1.6"/>')
    out.append(f'<circle cx="{fmt(xe+5)}" cy="{yl}" r="4.2" fill="none" stroke="{F["dim"]}" stroke-width="1.3" stroke-dasharray="2 2"/>')
    out.append(f'<circle cx="{fmt(xe+5)}" cy="{yp}" r="4.4" fill="{F["amber"]}"/>')
    # padlock on the live lane
    lx = xg + 30; ly = yl
    out.append(f'<rect x="{fmt(lx-5)}" y="{fmt(ly-3.5)}" width="10" height="8" rx="1.4" fill="{F["bg"]}" stroke="{F["amber"]}" stroke-width="1.3"/>'
               f'<path d="M{fmt(lx-3)} {fmt(ly-3.5)}v-2.6a3 3 0 0 1 6 0v2.6" fill="none" stroke="{F["amber"]}" stroke-width="1.3"/>')
    out.append(doc.text(xe + 14, yl + 2.4, 'LIVE', 'M6', 6.4, F['dim'], track=0.1))
    out.append(doc.text(xe + 14, yp + 2.4, 'PRACTICE', 'M6', 6.4, F['amber'], track=0.1))
    out.append(doc.text(x1 - 8, h - 9, 'TYPED EVENT BUS', 'M6', 6.2, F['line'], track=0.1))
    out.append(doc.text(xg, h - 9, 'GATE, FAIL-CLOSED', 'M6', 6.2, F['amber'], anchor='middle', track=0.1))
    # events run down the bus, and after the gate they only ever take the practice lane
    doc.css.append(f'.pl{{animation:pl {fmt(P)}s linear infinite}}@keyframes pl{{0%{{transform:translate(0,0)}}'
                   f'{fmt(k1)}%{{transform:translate({fmt(L1)}px,0)}}{fmt(k2)}%{{transform:translate({fmt(L1+10)}px,0)}}'
                   f'{fmt(k3)}%{{transform:translate({fmt(L1+10)}px,20px)}}86%{{transform:translate({fmt(xe-x1)}px,20px);opacity:1}}'
                   f'92%,100%{{transform:translate({fmt(xe-x1)}px,20px);opacity:0}}}}')
    for k in range(3):
        out.append(f'<circle class="pl mv" style="animation-delay:{fmt(-k*gap)}s" cx="{x1}" cy="{y0}" r="3.2" fill="{F["amber"]}"/>')
    return ''.join(out)

def fig_singularity(doc, w, h):
    F = FIG; cx, cy = w / 2, h / 2 - 1
    gid = doc.uid('g')
    doc.defs.append(f'<linearGradient id="{gid}" x1="0" x2="1" y1="0" y2="0"><stop offset="0" stop-color="#FFE2A8"/>'
                    f'<stop offset=".45" stop-color="{F["amber"]}"/><stop offset="1" stop-color="#7B2FE0"/></linearGradient>')
    r = random.Random(11)
    stars = ''.join(f'M{fmt(r.random()*w)} {fmt(r.random()*h)}h.01' for _ in range(int(34 * w / 134)))
    out = [f'<rect width="{w}" height="{h}" fill="#050308"/>',
           f'<path d="{stars}" stroke="{F["white"]}" stroke-width="1.1" stroke-linecap="round" opacity="0.55"/>']
    out.append(f'<path d="M{cx-29} {cy+2}C{cx-29} {cy-38} {cx+29} {cy-38} {cx+29} {cy+2}" fill="none" stroke="url(#{gid})" stroke-width="6" opacity="0.92"/>')
    out.append(f'<path d="M{cx-25} {cy+2}C{cx-25} {cy+31} {cx+25} {cy+31} {cx+25} {cy+2}" fill="none" stroke="url(#{gid})" stroke-width="3.2" opacity="0.6"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="19.5" fill="#000"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="20.4" fill="none" stroke="#FFE2A8" stroke-width="1" opacity="0.85"/>')
    out.append(f'<path d="M{cx-60} {cy+2}C{cx-40} {cy+10} {cx+40} {cy+10} {cx+60} {cy+2}C{cx+40} {cy+4.5} {cx-40} {cy+4.5} {cx-60} {cy+2}Z" fill="url(#{gid})"/>')
    doc.css.append('.dk{animation:dk 5s linear infinite}@keyframes dk{from{stroke-dashoffset:0}to{stroke-dashoffset:44}}')
    out.append(f'<path class="dk" d="M{cx-56} {cy+2.6}C{cx-38} {cy+8.4} {cx+38} {cy+8.4} {cx+56} {cy+2.6}" fill="none" stroke="#050308" stroke-width="1.2" stroke-dasharray="5 17" opacity="0.45"/>')
    return ''.join(out)

def fig_agora(doc, w, h, seconds):
    """the book, under a bar that takes as long to fill as the real replay took"""
    F = FIG; mid = w / 2; out = []
    r = random.Random(5)
    bx, by, bw_, bh = 8, 8, w - 16, 5
    doc.css.append(f'.rp{{transform-box:fill-box;transform-origin:left center;animation:rp {seconds}s linear infinite}}'
                   '@keyframes rp{from{transform:scaleX(0)}to{transform:scaleX(1)}}')
    out.append(f'<rect x="{bx}" y="{by}" width="{bw_}" height="{bh}" fill="{F["faint"]}"/>')
    out.append(f'<rect class="rp" x="{bx}" y="{by}" width="{bw_}" height="{bh}" fill="{F["amber"]}"/>')
    top = by + bh + 8
    out.append(f'<path d="M{mid} {top-2}V{h-6}" stroke="{F["dim"]}" stroke-width="1"/>')
    rows = 7; rh = (h - top - 6) / rows
    doc.css.append('.bk{transform-box:fill-box;animation:bk 2.6s ease-in-out infinite alternate}'
                   '.bl{transform-origin:right center}.br{transform-origin:left center}'
                   '@keyframes bk{from{transform:scaleX(1)}to{transform:scaleX(.55)}}')
    for i in range(rows):
        y = top + i * rh
        depth = (14 + i * 5.2) * w / 134 * 0.8
        bw = depth * r.uniform(0.7, 1.15); aw = depth * r.uniform(0.7, 1.15)
        t = i == 0
        out.append(f'<rect class="bk bl" style="animation-duration:{fmt(r.uniform(1.6,3.4))}s;animation-delay:{fmt(-r.random()*3)}s" x="{fmt(mid-3-bw)}" y="{fmt(y)}" width="{fmt(bw)}" height="{fmt(rh-2.2)}" fill="{F["line"]}" opacity="{1 if t else 0.62}"/>')
        out.append(f'<rect class="bk br" style="animation-duration:{fmt(r.uniform(1.6,3.4))}s;animation-delay:{fmt(-r.random()*3)}s" x="{fmt(mid+3)}" y="{fmt(y)}" width="{fmt(aw)}" height="{fmt(rh-2.2)}" fill="{F["amber"]}" opacity="{1 if t else 0.6}"/>')
    out.append(doc.text(8, top + 6, 'BID', 'M6', 6.4, F['line'], track=0.1))
    out.append(doc.text(w - 8, top + 6, 'ASK', 'M6', 6.4, F['amber'], anchor='end', track=0.1))
    return ''.join(out)

def fig_procrustes(doc, w, h, n):
    """one bar per rule. The best of them still ends under the pass line. A schematic, not data."""
    F = FIG; out = []
    r = random.Random(118)
    x0, x1 = 8, w - 8; base = h - 9; yline = 20
    step = (x1 - x0) / n
    hs = [max(3, min(base - yline - 14, abs(r.gauss(0, 1)) * (base - yline) * 0.3 + 3)) for _ in range(n)]
    best = max(range(n), key=lambda i: hs[i]); hs[best] = base - yline - 7
    d = ''.join(f'M{fmt(x0 + (i + .5) * step)} {base}v{fmt(-hs[i])}' for i in range(n) if i != best)
    out.append(f'<path d="{d}" stroke="{F["dim"]}" stroke-width="{fmt(step*0.62)}" opacity="0.9"/>')
    bx = x0 + (best + .5) * step
    doc.css.append('.wn{transform-box:fill-box;transform-origin:center bottom;animation:wn 6s ease-in-out infinite}'
                   '@keyframes wn{0%,12%{transform:scaleY(.25)}40%,88%{transform:scaleY(1)}100%{transform:scaleY(.25)}}')
    bwd = max(step * 0.9, 1.8)
    out.append(f'<rect class="wn" x="{fmt(bx-bwd/2)}" y="{fmt(base-hs[best])}" width="{fmt(bwd)}" height="{fmt(hs[best])}" fill="{F["amber"]}"/>')
    out.append(f'<path d="M{x0} {yline}H{x1}" stroke="{F["white"]}" stroke-width="0.9" stroke-dasharray="3 3" opacity="0.8"/>')
    out.append(doc.text(x1, yline - 5, 'PASS LINE', 'M6', 6.2, F['white'], anchor='end', track=0.1))
    anchor = 'start' if bx < w * 0.6 else 'end'
    out.append(doc.text(bx + (6 if anchor == 'start' else -6), yline + 13, f'BEST OF {n}', 'M6', 6.2, F['amber'], anchor=anchor, track=0.1))
    return ''.join(out)

def figure(doc, e, w, h):
    f = e['fig']
    if f == 'orpheus': return fig_orpheus(doc, w, h)
    if f == 'kaizen': return fig_kaizen(doc, w, h)
    if f == 'agon': return fig_agon(doc, w, h, e['bars'])
    if f == 'oneiros': return fig_oneiros(doc, w, h, e['cells'])
    if f == 'singularity': return fig_singularity(doc, w, h)
    if f == 'agora': return fig_agora(doc, w, h, e['seconds'])
    if f == 'procrustes': return fig_procrustes(doc, w, h, e['rules'])
    raise KeyError(f)

# ====================================================================== the m0 seal (the mark from the site's favicon)
def seal(doc, cx, cy, R, th):
    c = th['accent']; s = (R * 1.02) / 50
    mark = (f'<g transform="translate({fmt(cx-50*s)} {fmt(cy-50*s)}) scale({s:.4f})">'
            f'<polygon fill="none" stroke="{c}" stroke-width="3" points="97,50 73.5,90.7 26.5,90.7 3,50 26.5,9.3 73.5,9.3"/>'
            f'<path fill="none" stroke="{c}" stroke-width="6.25" d="M21.875 68.75V37.5M21.875 46.875a6.25 6.25 0 0 1 12.5 0V68.75M34.375 46.875a6.25 6.25 0 0 1 12.5 0V68.75"/>'
            f'<path fill="{c}" fill-rule="evenodd" d="M65.625 25h6.25a9.375 9.375 0 0 1 9.375 9.375v25a9.375 9.375 0 0 1-9.375 9.375h-6.25a9.375 9.375 0 0 1-9.375-9.375v-25a9.375 9.375 0 0 1 9.375-9.375zM65.625 31.25a3.125 3.125 0 0 0-3.125 3.125v25a3.125 3.125 0 0 0 3.125 3.125h6.25a3.125 3.125 0 0 0 3.125-3.125v-25a3.125 3.125 0 0 0-3.125-3.125z"/>'
            f'<polygon fill="{c}" points="62.5,57 62.5,49.2 75,36.7 75,44.5"/></g>')
    ring = (f'<circle cx="{cx}" cy="{cy}" r="{R+26}" fill="none" stroke="{c}" stroke-width="1.4"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{R+9}" fill="none" stroke="{c}" stroke-width="0.8" stroke-dasharray="1.5 3"/>')
    t1 = doc.arc_text(cx, cy, R + 13.5, 'FOR THE LOVE OF THE GAME', 'M6', 7.6, c, start_deg=-90, track=0.2)
    return ring + t1 + _bottom_arc(doc, cx, cy, R + 19.2, 'MAL0SS.COM', c) + mark

def _bottom_arc(doc, cx, cy, r, s, c):
    F = faces()['M6']; size = 7.6; sc = size / F.upm
    adv, items = F.layout(s, 0.3)
    total = adv * sc
    a0 = math.radians(90) + (total / r) / 2
    out = []
    for g, xo in items:
        gid = doc._reg('M6', g)
        if not gid: continue
        gw = F.hmtx[g][0] * sc
        a = a0 - (xo * sc + gw / 2) / r
        px = cx + r * math.cos(a); py = cy + r * math.sin(a)
        deg = math.degrees(a) - 90
        out.append(f'<use xlink:href="#{gid}" transform="translate({fmt(px)} {fmt(py)}) rotate({fmt(deg)}) scale({sc:.5f} -{sc:.5f}) translate({fmt(-F.hmtx[g][0]/2)} 0)"/>')
    return f'<g fill="{c}">' + ''.join(out) + '</g>'

# ====================================================================== words for people who cannot see the images
def plain(s):
    return s.replace('\u2019', "'").replace('\u00b7', ',')

def alt_tile(e):
    if e.get('stamp'):
        head = f'{e["what"]} {e["stamp"].capitalize()}, {" ".join(e["unit"])}.'
    else:
        u = f'{e["num"]} {" ".join(e["unit"])}'
        head = f'{e["what"]} {u}' + ('' if u.endswith('.') else '.')
    kind, _, said = e['foot']
    tail = (' Handwritten note: ' if kind == 'note' else ' ') + said
    return plain(f'Exhibit {e["k"]}: {e["name"]}. {head} {e["desc"]}{tail}')

def alt_card(e):
    rows = ' '.join(f'{n} {" ".join(u)}.' for n, u in e['rows'])
    d = (' ' + e['desc']) if e['desc'] else ''
    return plain(f'Exhibit {e["k"]}: {e["name"]}. {e["what"]} {rows}{d}')

def alt_part(part, n, total):
    title, note = PARTS[part]
    said = '. '.join(x.capitalize() for x in note.split(' \u00b7 '))
    return f'Part {n} of {total}: {title.capitalize()}. {said}.'

def alt_cover():
    p = PERSON
    return plain(f'File cover. {p["name"]}, GitHub {p["handle"]}. {p["school"]}. {p["place"]}. '
                 f'Statement: {p["statement"]} Builds: {p["builds"]} '
                 f'Stamped: available, summer 2027, AI engineering intern.')

def alt_hermes():
    h = HERMES
    return plain(f'Exhibit {h["k"]}, the flagship: Hermes. {h["sub"]} About {h["num"]} {h["unit"]} {h["unit2"]}, {h["note"]}. '
                 '260+ event types on a typed bus, about 90 services, a Deflated Sharpe ratio of 0.95 that a strategy must clear, '
                 'and one live IPO trade that closed 9.2% above the opening cross, entry automated and exit by hand. '
                 f'{h["method"]} Handwritten note: One trade. It shows the execution works and nothing more. '
                 'The repository is private. Writeup on request.')

# ====================================================================== the images
def cover(th):
    W, H = 880, 336
    p = PERSON
    doc = Doc(W, H, f'File cover: {p["name"]}', alt_cover())
    sx, sy, sw, sh = 6, 26, 868, 302
    doc.add(back_sheet(sx + 3, sy + 4, sw - 2, sh - 2, th, -0.5))
    doc.add(tab(doc, 30, 3, tab_w('FILE \u00b7 MAL0WARE'), 24, 'FILE \u00b7 MAL0WARE', th))
    doc.add(paper(sheet_path(sx, sy, sw, sh, holes=[(42, 112, 8.5), (42, 244, 8.5)]), th))
    doc.add(grain(sw - 20, sh - 20, 420, th['grain'], 1, sx + 10, sy + 10, th['grain_o']))
    doc.add(f'<path d="M66 {sy+1}V{sy+sh-1}" stroke="{th["accent"]}" stroke-opacity="0.45"/>')
    x0 = 90
    doc.add(label(doc, x0, 60, f'{th["copy"]} \u00b7 EVERY NUMBER IS SOURCED ON THE LAST PAGE', th, size=8.4, face='M4', track=0.16, color=th['ink2']))
    nsz = 94
    nw = measure(p['name'].upper(), 'D8', nsz, 0.005)
    if nw > 560: nsz *= 560 / nw
    doc.add(doc.text(x0 - 3, 134, p['name'].upper(), 'D8', nsz, th['ink'], track=0.005))
    doc.add(rule(x0, 152, 850, th))
    cols = [(x0, 'GITHUB', p['handle']), (x0 + 112, 'SCHOOL', p['school']), (x0 + 448, 'BASED IN', p['place'])]
    for x, l, v in cols:
        doc.add(label(doc, x, 171, l, th))
        doc.add(doc.text(x, 190, v, 'G6', 14, th['ink']))
    doc.add(rule(x0, 205, 716, th))
    doc.add(label(doc, x0, 228, 'STATEMENT', th, color=th['accent']))
    line = p['statement']
    asz = 31
    aw = measure(line, 'G6', asz)
    if aw > 600: asz *= 600 / aw; aw = 600
    doc.add(doc.text(x0, 262, line, 'G6', asz, th['ink']))
    # the line is declassified on load: a redaction bar wipes off it
    doc.css.append('.rd{opacity:0;transform-box:fill-box;transform-origin:right center;animation:rd .9s .7s cubic-bezier(.7,0,.2,1) backwards}'
                   '@keyframes rd{from{opacity:1;transform:scaleX(1)}to{opacity:1;transform:scaleX(0)}}'
                   '.cur{animation:cur 1.1s steps(1) infinite}@keyframes cur{50%{opacity:0}}')
    doc.add(f'<rect class="rd" x="{x0-4}" y="236" width="{fmt(aw+8)}" height="34" fill="{th["redact"]}"/>')
    doc.add(f'<rect class="cur" x="{fmt(x0+aw+7)}" y="238" width="3" height="26" fill="{th["accent"]}"/>')
    doc.add(label(doc, x0, 292, 'BUILDS', th))
    doc.add(doc.text(x0 + 58, 293, p['builds'], 'G4', 15, th['ink2']))
    doc.add(rule(x0, 306, 850, th, dash='1 3'))
    idx = 'INSIDE \u00b7 ' + ' \u00b7 '.join(f'{e["k"]} {e["name"].upper()}' for e in ALL)
    isz = 7.2
    iw = measure(idx, 'M4', isz, 0.14)
    if iw > 760: isz *= 760 / iw
    doc.add(label(doc, x0, 320, idx, th, size=isz, face='M4', track=0.14))
    doc.add(seal(doc, 790, 238, 31, th))
    doc.add(stamp(doc, 742, 104, 222, 80, p['stamp_big'], p['stamp_small'], th, -6, 1.7, 9))
    doc.add(paperclip(580, 2, th))
    doc.add(label(doc, 612, 18, 'PLATE 0 ATTACHED ABOVE', th, size=7.4, face='M4'))
    return doc.render()

def hermes(th):
    W, H = 880, 418
    hz = HERMES
    doc = Doc(W, H, f'Exhibit {hz["k"]}, the flagship: Hermes', alt_hermes())
    sx, sy, sw, sh = 6, 26, 868, 384
    doc.add(back_sheet(sx + 3, sy + 4, sw - 2, sh - 2, th, 0.4))
    tl = f'EXHIBIT {hz["k"]} \u00b7 THE FLAGSHIP'
    doc.add(tab(doc, 30, 3, tab_w(tl), 24, tl, th))
    doc.add(paper(sheet_path(sx, sy, sw, sh, holes=[(42, 120, 8.5), (42, 300, 8.5)]), th))
    doc.add(grain(sw - 20, sh - 20, 480, th['grain'], 2, sx + 10, sy + 10, th['grain_o']))
    doc.add(f'<path d="M66 {sy+1}V{sy+sh-1}" stroke="{th["accent"]}" stroke-opacity="0.45"/>')
    x0 = 90
    # the source is private, so it is blacked out
    doc.add(label(doc, x0, 58, 'SOURCE', th, face='M4', size=8.4))
    doc.add(f'<rect x="{x0+56}" y="49" width="112" height="12" fill="{th["redact"]}"/><rect x="{x0+174}" y="49" width="46" height="12" fill="{th["redact"]}"/>')
    doc.add(label(doc, x0 + 232, 58, 'PRIVATE REPOSITORY \u00b7 WRITEUP ON REQUEST', th, color=th['accent'], size=8.4))
    doc.add(doc.text(x0 - 4, 136, 'HERMES', 'D8', 88, th['ink'], track=0.01))
    ssz = 15.5
    sw_ = measure(hz['sub'], 'G4', ssz)
    if sw_ > 462: ssz *= 462 / sw_
    doc.add(doc.text(x0, 161, hz['sub'], 'G4', ssz, th['ink2']))
    # the one number
    doc.add(label(doc, x0, 187, 'ABOUT', th))
    nsz = 106
    nw = measure(hz['num'], 'D8', nsz)
    doc.add(doc.text(x0 - 4, 282, hz['num'], 'D8', nsz, th['ink']))
    ux = x0 + nw + 34
    doc.add(doc.text(ux, 242, hz['unit'], 'G6', 23, th['ink']))
    for i, ln in enumerate(wrap(hz['unit2'], 'G4', 14, 200)):
        doc.add(doc.text(ux, 263 + i * 18, ln, 'G4', 14, th['ink2']))
    doc.add(pencil(doc, x0 + nw / 2 - 4, 246, nw / 2 + 22, 50, th, 4, delay=1.2, period=24, sw=2.6))
    doc.add(hand(doc, x0 + nw - 60, 312, hz['note'], th, size=13.5, rot=-5))
    # figure and method, right column
    fx, fy, fw, fh = 570, 76, 286, 112
    doc.add(photo(doc, fx, fy, fw, fh, th, fig_hermes(doc, fw, fh), f'FIG. {hz["k"]}1 \u00b7 THE BUS, THE GATE, AND A LOCKED LIVE LANE'))
    doc.add(label(doc, fx, 228, 'METHOD', th, color=th['accent']))
    for i, ln in enumerate(wrap(hz['method'], 'G4', 13.6, fw)):
        doc.add(doc.text(fx, 247 + i * 18, ln, 'G4', 13.6, th['ink']))
    # evidence strip
    doc.add(rule(x0, 322, 856, th))
    cws = [182, 128, 216, 240]
    for i, (n, ls) in enumerate(hz['strip']):
        cx = x0 + sum(cws[:i])
        if i: doc.add(f'<path d="M{fmt(cx-12)} 330V372" stroke="{th["ink"]}" stroke-opacity="{th["rule_o"]}"/>')
        nwid = measure(n, 'D8', 30)
        doc.add(doc.text(cx, 357, n, 'D8', 30, th['accent']))
        for j, l in enumerate(ls):
            doc.add(label(doc, cx + nwid + 10, 345 + j * 11.5 + (5.5 if len(ls) == 1 else 0), l, th, color=th['ink2'], size=6.9, face='M4', track=0.1))
    doc.add(rule(x0, 378, 856, th, dash='1 3'))
    # his own caveat, in the margin under the trade
    tx_ = x0 + sum(cws[:3])
    msz = 11.2
    mw = measure(hz['margin'], 'PM', msz)
    if mw > 400: msz *= 400 / mw
    doc.add(drawn(doc, f'M{fmt(tx_+31)} 386.5C{fmt(tx_+23)} 385 {fmt(tx_+18)} 379 {fmt(tx_+18.5)} 369.5M{fmt(tx_+14)} 374.5L{fmt(tx_+18.5)} 369L{fmt(tx_+24)} 373.5',
                    th['pencil'], 1.7, delay=2.4, period=24))
    doc.add(hand(doc, 854, 398.5, hz['margin'], th, size=msz, anchor='end', rot=-0.6))
    doc.add(label(doc, x0, 395, hz['link'].upper(), th, color=th['accent'], size=7.6))
    lw = measure(hz['link'].upper(), 'M6', 7.6, 0.16)
    doc.add(arrow_ne(x0 + lw + 7, 388.5, 6.5, th['accent']))
    return doc.render()

DESC_LINES = 3
def tile(e, th, idx):
    """half-width exhibit: figure, name, one number with a pencil mark on it, two or three plain lines"""
    W = 434
    sx, sy, sw = 3, 22, 428
    y_rule2 = 204 + (DESC_LINES - 1) * 15.5 + 21
    sh = int(y_rule2 + 26 - sy)
    H = sy + sh + 6
    doc = Doc(W, H, f'Exhibit {e["k"]}: {e["name"]}', alt_tile(e) + ' ' + e['link'])
    doc.add(back_sheet(sx + 2, sy + 3, sw - 2, sh - 2, th, 0.5 if idx % 2 else -0.5))
    tl = 'EXHIBIT ' + e['k']
    doc.add(tab(doc, 16, 2, tab_w(tl), 21, tl, th))
    doc.add(paper(sheet_path(sx, sy, sw, sh, ear=20), th))
    doc.add(f'<path d="M{sx+sw-20} {sy}V{sy+20}H{sx+sw}Z" fill="{th["paper2"]}" stroke="{th["edge"]}" stroke-opacity="{th["edge_o"]}"/>')
    doc.add(grain(sw - 14, sh - 14, 200, th['grain'], 20 + idx, sx + 7, sy + 7, th['grain_o']))
    doc.add(label(doc, sx + sw - 30, 41, e['kind'], th, anchor='end', face='M4', size=7.4, track=0.14))
    fx, fy, fw, fh = 20, 54, 134, 94
    doc.add(photo(doc, fx, fy, fw, fh, th, figure(doc, e, fw, fh), f'FIG. {e["k"]}1 \u00b7 {e["cap"]}'))
    tx = 177
    right = sx + sw - 16
    name = e['name'].upper()
    nsz = 38
    nw = measure(name, 'D8', nsz, 0.01)
    if nw > 232: nsz *= 232 / nw
    doc.add(doc.text(tx - 1.5, 84, name, 'D8', nsz, th['ink'], track=0.01))
    wmax = right - 2 - tx
    wsz = min(12.6, 12.6 * wmax / measure(e['what'], 'G4', 12.6))
    doc.add(doc.text(tx, 102, e['what'], 'G4', wsz, th['ink2']))
    nb = 166
    delay = 1.6 + idx * 0.7
    if e['mark'] == 'stamp':
        # the verdict is stamped where the other cards have a number
        stw, sth = 150, 44
        scx, scy = tx + stw / 2 + 2, nb - 21
        doc.add(stamp(doc, scx, scy, stw, sth, e['stamp'], None, th, -3.5, delay, 60 + idx, bmax=27))
        ux = tx + stw + 18
        usz = min(12.8, 12.8 * (right - ux) / max(measure(ln, 'G6', 12.8) for ln in e['unit']))
        for i, ln in enumerate(e['unit']):
            doc.add(doc.text(ux, nb - 26 + i * 15.5, ln, 'G6', usz, th['ink']))
    else:
        nz = 58
        numw = measure(e['num'], 'D8', nz)
        doc.add(doc.text(tx - 2, nb, e['num'], 'D8', nz, th['accent']))
        ux = tx + numw + (24 if e['mark'] in ('circle', 'box') else 16)
        uy = nb - 26 if len(e['unit']) > 1 else nb - 16
        usz = min(12.8, 12.8 * (right - ux) / max(measure(ln, 'G6', 12.8) for ln in e['unit']))
        for i, ln in enumerate(e['unit']):
            doc.add(doc.text(ux, uy + i * 15.5, ln, 'G6', usz, th['ink']))
        if e['mark'] == 'circle':
            doc.add(pencil(doc, tx + numw / 2, nb - 20, numw / 2 + 13, 28, th, 40 + idx, delay=delay, period=22))
        elif e['mark'] == 'box':
            doc.add(boxed(doc, tx - 9, nb - 47, tx + numw + 9, nb + 8, th, 40 + idx, delay=delay, period=22))
        elif e['mark'] == 'underline':
            doc.add(underline2(doc, tx - 3, tx + numw + 5, nb + 7.5, th, 40 + idx, delay=delay, period=22))
    doc.add(rule(20, 186, right - 2, th))
    lines = wrap(e['desc'], 'G4', 12.4, sw - 44)
    assert len(lines) <= DESC_LINES, (e['key'], len(lines), lines)
    for i, ln in enumerate(lines):
        doc.add(doc.text(20, 204 + i * 15.5, ln, 'G4', 12.4, th['ink']))
    doc.add(rule(20, y_rule2, right - 2, th, dash='1 3'))
    fy_ = y_rule2 + 14
    doc.add(label(doc, 20, fy_, e['link'].upper(), th, color=th['accent'], size=7.6))
    lw = measure(e['link'].upper(), 'M6', 7.6, 0.16)
    doc.add(arrow_ne(20 + lw + 7, fy_ - 6.5, 6.5, th['accent']))
    kind, txt, _ = e['foot']
    if kind == 'note':
        doc.add(hand(doc, right - 2, fy_ + 1.5, txt, th, size=11.4, anchor='end', rot=-1.2))
    else:
        doc.add(label(doc, right - 2, fy_, txt, th, size=6.9, anchor='end', face='M4', track=0.1, color=th['ink2']))
    return doc.render()

def card(e, th, idx):
    """third-width index card: figure on top, name, one or two numbers. Quieter than the tiles on purpose."""
    W, H = 288, 330
    sx, sy, sw, sh = 3, 22, 282, 302
    doc = Doc(W, H, f'Exhibit {e["k"]}: {e["name"]}', alt_card(e) + ' ' + e['where'])
    doc.add(back_sheet(sx + 2, sy + 3, sw - 2, sh - 2, th, 0.5 if idx % 2 else -0.5))
    tl = 'EXHIBIT ' + e['k']
    doc.add(tab(doc, 14, 2, tab_w(tl), 21, tl, th))
    doc.add(paper(sheet_path(sx, sy, sw, sh, ear=18), th))
    doc.add(f'<path d="M{sx+sw-18} {sy}V{sy+18}H{sx+sw}Z" fill="{th["paper2"]}" stroke="{th["edge"]}" stroke-opacity="{th["edge_o"]}"/>')
    doc.add(grain(sw - 14, sh - 14, 150, th['grain'], 70 + idx, sx + 7, sy + 7, th['grain_o']))
    left = 19; right = sx + sw - 16
    ksz = min(7.2, 7.2 * 150 / measure(e['kind'], 'M4', 7.2, 0.14))
    doc.add(label(doc, right - 12, 40, e['kind'], th, anchor='end', face='M4', size=ksz, track=0.14))
    fx, fy, fw, fh = left, 50, right - left, 84
    doc.add(photo(doc, fx, fy, fw, fh, th, figure(doc, e, fw, fh), f'FIG. {e["k"]}1 \u00b7 {e["cap"]}'))
    name = e['name'].upper()
    nsz = 31
    nw = measure(name, 'D8', nsz, 0.01)
    if nw > fw: nsz *= fw / nw
    doc.add(doc.text(left - 1, 182, name, 'D8', nsz, th['ink'], track=0.01))
    wsz = min(12.2, 12.2 * fw / measure(e['what'], 'G4', 12.2))
    doc.add(doc.text(left, 199, e['what'], 'G4', wsz, th['ink2']))
    doc.add(rule(left, 210, right, th))
    rows = e['rows']
    if len(rows) == 1:
        n, u = rows[0]
        nz = 46
        numw = measure(n, 'D8', nz)
        doc.add(doc.text(left - 1.5, 252, n, 'D8', nz, th['accent']))
        ux = left + numw + 12
        usz = min(12.2, 12.2 * (right - ux) / max(measure(ln, 'G6', 12.2) for ln in u))
        for i, ln in enumerate(u):
            doc.add(doc.text(ux, 233 + i * 15, ln, 'G6', usz, th['ink']))
        for i, ln in enumerate(wrap(e['desc'], 'G4', 11.6, fw)):
            doc.add(doc.text(left, 273 + i * 14.5, ln, 'G4', 11.6, th['ink']))
    else:
        nz = 31
        colw = max(measure(n, 'D8', nz) for n, _ in rows)
        for j, (n, u) in enumerate(rows):
            yb = 243 + j * 39
            doc.add(doc.text(left - 1, yb, n, 'D8', nz, th['accent']))
            ux = left + colw + 12
            usz = min(11.8, 11.8 * (right - ux) / max(measure(ln, 'G6', 11.8) for ln in u))
            for i, ln in enumerate(u):
                doc.add(doc.text(ux, yb - 15 + i * 14, ln, 'G6', usz, th['ink']))
    doc.add(rule(left, 297, right, th, dash='1 3'))
    doc.add(label(doc, left, 311, e['link'].upper(), th, color=th['accent'], size=7.4))
    lw = measure(e['link'].upper(), 'M6', 7.4, 0.16)
    doc.add(arrow_ne(left + lw + 7, 304.5, 6.5, th['accent']))
    return doc.render()

def route(r, th):
    no, name, sub, url = r
    W, H = 214, 50
    doc = Doc(W, H, f'{name}: {sub}', f'Link {no}: {name}, {sub}')
    doc.add(f'<rect x="0.5" y="4.5" width="{W-1}" height="{H-9}" rx="3" fill="{th["paper"]}" stroke="{th["edge"]}" stroke-opacity="{th["edge_o"]}"/>')
    doc.add(f'<path d="M3.5 4.5H38V{H-4.5}H3.5A3 3 0 0 1 .5 {H-7.5}V7.5A3 3 0 0 1 3.5 4.5Z" fill="{th["tab"]}"/>')
    doc.add(doc.text(19.5, 30.5, no, 'M6', 11, th['tabtext'], anchor='middle', track=0.06))
    doc.add(doc.text(49, 25, name, 'D8', 17, th['ink'], track=0.04))
    sz = 7.2
    w = measure(sub, 'M4', sz, 0.06)
    if w > 138: sz *= 138 / w
    doc.add(doc.text(49.5, 38, sub, 'M4', sz, th['ink2'], track=0.06))
    doc.add(arrow_ne(194, 20, 8, th['accent'], 1.6))
    return doc.render()

def divider(part, n, total, th):
    """index divider between the parts of the file"""
    title, note = PARTS[part]
    W, H = 880, 44
    doc = Doc(W, H, f'Part {n} of {total}: {title.capitalize()}', alt_part(part, n, total))
    y, h = 8, 30
    doc.add(f'<rect x="6.5" y="{y+.5}" width="867" height="{h-1}" rx="3" fill="{th["paper2"]}" stroke="{th["edge"]}" stroke-opacity="{th["edge_o"]}"/>')
    pl = f'PART {n} OF {total}'
    pw = measure(pl, 'M6', 9.5, 0.16) + 30
    doc.add(f'<path d="M9.5 {y+.5}H{fmt(6+pw)}L{fmt(6+pw+13)} {y+h-.5}H9.5A3 3 0 0 1 6.5 {y+h-3.5}V{y+3.5}A3 3 0 0 1 9.5 {y+.5}Z" fill="{th["tab"]}"/>')
    doc.add(doc.text(20, y + h / 2 + 3.6, pl, 'M6', 9.5, th['tabtext'], track=0.16))
    tx = 6 + pw + 30
    doc.add(doc.text(tx, y + h / 2 + 6.2, title, 'D8', 18, th['ink'], track=0.03))
    tw = measure(title, 'D8', 18, 0.03)
    nw = measure(note, 'M4', 7.6, 0.14)
    doc.add(label(doc, 860, y + h / 2 + 2.8, note, th, size=7.6, anchor='end', face='M4', track=0.14, color=th['ink2']))
    doc.add(f'<path d="M{fmt(tx+tw+16)} {y+h/2}H{fmt(860-nw-16)}" stroke="{th["ink"]}" stroke-opacity="{th["rule_o"]}" stroke-dasharray="1 3"/>')
    return doc.render()

def footer(th):
    W, H = 880, 66
    doc = Doc(W, H, 'End of file', 'End of file. This file has a second copy. Change your theme to read it.')
    t = 'END OF FILE'
    tw = measure(t, 'M6', 10, 0.42)
    doc.add(f'<path d="M24 20H{fmt(440-tw/2-18)}M{fmt(440+tw/2+18)} 20H856" stroke="{th["accent"]}" stroke-opacity="0.6"/>')
    doc.add(doc.text(440, 23.6, t, 'M6', 10, th['accent'], anchor='middle', track=0.42))
    doc.add(doc.text(440, 47, 'This file has a second copy. Change your theme to read it.', 'G4', 13, th['ink2'], anchor='middle'))
    return doc.render()

# ====================================================================== write the images
written = []
def put(name, svg):
    with open(os.path.join(ASSETS, name), 'w', encoding='utf-8', newline='\n') as f: f.write(svg)
    written.append(name)

for old in os.listdir(ASSETS):
    if old.endswith('.svg'): os.remove(os.path.join(ASSETS, old))
for tid, th in TH.items():
    put(f'cover-{tid}.svg', cover(th))
    for r in ROUTES:
        put(f'route-{r[1].lower()}-{tid}.svg', route(r, th))
    for n, part in enumerate(ORDER, 1):
        put(f'part-{part}-{tid}.svg', divider(part, n, len(ORDER), th))
    for i, e in enumerate(AGENTS):
        put(f'{e["key"]}-{tid}.svg', tile(e, th, i))
    put(f'hermes-{tid}.svg', hermes(th))
    for i, e in enumerate(SYSTEMS):
        put(f'{e["key"]}-{tid}.svg', card(e, th, i))
    put(f'end-{tid}.svg', footer(th))
if os.path.abspath(BANNER_SRC) != os.path.abspath(os.path.join(ASSETS, 'banner.gif')):
    shutil.copyfile(BANNER_SRC, os.path.join(ASSETS, 'banner.gif'))

# ====================================================================== README.md
def pic(base, alt, width):
    return (f'<picture><source media="(prefers-color-scheme: dark)" srcset="./assets/{base}-dark.svg" />'
            f'<img src="./assets/{base}-light.svg" width="{width}" alt="{html.escape(alt, quote=True)}" /></picture>')

def esc_t(s):
    # a dollar sign is written as an entity so GitHub never reads two of them as the ends of a formula
    return html.escape(plain(s), quote=False).replace('$', '&#36;')

L = []
L.append('<!-- Profile README. The images in assets/ come in pairs, a print copy for light themes and a safelight copy for dark ones.')
if os.path.isfile(os.path.join(OUT, 'tools', 'build.py')):
    L.append('     They are generated. To change a number, edit the data block in tools/build.py and run it: the images, alt text and text table all follow. -->')
else:
    L.append('     They are generated from one data block, so the images, alt text and text table agree. -->')
L.append('<p align="center">')
L.append('<img src="./assets/banner.gif" width="100%" alt="Pixel art, animated: a knight resting beside a bonfire at night" />')
L.append(pic('cover', alt_cover(), '100%'))
for r in ROUTES:
    L.append(f'<a href="{r[3]}">{pic("route-" + r[1].lower(), {"LINKEDIN": "LinkedIn"}.get(r[1], r[1].capitalize()) + ": " + r[2], "24%")}</a>')
L.append('</p>')
L.append('')
L.append(f'<p align="center">{esc_t(INTRO)}</p>')
L.append('')
for n, part in enumerate(ORDER, 1):
    title, note = PARTS[part]
    L.append('<p align="center">')
    L.append(pic(f'part-{part}', alt_part(part, n, len(ORDER)), '100%'))
    if part == 'agents':
        for e in AGENTS:
            L.append(f'<a href="{e["url"]}">{pic(e["key"], alt_tile(e), "49%")}</a>')
    elif part == 'flagship':
        L.append(f'<a href="{HERMES["url"]}">{pic("hermes", alt_hermes(), "100%")}</a>')
    else:
        for e in SYSTEMS:
            L.append(f'<a href="{e["url"]}">{pic(e["key"], alt_card(e), "32%")}</a>')
    L.append('</p>')
    L.append('')
    if part == 'flagship':
        L.append(f'<p>{esc_t(HERMES_STORY)}</p>')
        L.append('')
L.append('<p align="center">')
L.append('Also on file: ' + ', and '.join(f'<a href="{u}">{n}</a>, {d}' for n, u, d in ALSO) + '.<br />')
L.append(esc_t(ALSO_TAIL))
L.append('</p>')
L.append('')
L.append('<details>')
L.append('<summary>Read this file as text, with the source of each number</summary>')
L.append('<br />')
L.append('<table>')
L.append('<tr><th>Exhibit</th><th>What it is</th><th>Numbers</th><th>Where they come from</th></tr>')
def code_t(s_):
    return re.sub(r'`([^`]+)`', r'<code>\1</code>', esc_t(s_))

for e in ALL:
    if e is HERMES:
        what = e['sub'] + ' ' + e['method']
        where = f'<a href="{e["url"]}">{e["link"]}</a>'
    elif 'rows' in e:
        what = e.get('about') or (e['what'] + ((' ' + e['desc']) if e['desc'] else ''))
        where = f'<a href="{e["url"]}">{e["where"]}</a>'
    else:
        what = e.get('about') or (e['what'] + ' ' + e['desc'])
        where = f'<a href="{e["url"]}">{e["link"]}</a>'
    L.append(f'<tr><td><b>{e["k"]} \u00b7 {e["name"]}</b><br />{where}</td><td>{esc_t(what)}</td>'
             f'<td>{esc_t(e["nums"])}</td><td>{code_t(e["src"])}</td></tr>')
L.append('</table>')
p_ = PERSON
L.append(f'<p>{p_["name"]} ({p_["handle"]}). {p_["school"]}. {p_["place"]}. '
         '<a href="https://mal0ss.com/">mal0ss.com</a> \u00b7 <a href="https://mal0ss.com/resume">resume</a> \u00b7 '
         '<a href="https://linkedin.com/in/mal0ware">LinkedIn</a> \u00b7 <a href="mailto:mal0ss.network@gmail.com">mal0ss.network@gmail.com</a></p>')
L.append('</details>')
L.append('')
L.append('<p align="center">')
L.append(pic('end', 'End of file. This file has a second copy. Change your theme to read it.', '100%'))
L.append('</p>')
readme = '\n'.join(L) + '\n'
with open(os.path.join(OUT, 'README.md'), 'w', encoding='utf-8', newline='\n') as f: f.write(readme)

# ====================================================================== preview.html (GitHub's look, dark first, no script)
def force(md, light):
    def sub(m):
        dark_src, img = m.group(1), m.group(2)
        return img if light else img.replace(re.search(r'src="([^"]+)"', img).group(1), dark_src)
    body = re.sub(r'<picture><source media="\(prefers-color-scheme: dark\)" srcset="([^"]+)" />(<img [^>]+/>)</picture>', sub, md)
    return re.sub(r'<!--.*?-->\n', '', body, flags=re.S)

PREVIEW = '''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Profile README preview: the final</title>
<meta name="robots" content="noindex">
<style>
*{box-sizing:border-box}
html,body{margin:0}
body{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans",Helvetica,Arial,sans-serif,"Apple Color Emoji","Segoe UI Emoji";font-size:14px;line-height:1.5}
input[name=t]{position:absolute;opacity:0;pointer-events:none}
.page{min-height:100vh;padding:0 0 64px;background:#0d1117;color:#f0f6fc}
.bar{display:flex;gap:16px;align-items:center;justify-content:center;padding:12px 16px;font-size:12px;border-bottom:1px solid #3d444d;color:#9198a1}
.bar label{cursor:pointer;padding:4px 12px;border:1px solid #3d444d;border-radius:6px;color:inherit}
.box{width:930px;max-width:calc(100% - 16px);margin:24px auto 0;border:1px solid #3d444d;border-radius:6px;padding:24px}
.crumb{font:12px/1.5 ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace;margin-bottom:16px;color:#f0f6fc}
.crumb span{color:#9198a1}
.markdown-body{font-size:16px;line-height:1.5;word-wrap:break-word;width:880px;max-width:100%}
.markdown-body p{margin:0 0 16px}
.markdown-body img{max-width:100%;height:auto;box-sizing:content-box;border-style:none;vertical-align:baseline}
.markdown-body a{color:#4493f8;text-decoration:none}
.markdown-body a:hover{text-decoration:underline}
.markdown-body details{display:block;margin:0 0 16px}
.markdown-body summary{display:list-item;cursor:pointer}
.markdown-body table{border-spacing:0;border-collapse:collapse;display:block;width:max-content;max-width:100%;overflow:auto;margin:0 0 16px;font-size:16px}
.markdown-body th,.markdown-body td{padding:6px 13px;border:1px solid #3d444d;vertical-align:top}
.markdown-body th{font-weight:600}
.markdown-body tr{background:#0d1117;border-top:1px solid #3d444db3}
.markdown-body tr:nth-child(2n){background:#151b23}
.light{display:none}
#tl:checked~.page{background:#fff;color:#1f2328}
#tl:checked~.page .bar{border-color:#d1d9e0;color:#59636e}
#tl:checked~.page .bar label{border-color:#d1d9e0}
#tl:checked~.page .box{border-color:#d1d9e0}
#tl:checked~.page .crumb{color:#1f2328}
#tl:checked~.page .crumb span{color:#59636e}
#tl:checked~.page .dark{display:none}
#tl:checked~.page .light{display:block}
#tl:checked~.page .markdown-body a{color:#0969da}
#tl:checked~.page .markdown-body th,#tl:checked~.page .markdown-body td{border-color:#d1d9e0}
#tl:checked~.page .markdown-body tr{background:#fff;border-top-color:#d1d9e0b3}
#tl:checked~.page .markdown-body tr:nth-child(2n){background:#f6f8fa}
#td:checked~.page label[for=td],#tl:checked~.page label[for=tl]{border-color:#8957e5;color:#8957e5}
</style>
</head>
<body>
<input type="radio" name="t" id="td" checked>
<input type="radio" name="t" id="tl">
<div class="page">
<div class="bar"><span>Preview of README.md as GitHub renders it. Not published.</span><label for="td">Dark</label><label for="tl">Light</label></div>
<div class="box">
<div class="crumb">mal0ware<span> / </span>README<span>.md</span></div>
<article class="markdown-body dark">
%DARK%
</article>
<article class="markdown-body light">
%LIGHT%
</article>
</div>
</div>
</body>
</html>
'''
with open(os.path.join(OUT, 'preview.html'), 'w', encoding='utf-8', newline='\n') as f:
    f.write(PREVIEW.replace('%DARK%', force(readme, False)).replace('%LIGHT%', force(readme, True)))

print('wrote', OUT)
big = 0
for n in written:
    sz = os.path.getsize(os.path.join(ASSETS, n))
    big = max(big, sz)
    assert sz < 1_000_000, n
print(f'  {len(written)} svg, largest {big} bytes, total {sum(os.path.getsize(os.path.join(ASSETS, n)) for n in written)} bytes, plus banner.gif')
