# builds mellotom.music/charlie/steps/ — the beginner step-by-step version of the charlie sheet (scrolling page)
# usage: python3 build/charlie/steps.py ../neutron-navigator/index.html charlie/steps/index.html
import re, sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import *

tpl = open(sys.argv[1], encoding='utf-8').read()
out = sys.argv[2]
TOKENS = re.search(r'<style>:root\{.*?</style>', tpl, re.S).group(0)
FONTS = re.search(r'<link rel="preconnect"[^>]*>\s*<link rel="stylesheet"[^>]*>', tpl, re.S).group(0)
THEME = re.search(r'<script>\(function\(\)\{var r=document\.documentElement,K="hn-mode".*?</script>', tpl, re.S).group(0)
THEME = re.sub(r'document\.querySelectorAll\("a\[download\]"\)\.forEach\(function\(a\)\{[^}]*\}\);', '', THEME)
COUNT = ''.join(re.findall(r'<script data-goatcounter[^>]*></script>|<script>\(function\(\)\{var e=document\.querySelector\(\'\.gc\'\).*?</script>', tpl, re.S))
U = 'color: inherit; text-decoration: underline; text-decoration-thickness: 1px; text-underline-offset: 2px'

CSS = '''
html,body{margin:0;background:var(--cF6F3F2);color:var(--c231B1B)}
body{font-family:'Archivo',sans-serif;-webkit-text-size-adjust:100%}
a{color:var(--c231B1B)}a:hover{color:var(--cB3252B)}
.wrap{max-width:820px;margin:0 auto;padding:0 20px 40px}
.top{display:flex;justify-content:space-between;align-items:flex-start;gap:12px;flex-wrap:wrap;padding:22px 0 18px;font-family:'Roboto Mono',monospace;font-size:13px;line-height:1.6}
.top .r{text-align:right}
h1{margin:6px 0 0;font-weight:900;font-size:min(110px,22vw);line-height:.82;letter-spacing:-.035em}
.sub{font-weight:900;font-size:min(34px,7.4vw);line-height:1;letter-spacing:-.02em;margin-top:10px}
.sub span{display:block}.sub span+span{color:var(--cB3252B)}
.bar{height:12px;background:var(--c231B1B);margin:18px 0 0}
.stripes{display:flex;flex-direction:column;gap:3px;margin:14px 0 0}.stripes div{height:3px}
.lede{font-size:19px;line-height:1.5;color:var(--c4B3E3E);margin:22px 0 0}
.lede b{color:var(--c231B1B)}
.key{display:flex;flex-wrap:wrap;gap:8px 22px;margin:16px 0 0;font-family:'Roboto Mono',monospace;font-size:13px;color:var(--c4B3E3E)}
.kb{font-family:'Roboto Mono',monospace;font-weight:700;font-size:.86em;white-space:nowrap;color:var(--c231B1B);background:var(--cEDE6E5);border:1px solid var(--cCDBFBE);padding:1px 6px}
.xn{font-family:'Roboto Mono',monospace;font-weight:700;font-size:.66em;color:var(--c2F7690);vertical-align:super;line-height:0;margin-left:2px}
.toc{margin:26px 0 0;border-top:4px solid var(--c231B1B);padding-top:12px}
.toc h2{margin:0 0 8px;font-weight:900;font-size:22px}
.toc ol{margin:0;padding:0;list-style:none;columns:2;column-gap:28px}
.toc li{font-family:'Roboto Mono',monospace;font-size:14px;line-height:1.9;break-inside:avoid}
.toc li span{color:var(--c776968);margin-right:8px}
@media (max-width:600px){.toc ol{columns:1}}
.part{margin:44px 0 0;border-top:4px solid var(--c231B1B);padding-top:10px;display:flex;align-items:baseline;gap:14px}
.part span{font-family:'Roboto Mono',monospace;font-size:13px;color:var(--c776968)}
.part h2{margin:0;font-weight:900;font-size:min(40px,9vw);letter-spacing:-.02em;line-height:1}
.step{margin:28px 0 0;padding:0 0 22px;border-bottom:1px solid var(--cCDBFBE);scroll-margin-top:16px}
.sh{display:flex;align-items:center;gap:14px}
.sn{flex:none;min-width:52px;height:52px;display:flex;align-items:center;justify-content:center;font-family:'Roboto Mono',monospace;font-weight:700;font-size:22px;color:#1D1F21}
.sh h3{margin:0;font-weight:900;font-size:min(28px,6.6vw);line-height:1.08;letter-spacing:-.015em}
.step p,.step li{font-size:18px;line-height:1.55;color:var(--c4B3E3E)}
.step p{margin:12px 0 0}
.step b{color:var(--c231B1B)}
.step ol,.step ul{margin:12px 0 0;padding:0 0 0 24px}
.step li{padding:3px 0}
.step li::marker{font-family:'Roboto Mono',monospace;font-weight:700;color:var(--c231B1B)}
.ex{margin:14px 0 0;border-left:3px solid var(--c2F7690);background:color-mix(in srgb,var(--c2F7690) 8%,transparent);padding:10px 14px;font-family:'Roboto Mono',monospace;font-size:14.5px;line-height:1.55;color:var(--c2F7690)}
.ex .xl{display:block;font-weight:700;font-size:12px;letter-spacing:.04em;text-transform:uppercase;margin-bottom:2px}
.ex b{color:inherit}
.tbl{margin:14px 0 0;border-top:2px solid var(--c231B1B)}
.tr{display:grid;grid-template-columns:minmax(0,190px) minmax(0,1fr);gap:4px 16px;padding:10px 0;border-bottom:1px solid var(--cE2D8D7)}
.tr>div:first-child{font-family:'Roboto Mono',monospace;font-weight:700;font-size:15px;color:var(--c231B1B)}
.tr>div:last-child{font-size:17px;line-height:1.5;color:var(--c4B3E3E)}
@media (max-width:600px){.tr{grid-template-columns:minmax(0,1fr)}}
.dz{margin:18px 0 0;border:3px solid var(--cB3252B);background:color-mix(in srgb,var(--cB3252B) 9%,transparent);padding:14px 16px;display:flex;gap:14px;align-items:flex-start}
.dz .t{font-weight:900;font-size:22px;line-height:1.1;color:var(--cB3252B)}
.dz p{margin:6px 0 0;font-size:17.5px;line-height:1.5;color:var(--c231B1B)}
.dz b{color:var(--cB3252B)}
.fig{margin:22px 0 0;background:var(--cEDE6E5);border:2px solid var(--c231B1B);padding:0 16px 16px}
.fig .fs{display:flex;flex-direction:column;gap:2px;margin:0 -16px 12px}.fig .fs div{height:4px}
.fig .ft{display:flex;justify-content:space-between;align-items:baseline;gap:10px;flex-wrap:wrap;margin-bottom:8px}
.fig .ft span:first-child{font-weight:900;font-size:24px;letter-spacing:-.02em}
.fig .ft span:last-child{font-family:'Roboto Mono',monospace;font-size:12px;color:var(--c776968)}
.cflow{display:block;width:100%;height:auto}
@media (max-width:640px){.cfw{overflow-x:auto;-webkit-overflow-scrolling:touch}.cflow{min-width:560px}.fig .ft span:last-child::after{content:' · swipe to see it all'}}
.ok{margin:14px 0 0;border:2px solid var(--c231B1B);padding:10px 14px;font-size:17px;line-height:1.5}
.ok b{color:var(--c231B1B)}
.btn{display:inline-flex;align-items:center;gap:10px;min-height:44px;padding:8px 14px;box-sizing:border-box;background:var(--c231B1B);color:var(--cF6F3F2)!important;font-family:'Roboto Mono',monospace;font-weight:700;font-size:14px;text-decoration:none}
.btn:hover{background:var(--cB3252B)}
.tm{font:inherit;color:inherit;background:none;border:0;padding:0 2px;margin:0;cursor:pointer;text-decoration:underline;text-decoration-thickness:1px;text-underline-offset:2px}
.tm[aria-pressed="true"]{font-weight:700;text-decoration:none;color:var(--cB3252B)}
.foot{margin:44px 0 0;border-top:4px solid var(--c231B1B);padding-top:12px;display:flex;justify-content:space-between;align-items:flex-end;gap:16px;flex-wrap:wrap;font-family:'Roboto Mono',monospace;font-size:12px;line-height:1.6;color:var(--c776968)}
.foot .r{text-align:right;color:var(--c231B1B)}
button:focus-visible,a:focus-visible{outline:2px solid var(--c231B1B);outline-offset:2px}
@media print{.noprint{display:none!important}html,body{background:#fff!important}.step{break-inside:avoid}}
'''

