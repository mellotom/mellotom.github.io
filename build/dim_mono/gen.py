# builds the DIM!!MONO!! page (mellotom.music/dim-mono/) as a travelers guide sheet
# usage: python3 build/dim_mono/gen.py ../dvca-navigator/index.html dim-mono/index.html
import re, sys, math, datetime
tpl = open(sys.argv[1], encoding='utf-8').read()
out = sys.argv[2]
REV = datetime.date.today().strftime('%Y.%m')
import json, os
GUMROAD = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'gumroad.json'), encoding='utf-8'))['dim_mono']
TITLE = 'DIM!!MONO!! · free ableton monitoring rack by mellotom'
U = 'color: inherit; text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 2px'
INK, INK2, MUTE = 'var(--cF2F2F0)', 'var(--cD0D0CC)', 'var(--c96968F)'
BG, PANEL, FIELD, LINE = 'var(--c0E0E0F)', 'var(--c171718)', 'var(--c2A2A2B)', 'var(--c3A3A3B)'
R, P, O, B, Y, G, DARK = 'var(--cE5484D)', 'var(--cE83E8C)', 'var(--cF28A2A)', 'var(--c3FA7E0)', 'var(--cE8C534)', 'var(--c2FB36A)', 'var(--c111112)'
STRIPES = [B, Y, G, O, 'var(--cE6E6E3)']

head = tpl[:tpl.find('<div id="frame">')]
head = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', head, count=1)
head = re.sub(r'<meta name="description" content="[^"]*">',
              '<meta name="description" content="DIM!!MONO!!: a free ableton audio effect rack for the end of your master bus. switch between normal, mono, dim and dim + mono to reference your mix quieter and in mono.">', head, count=1)
head = head.replace('</style>', '.mmfig{display:block;width:100%;height:auto}.mmbtn{display:inline-flex;align-items:center;gap:8px;font-family:\'Roboto Mono\',monospace;font-weight:600;font-size:12px;padding:8px 12px;border:1.5px solid var(--cF2F2F0);color:var(--cF2F2F0);text-decoration:none}.mmbtn.go{background:var(--c3FA7E0);border-color:var(--c3FA7E0);color:var(--c111112)}.mmbtn:hover{border-color:var(--cF28A2A);color:var(--cF28A2A)}.mmbtn.go:hover{background:var(--cF28A2A);border-color:var(--cF28A2A);color:var(--c111112)}.mmacts{display:flex;flex-wrap:wrap;gap:8px}@media screen and (max-width: 899px){.dmrack{flex-direction:column}}.m-titlerow{align-items:last baseline!important}.m-sub.mmacts{padding-bottom:0!important}@media screen and (max-width: 899px){.m-titlerow{flex-wrap:wrap!important;row-gap:14px!important}.m-sub.mmacts{flex-basis:100%;padding-bottom:0!important}.m-sub.mmacts .mmbtn{font-size:13px!important;padding:9px 14px!important}}.btp{font-family:\'Archivo\',sans-serif;font-size:13.5px;line-height:1.5;color:var(--cD0D0CC);margin:6px 0 0}.btp b{color:var(--cF2F2F0)}#sheet .m-grid>.col{gap:30px}@media screen and (max-width: 899px){.btdev .mmfig{width:100%}.btdev div[style*="width: 832px"]{width:100%!important;flex:none!important;box-sizing:border-box}.btdev div[style*="display: flex; gap: 28px"]{flex-direction:column}}html.tall .btdev div[style*="width: 832px"]{width:100%!important;flex:none!important;box-sizing:border-box}html.tall .btdev div[style*="display: flex; gap: 28px"]{flex-direction:column}@media screen and (max-width: 899px){.btdev{grid-column:auto!important;grid-row:auto!important}}html.tall .btdev{grid-column:1 / -1!important;grid-row:auto!important}@media screen and (max-width: 899px){h1.m-h1.long{font-size:min(56px,9.4vw)!important}}\n</style>', 1)
tail = tpl[tpl.find('</footer>') + len('</footer>'):]

import os as _os
_COF = open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'coffee.html'), encoding='utf-8').read()  # the buy me a coffee button the other guides use
def coffee(note=''):
    n = f'<span style="font-family: Roboto Mono, monospace; font-size: 10.5px; color: {MUTE}; text-align: right; max-width: 280px">{note}</span>' if note else ''
    return f'<div class="noprint m-btns" style="margin-top: auto; display: flex; flex-wrap: wrap; justify-content: flex-end; align-items: center; gap: 10px">{n}{_COF}</div>'
