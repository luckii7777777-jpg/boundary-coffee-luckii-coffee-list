#!/usr/bin/env python3
"""더바운더리 원두 소개 사이트 생성기.

beans/*.json  → docs/index.html            (① 원두 고르기: 산지 지도 + 원두 카드 · 매장 고정 QR이 가리키는 곳)
              → docs/beans/<slug>/index.html (① 원두 → ② 산지·농장·생산과정 → ③ 향미 · 봉투 라벨 QR이 가리키는 곳)
              → docs/qr/*.png, *.svg        (QR 이미지)
              → docs/print.html             (카운터 카드 + 봉투 라벨 인쇄 시트)

사용법:  python3 build.py
필요:    pip install "qrcode[pil]"
"""
import json, math, re, shutil, sys
from html import escape
from pathlib import Path

import qrcode
import qrcode.image.svg

import geo
from icons import icon

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "docs"
SITE = json.loads((ROOT / "site.json").read_text(encoding="utf-8"))
BASE = SITE["base_url"].rstrip("/") + "/"

def e(s):
    return escape(str(s if s is not None else ""), quote=True)

# ---------- 노트 색 ----------
NOTE_COLORS = {
    "복숭아": "#E9785A", "살구": "#EBA13E", "꿀": "#D9962B", "만다린": "#E37B23", "오렌지": "#E8862A",
    "아몬드": "#8E553A", "헤이즐넛": "#8A5A3B", "초콜릿": "#5A3626", "다크초콜릿": "#3E2419", "카카오": "#4B2C20",
    "캐러멜": "#B9732F", "카라멜": "#B9732F", "흑설탕": "#7A4A2A", "바닐라": "#E2C28A", "딸기": "#D9404E",
    "베리": "#9C2F55", "블루베리": "#4D4A8C", "라즈베리": "#C63558", "체리": "#A82434", "포도": "#6B3A6E",
    "자두": "#7C3550", "레몬": "#E5C534", "라임": "#9DBA3A", "자몽": "#E8705A", "사과": "#C9463D",
    "청사과": "#8DB84A", "배": "#C8B45A", "파인애플": "#E6B93A", "망고": "#F0A32E", "열대과일": "#F09A2E",
    "자스민": "#E8DFC0", "꽃": "#D99AB8", "라벤더": "#9A86C2", "홍차": "#9A4B2A", "와인": "#7A2235",
    "호두": "#8A6342", "허브": "#7C9A5A", "토피": "#B07A3A", "럼": "#7A3E22", "위스키": "#A8692E", "무화과": "#7E4A6A",
    "시나몬": "#A0522D", "향신료": "#A0522D", "견과류": "#9A6A44", "땅콩": "#B88A57",
}
FALLBACK = ["#E07A55", "#D9962B", "#8E553A", "#B9732F", "#9C2F55", "#5A7D4E"]

def note_color(n, i=0):
    for k, c in NOTE_COLORS.items():
        if k in n:
            return c
    return FALLBACK[i % len(FALLBACK)]

def mix(hex_c, t):  # t: 0=원색, 1=흰색
    h = hex_c.lstrip("#")
    r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
    f = lambda x: round(x + (255 - x) * t)
    return f"#{f(r):02X}{f(g):02X}{f(b):02X}"

def dot(n, i, size=""):
    svg = icon(n)
    if svg:
        return f'<div class="ico">{svg}</div>'
    c = note_color(n, i)
    return f'<div class="dot{size}" style="background:radial-gradient(circle at 35% 35%,{mix(c,.35)},{c})"></div>'

# ---------- 점수 ----------
SCORE_KEYS = [("fragrance", "Fragrance", "분쇄커피 향기", "분쇄향"), ("aroma", "Aroma", "물 부은 후 향기", "물 부은 향"),
              ("flavor", "Flavor", "풍미", "풍미"), ("aftertaste", "Aftertaste", "후미", "후미"),
              ("acidity", "Acidity", "산미", "산미"), ("sweetness", "Sweetness", "단맛", "단맛"),
              ("mouthfeel", "Mouthfeel", "마우스필", "마우스필"), ("overall", "Overall", "총평", "총평")]
INTENSITY_KEYS = [("fragrance", "Fragrance · 분쇄커피 향기"), ("aroma", "Aroma · 물 부은 후 향기"), ("flavor", "Flavor · 커피의 향미")]