N = {'x': 0}


def ex(text):
    """explainer box: blue, mono, numbered — clearly not part of the steps"""
    N['x'] += 1
    return f'<div class="ex" role="note"><span class="xl">explainer {N["x"]}</span>{text}</div>'


def kb(t): return f'<span class="kb">{t}</span>'


STEPS = []


def step(col, title, body, sid):
    STEPS.append((sid, title))
    n = len(STEPS)
    return (f'<section class="step" id="{sid}"><div class="sh"><span class="sn" style="background: {col}">{n:02d}</span><h3>{title}</h3></div>{body}</section>')


def tbl(rows): return '<div class="tbl">' + ''.join(f'<div class="tr"><div>{k}</div><div>{v}</div></div>' for k, v in rows) + '</div>'


C = STRIPE
DANGER = ('<div class="dz" role="note">' + warn_icon(40) + '<div><div class="t">danger: keep +48V OFF</div>'
          '<p>the <b>+48V</b> switch on the <b>back</b> of the U-PHORIA should be <b>off</b> at all times. '
          'the only time it goes on is for a <b>condenser microphone</b> plugged in with an XLR mic cable. '
          '<b>never</b> turn it on for the Neutron.</p></div></div>')

part1 = []
part1.append(step(C[0], 'get your cables ready', f'''
<p>you need four kinds of cable. lay them out before you start:</p>
{tbl([
    ('① ¼-inch cable', 'Neutron › U-PHORIA. the big plug, like a guitar cable.'),
    ('② USB cable', 'U-PHORIA › your Mac.'),
    ('③ 2 TRS cables', 'U-PHORIA › the MR3 speakers. one for left, one for right.'),
    ('④ speaker cable', 'active MR3 › passive MR3. it comes in the MR3 box.'),
])}
{ex('a <b>TS</b> plug has <b>one</b> black ring on the tip. a <b>TRS</b> plug has <b>two</b>. for cable ① either kind works. for cable ③ use TRS: TRS cables are “balanced”, which means they cancel out buzz and hum the cable picks up along the way.')}
''', 'cables'))