def sec(n, col, title, sc, body):
    return (f'<section class="sec"><div class="sh"><span class="sn" style="background: {col}; color: {DARK}">{n:02d}</span>'
            f'<h2 class="st">{title}</h2><span class="sc">{sc}</span></div>{body}</section>')
def r(k, a): return f'<div class="r"><div class="kc">{k}</div><div class="a">{a}</div></div>'
def v(t): return f'<span class="v">{t}</span>'
def nm(t): return f'<span class="nm">{t}</span>'
def b(t): return f'<span class="b">[ {t} ]</span>'
def para(*ps): return ''.join(f'<p class="btp">{p}</p>' for p in ps)
def figsec(title, sc, svg):
    return (f'<section class="sec" style="gap: 8px"><div style="display: flex; justify-content: space-between; align-items: baseline; border-top: 4px solid {INK}; padding-top: 6px">'
            f'<span style="font-family: \'Archivo\', sans-serif; font-weight: 900; font-size: 20px; letter-spacing: -.015em">{title}</span><span class="sc">{sc}</span></div>{svg}</section>')
MONO = 'font-family="Roboto Mono, monospace"'; SANS = 'font-family="Archivo, sans-serif"'

# ---- the default curve, from the preset's settings: 48 dB/oct high pass at 180 Hz, low shelf -5 dB at 640 Hz, high shelf 0 dB at 5 kHz
# ---- DIM!!MONO!! content (facts read from DIM!!MONO!!.adg: one macro drives the chain selector; four chains)
DIMDB = '−16 dB'
def rack():
    # the rack as it sits in live, macro variations open · 205 x 237, after a screenshot
    s = [f'<svg class="mmfig" viewBox="0 0 205 237" role="img" aria-label="the DIM!!MONO!! rack with its four macro variations">']
    s.append(f'<rect x="0.5" y="0.5" width="204" height="236" rx="4" fill="{PANEL}" stroke="{LINE}"/>')
    s.append(f'<rect x="0.5" y="0.5" width="204" height="22" rx="4" fill="{FIELD}"/>')
    s.append(f'<circle cx="12" cy="11.5" r="6" fill="{R}"/><text x="24" y="15.5" {MONO} font-size="10" font-weight="700" fill="{INK}">[ DIM!!MONO!! ]</text>')
    for i in range(3): s.append(f'<circle cx="{160 + i * 15}" cy="11.5" r="5.5" fill="{LINE}"/>')
    for i in range(4): s.append(f'<circle cx="12" cy="{40 + i * 20}" r="6" fill="{R if i == 1 else LINE}"/>')
    s.append(f'<rect x="80" y="30" width="50" height="15" rx="7.5" fill="{FIELD}"/><text x="105" y="41" text-anchor="middle" {SANS} font-size="9.5" font-weight="600" fill="{INK}">New</text>')
    for i, t in enumerate(['NORMAL', 'MONO', 'DIM', 'DIM + MONO']):
        y = 52 + i * 22; sel = i == 0
        s.append(f'<rect x="28" y="{y}" width="168" height="20" rx="1.5" fill="{R if sel else FIELD}" opacity="{1 if sel else .9}"/>')
        s.append(f'<rect x="34" y="{y + 6}" width="10" height="8" rx="1.5" fill="{DARK if sel else MUTE}"/>')
        s.append(f'<text x="54" y="{y + 14}" {SANS} font-size="10.5" font-weight="{800 if sel else 600}" fill="{INK}">{t}</text>')
        s.append(f'<path d="M180 {y + 5} l9 5 l-9 5 z" fill="{INK if sel else MUTE}"/>')
    s.append(f'<text x="112" y="182" text-anchor="middle" {SANS} font-size="10" font-weight="600" fill="{MUTE}">Macro Variations</text>')
    s.append('</svg>')
    return ''.join(s)
