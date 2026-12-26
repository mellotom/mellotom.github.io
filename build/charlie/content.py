# shared words + drawings for the charlie pages (neutron › u-phoria umc202hd › edifier mr3 + ableton live)
# facts: behringer neutron manual (rear OUTPUT: 1/4" balanced, max +12 dBu; turn speakers on last / off first),
# behringer umc202hd quick start + spec sheet (line in max +20 dBu, +48 V switch on the back, front LEDs),
# edifier mr3 manual (balanced TRS / RCA / AUX inputs on the active speaker, hold the knob 1.5 s, headphones mute speakers)

INK, INK2, MUTE = 'var(--c231B1B)', 'var(--c4B3E3E)', 'var(--c776968)'
BG, PANEL, RULE, RULE2 = 'var(--cF6F3F2)', 'var(--cEDE6E5)', 'var(--cE2D8D7)', 'var(--cCDBFBE)'
RED, BLUE = 'var(--cB3252B)', 'var(--c2F7690)'
STRIPE = ['#EE8487', '#F5B47A', '#8FC7D9', '#F6B3BB', '#EBCB7E', '#C9CFD1']
MONO = 'font-family="Roboto Mono, monospace"'
SANS = 'font-family="Archivo, sans-serif"'


def warn_icon(size=26, col=RED):
    # danger triangle
    return (f'<svg width="{size}" height="{size}" viewBox="0 0 26 26" aria-hidden="true" style="display: block; flex: none">'
            f'<path d="M13 2 L25 23.5 H1 Z" style="fill:{col}"/><rect x="11.6" y="8.5" width="2.8" height="8.5" style="fill:#FFFFFF"/>'
            f'<rect x="11.6" y="18.6" width="2.8" height="2.8" style="fill:#FFFFFF"/></svg>')


