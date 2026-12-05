"""8W8's look for tools/drum_skin.py, in the manner of the TR-808 (drawn from scratch: no photo, no maker's name or mark):
a charcoal plate with column rules, cream small-caps voice tiles, black knurled knobs with an orange LEVEL cap and white
caps, the four-colour bar, dark end cheeks and black Phillips screws. Header in URW Gothic.

The layout, Q-Links and filmstrips are drum_skin.py's; this file only draws."""
import math

from PIL import Image, ImageDraw, ImageFilter

import drum_skin as ds
from drum_skin import SS, W, H, HEAD, polar

SIDE = 22
ORANGE = (232, 98, 40)
CAP_LEVEL = (246, 170, 40)
CAP = (236, 236, 228)
BAR = [(231, 46, 46), (248, 161, 37), (241, 248, 39), (240, 240, 236)]

STYLE = dict(
    ink=(222, 222, 214), rule=(150, 150, 144), tile="tile", names={"tune": "TUNING"},
    slot=((30, 30, 29), (12, 12, 12), (96, 96, 92)),
    theme="bg=3a3a38 ink=dedcd6 ink_dim=9a9a94 accent=f0aa3c accent_hi=f8c060 seg_active=f0aa3c seg_inactive=1e1e1d "
          "seg_active_tx=1e1e1d lcd=1e1e1d line=96968f btn_bg=1e1e1d btn_text=dedcd6 box=1e1e1d display_ink=f0aa3c",
    tabs=[("BD - MT", ["bd", "sd", "lt", "mt"]), ("HT - HC", ["ht", "lc", "mc", "hc"]),
          ("RS - CP", ["rs", "cl", "ma", "cp"]), ("CB - CY", ["cb", "ch", "oh", "cy"])])


