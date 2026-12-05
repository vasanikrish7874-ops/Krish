# Minimal UI panel artwork, drawn as SVG in the site's own style (no logos, no stock).
# One panel per service, and one cover per blog post: the motif follows the post's topic,
# while colours and layout details vary per post, so no two covers are the same.
import hashlib, random

W, H = 640, 360
BG = "#0b1128"; PANEL = "#111a3a"; LINE = "#26305a"; INK = "#e9edf7"; MUTE = "#7f89aa"

def _rng(key):
    return random.Random(int(hashlib.md5(key.encode()).hexdigest()[:8], 16))

def _hsl(h, s, l): return f"hsl({h % 360} {s}% {l}%)"

def _frame(inner, hue, hue2, uid):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img" aria-hidden="true">
<defs>
<linearGradient id="bg{uid}" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{_hsl(hue2, 45, 13)}"/><stop offset="1" stop-color="{BG}"/></linearGradient>
<radialGradient id="gl{uid}" cx=".8" cy=".15" r=".7"><stop offset="0" stop-color="{_hsl(hue, 90, 60)}" stop-opacity=".35"/><stop offset="1" stop-color="{_hsl(hue, 90, 60)}" stop-opacity="0"/></radialGradient>
<linearGradient id="ac{uid}" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{_hsl(hue, 90, 60)}"/><stop offset="1" stop-color="{_hsl(hue2, 85, 62)}"/></linearGradient>
</defs>
<rect width="{W}" height="{H}" fill="url(#bg{uid})"/><rect width="{W}" height="{H}" fill="url(#gl{uid})"/>
{inner}
</svg>'''

def _win(x, y, w, h, title_w=90):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{PANEL}" stroke="{LINE}"/>'
            f'<circle cx="{x+18}" cy="{y+16}" r="4" fill="#ff6b6b" opacity=".8"/><circle cx="{x+32}" cy="{y+16}" r="4" fill="#ffc94d" opacity=".8"/><circle cx="{x+46}" cy="{y+16}" r="4" fill="#4cd97b" opacity=".8"/>'
            f'<rect x="{x+w/2-title_w/2}" y="{y+11}" width="{title_w}" height="10" rx="5" fill="{LINE}"/>')

def _bars(x, y, w, n, r, gap=14, h=8, op=.9, fill=LINE):
    out = ""
    for i in range(n):
        ww = w * r.uniform(.45, 1)
        out += f'<rect x="{x}" y="{y+i*gap}" width="{ww:.0f}" height="{h}" rx="{h/2}" fill="{fill}" opacity="{op}"/>'
    return out

def _phone(x, y, w, h):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{PANEL}" stroke="{LINE}" stroke-width="2"/><rect x="{x+w/2-18}" y="{y+8}" width="36" height="6" rx="3" fill="{LINE}"/>'

def _play(cx, cy, r=18, uid=""):
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#ac{uid})"/><path d="M{cx-5} {cy-8} L{cx+8} {cy} L{cx-5} {cy+8}Z" fill="#111"/>'

# ---------- motifs ----------
def m_shortform(r, uid):
    px = r.choice([210, 250, 290]); out = _phone(px, 34, 150, 292)
    out += f'<rect x="{px+10}" y="{50}" width="130" height="200" rx="12" fill="{_hsl(r.randint(0,360),40,22)}"/>'
    out += _play(px + 75, 150, 20, uid)
    out += f'<rect x="{px+22}" y="{214}" width="106" height="20" rx="10" fill="url(#ac{uid})"/><rect x="{px+34}" y="{221}" width="{r.randint(50,80)}" height="6" rx="3" fill="#111" opacity=".7"/>'
    out += f'<rect x="{px+14}" y="{268}" width="122" height="4" rx="2" fill="{LINE}"/><rect x="{px+14}" y="{268}" width="{r.randint(40,110)}" height="4" rx="2" fill="url(#ac{uid})"/>'
    side = px + 180 if px < 290 else px - 150
    out += f'<rect x="{side}" y="90" width="120" height="70" rx="12" fill="{PANEL}" stroke="{LINE}"/>' + _bars(side + 14, 106, 90, 3, r)
    out += f'<rect x="{side}" y="176" width="120" height="44" rx="12" fill="{PANEL}" stroke="{LINE}"/><rect x="{side+14}" y="192" width="56" height="12" rx="6" fill="url(#ac{uid})"/>'
    return out

def m_youtube(r, uid):
    out = _win(70, 40, 500, 280, 140)
    out += f'<rect x="90" y="70" width="460" height="170" rx="10" fill="{_hsl(r.randint(0,360),35,20)}"/>' + _play(320, 155, 24, uid)
    out += f'<rect x="90" y="256" width="460" height="6" rx="3" fill="{LINE}"/>'
    x = 90
    for _ in range(r.randint(3, 5)):
        w = r.randint(60, 130)
        if x + w > 550: break
        out += f'<rect x="{x}" y="256" width="{w-4}" height="6" rx="3" fill="url(#ac{uid})" opacity="{r.uniform(.5,1):.2f}"/>'; x += w
    out += _bars(90, 276, 300, 2, r, 14, 7)
    return out

def m_ads(r, uid):
    out = _phone(120, 34, 150, 292)
    out += f'<rect x="130" y="50" width="130" height="190" rx="12" fill="{_hsl(r.randint(0,360),40,24)}"/>'
    out += f'<circle cx="195" cy="120" r="30" fill="{_hsl(r.randint(0,360),30,45)}"/><rect x="160" y="160" width="70" height="60" rx="30" fill="{_hsl(r.randint(0,360),30,40)}"/>'
    out += f'<rect x="140" y="252" width="110" height="28" rx="14" fill="url(#ac{uid})"/><rect x="165" y="263" width="60" height="6" rx="3" fill="#111" opacity=".75"/>'
    out += f'<rect x="320" y="70" width="220" height="100" rx="14" fill="{PANEL}" stroke="{LINE}"/>'
    vals = [r.randint(30, 70) for _ in range(6)]
    for i, v in enumerate(vals):
        out += f'<rect x="{340+i*32}" y="{150-v}" width="18" height="{v}" rx="4" fill="url(#ac{uid})" opacity="{.45+i*.09:.2f}"/>'
    out += f'<rect x="320" y="186" width="104" height="70" rx="14" fill="{PANEL}" stroke="{LINE}"/><rect x="436" y="186" width="104" height="70" rx="14" fill="{PANEL}" stroke="{LINE}"/>'
    out += _bars(334, 204, 70, 2, r, 16) + _bars(450, 204, 70, 2, r, 16)
    return out

def m_saas(r, uid):
    out = _win(60, 36, 520, 288, 160)
    out += f'<rect x="60" y="64" width="110" height="260" fill="#0e1631"/>' + _bars(76, 84, 80, 6, r, 24)
    out += f'<rect x="76" y="{84+24*r.randint(0,5)-4}" width="84" height="16" rx="8" fill="url(#ac{uid})" opacity=".25"/>'
    out += f'<rect x="190" y="84" width="170" height="90" rx="10" fill="{PANEL}" stroke="{LINE}"/><rect x="376" y="84" width="180" height="90" rx="10" fill="{PANEL}" stroke="{LINE}"/>'
    pts = " ".join(f"{200+i*30},{160-r.randint(10,60)}" for i in range(6))
    out += f'<polyline points="{pts}" fill="none" stroke="url(#ac{uid})" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
    out += _bars(392, 104, 140, 3, r, 18)
    out += f'<rect x="190" y="190" width="366" height="116" rx="10" fill="{PANEL}" stroke="{LINE}"/>' + _bars(208, 210, 300, 4, r, 22)
    cx, cy = r.randint(300, 480), r.randint(210, 280)
    out += f'<path d="M{cx} {cy} l0 22 l6 -6 l5 11 l5 -2 l-5 -11 l9 0z" fill="#fff" stroke="#111" stroke-width="1.5"/>'
    return out

def m_motion(r, uid):
    out = _win(60, 36, 520, 288, 120)
    out += f'<rect x="80" y="70" width="480" height="150" rx="10" fill="#0e1631"/>'
    y0 = 190; pts = []
    for i in range(5):
        pts.append((110 + i * 105, y0 - r.randint(10, 100)))
    d = f"M{pts[0][0]} {pts[0][1]} " + " ".join(f"C{a[0]+50} {a[1]} {b[0]-50} {b[1]} {b[0]} {b[1]}" for a, b in zip(pts, pts[1:]))
    out += f'<path d="{d}" fill="none" stroke="url(#ac{uid})" stroke-width="3"/>'
    for x, y in pts:
        out += f'<rect x="{x-6}" y="{y-6}" width="12" height="12" transform="rotate(45 {x} {y})" fill="#fff"/>'
    out += f'<rect x="80" y="236" width="480" height="70" rx="10" fill="#0e1631"/>'
    for row in range(3):
        x = 96 + r.randint(0, 60); w = r.randint(120, 260)
        out += f'<rect x="{x}" y="{248+row*18}" width="{w}" height="10" rx="5" fill="url(#ac{uid})" opacity="{.4+row*.2:.1f}"/>'
    px = r.randint(180, 480); out += f'<rect x="{px}" y="232" width="2" height="78" fill="#fff"/><path d="M{px-6} 228 h14 l-7 8z" fill="#fff"/>'
    return out

def m_ai(r, uid):
    out = f'<rect x="80" y="44" width="480" height="56" rx="28" fill="{PANEL}" stroke="{LINE}"/>'
    out += f'<circle cx="112" cy="72" r="12" fill="url(#ac{uid})"/>' + _bars(136, 68, 300, 1, r, 0, 9)
    out += f'<rect x="478" y="58" width="68" height="28" rx="14" fill="url(#ac{uid})"/><rect x="494" y="69" width="36" height="6" rx="3" fill="#111" opacity=".7"/>'
    for i in range(3):
        x = 80 + i * 164; hue = r.randint(0, 360)
        out += f'<rect x="{x}" y="124" width="152" height="190" rx="14" fill="{_hsl(hue,45,24)}" stroke="{LINE}"/>'
        out += f'<circle cx="{x+76}" cy="{200+r.randint(-20,20)}" r="{r.randint(26,42)}" fill="{_hsl(hue+40,60,50)}" opacity=".7"/>'
        out += f'<rect x="{x+12}" y="288" width="{r.randint(50,100)}" height="10" rx="5" fill="#fff" opacity=".25"/>'
    out += f'<path d="M{80+164*r.randint(0,2)+140} 132 l4 9 9 4 -9 4 -4 9 -4 -9 -9 -4 9 -4z" fill="#fff"/>'
    return out

def m_corporate(r, uid):
    out = _win(60, 40, 520, 280, 130)
    out += f'<rect x="80" y="68" width="480" height="232" rx="10" fill="{_hsl(r.randint(0,360),30,20)}"/>'
    out += f'<circle cx="{r.randint(240,400)}" cy="150" r="44" fill="{_hsl(r.randint(0,360),25,40)}"/><rect x="{r.randint(200,330)}" y="190" width="120" height="110" rx="50" fill="{_hsl(r.randint(0,360),25,34)}"/>'
    out += f'<rect x="100" y="242" width="220" height="40" rx="8" fill="#0b1128" opacity=".85"/><rect x="100" y="242" width="6" height="40" rx="3" fill="url(#ac{uid})"/>'
    out += f'<rect x="116" y="252" width="{r.randint(110,170)}" height="9" rx="4" fill="{INK}" opacity=".9"/><rect x="116" y="267" width="{r.randint(60,120)}" height="7" rx="3" fill="{MUTE}"/>'
    out += f'<rect x="480" y="84" width="60" height="22" rx="11" fill="#0b1128" opacity=".8"/><circle cx="494" cy="95" r="4" fill="#ff4d4d"/>'
    return out

def m_tools(r, uid):
    out = _win(50, 36, 540, 288, 150)
    out += f'<rect x="70" y="66" width="250" height="140" rx="8" fill="{_hsl(r.randint(0,360),35,22)}"/>' + _play(195, 136, 18, uid)
    out += f'<rect x="336" y="66" width="234" height="140" rx="8" fill="#0e1631"/>' + _bars(352, 84, 200, 5, r, 22)
    colors = [f"url(#ac{uid})", "#4c7dff", "#4cd97b"]
    for t in range(3):
        x = 70
        while x < 560:
            w = r.randint(40, 140)
            if x + w > 570: w = 570 - x
            out += f'<rect x="{x}" y="{224+t*30}" width="{max(w-4,8)}" height="20" rx="5" fill="{colors[t]}" opacity="{r.uniform(.45,.95):.2f}"/>'
            x += w
    px = r.randint(150, 520); out += f'<rect x="{px}" y="218" width="2" height="96" fill="#fff"/>'
    return out

def m_hiring(r, uid):
    out = f'<rect x="80" y="44" width="240" height="272" rx="16" fill="{PANEL}" stroke="{LINE}"/>'
    out += f'<circle cx="200" cy="108" r="36" fill="{_hsl(r.randint(0,360),35,40)}"/><circle cx="200" cy="98" r="14" fill="{_hsl(r.randint(0,360),30,70)}" opacity=".8"/>'
    out += f'<rect x="130" y="160" width="140" height="10" rx="5" fill="{INK}" opacity=".85"/><rect x="150" y="180" width="100" height="8" rx="4" fill="{MUTE}"/>'
    out += "".join(f'<rect x="{110+i*62}" y="206" width="54" height="40" rx="10" fill="#0e1631"/>' for i in range(3))
    out += f'<rect x="120" y="264" width="160" height="32" rx="16" fill="url(#ac{uid})"/><rect x="170" y="276" width="60" height="8" rx="4" fill="#111" opacity=".7"/>'
    out += f'<rect x="344" y="64" width="216" height="232" rx="16" fill="{PANEL}" stroke="{LINE}"/>'
    for i in range(5):
        y = 92 + i * 40; done = i < r.randint(2, 5)
        out += f'<rect x="364" y="{y-10}" width="20" height="20" rx="6" fill="{"url(#ac"+uid+")" if done else "#0e1631"}" stroke="{LINE}"/>'
        if done: out += f'<path d="M369 {y} l4 4 8 -8" fill="none" stroke="#111" stroke-width="2.5"/>'
        out += f'<rect x="396" y="{y-4}" width="{r.randint(90,140)}" height="8" rx="4" fill="{LINE}"/>'
    return out

def m_industries(r, uid):
    out = ""
    for row in range(2):
        for col in range(3):
            x = 70 + col * 170; y = 50 + row * 136; hue = r.randint(0, 360)
            out += f'<rect x="{x}" y="{y}" width="158" height="124" rx="14" fill="{PANEL}" stroke="{LINE}"/>'
            out += f'<rect x="{x+14}" y="{y+14}" width="130" height="62" rx="8" fill="{_hsl(hue,40,24)}"/>'
            out += f'<circle cx="{x+79}" cy="{y+45}" r="11" fill="url(#ac{uid})" opacity="{.6 if (row+col)%2 else 1}"/>'
            out += f'<rect x="{x+14}" y="{y+90}" width="{r.randint(60,120)}" height="8" rx="4" fill="{LINE}"/>'
    return out

def m_trends(r, uid):
    out = _win(70, 40, 500, 280, 120)
    pts = [(100 + i * 50, 280 - 18 * i - r.randint(0, 40)) for i in range(9)]
    area = "M100 290 " + " ".join(f"L{x} {y}" for x, y in pts) + " L500 290Z"
    out += f'<path d="{area}" fill="url(#ac{uid})" opacity=".18"/>'
    out += f'<polyline points="{" ".join(f"{x},{y}" for x, y in pts)}" fill="none" stroke="url(#ac{uid})" stroke-width="3.5" stroke-linejoin="round"/>'
    x, y = pts[-1]; out += f'<circle cx="{x}" cy="{y}" r="7" fill="#fff"/>'
    out += f'<rect x="400" y="80" width="140" height="56" rx="12" fill="#0e1631" stroke="{LINE}"/>' + _bars(414, 96, 110, 2, r, 16)
    return out

def m_portfolio(r, uid):
    out = ""
    for row in range(2):
        for col in range(4):
            x = 60 + col * 132; y = 46 + row * 140; hue = r.randint(0, 360)
            out += f'<rect x="{x}" y="{y}" width="120" height="128" rx="12" fill="{_hsl(hue,45,24)}" stroke="{LINE}"/>'
            if (row * 4 + col) % 3 == r.randint(0, 2): out += _play(x + 60, y + 64, 14, uid)
            else: out += f'<rect x="{x+12}" y="{y+104}" width="{r.randint(40,90)}" height="8" rx="4" fill="#fff" opacity=".25"/>'
    return out


def m_chat(r, uid):
    out = _win(90, 36, 460, 288, 120)
    y = 76
    for i in range(r.randint(4, 5)):
        mine = (i + r.randint(0, 1)) % 2 == 0; w = r.randint(150, 260); h = r.choice([30, 44])
        x = 530 - w if mine else 110
        out += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="15" fill="{"url(#ac"+uid+")" if mine else "#0e1631"}" opacity="{.9 if mine else 1}"/>'
        out += f'<rect x="{x+14}" y="{y+h/2-4}" width="{w*r.uniform(.4,.75):.0f}" height="8" rx="4" fill="{"#111" if mine else LINE}" opacity=".6"/>'
        y += h + 12
        if y > 280: break
    return out

def m_checklist(r, uid):
    out = f'<rect x="170" y="30" width="300" height="300" rx="16" fill="{PANEL}" stroke="{LINE}"/><rect x="196" y="56" width="{r.randint(120,200)}" height="14" rx="7" fill="{INK}" opacity=".85"/>'
    for i in range(6):
        y = 100 + i * 34; done = i < r.randint(2, 6)
        out += f'<rect x="196" y="{y-10}" width="20" height="20" rx="6" fill="{"url(#ac"+uid+")" if done else "#0e1631"}" stroke="{LINE}"/>'
        if done: out += f'<path d="M201 {y} l4 4 8 -8" fill="none" stroke="#111" stroke-width="2.5"/>'
        out += f'<rect x="228" y="{y-4}" width="{r.randint(120,210)}" height="8" rx="4" fill="{LINE}"/>'
    out += f'<circle cx="{r.choice([110,530])}" cy="{r.randint(90,270)}" r="34" fill="url(#ac{uid})" opacity=".85"/>'
    return out

POOL = {"Hiring": [m_hiring, m_chat, m_checklist], "Industries": [m_industries, m_portfolio, m_ads, m_corporate], "Short-form": [m_shortform, m_ads, m_tools],
        "YouTube": [m_youtube, m_tools, m_trends], "Ads": [m_ads, m_shortform, m_trends], "SaaS": [m_saas, m_motion, m_youtube],
        "Motion": [m_motion, m_tools, m_portfolio], "AI video": [m_ai, m_tools, m_chat], "Corporate": [m_corporate, m_youtube, m_checklist],
        "Tools": [m_tools, m_motion, m_saas], "Trends": [m_trends, m_portfolio, m_ai], "Portfolio": [m_portfolio, m_shortform, m_motion]}

MOTIF = {"Hiring": m_hiring, "Industries": m_industries, "Short-form": m_shortform, "YouTube": m_youtube, "Ads": m_ads,
         "SaaS": m_saas, "Motion": m_motion, "AI video": m_ai, "Corporate": m_corporate, "Tools": m_tools,
         "Trends": m_trends, "Portfolio": m_portfolio}
SERVICE_MOTIF = {"short": m_shortform, "motion": m_motion, "saas": m_saas, "ugc": m_ads, "corporate": m_corporate, "ai": m_ai}
SERVICE_HUE = {"short": (32, 350), "motion": (262, 210), "saas": (220, 280), "ugc": (150, 40), "corporate": (200, 32), "ai": (290, 190)}

def post_cover(slug, tag):
    r = _rng(slug); hue = r.choice([38, 32, 220, 262, 290, 150, 190, 340, 205]); hue2 = (hue + r.choice([60, 140, 200])) % 360
    uid = hashlib.md5(slug.encode()).hexdigest()[:6]
    motif = r.choice(POOL.get(tag, [m_tools]))
    inner = motif(r, uid)
    if motif in (m_shortform, m_ads, m_hiring, m_checklist) and r.random() < .5: inner = f'<g transform="translate({W} 0) scale(-1 1)">{inner}</g>'
    return _frame(inner, hue, hue2, uid)

def service_panel(key):
    r = _rng("svc-" + key); hue, hue2 = SERVICE_HUE[key]; uid = "s" + key
    return _frame(SERVICE_MOTIF[key](r, uid), hue, hue2, uid)
