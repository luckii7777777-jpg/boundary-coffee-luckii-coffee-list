"""지도 SVG 생성 (Natural Earth / world-atlas 데이터, 외부 요청 없음).

world_map(): 세계지도 — 산지 나라를 색으로 칠하고, 링크를 걸 수 있음
zoom_map():  산지 나라 확대 지도 — 이웃 나라는 회색, 생산지역에 점과 이름
"""
import json, math
from html import escape
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"
_cache = {}

def _load(res):
    if res in _cache:
        return _cache[res]
    topo = json.loads((DATA / f"countries-{res}.json").read_text(encoding="utf-8"))
    sx, sy = topo["transform"]["scale"]
    tx, ty = topo["transform"]["translate"]
    arcs = []
    for arc in topo["arcs"]:
        x = y = 0
        pts = []
        for dx, dy in arc:
            x += dx; y += dy
            pts.append((x * sx + tx, y * sy + ty))
        arcs.append(pts)

    def ring(idx):
        out = []
        for i in idx:
            a = arcs[i] if i >= 0 else arcs[~i][::-1]
            out.extend(a if not out else a[1:])
        return out

    countries = {}
    for g in topo["objects"]["countries"]["geometries"]:
        name = g.get("properties", {}).get("name")
        if not name or g["type"] not in ("Polygon", "MultiPolygon"):
            continue
        polys = g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]]
        countries[name] = [[ring(r) for r in poly] for poly in polys]
    _cache[res] = countries
    return countries

def _equal_earth(lon, lat):
    A1, A2, A3, A4 = 1.340264, -0.081106, 0.000893, 0.003796
    M = math.sqrt(3) / 2
    l, p = math.radians(lon), math.radians(lat)
    t = math.asin(M * math.sin(p))
    t2 = t * t; t6 = t2 * t2 * t2
    x = l * math.cos(t) / (M * (A1 + 3 * A2 * t2 + t6 * (7 * A3 + 9 * A4 * t2)))
    y = t * (A1 + A2 * t2 + t6 * (A3 + A4 * t2))
    return x, y

def _path(polys, proj):
    d = []
    for poly in polys:
        for r in poly:
            # 날짜변경선(±180°)을 넘는 고리는 조각으로 나눠 가로줄이 생기지 않게
            pieces, cur = [], [r[0]]
            for a, b in zip(r, r[1:]):
                if abs(b[0] - a[0]) > 180:
                    pieces.append(cur); cur = []
                cur.append(b)
            pieces.append(cur)
            for pc in pieces:
                if len(pc) < 3:
                    continue
                pts = [proj(lon, lat) for lon, lat in pc]
                d.append("M" + "L".join(f"{x:.1f},{y:.1f}" for x, y in pts) + "Z")
    return "".join(d)

def world_map(highlights, width=1000):
    """highlights: {나라 영문명: {"color":..., "href":..., "label":...}}"""
    countries = _load("110m")
    X0, _ = _equal_earth(-180, 0)
    _, Y0 = _equal_earth(0, 62)
    _, Y1 = _equal_earth(0, -47)
    s = width / (2 * -X0)
    height = (Y0 - Y1) * s
    proj = lambda lon, lat: ((_equal_earth(lon, lat)[0] - X0) * s, (Y0 - _equal_earth(lon, lat)[1]) * s)

    base, hi = [], []
    for name, polys in countries.items():
        if name == "Antarctica":
            continue
        d = _path(polys, proj)
        h = highlights.get(name)
        if h:
            el = f'<path d="{d}" fill="{h["color"]}" class="hl"><title>{escape(h.get("label", name))}</title></path>'
            if h.get("href"):
                el = f'<a href="{escape(h["href"])}" aria-label="{escape(h.get("label", name))}">{el}</a>'
            hi.append(el)
        else:
            base.append(f'<path d="{d}"/>')
    return (f'<svg class="worldmap" viewBox="0 0 {width} {height:.0f}" xmlns="http://www.w3.org/2000/svg" role="img">'
            f'<g fill="#E6DCCF" stroke="#FFFDF9" stroke-width=".6">{"".join(base)}</g>'
            f'<g stroke="#FFFDF9" stroke-width=".8">{"".join(hi)}</g></svg>')

def _main_bbox(polys):
    biggest = max(polys, key=lambda p: len(p[0]))
    lons = [x for x, _ in biggest[0]]; lats = [y for _, y in biggest[0]]
    return min(lons), min(lats), max(lons), max(lats)

def zoom_map(country, color, points=(), width=520, pad=0.35):
    """points: [{"lat":..,"lon":..,"label":..}]"""
    countries = _load("50m")
    if country not in countries:
        return ""
    x0, y0, x1, y1 = _main_bbox(countries[country])
    w, h = x1 - x0, y1 - y0
    x0 -= w * pad; x1 += w * pad; y0 -= h * pad; y1 += h * pad
    k = math.cos(math.radians((y0 + y1) / 2))
    sw, sh = (x1 - x0) * k, (y1 - y0)
    height = width * sh / sw
    s = width / sw
    proj = lambda lon, lat: ((lon - x0) * k * s, (y1 - lat) * s)

    def near(polys):
        for poly in polys:
            for lon, lat in poly[0][::5]:
                if x0 - 5 <= lon <= x1 + 5 and y0 - 5 <= lat <= y1 + 5:
                    return True
        return False

    others = "".join(f'<path d="{_path(p, proj)}"/>' for n, p in countries.items() if n != country and near(p))
    labels = ""
    for n, p in countries.items():  # 이웃 나라 이름
        if n == country or not near(p):
            continue
        bx0, by0, bx1, by1 = _main_bbox(p)
        if (bx1 - bx0) * (by1 - by0) < 6:  # 작은 섬 이름은 생략
            continue
        cx, cy = (max(bx0, x0) + min(bx1, x1)) / 2, (max(by0, y0) + min(by1, y1)) / 2
        if x0 < cx < x1 and y0 < cy < y1:
            px, py = proj(cx, cy)
            if 30 < px < width - 30 and 20 < py < height - 20:
                labels += f'<text x="{px:.0f}" y="{py:.0f}" class="nb">{escape(n)}</text>'
    main = f'<path d="{_path(countries[country], proj)}" fill="{color}" stroke="#FFFDF9" stroke-width="1.2"/>'
    pins = ""
    for pt in points:
        px, py = proj(pt["lon"], pt["lat"])
        anchor = "start" if px < width * 0.6 else "end"
        dx = 16 if anchor == "start" else -16
        pins += (f'<circle cx="{px:.1f}" cy="{py:.1f}" r="14" fill="#C2412E" opacity=".18"/>'
                 f'<circle cx="{px:.1f}" cy="{py:.1f}" r="6" fill="#C2412E" stroke="#fff" stroke-width="2"/>'
                 f'<text x="{px + dx:.0f}" y="{py + 5:.0f}" text-anchor="{anchor}" class="pin">{escape(pt.get("label", ""))}</text>')
    return (f'<svg class="zoommap" viewBox="0 0 {width} {height:.0f}" xmlns="http://www.w3.org/2000/svg" role="img">'
            f'<rect width="{width}" height="{height:.0f}" fill="#EAF1F2"/>'
            f'<g fill="#E6DCCF" stroke="#FFFDF9" stroke-width="1">{others}</g>{main}{labels}{pins}</svg>')