part1.append(step(C[1], 'plug the Neutron into the U-PHORIA', f'''
<ol>
<li>find the <b>OUTPUT</b> jack on the <b>back</b> of the Neutron (not the PHONES jack next to it — that one is for headphones).</li>
<li>plug one end of the ¼-inch cable ① into it.</li>
<li>plug the other end into <b>INPUT 1</b> on the <b>front</b> of the U-PHORIA.</li>
</ol>
{ex('INPUT 1 is a “combo” jack: the middle takes a ¼-inch plug, and the three little holes around it take an XLR microphone cable. push the ¼-inch plug straight into the middle.')}
''', 'neutron'))

part1.append(step(C[2], 'set the buttons on the U-PHORIA', f'''
<p>before any sound comes in, set the front panel like this:</p>
{tbl([
    (kb('LINE / INST'), 'set to <b>LINE</b>. the Neutron sends a “line level” signal. <b>INST</b> is only for a guitar or bass plugged straight in.'),
    (kb('PAD'), 'leave it <b>off</b>. it’s only for when a sound is too loud even with GAIN turned all the way down.'),
    (kb('GAIN'), 'turn it <b>all the way down</b> (all the way counter-clockwise). you’ll set it properly in step 08.'),
    (kb('DIRECT MONITOR'), 'leave it <b>off</b> for now. step 09 explains when to use it.'),
    (kb('OUTPUT'), 'turn it <b>down</b>. this is the speaker volume.'),
])}
{ex('“line level” is the strong signal that synths, drum machines and phones send out. a guitar pickup makes a much weaker signal, so the INST setting boosts it and changes how the input listens to it. on the Neutron, INST would make things too loud.')}
<p>and here’s what the lights mean:</p>
{tbl([
    ('SIG (green)', 'sound is coming in. it should flicker when you play.'),
    ('CLIP (red)', 'too loud! turn GAIN down until it never lights.'),
    ('+48V (red)', 'phantom power is on. this should be <b>dark</b> — see the next step.'),
])}
{ex('“clipping” means the sound is so loud that the top of the wave gets chopped off. it sounds crunchy and broken, and it can’t be fixed later.')}
''', 'front'))