def chainmap():
    W = 400
    zones = [('NORMAL', 0, 31, 'untouched', MUTE), ('MONO', 32, 63, 'mono · 0 dB', B), ('DIM + MONO', 64, 95, f'mono · {DIMDB}', Y), ('DIM', 96, 127, f'stereo · {DIMDB}', G)]
    X = lambda v: 4 + v / 127 * (W - 8)
    s = [f'<svg class="mmfig" viewBox="0 0 {W} 176" role="img" aria-label="the macro sweeps the chain selector across four chains">']
    s.append(f'<text x="0" y="11" {MONO} font-size="9.5" fill="{MUTE}">chain selector · 0–127 · driven by the one macro</text>')
    for name, a, b2, what, col in zones:
        x0, x1 = X(a), X(b2 + 1) if b2 < 127 else X(127)
        s.append(f'<rect x="{x0:.1f}" y="44" width="{x1 - x0 - 2:.1f}" height="40" fill="{col}"/>')
        s.append(f'<text x="{(x0 + x1) / 2:.1f}" y="69" text-anchor="middle" {MONO} font-size="10.5" font-weight="700" fill="{DARK}">{name}</text>')
        s.append(f'<text x="{(x0 + x1) / 2:.1f}" y="102" text-anchor="middle" {MONO} font-size="9.5" fill="{INK}">{what}</text>')
        s.append(f'<text x="{x0 + 1:.1f}" y="120" {MONO} font-size="9" fill="{MUTE}">{a}</text>')
    s.append(f'<text x="{X(127):.1f}" y="120" text-anchor="end" {MONO} font-size="9" fill="{MUTE}">127</text>')
    for name, val in (('NORMAL', 0), ('MONO', 42), ('DIM + MONO', 83), ('DIM', 127)):
        x = X(val)
        s.append(f'<path d="M{x - 5:.1f} 28 h10 l-5 9 z" fill="{INK}"/><line x1="{x:.1f}" x2="{x:.1f}" y1="37" y2="44" stroke="{INK}" stroke-width="1.5"/>')
        s.append(f'<text x="{min(max(x, 14), W - 14):.1f}" y="24" text-anchor="{"start" if val == 0 else "end" if val == 127 else "middle"}" {MONO} font-size="9.5" font-weight="700" fill="{INK}">{val}</text>')
    s.append(f'<text x="0" y="146" {MONO} font-size="9.5" fill="{MUTE}">▼ = where each macro variation sets the macro</text>')
    s.append(f'<text x="0" y="164" {MONO} font-size="9.5" fill="{MUTE}">one utility per chain does the work · normal has none</text>')
    s.append('</svg>')
    return ''.join(s)
def workflow():
    W = 400
    steps = [('1', 'DIM + MONO', 'most of the mix', True, True, Y), ('2', 'DIM', 'the stereo field', True, False, G), ('3', 'MONO', 'the hot tub → the pool', False, True, B), ('4', 'NORMAL', 'did it hold up?', False, False, MUTE)]
    s = [f'<svg class="mmfig" viewBox="0 0 {W} 300" role="img" aria-label="the four-step listening order">']
    for i, (n, name, what, dim, mono, col) in enumerate(steps):
        y = 6 + i * 74
        s.append(f'<rect x="0" y="{y}" width="{W}" height="58" fill="{FIELD}"/><rect x="0" y="{y}" width="8" height="58" fill="{col}"/>')
        s.append(f'<text x="22" y="{y + 26}" {MONO} font-size="12" font-weight="700" fill="{INK}">{n} · {name}</text>')
        s.append(f'<text x="22" y="{y + 46}" {MONO} font-size="10" fill="{MUTE}">{what}</text>')
        # level meter: dim = short
        lv = 0.32 if dim else 0.9
        s.append(f'<rect x="{W - 120}" y="{y + 14}" width="10" height="30" fill="{LINE}"/><rect x="{W - 120}" y="{y + 14 + 30 * (1 - lv):.1f}" width="10" height="{30 * lv:.1f}" fill="{col}"/>')
        s.append(f'<text x="{W - 104}" y="{y + 33}" {MONO} font-size="9.5" fill="{INK2}">{"dim" if dim else "full"}</text>')
        # stereo / mono dots
        if mono:
            s.append(f'<circle cx="{W - 34}" cy="{y + 29}" r="8" fill="{col}"/>')
        else:
            s.append(f'<circle cx="{W - 46}" cy="{y + 29}" r="7" fill="{col}"/><circle cx="{W - 22}" cy="{y + 29}" r="7" fill="{col}"/>')
        if i < 3:
            s.append(f'<path d="M{W / 2 - 6} {y + 62} h12 l-6 8 z" fill="{INK}"/>')
    s.append('</svg>')
    return ''.join(s)