def radar(scores, scale):
    keys = [k for k in SCORE_KEYS if k[0] in scores]
    n, cx, R = len(keys), 170, 120
    def pt(i, v):
        a = 2 * math.pi * i / n
        return f"{cx + R * v / scale * math.sin(a):.1f},{cx - R * v / scale * math.cos(a):.1f}"
    rings = "".join(f'<polygon points="{" ".join(pt(i, scale * f) for i in range(n))}"/>' for f in (1 / 3, 2 / 3, 1))
    spokes = "".join(f'<line x1="{cx}" y1="{cx}" x2="{pt(i, scale).split(",")[0]}" y2="{pt(i, scale).split(",")[1]}"/>' for i in range(n))
    data = " ".join(pt(i, scores[k[0]]) for i, k in enumerate(keys))
    dots = "".join(f'<circle cx="{pt(i, scores[k[0]]).split(",")[0]}" cy="{pt(i, scores[k[0]]).split(",")[1]}" r="4"/>' for i, k in enumerate(keys))
    labels = ""
    for i, k in enumerate(keys):
        a = 2 * math.pi * i / n
        x, y = cx + (R + 30) * math.sin(a), cx - (R + 30) * math.cos(a) + 5
        labels += f'<text x="{x:.0f}" y="{y:.0f}">{e(k[3])}</text>'
    return (f'<svg viewBox="-24 0 388 340" width="100%" xmlns="http://www.w3.org/2000/svg">'
            f'<g fill="none" stroke="#E9DED1">{rings}{spokes}</g>'
            f'<polygon points="{data}" fill="rgba(238,154,118,.35)" stroke="#E07A55" stroke-width="2.5" stroke-linejoin="round"/>'
            f'<g fill="#E07A55">{dots}</g><g class="rl">{labels}</g></svg>')

def bars(scores, scale):
    out = ""
    for k, en, ko, _ in SCORE_KEYS:
        if k not in scores:
            continue
        v = scores[k]
        cells = "".join(f'<i class="{"on" if j < v else ""}"></i>' for j in range(scale))
        out += (f'<div class="bar{" overall" if k == "overall" else ""}"><div class="lab"><span>{en}<small>{ko}</small></span><b>{e(v)}</b></div>'
                f'<div class="track" style="grid-template-columns:repeat({scale},1fr)">{cells}</div></div>')
    return out

# ---------- 로스팅 ----------
STAGES = [("Light", "라이트 단계"), ("Cinnamon", "브라운 단계"), ("New England", "1차팝 시작"), ("American", "1차팝 절정"),
          ("City", "1차팝 완료"), ("City+", "휴지기"), ("2nd Crack", "2차팝 시작"), ("Full City", "2차팝 절정"),
          ("Vienna", "2차팝 완료"), ("French", "휴지기")]
AGTRON = [((100, 91), "#B98A6C"), ((90, 81), "#A47A4E"), ((80, 76), "#8B6A52"), ((75, 71), "#7E5A43"), ((70, 66), "#735443"),
          ((65, 61), "#62513F"), ((60, 56), "#523C2C"), ((55, 51), "#3A2A23"), ((50, 45), "#1C211D")]

def roast_line(level):
    names = [s[0].lower() for s in STAGES]
    idx = names.index(level.lower()) if level and level.lower() in names else 3
    start = max(0, min(idx - 2, len(STAGES) - 5))
    out = ""
    for i in range(start, start + 5):
        out += f'<div class="stage{" on" if i == idx else ""}"><div class="pt"></div><div class="s1">{STAGES[i][0]}</div><div class="s2">{STAGES[i][1]}</div></div>'
    return out

def agtron_row(agt):
    nums = [int(x) for x in re.findall(r"\d+", str(agt))]
    mid = sum(nums) / len(nums) if nums else None
    out = ""
    for (hi, lo), c in AGTRON:
        on = mid is not None and lo <= mid <= hi
        out += f'<div class="{"on" if on else ""}"><i style="background:{c}"></i>{hi}-{lo}</div>'
    return out

def headline(s):
    s = e(s).replace("\n", "<br>")
    return re.sub(r"\*(.+?)\*", r"<em>\1</em>", s)

# ---------- 캐릭터 안내 ----------
def guide(img, text, who="tb"):
    return (f'<div class="guide {who}"><img src="{{IMG}}{img}" alt="" loading="lazy">'
            f'<p class="bubble">{text}</p></div>')