part1.append(step('#EE8487', '⚠ +48V: leave it off', f'''
{DANGER}
<p>the switch lives on the <b>back</b> of the U-PHORIA. there’s a matching <b>+48V</b> light on the front so you can see if it’s on.</p>
<ul>
<li><b>turn it on only for:</b> a condenser microphone plugged in with an XLR cable (the cable with three pins).</li>
<li><b>never for:</b> the Neutron, keyboards, guitars, or anything plugged in with a ¼-inch cable.</li>
<li><b>before you flip it:</b> turn the speakers down, because switching it makes a pop.</li>
<li><b>when the mic is done:</b> flip it back <b>off</b>.</li>
<li>one switch powers <b>both</b> inputs at the same time.</li>
</ul>
{ex('“phantom power” sends 48 volts of electricity up the cable to power a microphone that needs it. gear that doesn’t need it can buzz, pop loudly, or get damaged. if you’re not sure — leave it off.')}
''', '48v'))

part1.append(step(C[4], 'plug the U-PHORIA into your Mac', f'''
<ol>
<li>plug the USB cable ② into the <b>back</b> of the U-PHORIA.</li>
<li>plug the other end into your Mac.</li>
<li>the light on the front of the U-PHORIA comes on.</li>
</ol>
{ex('the U-PHORIA has no power button. it gets its power from the USB cable, so it turns on when the Mac is on. the same cable also carries the sound to the computer and back.')}
''', 'usb'))

part1.append(step(C[5], 'wire up the MR3 speakers', f'''
<p>one MR3 speaker is <b>active</b> (it has the knobs and the power cord). the other is <b>passive</b> (it gets its power and sound from the active one).</p>
<ol>
<li>plug one TRS cable ③ into <b>OUTPUT 1/L</b> on the back of the U-PHORIA and the other end into the <b>left</b> TRS input on the back of the active MR3.</li>
<li>plug the second TRS cable into <b>OUTPUT 2/R</b> and the other end into the <b>right</b> TRS input. check the small labels next to each jack.</li>
<li>connect the two speakers with the speaker cable ④ from the MR3 box.</li>
<li>plug the power cord into the <b>active</b> speaker only.</li>
</ol>
{ex('L = left, R = right. if they’re swapped, sounds that should be on the left come out on the right.')}
{ex('headphones plugged into the MR3 mute the speakers. if the speakers go silent, check for headphones.')}
''', 'speakers'))

