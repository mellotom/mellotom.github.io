# builds mellotom.music/charlie/ — the hidden neutron setup sheet (opened from the PARAPHONIC button on the neutron-navigator panel)
# usage: python3 build/charlie/gen.py ../neutron-navigator/index.html charlie/index.html
import re, sys, os, datetime
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import *

tpl = open(sys.argv[1], encoding='utf-8').read()
out = sys.argv[2]
REV = datetime.date.today().strftime('%Y.%m')
TITLE = 'neutron setup · synth to interface to speakers + ableton'
DESC = ('beginner setup guide: plug a behringer neutron into a behringer u-phoria umc202hd, set LINE / INST, PAD, GAIN and the '
        'SIG / CLIP lights, keep +48V off, use direct monitor, set good levels, wire edifier mr3 speakers and set up ableton live audio settings.')
U = 'color: inherit; text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 2px'

CSS = ('.xn{font-family:"Roboto Mono",monospace;font-weight:700;font-size:.72em;color:var(--c2F7690);vertical-align:super;line-height:0;margin-left:1px}'
       '.xb{display:grid;grid-template-columns:18px minmax(0,1fr);column-gap:6px;font-family:"Roboto Mono",monospace;font-size:10.5px;line-height:1.4;color:var(--c2F7690);padding:3px 0 0}'
       '.xb b{font-weight:700}.xs{border-top:1px dashed var(--c2F7690);margin-top:5px;padding-top:3px}'
       '.dz{border:2.5px solid var(--cB3252B);background:color-mix(in srgb,var(--cB3252B) 9%,transparent);padding:8px 10px;display:flex;gap:10px;align-items:flex-start}'
       '.dz .a{color:var(--c231B1B)}.dzt{font-family:"Archivo",sans-serif;font-weight:900;font-size:17px;line-height:1.1;color:var(--cB3252B);margin-bottom:3px}'
       '.cflow{display:block;width:100%;height:auto}'
       '@media screen and (max-width:899px){.cfw{overflow-x:auto;-webkit-overflow-scrolling:touch}.cflow{min-width:560px}}html.tall .cfw{overflow-x:auto}'
       '.cbtn{display:inline-flex;align-items:center;gap:10px;min-height:44px;padding:8px 14px;box-sizing:border-box;background:var(--c231B1B);color:var(--cF6F3F2)!important;'
       'font-family:"Roboto Mono",monospace;font-weight:700;font-size:13px;text-decoration:none;border:2px solid var(--c231B1B)}'
       '.cbtn:hover{background:var(--cB3252B);border-color:var(--cB3252B)}'
       '.ol{margin:0;padding:0 0 0 18px;font-family:"Archivo",sans-serif;font-size:13px;line-height:1.36;color:var(--c4B3E3E)}.ol li{padding:2px 0}.ol b{color:var(--c231B1B)}')

head = tpl[:tpl.find('<div id="frame">')]
head = re.sub(r'<title>.*?</title>', f'<title>{TITLE}</title>', head, count=1)
head = re.sub(r'<meta name="description" content="[^"]*">', f'<meta name="description" content="{DESC}">', head, count=1)
head = head.replace('<meta name="viewport"', '<meta name="robots" content="noindex"><meta name="viewport"', 1)
head = head.replace('</style>', CSS + '</style>', 1)
tail = tpl[tpl.find('</footer>') + len('</footer>'):]
tail = re.sub(r'document\.querySelectorAll\("a\[download\]"\)\.forEach\(function\(a\)\{[^}]*\}\);', '', tail)

X = {'n': 0}
NOTES = []


def x(text):
    """explainer marker; the note text is printed at the end of the section"""
    X['n'] += 1
    NOTES.append((X['n'], text))
    return f'<sup class="xn">{X["n"]}</sup>'


def notes():
    global NOTES
    if not NOTES:
        return ''
    h = '<div class="xs">' + ''.join(f'<div class="xb"><b>{n}</b><span>{t}</span></div>' for n, t in NOTES) + '</div>'
    NOTES = []
    return h


def sec(n, col, title, sc, body):
    return (f'<section class="sec"><div class="sh"><span class="sn" style="background: {col}; color: #1D1F21">{n:02d}</span>'
            f'<h2 class="st">{title}</h2><span class="sc">{sc}</span></div>{body}{notes()}</section>')


def r(k, a): return f'<div class="r"><div class="kc">{k}</div><div class="a">{a}</div></div>'
def v(t): return f'<span class="v">{t}</span>'
def b(t): return f'<span class="b">[ {t} ]</span>'