COLLAB = """<section class="collab">
  <div class="collab-chars"><img src="{IMG}tb_duo.webp" alt="더바운더리 캐릭터"><span class="x">×</span><img src="{IMG}lucki_cow.webp" alt="러키 캐릭터"></div>
  <h2>더바운더리 커피로스터스 x 러키 필터커피 리스트</h2>
</section>"""

# ---------- 공통 틀 ----------
def page(title, desc, css_path, body):
    img = css_path.replace("style.css", "img/")
    return f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="color-scheme" content="light">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<link href="https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/static/pretendard.min.css" rel="stylesheet">
<link href="{css_path}" rel="stylesheet">
</head>
<body>
<div class="page">
{body.replace("{IMG}", img)}
{COLLAB.replace("{IMG}", img)}
<footer><img src="{img}tb_logo.webp" alt="{e(SITE['brand_en'])}" class="flogo"><p>{e(SITE['brand_ko'])} · with Lucki</p></footer>
</div>
</body>
</html>
"""

def bean_url(b):
    return f"{BASE}beans/{b['slug']}/"

# ---------- 나라 색 · 지도 ----------
COUNTRY_COLORS = {
    "Colombia": "#E0A33A", "Ethiopia": "#6E9A54", "Kenya": "#B5483F", "Brazil": "#3E8A6A", "Guatemala": "#4F7FB0",
    "Costa Rica": "#C9663B", "Panama": "#8E5BA8", "Rwanda": "#D07C3A", "Burundi": "#7E9A3A", "Honduras": "#5B9AA0",
    "Peru": "#A85A6A", "Indonesia": "#8A6E3A", "Mexico": "#C04F3A", "El Salvador": "#3D6BA8", "Yemen": "#9A7A3A",
    "Tanzania": "#4A8F8A", "Nicaragua": "#5A7FA8", "Bolivia": "#8A5A3A", "Ecuador": "#C8A23A", "Uganda": "#A0603A",
    "India": "#D08A2A", "Laos": "#6A8A4A", "Vietnam": "#B0503A", "China": "#A83A3A", "Papua New Guinea": "#3A7A5A",
    "Myanmar": "#8A6A2A", "Jamaica": "#2F8A6A", "United States of America": "#5A6AA8",
}

def country_color(b):
    name = b.get("map", {}).get("country") or b.get("country_en", "")
    return b.get("map", {}).get("color") or COUNTRY_COLORS.get(name, FALLBACK[hash(name) % len(FALLBACK)])

def country_key(b):
    return re.sub(r"[^a-z0-9]+", "-", (b.get("map", {}).get("country") or b.get("country_en", "")).lower()).strip("-")

# ---------- 가공방식별 생산과정 (일반적인 과정) ----------
PROCESS_TEMPLATES = {
    "washed": ("깔끔하고 선명한 산미", [
        ("수확", "잘 익은 빨간 커피 체리만 골라 땁니다."),
        ("펄핑", "체리의 껍질과 과육을 벗겨 씨앗을 꺼냅니다."),
        ("발효", "물탱크에 담가 씨앗을 감싼 끈적한 점액질을 분해합니다."),
        ("세척", "깨끗한 물로 남은 점액질을 씻어 냅니다."),
        ("건조", "햇볕이나 건조대에서 천천히 말립니다."),
        ("휴지·탈곡", "몇 주 쉬게 한 뒤 겉껍질(파치먼트)을 벗겨 생두로 만듭니다.")]),
    "natural": ("진한 과일 향과 단맛", [
        ("수확", "잘 익은 빨간 커피 체리만 골라 땁니다."),
        ("선별", "덜 익거나 상한 체리를 골라 냅니다."),
        ("체리째 건조", "과육을 벗기지 않은 채 여러 주 동안 뒤집어 가며 말립니다. 과육의 당분과 향이 씨앗에 스며듭니다."),
        ("휴지", "마른 체리를 쉬게 해 수분을 고르게 맞춥니다."),
        ("탈곡", "말라붙은 껍질과 과육을 한꺼번에 벗겨 생두로 만듭니다.")]),
    "honey": ("깔끔함과 단맛 사이의 균형", [
        ("수확", "잘 익은 빨간 커피 체리만 골라 땁니다."),
        ("선별", "덜 익거나 상한 체리를 골라 냅니다."),
        ("펄핑", "껍질과 과육만 벗기고, 씨앗을 감싼 꿀처럼 끈적한 점액질은 남겨 둡니다."),
        ("점액질째 건조", "점액질이 붙은 채로 말립니다. 점액질의 당분이 단맛과 둥근 질감을 더합니다."),
        ("휴지", "마른 파치먼트를 쉬게 해 수분을 고르게 맞춥니다."),
        ("탈곡", "겉껍질을 벗겨 생두로 만듭니다.")]),
    "anaerobic": ("독특하고 강렬한 발효 향", [
        ("수확", "잘 익은 빨간 커피 체리만 골라 땁니다."),
        ("밀폐 발효", "산소를 차단한 탱크에 넣어 정해진 시간 동안 발효합니다."),
        ("건조", "발효를 마친 커피를 천천히 말립니다."),
        ("휴지·탈곡", "쉬게 한 뒤 겉껍질을 벗겨 생두로 만듭니다.")]),
}

def process_info(b):
    if b.get("hide_process"):
        return "", [], False
    if b.get("process_steps"):
        return (b.get("process_character", ""), [(s["title"], s["body"]) for s in b["process_steps"]],
                bool(b.get("process_generic")))
    t = (b.get("process_en", "") + " " + b.get("process_ko", "")).lower()
    for key, words in (("anaerobic", ("anaerobic", "무산소")), ("honey", ("honey", "허니")),
                       ("natural", ("natural", "내추럴")), ("washed", ("washed", "워시드", "fully"))):
        if any(w in t for w in words):
            ch, steps = PROCESS_TEMPLATES[key]
            return ch, steps, True
    return "", [], False

# ---------- 상세 페이지: ① 원두 → ② 산지·농장·생산과정 → ③ 향미 ----------
def bean_page(b):
    notes = b.get("notes", [])
    c1 = note_color(notes[0], 0) if notes else "#EE9A76"
    c2 = note_color(notes[1], 1) if len(notes) > 1 else "#D9962B"
    hero_bg = f"linear-gradient(160deg,{mix(c1,.85)} 0%,{mix(c2,.72)} 60%,{mix(c2,.5)} 100%)"
    cc = country_color(b)
    scale = int(b.get("score_scale", 9))
    scores, inten = b.get("scores", {}), b.get("intensity", {})

    def cell(k, ko, en=""):
        if not ko:
            return ""
        return f'<div class="cell"><div class="k">{k}</div><div class="v">{e(ko)}{f"<small>{e(en)}</small>" if en and en != ko else ""}</div></div>'

    past = '<div class="pastbar">현재 판매가 끝난 원두입니다. 지금 내리는 원두는 목록에서 확인해 주세요.</div>' if b.get("status") == "past" else ""
    origin = " · ".join(x for x in [b.get("country_en", "").upper(), (b.get("region_en", "").split(",")[0]).upper()] if x)
    note_html = "".join(f'<div class="note">{dot(n, i)}<span>{e(n)}</span></div>' for i, n in enumerate(notes))
    quick = "".join(f'<div><span>{k}</span><b>{e(v)}</b></div>' for k, v in
                    (("가공", b.get("process_ko")), ("품종", b.get("variety_ko")), ("로스팅", b.get("roast_level"))) if v)

    # 이름 풀이
    parts = b.get("name_parts", [])
    names_html = ""
    if parts:
        items = "".join(f'<li><b>{e(p["term"])}</b><p>{e(p.get("meaning", ""))}</p></li>' for p in parts)
        names_html = (f'<section class="names"><div class="stepno">이름 풀이</div><h2>이름에 담긴 뜻</h2>'
                      + guide("tb_duo.webp", "원두 이름은 암호 같지만, 하나씩 풀면 이 원두의 이야기가 보여요!")
                      + f'<ul class="nparts">{items}</ul></section>')
    award = f'<div class="award">{e(b["award"])}</div>' if b.get("award") else ""

    # ① 원두
    step1 = f"""<header class="hero" id="bean" style="background:{hero_bg}">
  {'<div class="newb big">NEW</div>' if b.get("is_new") else ''}
  {f'<div class="no">No. {e(b["no"])}</div>' if b.get("no") else ''}
  <div class="origin">{e(origin)}</div>
  <h1>{e(b["name_ko"])}</h1>
  <div class="en">{e(b.get("name_en", "")).upper()}</div>
  {award}
  <div class="notes">{note_html}</div>
  {f'<div class="quick">{quick}</div>' if quick else ''}