part1.append(step(C[0], 'turn everything on, in order', f'''
<ol>
<li>make sure the MR3 volume and the U-PHORIA <b>OUTPUT</b> knob are turned down.</li>
<li>turn on the <b>Neutron</b> (the switch on its back).</li>
<li>check the <b>U-PHORIA</b> is on (its light is lit).</li>
<li>turn on the <b>speakers last</b>: press and hold the MR3 volume knob for about 1.5 seconds.</li>
</ol>
<p>when you’re finished, do it backwards: <b>speakers off first</b>, then everything else.</p>
{ex('switching gear on or off can send a loud “pop” down the cables. if the speakers are the last thing on and the first thing off, they’re never on when the pop happens — your ears and speakers stay safe.')}
''', 'power'))

part1.append(step(C[1], 'get a good level', f'''
<p>this is the most important part. you want the sound coming in strong, but never too loud.</p>
<ol>
<li>start with U-PHORIA <b>GAIN</b> all the way down.</li>
<li>turn the Neutron’s <b>VOLUME</b> knob up.</li>
<li>play the <b>loudest</b> sound you plan to use. no keyboard plugged into the Neutron? turn <b>VCA BIAS</b> up and it plays one steady note.</li>
<li>slowly turn <b>GAIN</b> up. stop when the green <b>SIG</b> light flickers and the red <b>CLIP</b> light <b>never</b> comes on.</li>
<li>later, in ableton (step 15), the meter on your track should move up but stay in the green and never reach the top.</li>
</ol>
{ex('leave some space above your loudest sound. that space is called <b>headroom</b>. a recording that’s a little quiet is easy to fix later. one that’s too loud (clipped) is not.')}
<div class="ok"><b>to make it louder in the room, turn up OUTPUT — not GAIN.</b> GAIN changes what goes into the computer. OUTPUT (and the MR3 knob) only change how loud you hear it. bring OUTPUT up slowly until it’s comfortable.</div>
''', 'levels'))

part1.append(step(C[2], 'direct monitor: when to use it', f'''
<p><b>DIRECT MONITOR</b> sends INPUT 1 straight to your speakers and headphones, skipping the computer. the blue dashed line in the drawing at the top shows its shortcut.</p>
{tbl([
    ('off (normal)', 'you hear the Neutron through ableton, with any effects you add there.'),
    ('on', 'when you notice a delay between playing and hearing it, or when ableton isn’t open and you just want to hear the Neutron.'),
])}
<p><b>watch out:</b> if DIRECT MONITOR is on <b>and</b> your ableton track is listening too (Monitor set to In), you’ll hear the Neutron twice. it sounds hollow and swirly. use one or the other.</p>
{ex('sound that goes through the computer arrives a tiny bit late, because the computer needs a moment to work on it. that delay is called <b>latency</b>. direct monitor skips the computer, so there’s zero latency.')}
''', 'direct'))

part2 = []
part2.append(step(C[3], 'open ableton’s settings', f'''
<ol>
<li>open <b>Ableton Live</b>.</li>
<li>click the <b>Live</b> menu at the top-left of the screen, then click <b>Settings</b>.</li>
<li>or use the shortcut: hold {kb('⌘ command')} and press {kb(',')} (the comma key).</li>
</ol>
{ex('older versions of Live call this window <b>Preferences</b> instead of Settings. it’s the same window.')}
''', 'open'))

part2.append(step(C[4], 'click the Audio tab', '''
<p>down the left side of the window is a list of tabs. click <b>Audio</b>. everything in the next steps is on this tab.</p>
''', 'tab'))

part2.append(step(C[5], 'choose the U-PHORIA', f'''
<p>at the top of the Audio tab are three dropdown menus. set them in this order:</p>
{tbl([
    ('1 · Driver Type', '<b>CoreAudio</b>. always do this one first — the other two menus only show the right choices after it’s set.'),
    ('2 · Audio Input Device', 'the U-PHORIA (it shows up as <b>UMC202HD</b>).'),
    ('3 · Audio Output Device', 'the U-PHORIA (<b>UMC202HD</b>) again.'),
])}
{ex('CoreAudio is the part of the Mac that talks to audio gear. the input device is where sound comes <b>in</b> from (the Neutron, through the U-PHORIA). the output device is where sound goes <b>out</b> to (the speakers, through the U-PHORIA).')}
''', 'devices'))