C = STRIPE
# ---------- column 1
s1 = sec(1, C[0], 'plug it in', 'cables', ''.join([
    r(v('① neutron'), f'<b>OUTPUT</b> (back) › <b>INPUT 1</b> on the front of the U-PHORIA, with a ¼-inch cable{x("¼-inch = the big plug, like a guitar cable. a plain guitar cable (one black ring on the tip, called TS) works. a TRS cable (two black rings) works too.")}'),
    r(v('② usb'), f'U-PHORIA back › your Mac. this one cable carries the sound both ways and powers the U-PHORIA{x("the U-PHORIA has no power switch. it turns on when the USB cable is plugged into a computer that is on.")}'),
    r(v('③ 2 trs cables'), f'U-PHORIA <b>OUTPUTS 1/L</b> and <b>2/R</b> (back) › the two TRS inputs on the back of the active MR3 speaker{x("TRS cables have two black rings on the tip. they are “balanced”: they cancel buzz and hum the cable picks up on the way.")}'),
    r(v('④ speakers'), 'active MR3 › passive MR3 with the speaker cable from the MR3 box'),
]))
s2 = sec(2, C[1], 'power order', 'on + off', ''.join([
    r(v('turn on'), f'Neutron and U-PHORIA first · <b>speakers last</b>'),
    r(v('turn off'), f'<b>speakers first</b> · then everything else{x("switching gear on or off can send a loud “pop” down the cables. if the speakers are already off, they can’t play it — your ears and speakers stay safe.")}'),
    r(v('start quiet'), 'turn the U-PHORIA <b>OUTPUT</b> knob and the MR3 volume down before you switch on, then bring them up slowly'),
    r(v('mr3 on / off'), 'press and hold the MR3 volume knob for about 1.5 seconds'),
]))
col1 = f'<div class="col">{s1}{s2}</div>'

# ---------- column 2
s3 = sec(3, C[2], 'the front panel', 'u-phoria', ''.join([
    r(b('LINE / INST'), f'set to <b>LINE</b> for the Neutron. <b>INST</b> is only for a guitar or bass plugged straight in{x("“line level” is the strong signal synths, drum machines and phones send. a guitar pickup makes a much weaker signal, so INST boosts it and changes how the input listens to it.")}'),
    r(b('PAD'), f'leave <b>off</b>. turn it on only if the red CLIP light still flashes with GAIN turned almost all the way down{x("PAD makes everything coming in quieter by a fixed amount, for sources that are too loud even with GAIN at the bottom.")}'),
    r(b('GAIN'), 'how much of the Neutron gets into the computer. start all the way down (counter-clockwise), then raise it'),
    r(v('SIG light'), '<b>green</b> = sound is coming in. it should flicker when you play'),
    r(v('CLIP light'), f'<b>red</b> = too loud. turn GAIN down until it never lights{x("“clipping” means the sound is so loud the top of the wave gets chopped off. it sounds crunchy and broken, and you can’t fix it later.")}'),
    r(b('OUTPUT'), 'speaker volume · <b>PHONES</b> = headphone volume. neither one changes what gets recorded'),
]))
s4 = sec(4, C[3], '+48V', 'phantom power', ''.join([
    '<div class="dz" role="note">' + warn_icon(30) + '<div><div class="dzt">danger: keep +48V OFF</div>'
    f'<div class="a">the <b>+48V</b> switch is on the <b>back</b> of the U-PHORIA. leave it <b>off</b> all the time{x("phantom power sends 48 volts of electricity up the cable to power a microphone. gear that doesn’t need it can buzz, pop loudly, or get damaged.")}.</div></div></div>',
    r(v('only turn on'), 'for a <b>condenser microphone</b> plugged in with an XLR cable (the 3-pin mic cable)'),
    r(v('never for'), 'the Neutron, keyboards, guitars or any ¼-inch cable'),
    r(v('before you flip it'), 'turn the speakers down · flip it back <b>off</b> when the mic is done. it powers both inputs at once'),
    r(v('+48V light'), 'on the front. if it’s lit, phantom power is on'),
]))
col2 = f'<div class="col">{s3}{s4}</div>'