def flow_svg():
    """signal flow: neutron › u-phoria › mac › u-phoria › mr3 active › mr3 passive. 600 x 730."""
    s = []
    a = s.append
    a('<div class="cfw"><svg class="cflow" viewBox="0 0 600 730" role="img" aria-label="signal flow drawing. 1: a quarter inch cable goes from the neutron rear OUTPUT to INPUT 1 on the front of the u-phoria. 2: a usb cable connects the u-phoria to the mac running ableton live; sound goes to the computer and comes back. 3: two TRS cables go from the u-phoria rear OUTPUTS 1/L and 2/R to the TRS inputs on the back of the active MR3 speaker. 4: the speaker cable joins the active speaker to the passive speaker. the +48V switch on the back of the u-phoria stays off. direct monitor sends the input straight to the outputs, skipping the computer.">')
    a(f'<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill:{INK}"/></marker>'
      f'<marker id="ahb" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0 0 L10 5 L0 10 z" style="fill:{BLUE}"/></marker></defs>')

    def box(x, y, w, h, title, sub=None, fill=BG):
        a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="3" stroke-width="2" style="fill:{fill};stroke:{INK}"/>')
        a(f'<text x="{x + 12}" y="{y + 24}" {SANS} font-weight="900" font-size="19" style="fill:{INK}">{title}</text>')
        if sub:
            a(f'<text x="{x + 12}" y="{y + 41}" {MONO} font-size="11" style="fill:{MUTE}">{sub}</text>')

    def jack(x, y, label=None, anchor='middle', dy=-12):
        a(f'<circle cx="{x}" cy="{y}" r="7" stroke-width="2" style="fill:{BG};stroke:{INK}"/><circle cx="{x}" cy="{y}" r="2.6" style="fill:{INK}"/>')
        if label:
            a(f'<text x="{x}" y="{y + dy}" text-anchor="{anchor}" {MONO} font-weight="600" font-size="10.5" style="fill:{INK}">{label}</text>')

    def badge(x, y, n):
        a(f'<circle cx="{x}" cy="{y}" r="12" style="fill:{INK}"/><text x="{x}" y="{y + 5}" text-anchor="middle" {MONO} font-weight="700" font-size="13" style="fill:{BG}">{n}</text>')

    def label(x, y, t, anchor='start', col=INK2, size=11.5, weight=500):
        a(f'<text x="{x}" y="{y}" text-anchor="{anchor}" {MONO} font-weight="{weight}" font-size="{size}" style="fill:{col}">{t}</text>')

    # neutron
    box(20, 16, 250, 96, 'NEUTRON', 'the synth · one (mono) sound')
    jack(240, 84)
    label(226, 88, 'OUTPUT (back)', 'end', INK, 10.5, 600)
    # mac
    box(330, 16, 250, 96, 'MAC', 'running ableton live')
    a(f'<rect x="346" y="62" width="120" height="34" rx="2" stroke-width="1.2" style="fill:{PANEL};stroke:{INK}"/>')
    label(406, 83, 'settings › audio', 'middle', INK, 10)
    # u-phoria
    box(20, 210, 560, 220, 'U-PHORIA UMC202HD')
    label(566, 234, 'the audio interface', 'end', MUTE, 11, 500)
    a(f'<line x1="300" y1="262" x2="300" y2="384" stroke-width="1" stroke-dasharray="3 4" style="stroke:{RULE2}"/>')
    label(102, 254, 'FRONT', 'start', MUTE, 9.5, 600)
    label(316, 254, 'BACK', 'start', MUTE, 9.5, 600)
    jack(60, 304)
    label(60, 330, 'INPUT 1', 'middle', INK, 10.5, 600)
    for t, y in [('LINE', 284), ('PAD off', 308), ('GAIN', 332)]:
        a(f'<rect x="102" y="{y - 13}" width="80" height="18" rx="2" stroke-width="1.2" style="fill:{PANEL};stroke:{INK}"/>')
        label(142, y, t, 'middle', INK, 10.5, 600)
    a(f'<circle cx="202" cy="280" r="5" style="fill:#3FA34D"/><circle cx="202" cy="304" r="5" style="fill:{RED}"/>')
    label(212, 284, 'SIG', 'start', INK, 10)
    label(212, 308, 'CLIP', 'start', INK, 10)
    a(f'<rect x="102" y="343" width="122" height="20" rx="2" stroke-width="1.2" style="fill:{PANEL};stroke:{INK}"/>')
    label(163, 357, 'DIRECT MONITOR', 'middle', INK, 9.5, 600)
    a(f'<circle cx="240" cy="353" r="9" stroke-width="1.5" style="fill:{BG};stroke:{INK}"/><line x1="240" y1="353" x2="240" y2="345" stroke-width="1.5" style="stroke:{INK}"/>')
    label(240, 378, 'OUTPUT', 'middle', INK, 9.5, 600)
    # back
    jack(340, 304)
    label(340, 330, 'USB', 'middle', INK, 10.5, 600)
    jack(470, 304)
    jack(530, 304)
    label(470, 289, '1/L', 'middle', INK, 10.5, 600)
    label(530, 289, '2/R', 'middle', INK, 10.5, 600)
    label(500, 254, 'OUTPUTS', 'middle', MUTE, 9.5, 600)
    a(f'<rect x="330" y="340" width="66" height="26" rx="2" stroke-width="1.6" style="fill:{BG};stroke:{RED}"/>')
    label(363, 358, '+48V', 'middle', RED, 11, 700)
    ic = warn_icon(24)
    a(f'<g transform="translate(404 341)">{ic[ic.find(">") + 1:-6]}</g>')
    label(363, 384, 'keep OFF', 'middle', RED, 11.5, 700)
    # direct monitor shortcut (blue, dashed)
    a(f'<path d="M67 304 H86 V398 H470 V320" fill="none" stroke-width="2" stroke-dasharray="6 5" style="stroke:{BLUE}" marker-end="url(#ahb)"/>')
    label(265, 418, 'direct monitor: input › outputs, skips the computer', 'middle', BLUE, 10.5, 600)

    # 1: neutron output › input 1
    a(f'<path d="M240 91 V160 H60 V292" fill="none" stroke-width="3" style="stroke:{INK}" marker-end="url(#ah)"/>')
    badge(150, 160, 1)
    label(168, 182, '¼-inch cable', 'start', INK, 11, 600)
    # 2: usb both ways
    a(f'<path d="M340 292 V172 H455 V114" fill="none" stroke-width="3" style="stroke:{INK}" marker-start="url(#ah)" marker-end="url(#ah)"/>')
    badge(398, 172, 2)
    label(466, 146, 'USB · sound goes in', 'start', INK, 11, 600)
    label(466, 160, 'and comes back out', 'start', INK, 11, 600)

    # speakers
    def speaker(x, y, title, sub):
        a(f'<rect x="{x}" y="{y}" width="200" height="200" rx="4" stroke-width="2" style="fill:{BG};stroke:{INK}"/>')
        a(f'<circle cx="{x + 100}" cy="{y + 54}" r="16" stroke-width="2" style="fill:{PANEL};stroke:{INK}"/>')
        a(f'<circle cx="{x + 100}" cy="{y + 118}" r="38" stroke-width="2" style="fill:{PANEL};stroke:{INK}"/><circle cx="{x + 100}" cy="{y + 118}" r="12" style="fill:{INK}"/>')
        a(f'<text x="{x + 100}" y="{y + 184}" text-anchor="middle" {SANS} font-weight="900" font-size="16" style="fill:{INK}">{title}</text>')
        label(x + 100, y + 22, sub, 'middle', MUTE, 9.5)
    speaker(320, 496, 'MR3 · ACTIVE', 'has the knobs + power')
    speaker(20, 496, 'MR3 · PASSIVE', 'no power cable')
    # trs inputs on the active speaker's back
    a(f'<rect x="530" y="520" width="64" height="96" rx="2" stroke-width="1.5" style="fill:{PANEL};stroke:{INK}"/>')
    jack(548, 560)
    jack(578, 560)
    label(548, 584, 'L', 'middle', INK, 10, 700)
    label(578, 584, 'R', 'middle', INK, 10, 700)
    label(562, 604, 'back · TRS', 'middle', INK, 9, 600)
    a(f'<line x1="520" y1="568" x2="530" y2="568" stroke-width="1.5" stroke-dasharray="2 2" style="stroke:{INK}"/>')
    # 3: two trs cables
    a(f'<path d="M470 316 V466 H548 V548" fill="none" stroke-width="3" style="stroke:{INK}" marker-end="url(#ah)"/>')
    a(f'<path d="M530 316 V450 H578 V548" fill="none" stroke-width="3" style="stroke:{INK}" marker-end="url(#ah)"/>')
    badge(505, 466, 3)
    label(458, 470, '2 TRS cables', 'end', INK, 11, 600)
    # 4: speaker cable
    a(f'<path d="M320 650 H226" fill="none" stroke-width="3" style="stroke:{INK}" marker-end="url(#ah)"/>')
    badge(272, 650, 4)
    label(270, 720, 'speaker cable (in the MR3 box)', 'middle', INK, 11, 600)
    a('</svg></div>')
    return ''.join(s)