c1 = ''.join([
 sec(1, B, 'what it is', 'dm_01', ''.join([
   r(v('an audio effect rack'), 'four chains, one macro, four macro variations'),
   r(v('one job'), 'switch how you monitor your mix: quieter, in mono, or both'),
   r(v('where'), 'the very last device on your master bus'),
   r(v('price'), 'free · name your price if you want to'),
 ])),
 sec(2, B, 'the four modes', 'dm_02 · fig.03', ''.join([
   r(v('NORMAL'), 'the mix as it is · this chain is empty'),
   r(v('MONO'), 'summed to mono · level unchanged'),
   r(v('DIM'), f'stereo · down {DIMDB}'),
   r(v('DIM + MONO'), f'summed to mono · down {DIMDB}'),
   r(v('how'), 'one utility per chain sets mono and gain'),
 ])),
 sec(3, Y, 'switching', 'dm_03', ''.join([
   r(v('macro variations'), 'open the rack’s variations and press the mode you want · fig.02'),
   r(v('or the macro'), b('NORMAL/MONO DIM+MONO/DIM') + ' · sweeps the chain selector through the four chains'),
   r(v('macro values'), 'NORMAL 0 · MONO 42 · DIM + MONO 83 · DIM 127'),
 ])),
])
c2 = ''.join([
 figsec('__fig.03 : the chains', 'chain selector map', chainmap()),
 sec(4, Y, 'where it goes', 'dm_04 · last in line', ''.join([
   r(v('master bus'), 'after everything else, including your limiter'),
   r(v('why last'), 'it only changes what you hear · nothing after it can undo or react to the change'),
   r(v('it’s for listening'), 'a monitoring control, not a mix move'),
 ])),
])
c3 = ''.join([
 sec(5, G, 'the listening order', 'dm_05 · fig.04', ''.join([
   r(nm('1') + ' ' + v('dim + mono'), 'where most of the mixing happens · whatever sticks out is hard to miss'),
   r(nm('2') + ' ' + v('dim'), 'once the balance is close · the stereo field, at the same low level'),
   r(nm('3') + ' ' + v('mono'), 'the jump back up in level · does the balance still hold after the stereo moves?'),
   r(nm('4') + ' ' + v('normal'), 'when all three sound right · the final check'),
 ])),
 figsec('__fig.04 : the order', 'every mix', workflow()),
])
c4 = ''.join([
 sec(6, O, 'before you export', 'dm_06 · important', ''.join([
   r(v('back to NORMAL'), 'DIM!!MONO!! sits on the master, so the mode it’s in ends up in your render'),
   r(v('habit'), 'switch to NORMAL, or turn the rack off, before every bounce'),
 ])),
 sec(7, P, 'install', 'dm_07', ''.join([
   r(v('download'), f'<a href="{GUMROAD}" target="_blank" rel="noopener" style="{U}">get the rack</a> · free, with a name-your-price option'),
   r(v('use it'), 'drag the file onto your master track, after your last device'),
   r(v('keep it'), 'drop it into your user library so it sits in live’s browser'),
   r(v('saved in'), 'ableton live 12.2'),
 ])),
]) + coffee()
WHY = para(
 '<b>DIM!!MONO!! lives at the very end of my master bus.</b> it’s a monitoring control: one switch that lets me reference a mix quieter, in mono, or both.',
 'most of my mixing happens in <b>DIM + MONO</b>. quiet and summed to mono, the elements sticking out of the mix are hard to miss.',
 'once the balance is close, i switch to <b>DIM</b> in stereo. it’s the same low level, so there’s no extra excitement from a volume jump, but now i can hear how everything sits in the stereo field.',
 'when i’m happy in DIM, i jump up to <b>MONO</b>. it’s like going from the hot tub to the pool: the level change recontextualizes the mix again and shows whether the overall balance survived the rebalancing and spatial moves i made in DIM.',
 'once it sounds good in all three, i switch back to <b>NORMAL</b> to hear how the changes held up. i do this on every single mix.')
LEG = ''.join(f'<p style="margin: 0 0 6px"><b style="color: {INK}">{k}</b> · {t}</p>' for k, t in [
 ('1:1', 'the rack as it loads, variations open'), ('NORMAL', 'selected in red'), ('variations', 'press one to switch modes'), ('macro', 'the one knob behind it, hidden here')])