# ---------- column 3
s5 = sec(5, C[4], 'good levels', 'gain', ''.join([
    '<ol class="ol">'
    '<li>U-PHORIA <b>GAIN</b> all the way down</li>'
    '<li>Neutron <b>VOLUME</b> turned up</li>'
    '<li>play the loudest sound you plan to use</li>'
    '<li>raise <b>GAIN</b> until green <b>SIG</b> flickers and red <b>CLIP</b> never lights</li>'
    f'<li>in ableton, the track meter should stay in the green and never hit the top{x("leave some space above your loudest note. that space is called headroom. too quiet is easy to fix later; too loud (clipped) is not.")}</li>'
    '</ol>',
    r(v('loudness'), f'to make it louder in the room, turn up <b>OUTPUT</b> — not GAIN{x("GAIN changes the sound going into the computer. OUTPUT only changes how loud you hear it.")}'),
]))
s6 = sec(6, C[5], 'direct monitor', 'zero delay', ''.join([
    r(v('what it does'), f'sends INPUT 1 straight to your speakers and headphones, skipping the computer — so there is zero delay{x("sound going through the computer arrives a tiny bit late. that delay is called latency. direct monitor skips the computer, so there’s none.")}'),
    r(v('switched off'), 'normal setting · you hear the Neutron through ableton, with any effects you add'),
    r(v('switched on'), 'when you hear a delay while playing or recording, or when ableton isn’t open'),
    r(v('watch out'), f'with it on <b>and</b> the ableton track listening, you hear the Neutron twice{x("two copies a few milliseconds apart sound hollow, like a flanger. use one or the other.")}'),
]))


# ---------- column 4
s7 = sec(7, C[0], 'ableton audio', 'settings', ''.join([
    r(v('open'), f'<b>Live</b> menu › <b>Settings</b>, or press <b>⌘ ,</b> (command + comma){x("older versions of Live call this window Preferences. it’s the same place.")}'),
    r(v('tab'), 'click the <b>Audio</b> tab on the left'),
    r(v('driver type'), '<b>CoreAudio</b> — always set this first'),
    r(v('input device'), 'the U-PHORIA (<b>UMC202HD</b>)'),
    r(v('output device'), 'the U-PHORIA (<b>UMC202HD</b>)'),
    r(v('sample rate'), f'<b>48000</b> (48 kHz) — Tom’s sessions run at 48k. never below 44100{x("sample rate = how many tiny snapshots of the sound the computer takes each second. 48000 a second is plenty.")}'),
]))
s8 = sec(8, C[1], 'buffer size', 'start at 256', ''.join([
    r(v('start'), '<b>256 samples</b>'),
    r(v('rule'), f'use the <b>lowest</b> buffer that doesn’t crackle or pop{x("the buffer is a small bucket of sound the computer fills before it plays it. a small bucket is fast, but the computer has to hurry to keep it full.")}'),
    r(v('crackles or pops'), 'raise it one step (256 › 512)'),
    r(v('why low'), f'a bigger buffer adds delay, so turns and notes reach your ears late. low = you hear changes right away{x("Live shows the delay in ms under the buffer setting as overall latency.")}'),
    r(v('when to change'), 'raise it for big sessions with lots of effects · lower it again for playing and recording'),
]))
s9 = sec(9, C[2], 'test it', 'hear the neutron', ''.join([
    '<ol class="ol">'
    '<li>new audio track: <b>⌘ T</b></li>'
    f'<li><b>Audio From</b> › <b>Ext. In</b> · below it pick <b>1</b>{x("can’t see Audio From? press ⌘ option I to show the in / out section.")}</li>'
    '<li><b>Monitor</b> › <b>In</b></li>'
    '<li>play the Neutron (no keyboard? turn up <b>VCA BIAS</b> for a steady note): the meter moves and you hear it</li>'
    '<li>done? set <b>Monitor</b> back to <b>Auto</b></li>'
    '</ol>',
]))
col3 = f'<div class="col">{s5}{s6}{s7}</div>'
col4 = f'<div class="col">{s8}{s9}</div>'

# ---------- panel
panel = (f'<div class="m-panel" style="display: flex; flex-direction: column; background: var(--cEDE6E5); color: var(--c231B1B); border: 2px solid var(--c231B1B); padding: 0 26px 16px; min-width: 0; min-height: 0">'
         '<div style="display: flex; flex-direction: column; gap: 2px; margin: 0 -26px 12px" aria-hidden="true">' + ''.join(f'<div style="height: 4px; background: {c}"></div>' for c in STRIPE) + '</div>'
         '<div class="m-figblock" style="flex: none; display: flex; flex-direction: column; gap: 8px">'
         '<div style="display: flex; justify-content: space-between; align-items: baseline"><span style="font-family: \'Archivo\', sans-serif; font-weight: 900; font-size: 27px; line-height: 1; letter-spacing: -.02em">__fig.01 : signal flow</span><span class="sc">follow the arrows · ① – ④ = cables</span></div>'
         + flow_svg() +
         '</div>'
         '<div style="margin-top: auto; display: flex; flex-direction: column; gap: 6px; padding-top: 10px">'
         '<div class="r"><div class="kc"><span class="v">the path</span></div><div class="a">Neutron › U-PHORIA › Mac (ableton) › U-PHORIA › MR3 speakers</div></div>'
         '<div class="r"><div class="kc"><span class="v" style="color: var(--c2F7690)">blue dashes</span></div><div class="a">direct monitor’s shortcut · see 06</div></div>'
         '<div class="r"><div class="kc"><span class="v" style="color: var(--cB3252B)">red</span></div><div class="a">+48V stays off · see 04</div></div>'
         '</div></div>')

