"""향미 노트 일러스트 (SVG, 64x64). 노트 이름에 키워드가 들어 있으면 그 그림을 씁니다.
새 노트를 그리려면 ICONS에 키워드와 SVG 내용을 추가하세요. 없으면 색 동그라미로 표시됩니다."""

STEM = '<path d="M32 20l-1-8" stroke="#6B4A2E" stroke-width="3" stroke-linecap="round"/>'
LEAF = '<path d="M32 18c3-8 11-11 18-9-3 7-10 10-18 9z" fill="#7BA05B"/>'

ICONS = {
    "복숭아": STEM + '<path d="M32 19c-13-5-25 3-25 17 0 12 11 21 25 21s25-9 25-21c0-14-12-22-25-17z" fill="#F4A486"/>'
            '<path d="M32 19c13-5 25 3 25 17 0 12-11 21-25 21 7-10 8-27 0-38z" fill="#EC8466"/>'
            '<path d="M31 21c-5 11-5 24 1 35" stroke="#D8664A" stroke-width="2" fill="none" stroke-linecap="round"/>'
            '<ellipse cx="20" cy="30" rx="5" ry="3" fill="#fff" opacity=".35" transform="rotate(-30 20 30)"/>' + LEAF,
    "살구": STEM + '<circle cx="32" cy="37" r="22" fill="#EFA640"/><circle cx="32" cy="37" r="18" fill="#F8CA74"/>'
            '<ellipse cx="32" cy="38" rx="7.5" ry="10.5" fill="#9A5A32"/><ellipse cx="30" cy="35" rx="2" ry="3.5" fill="#B9774C"/>',
    "꿀": '<rect x="13" y="25" width="38" height="31" rx="11" fill="#F2B23A"/><rect x="17" y="19" width="30" height="8" rx="3" fill="#C98A2B"/>'
          '<path d="M17 30h30v4c0 3-2 3-3 1s-3-2-4 1-3 3-4 0-3-3-4 0-3 4-5 1-3-3-4 0-3 2-4-1z" fill="#FBD36B"/>'
          '<ellipse cx="22" cy="42" rx="3" ry="6" fill="#fff" opacity=".35"/>'
          '<path d="M50 4L38 20" stroke="#8A5A32" stroke-width="3" stroke-linecap="round"/>'
          '<ellipse cx="36" cy="22" rx="5" ry="3.5" fill="#B07A3A" transform="rotate(-50 36 22)"/>',
    "만다린": '<circle cx="32" cy="37" r="21" fill="#F0922E"/>'
              '<g fill="#D9741C"><circle cx="24" cy="30" r="1.6"/><circle cx="40" cy="28" r="1.6"/><circle cx="44" cy="40" r="1.6"/>'
              '<circle cx="30" cy="46" r="1.6"/><circle cx="20" cy="42" r="1.6"/><circle cx="35" cy="36" r="1.6"/></g>'
              '<ellipse cx="23" cy="27" rx="5" ry="3" fill="#fff" opacity=".35" transform="rotate(-30 23 27)"/>'
              '<path d="M32 17c3-7 10-9 16-7-3 6-9 8-16 7z" fill="#6E9A54"/>',
    "아몬드": '<path d="M32 7c11 10 15 25 11 37-2 8-7 13-11 13s-9-5-11-13C17 32 21 17 32 7z" fill="#B87A52"/>'
              '<path d="M32 11c-4 12-4 30 0 43M26 20c-2 9-1 20 2 29M38 20c2 9 1 20-2 29" stroke="#8E553A" stroke-width="1.6" fill="none" stroke-linecap="round"/>',
    "자몽": '<circle cx="32" cy="34" r="23" fill="#F2A44A"/><circle cx="32" cy="34" r="19.5" fill="#FBE7C9"/><circle cx="32" cy="34" r="17.5" fill="#F07A68"/>'
            '<g stroke="#FBE7C9" stroke-width="2"><path d="M32 16.5v35M14.5 34h35M19.6 21.6l24.8 24.8M44.4 21.6L19.6 46.4"/></g><circle cx="32" cy="34" r="3" fill="#FBE7C9"/>',
    "사과": '<path d="M32 21c-6-5-22-3-22 15 0 12 9 22 15 22 3 0 4-2 7-2s4 2 7 2c6 0 15-10 15-22 0-18-16-20-22-15z" fill="#D9493F"/>'
            '<path d="M32 22c-1-6 0-10 2-13" stroke="#6B4A2E" stroke-width="3" fill="none" stroke-linecap="round"/>'
            '<path d="M34 16c4-6 11-7 15-5-3 5-9 7-15 5z" fill="#7BA05B"/><ellipse cx="20" cy="31" rx="4" ry="6" fill="#fff" opacity=".3" transform="rotate(20 20 31)"/>',
    "호두": '<path d="M32 9c13 0 21 10 21 23S45 56 32 56 11 45 11 32 19 9 32 9z" fill="#C49464"/>'
            '<path d="M32 10v45" stroke="#8A6342" stroke-width="2"/>'
            '<path d="M20 20c4 2 2 6 6 7s1 6 5 7M44 20c-4 2-2 6-6 7s-1 6-5 7M18 38c4 1 3 5 7 5s2 5 6 6M46 38c-4 1-3 5-7 5s-2 5-6 6" stroke="#8A6342" stroke-width="1.8" fill="none" stroke-linecap="round"/>',
    "캐러멜": '<path d="M12 22l20-10 20 10v22L32 54 12 44z" fill="#C8843A"/><path d="M12 22l20 10 20-10-20-10z" fill="#E0A55A"/>'
              '<path d="M32 32v22l20-10V22z" fill="#A96A2A"/><path d="M18 24c4 2 3 8 6 9s2-5 4-4" stroke="#F4CD8C" stroke-width="2.5" fill="none" stroke-linecap="round"/>',
    "허브": '<path d="M14 28h32v8c0 11-7 18-16 18s-16-7-16-18z" fill="#F2EADB"/><path d="M17 31h26v5c0 9-6 15-13 15s-13-6-13-15z" fill="#C7B85A"/>'
            '<path d="M46 31c6 0 8 3 8 6s-3 6-8 6" stroke="#F2EADB" stroke-width="4" fill="none"/>'
            '<path d="M24 22c-2-3 2-5 0-9M33 22c-2-3 2-5 0-9" stroke="#B9AE9E" stroke-width="2" fill="none" stroke-linecap="round"/>'
            '<path d="M40 8c7 0 12 5 12 12-7 0-12-5-12-12z" fill="#7C9A5A"/><path d="M40 8l12 12" stroke="#5E7A42" stroke-width="1.5"/>',
    "위스키": '<path d="M13 16h38l-4 38c0 2-2 4-4 4H21c-2 0-4-2-4-4z" fill="#EEF2F2" stroke="#C9D4D6" stroke-width="2"/>'
              '<path d="M15 32h34l-2.5 21c0 1.5-1.5 3-3 3H20.5c-1.5 0-3-1.5-3-3z" fill="#C98235"/>'
              '<rect x="21" y="26" width="11" height="11" rx="2" fill="#fff" opacity=".75" transform="rotate(-12 26 31)"/>'
              '<rect x="33" y="29" width="10" height="10" rx="2" fill="#fff" opacity=".65" transform="rotate(10 38 34)"/>',
    "럼": '<rect x="27" y="4" width="10" height="8" rx="2" fill="#3E2A20"/><path d="M28 12h8v8c6 3 9 8 9 14v20c0 3-2 5-5 5H24c-3 0-5-2-5-5V34c0-6 3-11 9-14z" fill="#7A3E22"/>'
          '<rect x="21" y="34" width="22" height="14" rx="2" fill="#F2E2C4"/><path d="M26 41h12" stroke="#7A3E22" stroke-width="2.5" stroke-linecap="round"/>'
          '<path d="M24 24c-1 4-1 8 0 10" stroke="#fff" stroke-width="2" opacity=".35" fill="none" stroke-linecap="round"/>',
    "토피": '<path d="M18 32l-12-9v18zM46 32l12-9v18z" fill="#E8B04E"/><rect x="16" y="20" width="32" height="24" rx="10" fill="#B07A3A"/>'
            '<path d="M22 26h20M22 32h20M22 38h20" stroke="#D69A54" stroke-width="2" stroke-linecap="round"/>',
    "헤이즐넛": '<path d="M32 18c12 0 19 10 19 20 0 11-9 18-19 18s-19-7-19-18c0-10 7-20 19-20z" fill="#B57A44"/>'
                '<path d="M15 26c3-10 10-15 17-15s14 5 17 15c-6-3-11-4-17-4s-11 1-17 4z" fill="#D9C28A"/>'
                '<path d="M32 11V6" stroke="#6B4A2E" stroke-width="3" stroke-linecap="round"/><ellipse cx="24" cy="38" rx="4" ry="6" fill="#fff" opacity=".25"/>',
    "무화과": '<path d="M32 10c4 0 5 4 6 8 8 5 14 14 14 23 0 10-9 16-20 16S12 51 12 41c0-9 6-18 14-23 1-4 2-8 6-8z" fill="#7E4A6A"/>'
              '<path d="M32 10V5" stroke="#5E7A42" stroke-width="3" stroke-linecap="round"/><ellipse cx="23" cy="36" rx="4" ry="8" fill="#fff" opacity=".22"/>'
              '<path d="M30 52c2 1 4 1 6 0" stroke="#5A2F4A" stroke-width="2" fill="none" stroke-linecap="round"/>',
    "흑설탕": '<g><path d="M8 34l12-6 12 6v14l-12 6-12-6z" fill="#7A4A2A"/><path d="M8 34l12 6 12-6-12-6z" fill="#9A6440"/>'
              '<path d="M32 34l12-6 12 6v14l-12 6-12-6z" fill="#6A3E22"/><path d="M32 34l12 6 12-6-12-6z" fill="#8E5A36"/>'
              '<path d="M20 18l12-6 12 6v14l-12 6-12-6z" fill="#87532F"/><path d="M20 18l12 6 12-6-12-6z" fill="#A87048"/></g>',
    "자두": '<path d="M32 13c13 0 21 10 21 22S44 57 32 57 11 47 11 35s8-22 21-22z" fill="#7C3550"/>'
            '<path d="M32 15c-3 12-3 28 0 41" stroke="#5E2440" stroke-width="2" fill="none"/>'
            '<path d="M32 14l2-8" stroke="#6B4A2E" stroke-width="3" stroke-linecap="round"/><ellipse cx="22" cy="28" rx="5" ry="3" fill="#fff" opacity=".3" transform="rotate(-35 22 28)"/>',
    "홍차": '<ellipse cx="30" cy="54" rx="22" ry="5" fill="#E9DED1"/><path d="M12 28h36v8c0 11-8 18-18 18s-18-7-18-18z" fill="#fff" stroke="#D9CBBB" stroke-width="2"/>'
            '<ellipse cx="30" cy="30" rx="16" ry="3.5" fill="#9A4B2A"/>'
            '<path d="M48 32c6 0 8 3 8 6s-3 6-8 6" stroke="#D9CBBB" stroke-width="3.5" fill="none"/>'
            '<path d="M36 30V14" stroke="#B9AE9E" stroke-width="1.5"/><rect x="31" y="6" width="10" height="9" rx="1.5" fill="#E3A73F"/>',
}
ICONS["카라멜"] = ICONS["캐러멜"]
ICONS["오렌지"] = ICONS["만다린"]
ICONS["귤"] = ICONS["만다린"]
ICONS["차"] = ICONS["홍차"]