panel = (f'<div class="m-panel" style="display: flex; flex-direction: column; background: {PANEL}; color: {INK}; border: 2px solid {INK}; padding: 0 26px 18px; min-width: 0; min-height: 0">'
 '<div style="display: flex; flex-direction: column; gap: 2px; margin: 0 -26px 12px" aria-hidden="true">' + ''.join(f'<div style="height: 4px; background: {c}"></div>' for c in STRIPES) + '</div>'
 f'<div style="display: flex; justify-content: space-between; align-items: baseline"><span style="font-family: \'Archivo\', sans-serif; font-weight: 900; font-size: 27px; line-height: 1; letter-spacing: -.02em">__fig.01 : in my words</span><span class="sc">why it exists</span></div>'
 f'<div style="margin-top: 6px">{WHY}</div><div style="height: 18px"></div>'
 + figsec('__fig.02 : the rack', 'as it loads in live',
          f'<div class="dmrack" style="display: flex; gap: 24px; align-items: flex-start"><div style="flex: none; width: 236px; border: 1px solid {INK}; padding: 12px; background: {BG}">{rack()}</div>'
          f'<div style="min-width: 0; font-family: Archivo, sans-serif; font-size: 13px; line-height: 1.5; color: {INK2}">{LEG}</div></div>')
 + '<div style="flex: 1"></div>'
 f'<section class="sec" style="gap: 10px; margin-top: 14px"><div class="sh"><span class="sn" style="background: {B}; color: {DARK}">08</span><h2 class="st">get it</h2><span class="sc">dm_08 · free</span></div>'
 f'<div class="mmacts"><a class="mmbtn go" href="{GUMROAD}" target="_blank" rel="noopener">free download</a></div></section>'
 '</div>')

crops = ''.join(f'<div class="crop" style="{p}" aria-hidden="true"></div>' for p in [
 f'top: 24px; left: 24px; border-top: 2px solid {INK}; border-left: 2px solid {INK}', f'top: 24px; right: 24px; border-top: 2px solid {INK}; border-right: 2px solid {INK}',
 f'bottom: 24px; left: 24px; border-bottom: 2px solid {INK}; border-left: 2px solid {INK}', f'bottom: 24px; right: 24px; border-bottom: 2px solid {INK}; border-right: 2px solid {INK}'])
ticks = ''.join(f'<div class="m-hide" style="position: absolute; {side}: 26px; top: 360px; bottom: 120px; width: 14px; background: repeating-linear-gradient(to bottom, {INK} 0 2px, transparent 2px 28px)" aria-hidden="true"></div>' for side in ('left', 'right'))
ARROW = '<svg width="14" height="9" viewBox="0 0 14 9" aria-hidden="true" style="display: block; flex: none"><path d="M13.2 4.5 H1.6 M5.1 1 L1.6 4.5 L5.1 8" fill="none" stroke="currentColor" stroke-width="1.3"></path></svg>'
def stat(n, lab, acc=False):
    return (f'<div style="padding: 7px 10px; border-right: 2px solid {INK}; border-bottom: 2px solid {INK}; display: flex; align-items: baseline; gap: 10px">'
            f'<span style="font-family: \'Archivo\', sans-serif; font-weight: 900; font-size: 30px; line-height: 1; letter-spacing: -.02em; color: {B if acc else INK}">{n}</span>'
            f'<span style="font-family: \'Roboto Mono\', monospace; font-size: 10px; color: {MUTE}; white-space: nowrap">{lab}</span></div>')