</header>
{names_html}"""

    # ② 산지 · 농장 · 생산과정
    m = b.get("map", {})
    world = geo.world_map({m["country"]: {"color": cc, "label": b.get("country_ko", "")}}) if m.get("country") else ""
    zoom = geo.zoom_map(m["country"], cc, m.get("points", [])) if m.get("country") else ""
    maps = ""
    if world:
        maps = (f'<div class="maps"><div class="mworld">{world}<p class="mcap"><i style="background:{cc}"></i>{e(b.get("country_ko", ""))}</p></div>'
                f'<div class="mzoom">{zoom}</div></div>')
    farm_cells = "".join([
        cell("원산지", b.get("country_ko"), b.get("country_en")), cell("생산지역", b.get("region_ko"), b.get("region_en")),
        cell("농장", b.get("farm_ko"), b.get("farm_en")), cell("농장주", b.get("producer_ko"), b.get("producer_en")),
        cell("협동조합", b.get("coop_ko"), b.get("coop_en")), cell("재배고도", b.get("elevation")),
        cell("품종", b.get("variety_ko"), b.get("variety_en")), cell("가공방식", b.get("process_ko"), b.get("process_en")),
        cell("수확시기", b.get("harvest"), b.get("harvest_note")), cell("산지포장", b.get("packing"), b.get("packing_note")),
    ])
    rs, fs = b.get("region_story"), b.get("farm_story")
    region_html = ""
    if rs:
        crops = "".join(f'<div><b>{e(c["when"])}</b><span>{e(c["label"])}</span></div>' for c in rs.get("crops", []))
        region_html = (f'<div class="story-block"><h3>{e(rs["title"])}</h3>' + "".join(f'<p class="body">{e(p)}</p>' for p in rs.get("body", []))
                       + (f'<div class="harvest">{crops}</div>' if crops else "")
                       + (f'<p class="body small">{e(rs["crops_note"])}</p>' if rs.get("crops_note") else "") + "</div>")
    farm_html = ""
    if fs:
        farm_html = f'<div class="story-block"><h3>{e(fs["title"])}</h3>' + "".join(f'<p class="body">{e(p)}</p>' for p in fs.get("body", [])) + "</div>"
    ch, steps, generic = process_info(b)
    proc_html = ""
    if steps:
        items = "".join(f'<li><span class="n">{i + 1}</span><div><b>{e(t)}</b><p>{e(d)}</p></div></li>' for i, (t, d) in enumerate(steps))
        proc_html = (f'<div class="process"><h3>{e(b.get("process_ko", ""))} 가공은 이렇게 만들어져요</h3>'
                     + (f'<p class="pchar">{e(ch)}</p>' if ch else "")
                     + f'<ol class="steps">{items}</ol>'
                     + ('<p class="caption">* 가공 방식의 일반적인 과정이며, 농장마다 세부 시간과 방법은 다릅니다.</p>' if generic else "") + "</div>")
    step2 = f"""<section class="origin-sec" id="origin">
  <div class="stepno">STEP 2</div><h2>어디에서 왔을까요</h2>
  {guide("tb_duo.webp", "지도에 색칠된 나라가 이 원두의 고향이에요. 같이 가 볼까요?")}
  {maps}
  <div class="grid">{farm_cells}</div>
  {region_html}{farm_html}
  {proc_html}
  {f'<p class="caption src">정보 출처: {e(b["sources"])}</p>' if b.get("sources") else ''}