def _grapes(c, d):
    pts = [(24,24),(34,24),(44,24),(29,33),(39,33),(24,42),(34,42),(44,42),(29,51),(39,51)][:9] + [(34,58)]
    g = "".join(f'<circle cx="{x}" cy="{y}" r="6.2" fill="{c}"/><circle cx="{x-2}" cy="{y-2}" r="1.6" fill="#fff" opacity=".4"/>' for x, y in pts)
    return ('<path d="M34 18V8" stroke="#6B4A2E" stroke-width="3" stroke-linecap="round"/>'
            f'<path d="M35 12c5-6 13-6 17-3-4 5-11 6-17 3z" fill="{d}"/>' + g)

ICONS.update({
    "자스민": '<g fill="#FFFFFF" stroke="#E3DCC9" stroke-width="1.2">'
              '<ellipse cx="32" cy="18" rx="6" ry="11"/><ellipse cx="32" cy="18" rx="6" ry="11" transform="rotate(72 32 30)"/>'
              '<ellipse cx="32" cy="18" rx="6" ry="11" transform="rotate(144 32 30)"/><ellipse cx="32" cy="18" rx="6" ry="11" transform="rotate(216 32 30)"/>'
              '<ellipse cx="32" cy="18" rx="6" ry="11" transform="rotate(288 32 30)"/></g><circle cx="32" cy="30" r="4" fill="#F2C94C"/>'
              '<path d="M14 54c6-8 14-10 18-10-2 6-10 12-18 10z" fill="#7BA05B"/><path d="M50 56c-5-7-12-9-16-9 2 6 9 11 16 9z" fill="#6E9A54"/>',
    "청포도": _grapes("#A9C95B", "#7BA05B"),
    "포도": _grapes("#6B3A6E", "#7BA05B"),
    "블루베리": '<g><circle cx="22" cy="38" r="12" fill="#4D5A9C"/><circle cx="42" cy="36" r="12" fill="#3F4B88"/><circle cx="32" cy="22" r="11" fill="#56649F"/>'
                '<g fill="#2C3466"><path d="M19 35l3 3 3-3-3-2z"/><path d="M39 33l3 3 3-3-3-2z"/><path d="M29 19l3 3 3-3-3-2z"/></g>'
                '<circle cx="17" cy="33" r="2.5" fill="#fff" opacity=".35"/><circle cx="27" cy="17" r="2.5" fill="#fff" opacity=".35"/></g>'
                '<path d="M40 14c5-6 12-6 15-3-4 5-10 6-15 3z" fill="#7BA05B"/>',
    "딸기": '<path d="M32 18c12 0 20 6 20 15 0 11-10 22-20 25-10-3-20-14-20-25 0-9 8-15 20-15z" fill="#E04452"/>'
            '<g fill="#F7D36B"><ellipse cx="24" cy="28" rx="1.2" ry="2"/><ellipse cx="32" cy="27" rx="1.2" ry="2"/><ellipse cx="40" cy="28" rx="1.2" ry="2"/>'
            '<ellipse cx="20" cy="37" rx="1.2" ry="2"/><ellipse cx="28" cy="36" rx="1.2" ry="2"/><ellipse cx="36" cy="36" rx="1.2" ry="2"/><ellipse cx="44" cy="37" rx="1.2" ry="2"/>'
            '<ellipse cx="25" cy="45" rx="1.2" ry="2"/><ellipse cx="32" cy="46" rx="1.2" ry="2"/><ellipse cx="39" cy="45" rx="1.2" ry="2"/></g>'
            '<path d="M32 20l-10-6 6 1-2-7 6 5 4-6 1 7 7-3-4 6 9 1z" fill="#5E9A4A"/>',
    "메이플": '<path d="M24 14h14v6c8 3 12 9 12 17v14c0 4-3 7-7 7H23c-4 0-7-3-7-7V37c0-8 4-14 8-17z" fill="#EEF2F2" stroke="#C9D4D6" stroke-width="2"/>'
              '<path d="M18 38h30v13c0 3-2 5-5 5H23c-3 0-5-2-5-5z" fill="#C46A1E"/>'
              '<path d="M38 24c8-1 12 4 10 10" stroke="#C9D4D6" stroke-width="3" fill="none" stroke-linecap="round"/>'
              '<rect x="22" y="9" width="18" height="6" rx="2" fill="#8A5A32"/><ellipse cx="24" cy="44" rx="2.5" ry="5" fill="#fff" opacity=".3"/>',
})