header = f'''<header style="padding-top: 30px; display: flex; flex-direction: column; gap: 14px">
<div class="m-slugs" style="display: flex; justify-content: space-between; font-family: 'Roboto Mono', monospace; font-size: 10.5px; line-height: 1.45; color: {INK}">
<div style="display: flex; flex-direction: column"><span style="font-weight: 600">dim!!mono!! ................... 00.00_04</span><span>monitoring rack ..... <a href="{GUMROAD}" target="_blank" rel="noopener" style="{U}">free download</a></span></div>
<div class="tm-line" style="display: flex; flex-direction: column; align-items: center"><span><a class="tm" href="/tools/" style="display: inline-flex; align-items: center; gap: 5px">{ARROW}<span>back to free tools</span></a></span><span>mode ....................... <button type="button" class="tm" data-t="alt" aria-pressed="false">light</button>/<button type="button" class="tm" data-t="native" aria-pressed="false">dark</button></span><span class="vw-line">view ............. <button type="button" class="tm" data-v="sheet" aria-pressed="false">sheet</button>/<button type="button" class="tm" data-v="scroll" aria-pressed="false">scroll</button></span></div>
<div style="display: flex; flex-direction: column; text-align: right; position: relative"><span>made by ................ <a href="https://linktr.ee/mellotom" target="_blank" rel="noopener" style="{U}">mellotom</a></span><span>rev ............................ {REV}</span><span class="gc" data-l="40" style="position: absolute; right: 0; top: 100%; white-space: nowrap; visibility: hidden">visitors</span></div>
</div>
<div class="m-hgrid" style="display: grid; grid-template-columns: minmax(0, 1fr) 720px; gap: 56px; align-items: end">
<div style="display: flex; flex-direction: column; gap: 12px; min-width: 0">
<div class="m-titlerow" style="display: flex; align-items: flex-end; gap: 28px">
<h1 class="m-h1 long" style="margin: 0; font-family: 'Archivo', sans-serif; font-weight: 900; font-size: 116px; line-height: .8; letter-spacing: -.035em; white-space: nowrap">DIM!!MONO!!</h1>
<div class="m-sub mmacts" style="padding-bottom: 6px; gap: 10px"><a class="mmbtn go" style="font-size: 17px; padding: 12px 18px" href="{GUMROAD}" target="_blank" rel="noopener">free download</a></div>
</div>
<div class="ttlbar" style="height: 14px; background: {INK}"></div>
</div>
<div style="display: flex; flex-direction: column; gap: 10px">
<div class="stx" style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); border-top: 2px solid {INK}; border-left: 2px solid {INK}">{stat('−16', 'dB when dimmed', True)}{stat('4', 'listening modes')}{stat('1', 'macro')}</div>
<div style="display: flex; flex-wrap: wrap; gap: 6px 18px; font-family: 'Roboto Mono', monospace; font-size: 11px; color: {INK2}; align-items: baseline"><span>[ name ] = the macro on the rack</span><span>numbers = listening order</span><span>ableton audio effect rack</span></div>
</div>
</div>
</header>'''
stripes = '<div class="m-stripes" style="display: flex; flex-direction: column; gap: 3px; margin: 16px -64px 0" aria-hidden="true">' + ''.join(f'<div style="height: 3px; background: {c}"></div>' for c in STRIPES + [INK]) + '</div>'
strip = f'<div class="m-strip" style="display: flex; justify-content: space-between; padding: 8px 0; border-bottom: 1px solid {INK}; font-family: \'Roboto Mono\', monospace; font-size: 10.5px; color: {MUTE}"><span>monitoring control for the end of your master bus · normal, mono, dim and dim + mono on one macro · reference your mix quieter and in mono</span><span></span><span></span></div>'
grid = ('<div class="m-grid" style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)) minmax(0, 1.55fr); gap: 28px; padding-top: 14px; align-items: stretch; flex: 1; min-height: 0">'
        + ''.join(f'<div class="col" style="align-self: stretch">{c}</div>' for c in (c1, c2, c3, c4)) + panel + '</div>')
footer = f'''<footer class="m-footer" style="margin-top: 12px; margin-bottom: 24px; height: 50px; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)) minmax(0, 1.55fr); column-gap: 28px; font-family: 'Roboto Mono', monospace; font-size: 10.5px; line-height: 1.5; color: {MUTE}">
<div style="grid-column: 1 / span 4; border-top: 4px solid {INK}; display: flex; align-items: center"><span>design homage to the <a href="https://www.marvel.com/comics/guides/1556/house-of-xpowers-of-x" target="_blank" rel="noopener" style="{U}">house of x / powers of x</a> data pages — designed by tom muller with jonathan hickman<br>not affiliated with ableton or marvel</span></div>
<div style="display: flex; flex-direction: column; align-items: flex-end; justify-content: center; padding-top: 4px; color: {INK}; white-space: nowrap"><span style="display: block">conceived by&nbsp;<a href="https://linktr.ee/mellotom" target="_blank" rel="noopener" style="{U}">mellotom</a>&nbsp;· dim!!mono!! ... 00.00_04</span><span style="display: block; opacity: .62"><a href=https://mellotom.music/ai-usage-disclaimer/ style=color:inherit;text-underline-offset:2px>AI Usage Disclaimer</a></span></div>
</footer>'''
sheet = (f'<div id="frame">\n<div id="sheet" style="position: absolute; top: 0; left: 0; width: 2560px; height: 1440px; transform-origin: 0 0; box-sizing: border-box; background: {BG}; color: {INK}; display: flex; flex-direction: column; padding: 0 64px">\n'
         + crops + ticks + header + stripes + strip + grid + footer)
open(out, 'w', encoding='utf-8').write(head + sheet + tail)
print('ok')