</section>"""

    # ③ 향미
    radar_html = ""
    if scores:
        radar_html = (f'<div class="sub-h">커피 품질 평가</div><div class="scores-wrap"><div class="radar">{radar(scores, scale)}</div>'
                      f'<div class="bars">{bars(scores, scale)}</div></div><p class="caption">* {scale}점 척도 기준 평가입니다.</p>')
    meters = "".join(
        f'<div class="meter"><div class="lab"><span>{lab}</span><b>{e(inten[k])} / 15</b></div>'
        f'<div class="rail"><div class="fill" style="width:{float(inten[k]) / 15 * 100:.1f}%"></div></div>'
        f'<div class="ticks"><span>0</span><span>5</span><span>10</span><span>15</span></div></div>'
        for k, lab in INTENSITY_KEYS if k in inten)
    tags = "".join(f'<span class="tag{" main" if d.get("main") else ""}">{e(d["label"])}</span>' for d in b.get("descriptors", []))
    inten_html = ""
    if meters or tags:
        if meters:
            inten_html = f'<div class="sub-h">향미 강도</div>{meters}' + (f'<p class="sub">향기 특성</p><div class="tags">{tags}</div>' if tags else "")
        else:
            inten_html = f'<div class="sub-h">맛의 특징</div><div class="tags">{tags}</div>'
    roast_html = ""
    if b.get("roast_level") or b.get("agtron"):
        stats = ""
        if b.get("agtron"):
            stats += f'<div class="stat"><div class="k">아그트론 수치</div><div class="v">{e(b["agtron"]).replace("-", " – ")} <small>Agtron</small></div></div>'
        if b.get("density"):
            stats += f'<div class="stat"><div class="k">생두 용적 밀도</div><div class="v">{e(b["density"])} <small>g/ml</small></div></div>'
        roast_html = (f'<div class="sub-h">로스팅 배출 포인트</div>'
                      + (f'<p class="body">{e(b["roast_note"])}</p>' if b.get("roast_note") else "")
                      + f'<div class="roast-line">{roast_line(b.get("roast_level", ""))}</div>'
                      + (f'<div class="agtron">{agtron_row(b["agtron"])}</div><p class="caption center">로스팅 단계 (Agtron 수치)</p>' if b.get("agtron") else "")
                      + f'<div class="stats">{stats}</div>')
    note_cards = "".join(f'<div class="ncard" style="background:{mix(note_color(n, i), .82)}">{dot(n, i)}<b>{e(n)}</b></div>' for i, n in enumerate(notes))
    step3 = f"""<section class="taste-sec" id="taste">
  <div class="stepno">STEP 3</div><h2>어떤 맛이 날까요</h2>
  {guide("lucki_cow.webp", "러키가 맛 노트를 알려 줄게요! 그림을 보면서 어떤 맛일지 떠올려 보세요.", "lk")}
  {f'<p class="quote">{headline(b["headline"])}</p>' if b.get("headline") else ''}
  {f'<div class="ncards">{note_cards}</div>' if note_cards else ''}
  {f'<p class="body">{e(b["summary"])}</p>' if b.get("summary") else ''}
  {'' if (note_cards or b.get("summary") or inten_html or radar_html) else '<p class="pending">향미 노트는 로스팅 후 커핑을 거쳐 곧 업데이트됩니다.</p>'}
  {inten_html}
  {radar_html}
  {roast_html}