def panel(t):
    d = t.d
    # charcoal, a little darker toward the bottom, with a faint grain
    g = Image.linear_gradient("L").resize((W * SS, H * SS)).point(lambda v: int(60 - 10 * v / 255))
    plate = Image.merge("RGB", (g, g, g.point(lambda v: max(0, v - 2))))
    noise = Image.effect_noise((W * SS, H * SS), 9).convert("L")
    t.hi.paste(Image.blend(plate, Image.merge("RGB", (noise,) * 3), 0.035), (0, 0))
    d.rectangle((0, 0, W * SS, 2 * SS), fill=(96, 96, 94))
    d.rectangle((0, (H - 2) * SS, W * SS, H * SS), fill=(26, 26, 26))
    x = SIDE + 30
    # the name: 8X8 reuses this style with its own (STYLE "logo")
    for s, size, fill, face in ((t.st.get("logo", "8W8"), 32, ORANGE, "logo"), ("Rhythm Composer", 26, ORANGE, "logo"),
                                ("Computer Controlled", 14, (205, 205, 200), "regular")):
        t.text(x, 25, s, size, fill, face, "lm")
        x += ds.font(size, face).getlength(s) / SS + 22
    for i, c in enumerate(BAR):
        d.rectangle(((950 + i * 66) * SS, 18 * SS, (1010 + i * 66) * SS, 30 * SS), fill=c)
    d.line([(SIDE * SS, HEAD * SS), ((W - SIDE) * SS, HEAD * SS)], fill=STYLE["rule"], width=2 * SS)
    for xa, xb in ((0, SIDE), (W - SIDE, W)):   # end cheeks: rounded, a navy cast, a dark joint against the plate
        for xx in range(xa * SS, xb * SS):
            f = (xx - xa * SS) / ((xb - xa) * SS)
            v = int(10 + 38 * math.sin(f * math.pi) ** 0.6)
            d.line([(xx, 0), (xx, H * SS)], fill=(v, v, v + 10))
        j = xb if xa == 0 else xa
        d.line([(j * SS, 0), (j * SS, H * SS)], fill=(8, 8, 10), width=2 * SS)
    for sx, sy in ((SIDE + 14, 12), (W - SIDE - 14, 12), (SIDE + 14, H - 15), (W - SIDE - 14, H - 15), (W // 2, 12)):
        ds.screw(t, sx, sy)


_body = {}


def knob_body(r, cap):
    """What doesn't turn, lit from the top left: the black knurled skirt and the domed coloured cap."""
    k = (r, cap)
    if k in _body:
        return _body[k]
    R = r * SS
    s = int(2 * R + 8 * SS)
    c = s / 2
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse((c - R, c - R, c + R, c + R), fill=(12, 12, 12, 255))
    for i in range(48):
        a = 360 * i / 48
        lit = max(0.0, math.cos(math.radians(a - ds.LIGHT)))
        x0, y0 = polar(c, c, R * 0.70, a)
        x1, y1 = polar(c, c, R * 0.97, a)
        v = int(26 + 34 * lit)
        d.line([(x0, y0), (x1, y1)], fill=(v, v, v, 255), width=max(1, int(2.0 * SS)))
    rim = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    ImageDraw.Draw(rim).arc((c - R + SS, c - R + SS, c + R - SS, c + R - SS), 200, 290, fill=(200, 200, 200, 120), width=int(1.4 * SS))
    im.alpha_composite(rim.filter(ImageFilter.GaussianBlur(0.8 * SS)))
    rc = R * 0.56
    st = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    ImageDraw.Draw(st).ellipse((c - rc + SS, c - rc + 2 * SS, c + rc + SS, c + rc + 2 * SS), fill=(0, 0, 0, 200))
    im.alpha_composite(st.filter(ImageFilter.GaussianBlur(1.5 * SS)))
    d = ImageDraw.Draw(im)
    for i in range(int(rc), 0, -1):    # dome, brightest toward the light
        f = i / rc
        off = (1 - f) * rc * 0.3
        k2 = 0.74 + 0.34 * (1 - f)
        d.ellipse((c - i - off, c - i - off, c + i - off, c + i - off), fill=tuple(min(255, int(v * k2)) for v in cap) + (255,))
    d.ellipse((c - rc, c - rc, c + rc, c + rc), outline=tuple(int(v * 0.55) for v in cap) + (255,), width=SS)
    _body[k] = (im, rc)
    return _body[k]


def knob_sprite(r, level, deg):
    """The knob at deg from the top: the fixed body with the cap's pointer dot."""
    body, rc = knob_body(r, CAP_LEVEL if level else CAP)
    im = body.copy()
    c = im.width / 2
    x, y = polar(c, c, rc * 0.62, deg)
    ImageDraw.Draw(im).ellipse((x - 3.2 * SS, y - 3.2 * SS, x + 3.2 * SS, y + 3.2 * SS), fill=(34, 24, 18, 255))
    return im


# ---------------------------------------------------------------- this fork's pages (PUNCH, NOTES) and STEMS
# The Punch kick and STEMS (1.2.0) and NOTES (1.3.0) are not in schwung-8W8: the voice pages leave their controls out
# (hide), the FX/MASTER page carries STEMS under VELOCITY, and two pages of their own follow it.

VOICES = ["bd", "sd", "lt", "mt", "ht", "lc", "mc", "hc", "rs", "cl", "ma", "cp", "cb", "ch", "oh", "cy"]
PUNCH = ["bd_pitch", "bd_pdecay", "bd_harm", "bd_pulse", "bd_noise", "bd_gate", "bd_comp"]
STYLE["hide"] = PUNCH + ["bd_model", "stems", "stems_status"] + ["note_" + v for v in VOICES] + \
    ["learn_" + v for v in VOICES] + ["notes_c1", "notes_gm", "note_in"]
STYLE["fx"] = [("rev", ["rev_level", "rev_decay", "rev_tone", "rev_hpf"], []),
               ("dly", ["dly_level", "dly_time", "dly_fdbk", "dly_tone"], ["dly_hpf"]),
               ("master", ["volume", "master_drive", "master_dist", "comp"], []),
               ("accent", ["vel_depth"], [])]
CREAM = (238, 232, 196)


def fx_extra(t, params):
    """STEMS on the Accent column's lower half: its switch, and what the recorder is doing under it."""
    x0, ca, cb = ds.X_START + 3 * ds.PITCH, ds.X_START + 3 * ds.PITCH + 80, ds.X_START + 3 * ds.PITCH + 218
    cx = (ca + cb) // 2
    y = t.rows[2]
    t.text(cx, y - 66, "STEMS", 19, CREAM, "bold")
    t.popup("stems", cx, y + 8, "", width=170)
    t.lines.append('readout cx=%d cy=%d w=280 h=30 label="" key=stems_status box=0 tsize=15' % (cx, y + 66 + ds.Y_OFF))


def punch_tab(st, params):
    """The Punch kick's own controls, a column of four per Q-Link bank: the pitch sweep and body, then the noise, gate,
    compression and the model switch."""
    t = ds.Tab(st, "PUNCH")
    names = {"bd_pitch": "PITCH", "bd_pdecay": "PITCH DEC", "bd_harm": "HARMONICS", "bd_pulse": "PULSE",
             "bd_noise": "NOISE", "bd_gate": "GATE", "bd_comp": "COMP"}
    x0, ca, cb = t.column(0)
    t.tile(x0, "Punch Kick")
    for key, (cx, cy) in zip(PUNCH[:4], [(ca, t.rows[0]), (cb, t.rows[0]), (ca, t.rows[1]), (cb, t.rows[1])]):
        t.knob(key, cx, cy, names[key])
    x0, ca, cb = t.column(1)
    t.tile(x0, "Kick Model")
    t.knob("bd_noise", ca, t.rows[0], names["bd_noise"])
    t.knob("bd_gate", cb, t.rows[0], names["bd_gate"])
    t.knob("bd_comp", ca, t.rows[1], names["bd_comp"])
    t.popup("bd_model", cb, t.rows[1] + 8, "MODEL", width=120)
    for n, line in enumerate(("MODEL 808: the circuit kick.", "MODEL PUNCH: these eight controls,",
                              "and TUNING, DECAY, ATTACK and TONE", "on the BASS DRUM page.")):
        t.text(ds.X_START + 2 * ds.PITCH + 24, t.rows[0] - 30 + 30 * n, line, 18, anchor="lm")
    t.column(2)
    t.qlinks.append(("PUNCH KICK", PUNCH + ["bd_model"]))
    return t


TITLE = {"bd": "BASS DRUM", "sd": "SNARE", "lt": "LOW TOM", "mt": "MID TOM", "ht": "HI TOM", "lc": "LOW CONGA",
         "mc": "MID CONGA", "hc": "HI CONGA", "rs": "RIM SHOT", "cl": "CLAVES", "ma": "MARACAS", "cp": "HAND CLAP",
         "cb": "COWBELL", "ch": "CLOSED HAT", "oh": "OPEN HAT", "cy": "CYMBAL"}


def notes_tab(st, params):
    """Which MIDI note plays which voice: per voice a knob (the note, its name under it) and LEARN (tap, then play the
    note); across the foot the last note that came in and two layouts (C1 upward, General MIDI)."""
    t = ds.Tab(st, "NOTES")
    rows = [114, 222, 330, 438]
    for i in range(4):
        x0 = ds.X_START + i * ds.PITCH   # the column rules stop above the foot
        if i:
            t.d.line([((x0 - 6) * SS, HEAD * SS), ((x0 - 6) * SS, 500 * SS)], fill=STYLE["rule"], width=2 * SS)
        for j, v in enumerate(VOICES[4 * i:4 * i + 4]):
            y = rows[j]
            t.text(x0 + 22, y - 40, v.upper(), 19, ORANGE, "bold", "lm")
            t.text(x0 + 62, y - 40, TITLE[v], 16, CREAM, "bold", "lm")
            t.knob("note_" + v, x0 + 64, y + 8, "", vs=22, r=24)
            t.lines.append('button cx=%d cy=%d w=136 h=54 label="LEARN" label_on="PLAY..." key=learn_%s' %
                           (x0 + 210, y + 14 + ds.Y_OFF, v))
    d = t.d
    d.line([((SIDE + 8) * SS, 508 * SS), ((W - SIDE - 8) * SS, 508 * SS)], fill=STYLE["rule"], width=2 * SS)
    t.text(SIDE + 30, 545, "LAST NOTE", 15, CREAM, "bold", "lm")
    fill, top, bottom = STYLE["slot"]
    d.rounded_rectangle(((SIDE + 128) * SS, 522 * SS, 700 * SS, 568 * SS), 4 * SS, fill=fill)
    t.lines.append('readout cx=%d cy=%d w=560 h=44 label="" key=note_in box=0 tsize=22' % (414, 545 + ds.Y_OFF))
    t.text(760, 545, "LAYOUT", 15, CREAM, "bold", "lm")
    t.lines.append('button cx=%d cy=%d w=170 h=54 label="C1 = 36-51" key=notes_c1' % (928, 545 + ds.Y_OFF))
    t.lines.append('button cx=%d cy=%d w=170 h=54 label="GM DRUMS" key=notes_gm' % (1110, 545 + ds.Y_OFF))
    t.text(W // 2, 596, "Turn a knob or tap LEARN and play the pad or key.  A note no voice has is ignored.", 14, (170, 170, 162))
    t.qlinks.append(("NOTES", ["note_" + v for v in VOICES]))
    return t


def extra_tabs(st, params):
    return [punch_tab(st, params), notes_tab(st, params)]