part2.append(step(C[0], 'set the sample rate', f'''
<p>find <b>Sample Rate</b> on the same tab and set it to <b>48000</b>.</p>
<ul>
<li>it should be at least <b>44100</b>.</li>
<li>Tom runs his sessions at <b>48000</b> (48 kHz), so use that.</li>
</ul>
{ex('the sample rate is how many tiny snapshots of the sound the computer takes every second. 48000 snapshots a second is plenty for great sound.')}
''', 'rate'))

part2.append(step(C[1], 'set the buffer size', f'''
<p>find <b>Buffer Size</b> and start at <b>256 samples</b>.</p>
<ul>
<li><b>the rule:</b> use the <b>lowest</b> buffer size that doesn’t make crackling or popping sounds.</li>
<li><b>hear crackles or pops?</b> raise it one step (256 › 512). that usually stops them.</li>
<li><b>why not just pick a big one?</b> a bigger buffer adds delay. you turn a knob or play a note, and you hear it a moment later. with a low buffer, you hear changes in ableton right away.</li>
<li><b>when to change it:</b> raise it when a big session with lots of effects starts crackling. lower it again when you’re playing or recording.</li>
</ul>
{ex('the buffer is like a small bucket the computer fills with sound before it plays it. a small bucket gets to you fast, but the computer has to hurry to keep it full — if it can’t keep up, you hear crackles. a big bucket is easy to keep full, but takes longer to arrive.')}
{ex('Live shows the delay right under the buffer size, in milliseconds (ms), as the overall latency. smaller number = less delay.')}
''', 'buffer'))

part2.append(step(C[2], 'test it: hear the Neutron in ableton', f'''
<p>close the Settings window. now make a track that listens to the Neutron:</p>
<ol>
<li>make a new audio track: click the <b>Create</b> menu › <b>Insert Audio Track</b>, or press {kb('⌘ command')} + {kb('T')}.</li>
<li>on the new track, find <b>Audio From</b>. click its top menu and choose <b>Ext. In</b>.</li>
<li>click the menu right under it and choose <b>1</b> (that’s INPUT 1, where the Neutron is plugged in).</li>
<li>find <b>Monitor</b> on the same track and click <b>In</b>.</li>
<li>play the Neutron (or turn up <b>VCA BIAS</b> for a steady note). the meter on the track moves and you hear it through the speakers.</li>
<li>bring the U-PHORIA <b>OUTPUT</b> knob up slowly until it’s a comfortable volume.</li>
<li>when you’re done testing, set <b>Monitor</b> back to <b>Auto</b>.</li>
</ol>
{ex('can’t see Audio From or Monitor? they’re in the track’s in / out section. press ' + kb('⌘ command') + ' + ' + kb('option') + ' + ' + kb('I') + ' to show it.')}
{ex('<b>Monitor In</b> means “always let me hear this input”. <b>Auto</b> means you hear the input only when the track is armed to record. with Auto, the track won’t double up with DIRECT MONITOR by accident.')}
''', 'test'))

part2.append(step(C[3], 'no sound? check these', f'''
<p>go down the list. most problems are one of these:</p>
<ol>
<li>is the cable in the Neutron’s <b>OUTPUT</b> jack (not PHONES) and in U-PHORIA <b>INPUT 1</b>?</li>
<li>does the green <b>SIG</b> light flicker when the Neutron plays? if not, check the Neutron’s <b>VOLUME</b> and the U-PHORIA <b>GAIN</b>.</li>
<li>is <b>LINE / INST</b> set to LINE, and is <b>PAD</b> off?</li>
<li>in Settings › Audio: is Driver Type <b>CoreAudio</b> and are both devices the <b>UMC202HD</b>?</li>
<li>on the track: <b>Audio From</b> = Ext. In / <b>1</b>, <b>Monitor</b> = In, and the track volume isn’t all the way down?</li>
<li>is the U-PHORIA <b>OUTPUT</b> knob up, is the MR3 on, and is its volume up?</li>
<li>are headphones plugged into the MR3? that mutes the speakers.</li>
</ol>
''', 'help'))