</section>"""

    nav = """<nav class="steps-nav"><a href="../../" class="back"><img src="{IMG}tb_duo.webp" alt="" class="navlogo"><span class="bt">원두 고르기</span></a>
<a href="#bean"><span>1</span>원두</a><a href="#origin"><span>2</span>산지</a><a href="#taste"><span>3</span>향미</a></nav>"""
    body = f"{nav}\n{past}\n{step1}\n{step2}\n{step3}"
    title = f"{b.get('country_ko', '')} {b['name_ko']} | {SITE['brand_en']}"
    desc = f"{', '.join(notes)} · {b.get('process_ko', '')} · {SITE['brand_ko']}"
    return page(title, desc, "../../assets/style.css", body)

# ---------- 목록 페이지: ① 원두 고르기 (지도 + 카드) ----------
def card_parts(b):
    items = "".join(f'<li><b>{e(p["term"])}</b> {e(p["short"])}</li>' for p in b.get("name_parts", []) if p.get("short"))
    return f'<ul class="cparts">{items}</ul>' if items else ""

def card(b):
    notes = b.get("notes", [])
    cc = country_color(b)
    chips = "".join(f'<span class="chip"><i style="background:{note_color(n, j)}"></i>{e(n)}</span>' for j, n in enumerate(notes))
    meta = " · ".join(x for x in [b.get("process_ko"), b.get("variety_ko"), b.get("roast_level")] if x)
    return (f'<a class="card" href="beans/{e(b["slug"])}/">'
            f'<div class="ctop" style="background:linear-gradient(135deg,{mix(cc,.55)},{cc})">'
            f'<span class="corigin">{e(" · ".join(x for x in [b.get("country_ko"), b.get("region_ko")] if x))}</span></div>'
            f'<div class="cbody">' + ('<span class="newb">NEW</span>' if b.get("is_new") else "") + (f'<span class="cawd">{e(b["award"])}</span>' if b.get("award") else "")
            + f'<h3>{e(b["name_ko"])}</h3><p class="cmeta">{e(meta)}</p>'
            + card_parts(b)
            + f'<div class="chips">{chips}</div>'
            f'<span class="more">자세히 보기 →</span></div></a>')

def index_page(beans):
    now = [b for b in beans if b.get("status") != "past"]
    past = [b for b in beans if b.get("status") == "past"]
    groups = {}
    for b in now:
        groups.setdefault(country_key(b), []).append(b)
    hl, legend = {}, ""
    for key, bs in groups.items():
        b0 = bs[0]
        name = b0.get("map", {}).get("country") or b0.get("country_en", "")
        label = f'{b0.get("country_ko", "")} ({len(bs)})'
        hl[name] = {"color": country_color(b0), "href": f"#c-{key}", "label": label}
        legend += f'<a href="#c-{key}" class="lg"><i style="background:{country_color(b0)}"></i>{e(label)}</a>'
    sections = ""
    for key, bs in groups.items():
        b0 = bs[0]
        sections += (f'<div class="cgroup" id="c-{key}"><h2><i style="background:{country_color(b0)}"></i>{e(b0.get("country_ko", ""))}</h2>'
                     f'<div class="cards">{"".join(card(b) for b in bs)}</div></div>')
    if not sections:
        sections = '<p class="body">지금 준비 중인 원두가 곧 올라옵니다.</p>'
    past_html = ""
    if past:
        items = "".join(f'<li><a href="beans/{e(b["slug"])}/">{e(b.get("country_ko", ""))} {e(b["name_ko"])}</a></li>' for b in past)
        past_html = f'<section class="pastlist"><details><summary>지난 원두 보기 ({len(past)})</summary><ul>{items}</ul></details></section>'
    body = f"""<header class="ihero">
  <img src="{{IMG}}tb_logo.webp" alt="{e(SITE['brand_en'])}" class="hlogo">
  <p class="htitle">더바운더리 커피로스터스 x 러키 필터커피 리스트</p>
  <p class="hbubble">오늘은 어떤 원두가 끌리세요?<br>지도에서 색칠된 나라를 눌러 골라 보세요!</p>