ICONS.update({
    "블랙베리": '<path d="M32 14c4 0 6-3 10-4-1 4-4 6-5 8z" fill="#5E9A4A"/>' + "".join(
        f'<circle cx="{x}" cy="{y}" r="6" fill="#2E2340"/><circle cx="{x-2}" cy="{y-2}" r="1.6" fill="#fff" opacity=".35"/>'
        for x, y in [(26,24),(38,24),(20,34),(32,33),(44,34),(26,43),(38,43),(32,52)]),
    "블랙커런트": '<path d="M14 14c10-2 22 2 30 12" stroke="#6B4A2E" stroke-width="2" fill="none"/><path d="M14 14c-2 6 2 10 8 10-1-5-4-8-8-10z" fill="#5E9A4A"/>' + "".join(
        f'<path d="M{x0},{y0} L{x},{y-8}" stroke="#6B4A2E" stroke-width="1.5"/><circle cx="{x}" cy="{y}" r="8" fill="#2A2238"/><circle cx="{x-3}" cy="{y-3}" r="2" fill="#fff" opacity=".35"/><circle cx="{x}" cy="{y+7}" r="1.4" fill="#6B4A2E"/>'
        for x0, y0, x, y in [(22,16,20,36),(30,18,34,40),(38,22,46,34),(28,17,28,52)]),
    "블러드오렌지": '<circle cx="32" cy="34" r="23" fill="#E8762E"/><circle cx="32" cy="34" r="19.5" fill="#FBE3CF"/><circle cx="32" cy="34" r="17.5" fill="#B8323A"/>'
                   '<g stroke="#FBE3CF" stroke-width="2"><path d="M32 16.5v35M14.5 34h35M19.6 21.6l24.8 24.8M44.4 21.6L19.6 46.4"/></g><circle cx="32" cy="34" r="3" fill="#FBE3CF"/>'
                   '<g fill="#E0606A" opacity=".7"><circle cx="25" cy="27" r="2"/><circle cx="40" cy="40" r="2"/><circle cx="24" cy="42" r="1.6"/></g>',
    "토마토": '<path d="M32 18c14 0 23 8 23 19s-10 19-23 19S9 48 9 37s9-19 23-19z" fill="#6A2E2A"/>'
              '<path d="M22 22c-3 6-3 18 1 28M42 22c3 6 3 18-1 28" stroke="#4E1F1C" stroke-width="1.5" fill="none" opacity=".6"/>'
              '<path d="M32 22l-8-5 6 0-3-6 6 4 3-6 1 7 7-2-5 5 8 2z" fill="#3E6A2E"/><ellipse cx="20" cy="33" rx="4" ry="6" fill="#fff" opacity=".2"/>',
    "감초": '<g stroke-linecap="round"><path d="M14 50L44 14" stroke="#6B4A2E" stroke-width="7"/><path d="M22 54L52 18" stroke="#8A5A32" stroke-width="7"/>'
            '<path d="M10 42L38 10" stroke="#7A4E2C" stroke-width="6"/></g>'
            '<g fill="#E8D3A8"><ellipse cx="44" cy="14" rx="3.5" ry="3" /><ellipse cx="52" cy="18" rx="3.5" ry="3"/><ellipse cx="38" cy="10" rx="3" ry="2.6"/></g>',
})