toc = ''.join(f'<li><span>{i + 1:02d}</span><a href="#{sid}" style="{U}">{t}</a></li>' for i, (sid, t) in enumerate(STEPS))
fig = ('<div class="fig"><div class="fs" aria-hidden="true">' + ''.join(f'<div style="background: {c}"></div>' for c in STRIPE) + '</div>'
       '<div class="ft"><span>__fig.01 : signal flow</span><span>follow the arrows · ① – ④ = cables</span></div>' + flow_svg() + '</div>')

page = f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="robots" content="noindex">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>neutron setup · step-by-step</title>
<meta name="description" content="step-by-step beginner guide: connect a behringer neutron to a behringer u-phoria umc202hd and edifier mr3 speakers, then set up ableton live's audio settings.">
{FONTS}
{TOKENS}
<style>{CSS}</style>
</head>
<body>
<div class="wrap">
<div class="top noprint">
<div><a href="../" style="{U}; display: inline-flex; align-items: center; gap: 6px"><svg width="14" height="9" viewBox="0 0 14 9" aria-hidden="true"><path d="M13.2 4.5 H1.6 M5.1 1 L1.6 4.5 L5.1 8" fill="none" stroke="currentColor" stroke-width="1.3"/></svg>back to the setup sheet</a><br><a href="/neutron-navigator/" style="{U}">neutron-navigator</a></div>
<div class="r">mode ... <button type="button" class="tm" data-t="native" aria-pressed="false">light</button>/<button type="button" class="tm" data-t="alt" aria-pressed="false">dark</button><br><span class="gc" data-l="24" style="visibility: hidden">visitors</span></div>
</div>
<h1>neutron</h1>
<div class="sub"><span>_step-by-step setup</span><span>_from synth to speakers</span></div>
<div class="bar"></div>
<div class="stripes" aria-hidden="true">{''.join(f'<div style="background: {c}"></div>' for c in STRIPE)}</div>
<p class="lede">this guide takes you from a Neutron in a box to hearing it through your speakers and inside <b>Ableton Live</b>. go in order, one step at a time.</p>
<div class="key"><span>{kb('GAIN')} = a knob or button</span><span>› = then</span><span style="color: var(--c2F7690)"><b>blue boxes</b> = explainers: extra info, not a step</span></div>
{DANGER}
{fig}
<nav class="toc"><h2>the steps</h2><ol>{toc}</ol></nav>
<div class="part"><span>part 1</span><h2>wire it up</h2></div>
{''.join(part1)}
<div class="part"><span>part 2</span><h2>set up ableton</h2></div>
{''.join(part2)}
<div class="foot"><div>not affiliated with behringer / music tribe, edifier or ableton<br>source: behringer + edifier manuals</div>
<div class="r">conceived by&nbsp;<a href="https://linktr.ee/mellotom" target="_blank" rel="noopener" style="{U}">mellotom</a>&nbsp;· charlie<br><span style="opacity: .62"><a href="https://mellotom.music/ai-usage-disclaimer/" style="color: inherit; text-underline-offset: 2px">AI Usage Disclaimer</a></span></div></div>
</div>
{THEME}
{COUNT}
</body>
</html>
'''
os.makedirs(os.path.dirname(out), exist_ok=True)
open(out, 'w', encoding='utf-8').write(page)
print('wrote', out, len(page), 'steps', len(STEPS), 'explainers', N['x'])