</header>
<section class="pick">
  <div class="imap">{geo.world_map(hl)}</div>
  <div class="legend">{legend}</div>
  {sections}
</section>
{past_html}"""
    return page("더바운더리 커피로스터스 x 러키 필터커피 리스트", f"{SITE['brand_ko']}에서 지금 내리는 원두와 산지, 향미 정보", "assets/style.css", body)

# ---------- QR ----------
def make_qr(url, name):
    qr = qrcode.QRCode(error_correction=qrcode.constants.ERROR_CORRECT_M, box_size=24, border=4)
    qr.add_data(url)
    qr.make(fit=True)
    qr.make_image(fill_color="#2E221B", back_color="white").save(OUT / "qr" / f"{name}.png")
    svg = qrcode.make(url, image_factory=qrcode.image.svg.SvgPathImage, border=4,
                      error_correction=qrcode.constants.ERROR_CORRECT_M)
    svg.save(str(OUT / "qr" / f"{name}.svg"))

def print_page(beans):
    now = [b for b in beans if b.get("status") != "past"]
    labels = "".join(
        f'<div class="lbl"><img src="qr/{e(b["slug"])}.svg" alt=""><div><img class="mini" src="assets/img/tb_duo.webp" alt=""><b>{e(b.get("country_ko", ""))}</b>'
        f'<span>{e(b["name_ko"])}</span><small>찍으면 원두 이야기가 열려요</small></div></div>' for b in now)
    return f"""<!DOCTYPE html>