ICONS.update({
    "레드베리": '<path d="M30 12c6-2 14 0 18 6" stroke="#6B4A2E" stroke-width="2" fill="none"/><path d="M30 12c-5-4-12-3-15 1 5 3 11 3 15-1z" fill="#5E9A4A"/>' + "".join(
        f'<circle cx="{x}" cy="{y}" r="{r}" fill="#D9364A"/><circle cx="{x-r/3:.1f}" cy="{y-r/3:.1f}" r="{r/4:.1f}" fill="#fff" opacity=".45"/>'
        for x, y, r in [(22,34,9),(38,30,9),(30,48,9),(46,46,8)]),
    "초콜릿": '<rect x="12" y="14" width="40" height="38" rx="4" fill="#4B2C20"/>'
              '<g fill="#5E3828"><rect x="16" y="18" width="14" height="10" rx="2"/><rect x="34" y="18" width="14" height="10" rx="2"/>'
              '<rect x="16" y="31" width="14" height="10" rx="2"/><rect x="34" y="31" width="14" height="10" rx="2"/></g>'
              '<path d="M12 44h40v4c0 2-2 4-4 4H16c-2 0-4-2-4-4z" fill="#3A2118"/><path d="M44 52c2 4 6 6 8 4" stroke="#4B2C20" stroke-width="3" fill="none" stroke-linecap="round"/>',
})

ICONS.update({
    "카카오": '<path d="M32 6c12 6 18 16 18 27S43 56 32 58c-11-2-18-14-18-25S20 12 32 6z" fill="#9A5A2E"/>'
              '<path d="M32 8c-4 14-4 34 0 49M24 12c-4 12-4 30 0 42M40 12c4 12 4 30 0 42" stroke="#7A4220" stroke-width="2" fill="none"/>'
              '<ellipse cx="25" cy="24" rx="3" ry="6" fill="#fff" opacity=".25"/>',
})

def icon(note):
    for key in sorted(ICONS, key=len, reverse=True):  # 긴 키워드 먼저 (허브티 → 허브, 홍차 → 홍차)
        if key in note:
            return f'<svg viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg" aria-hidden="true">{ICONS[key]}</svg>'
    return None