# ---------- header
STEPS_BTN = ('<a class="cbtn noprint" href="steps/"><svg width="20" height="14" viewBox="0 0 20 14" aria-hidden="true"><path d="M1 2h3M1 7h3M1 12h3M7 2h12M7 7h12M7 12h12" stroke="currentColor" stroke-width="2" fill="none"/></svg>'
             '<span>step-by-step guide</span><svg width="14" height="9" viewBox="0 0 14 9" aria-hidden="true"><path d="M0.8 4.5 H12.4 M8.9 1 L12.4 4.5 L8.9 8" fill="none" stroke="currentColor" stroke-width="1.5"/></svg></a>')
stat = lambda n, t, c=INK: (f'<div style="padding: 7px 10px; border-right: 2px solid var(--c231B1B); border-bottom: 2px solid var(--c231B1B); display: flex; align-items: baseline; gap: 10px">'
                            f'<span style="font-family: \'Archivo\', sans-serif; font-weight: 900; font-size: 30px; line-height: 1; letter-spacing: -.02em; color: {c}">{n}</span>'
                            f'<span style="font-family: \'Roboto Mono\', monospace; font-size: 10px; color: var(--c776968); white-space: nowrap">{t}</span></div>')
header = f'''<header style="padding-top: 30px; display: flex; flex-direction: column; gap: 14px">
<div class="m-slugs" style="display: flex; justify-content: space-between; font-family: 'Roboto Mono', monospace; font-size: 10.5px; line-height: 1.45; color: var(--c231B1B)">
<div style="display: flex; flex-direction: column"><span style="font-weight: 600">charlie ......................... 00.10_02</span><span>neutron › u-phoria umc202hd › edifier mr3</span></div>
<div class="tm-line" style="display: flex; flex-direction: column; align-items: center"><span><a class="tm" href="/neutron-navigator/" style="display: inline-flex; align-items: center; gap: 5px"><svg width="14" height="9" viewBox="0 0 14 9" aria-hidden="true" style="display: block; flex: none"><path d="M13.2 4.5 H1.6 M5.1 1 L1.6 4.5 L5.1 8" fill="none" stroke="currentColor" stroke-width="1.3"></path></svg><span>back to neutron-navigator</span></a></span><span>mode ....................... <button type="button" class="tm" data-t="native" aria-pressed="false">light</button>/<button type="button" class="tm" data-t="alt" aria-pressed="false">dark</button></span><span class="vw-line">view ............. <button type="button" class="tm" data-v="sheet" aria-pressed="false">sheet</button>/<button type="button" class="tm" data-v="scroll" aria-pressed="false">scroll</button></span></div>
<div style="display: flex; flex-direction: column; text-align: right; position: relative"><span>source ....... behringer + edifier manuals</span><span>rev ............................ {REV}</span><span class="gc" data-l="40" style="position: absolute; right: 0; top: 100%; white-space: nowrap; visibility: hidden">visitors</span></div>
</div>
<div class="m-hgrid" style="display: grid; grid-template-columns: minmax(0, 1fr) 720px; gap: 56px; align-items: end">
<div style="display: flex; flex-direction: column; gap: 12px; min-width: 0">
<div class="m-titlerow" style="display: flex; align-items: flex-end; gap: 28px">
<h1 class="m-h1" style="margin: 0; font-family: 'Archivo', sans-serif; font-weight: 900; font-size: 124px; line-height: .8; letter-spacing: -.035em">neutron</h1>
<div class="m-sub" style="display: flex; flex-direction: column; gap: 3px; padding-bottom: 2px; font-family: 'Archivo', sans-serif; font-weight: 900; font-size: 32px; line-height: .95; letter-spacing: -.02em"><span>_setup guide</span><span style="color: var(--cB3252B)">_from synth to speakers</span></div>
<div style="margin-left: auto; padding-bottom: 2px">{STEPS_BTN}</div>
</div>
<div style="height: 14px; background: var(--c231B1B)"></div>
</div>
<div style="display: flex; flex-direction: column; gap: 10px">
<div style="display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); border-top: 2px solid var(--c231B1B); border-left: 2px solid var(--c231B1B)">{stat('4', 'cables')}{stat('48', 'kHz sample rate')}{stat('OFF', '+48V, always', RED)}</div>
<div style="display: flex; flex-wrap: wrap; gap: 6px 18px; font-family: 'Roboto Mono', monospace; font-size: 11px; color: var(--c4B3E3E); align-items: baseline"><span><span class="b">[ GAIN ]</span> = a knob or button</span><span>› then</span><span><span class="xn" style="font-size: 10px; vertical-align: baseline">1</span> blue number = explainer, extra info, not a step</span></div>
</div>
</div>
</header>
<div class="m-stripes" style="display: flex; flex-direction: column; gap: 3px; margin: 16px -64px 0" aria-hidden="true">{''.join(f'<div style="height: 3px; background: {c}"></div>' for c in STRIPE)}<div style="height: 3px; background: var(--c231B1B)"></div><div style="height: 3px; background: #5A5A5A"></div></div>
<div class="m-strip" style="display: flex; justify-content: space-between; padding: 8px 0; border-bottom: 1px solid var(--c231B1B); font-family: 'Roboto Mono', monospace; font-size: 10.5px; color: var(--c776968)"><span>plug in · check the front panel · keep +48V off · set levels · wire the speakers · set up ableton</span><span>behringer neutron · behringer u-phoria umc202hd · edifier mr3 · ableton live</span><span style="color: var(--c2F7690)">blue = explainer</span></div>'''