<html lang="ko"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>QR 인쇄 시트 | {e(SITE['brand_en'])}</title>
<link href="https://cdn.jsdelivr.net/npm/pretendard@1.3.9/dist/web/static/pretendard.min.css" rel="stylesheet">
<style>
@page{{size:A4;margin:12mm}}
body{{font-family:'Pretendard',sans-serif;color:#2E221B;margin:0;padding:12mm;background:#fff;word-break:keep-all}}
h2{{font-size:14px;color:#6B5A4E;margin:0 0 6mm;font-weight:700}}
.counter{{width:90mm;border:1.5px solid #2E221B;border-radius:6mm;padding:8mm;text-align:center;margin-bottom:12mm;page-break-inside:avoid}}
.counter .b{{font-weight:900;font-size:12px;color:#A64A34;margin-top:2mm}}
.chars{{display:flex;align-items:flex-end;justify-content:center;gap:2mm}}.chars img:first-child{{width:34mm}}.chars img:last-child{{width:19mm}}.chars span{{color:#B9AE9E;font-weight:900;padding-bottom:3mm}}
.lbl .mini{{width:12mm;display:block;margin-bottom:1mm}}
.counter img{{width:60mm;height:60mm;display:block;margin:4mm auto}}
.counter h1{{font-size:20px;margin:0}}
.counter p{{font-size:11px;color:#6B5A4E;margin:2mm 0 0}}
.grid{{display:grid;grid-template-columns:repeat(2,1fr);gap:5mm}}
.lbl{{display:flex;gap:3mm;align-items:center;border:1px dashed #C9B8A6;border-radius:3mm;padding:3mm;page-break-inside:avoid}}
.lbl img{{width:28mm;height:28mm;flex:none}}
.lbl b{{display:block;font-size:11px;color:#A86B4C}}
.lbl span{{display:block;font-size:13px;font-weight:800;line-height:1.3}}
.lbl small{{display:block;font-size:9px;color:#6B5A4E;margin-top:1mm}}
.tip{{font-size:11px;color:#6B5A4E;margin-top:10mm}}
@media print{{.tip{{display:none}}body{{padding:0}}}}
</style></head><body>
<h2>매장 카운터 · 메뉴판용 (고정 QR — 원두가 바뀌어도 다시 인쇄하지 않아도 됩니다)</h2>
<div class="counter"><div class="chars"><img src="assets/img/tb_duo.webp" alt=""><span>×</span><img src="assets/img/lucki_cow.webp" alt=""></div><img src="qr/home.svg" alt=""><h1>지금 내리는 원두</h1><p>카메라로 찍으면 산지와 향미 이야기를 볼 수 있어요</p></div>
<h2>원두 봉투 라벨용 (원두마다 하나)</h2>
<div class="grid">{labels}</div>
<p class="tip">브라우저 인쇄(⌘P / Ctrl+P)로 출력하세요. QR은 가로 2cm 이상으로 인쇄해야 잘 찍힙니다.</p>
</body></html>
"""

# ---------- 실행 ----------
def main():
    beans = []
    for p in sorted((ROOT / "beans").glob("*.json")):
        b = json.loads(p.read_text(encoding="utf-8"))
        if b.get("slug") != p.stem:
            sys.exit(f"오류: {p.name}의 slug가 파일 이름과 다릅니다 ({b.get('slug')})")
        for k in ("slug", "name_ko"):
            if not b.get(k):
                sys.exit(f"오류: {p.name}에 {k}가 없습니다")
        beans.append(b)
    beans.sort(key=lambda b: b.get("added", ""), reverse=True)

    if OUT.exists():
        for child in OUT.iterdir():
            if child.name in ("CNAME",):
                continue
            shutil.rmtree(child) if child.is_dir() else child.unlink()
    (OUT / "assets").mkdir(parents=True, exist_ok=True)
    (OUT / "qr").mkdir(exist_ok=True)
    shutil.copy(ROOT / "assets" / "style.css", OUT / "assets" / "style.css")
    shutil.copytree(ROOT / "assets" / "img", OUT / "assets" / "img")
    (OUT / ".nojekyll").write_text("")

    (OUT / "index.html").write_text(index_page(beans), encoding="utf-8")
    make_qr(BASE, "home")
    for b in beans:
        d = OUT / "beans" / b["slug"]
        d.mkdir(parents=True, exist_ok=True)
        (d / "index.html").write_text(bean_page(b), encoding="utf-8")
        make_qr(bean_url(b), b["slug"])
    (OUT / "print.html").write_text(print_page(beans), encoding="utf-8")

    print(f"완료: 원두 {len(beans)}개 (판매 중 {sum(b.get('status') != 'past' for b in beans)}개)")
    print(f"  목록 QR  → {BASE}")
    for b in beans:
        print(f"  {b['slug']:<34} → {bean_url(b)}")

if __name__ == "__main__":
    main()
