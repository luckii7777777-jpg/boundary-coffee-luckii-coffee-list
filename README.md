# 더바운더리 원두 소개 페이지

손님이 QR코드를 찍으면 원두 정보를 바로 볼 수 있게 하는 사이트입니다.

흐름: **① 원두 고르기**(산지 나라가 색칠된 세계지도 + 원두 카드) → **② 산지**(확대 지도, 농장 정보, 생산과정) → **③ 향미**(노트, 향미 강도, 평가 점수, 로스팅)

- 매장 카운터·메뉴판 QR → `https://luckii7777777-jpg.github.io/boundary-coffee-luckii-coffee-list/` (지금 내리는 원두 목록, 주소 고정)
- 원두 봉투 라벨 QR → `https://luckii7777777-jpg.github.io/boundary-coffee-luckii-coffee-list/beans/<slug>/` (원두별 상세)

## 구조

| 경로 | 내용 |
|---|---|
| `beans/<slug>.json` | 원두 한 종류의 정보. 이 파일만 추가·수정하면 됩니다 |
| `site.json` | 사이트 주소와 브랜드 이름 |
| `assets/style.css` | 페이지 디자인 |
| `build.py` | `docs/` 폴더에 페이지·QR·인쇄 시트를 생성 |
| `geo.py`, `data/` | 산지 지도 생성 (Natural Earth 국가 경계 데이터, world-atlas) |
| `docs/` | GitHub Pages가 서비스하는 결과물 (직접 고치지 않음) |

## 새 원두 등록

1. `beans/`에 `<slug>.json` 추가 (기존 파일을 복사해 고치면 됩니다. slug는 영문 소문자와 하이픈만 쓰고 파일 이름과 같게)
2. `pip install "qrcode[pil]"` 후 `python3 build.py`
3. 커밋하고 push → 1~2분 뒤 반영
4. `docs/qr/<slug>.png`(또는 `.svg`)를 라벨에 인쇄하거나 `docs/print.html`을 열어 인쇄

## 판매가 끝난 원두

JSON의 `"status"`를 `"past"`로 바꾸세요. 목록에서는 내려가 "지난 원두"로 옮겨지지만, 페이지는 남아 있어서 손님이 갖고 있는 봉투의 QR은 계속 열립니다. **원두 파일은 지우지 마세요.**

## 원두 JSON 항목

필수: `slug`, `name_ko`. 나머지는 없으면 그 칸이나 섹션이 생략됩니다.

- `status`: `on_sale` 또는 `past` / `added`: 등록일(YYYY-MM-DD, 목록 정렬용) / `no`: 생두사 번호
- 이름·산지: `name_ko`, `name_en`, `country_ko/en`, `region_ko/en`, `farm_ko/en`, `producer_ko/en`, `coop_ko/en`, `variety_ko/en`, `process_ko/en`
- `elevation`, `harvest`, `harvest_note`, `packing`, `packing_note`
- `map`: `{"country": "Colombia", "points": [{"lat": 4.53, "lon": -75.68, "label": "킨디오, 아르메니아"}]}`
  - `country`는 지도 데이터의 영문 국가명(Natural Earth 기준: Colombia, Ethiopia, Kenya, Brazil, Guatemala, Costa Rica, Rwanda, Tanzania, United States of America …)
  - 나라 색은 `build.py`의 `COUNTRY_COLORS`에서 자동 지정. 바꾸려면 `"color": "#hex"` 추가
  - `points`는 생산지역 위치(위도·경도)와 지도에 표시할 이름
- `process_steps`(선택): `[{"title": "수확", "body": "…"}]` — 없으면 가공방식(워시드·내추럴·허니·무산소)에 맞는 일반 과정이 자동으로 들어가고 "일반적인 과정" 안내가 붙음. 특수 가공(코퍼먼트, 과일 발효 등)은 직접 적어야 표시됨. `process_character`로 한 줄 특징 지정
- `notes`: 향미 노트 배열. `icons.py`에 그림이 있는 노트(복숭아·살구·꿀·만다린·아몬드·자몽·사과·호두·캐러멜·허브티·위스키·럼·토피·헤이즐넛·무화과·흑설탕·자두·홍차)는 일러스트로, 나머지는 색 동그라미로 표시
- `headline`: 한 줄 요약. `*강조*`는 형광펜 표시, 줄바꿈은 `\n`
- `summary`: 향미 설명 문단
- `score_scale`(기본 9), `scores`: fragrance, aroma, flavor, aftertaste, acidity, sweetness, mouthfeel, overall
- `intensity`: fragrance, aroma, flavor (0–15)
- `descriptors`: `[{"label": "Fruity 과일향", "main": true}, ...]`
- `roast_level`: Light, Cinnamon, New England, American, City, City+, 2nd Crack, Full City, Vienna, French 중 하나
- `agtron`: 예 `"75-71"` / `density`: 예 `"0.640"` / `roast_note`: 배출 포인트 설명
- `region_story`: `{title, body:[문단], crops:[{when, label}], crops_note}`
- `farm_story`: `{title, body:[문단]}`