footer = f'''<footer class="m-footer" style="margin-top: 12px; margin-bottom: 24px; height: 50px; display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)) minmax(0, 1.55fr); column-gap: 28px; font-family: 'Roboto Mono', monospace; font-size: 10.5px; line-height: 1.5; color: var(--c776968)">
<div style="grid-column: 1 / span 4; border-top: 4px solid var(--c231B1B); display: flex; align-items: center"><span>design homage to the <a href="https://www.marvel.com/comics/guides/1556/house-of-xpowers-of-x" target="_blank" rel="noopener" style="{U}">house of x / powers of x</a> data pages — designed by tom muller with jonathan hickman<br>not affiliated with behringer / music tribe, edifier, ableton or marvel</span></div>
<div style="display: flex; flex-direction: column; align-items: flex-end; justify-content: center; padding-top: 4px; color: var(--c231B1B); white-space: nowrap"><span style="display: block">conceived by&nbsp;<a href="https://linktr.ee/mellotom" target="_blank" rel="noopener" style="{U}">mellotom</a>&nbsp;· charlie ... 00.10_02</span><span style="display: block; opacity: .62"><a href=https://mellotom.music/ai-usage-disclaimer/ style=color:inherit;text-underline-offset:2px>AI Usage Disclaimer</a></span></div>
</footer>
</div>
</div>'''

CROPS = ''.join(f'<div class="crop" style="{p}" aria-hidden="true"></div>' for p in [
    'top: 24px; left: 24px; border-top: 2px solid var(--c231B1B); border-left: 2px solid var(--c231B1B)',
    'top: 24px; right: 24px; border-top: 2px solid var(--c231B1B); border-right: 2px solid var(--c231B1B)',
    'bottom: 24px; left: 24px; border-bottom: 2px solid var(--c231B1B); border-left: 2px solid var(--c231B1B)',
    'bottom: 24px; right: 24px; border-bottom: 2px solid var(--c231B1B); border-right: 2px solid var(--c231B1B)'])
TICKS = ''.join(f'<div class="m-hide" style="position: absolute; {side}: 26px; top: 360px; bottom: 120px; width: 14px; background: repeating-linear-gradient(to bottom, var(--c231B1B) 0 2px, transparent 2px 28px)" aria-hidden="true"></div>' for side in ('left', 'right'))

grid = (f'<div class="m-grid" style="display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)) minmax(0, 1.55fr); gap: 28px; padding-top: 14px; align-items: stretch; flex: 1; min-height: 0">'
        f'{col1}{col2}{col3}{col4}{panel}</div>')
page = (head + '<div id="frame">\n<div id="sheet" style="position: absolute; top: 0; left: 0; width: 2560px; height: 1440px; transform-origin: 0 0; box-sizing: border-box; background: var(--cF6F3F2); color: var(--c231B1B); display: flex; flex-direction: column; padding: 0 64px">\n'
        + CROPS + TICKS + header + grid + footer + tail)
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, 'w', encoding='utf-8').write(page)
print('wrote', out, len(page))
