# 설탕 탑 (Sugar Tower) 웹사이트

음료 속 설탕을 배우는 카드게임 **Sugar Tower**를 소개하는 한 페이지짜리 웹사이트예요.
게임 방법, 눌러 보는 체험 게임, 카드 소개, 설탕 정보, 인쇄용 카드 PDF가 들어 있어요.

빌드 과정이 없는 정적 사이트예요. HTML, CSS, JavaScript 파일 그대로 올리면 돼요.

## 폴더 구조

```
index.html                       페이지의 모든 글과 구조
css/styles.css                   색, 글꼴, 배치
js/demo.js                       "Try a tower" 체험 게임
assets/cards/front/*.svg         음료 카드 앞면 16종 (음료 그림)
assets/cards/back/*.svg          음료 카드 뒷면 16종 (각설탕)
assets/cards/special/*.svg       특수 카드 3종 (SKIP, REVERSE, REFILL)
assets/hero-cards.svg            첫 화면의 카드 3장 그림
assets/fonts/baloo2-latin.woff2  글꼴 Baloo 2 (라틴 문자만)
print/sugar-tower-cards-a4.pdf   인쇄용 카드 시트 (A4 10쪽, 44장)
tools/                           카드 그림과 PDF를 다시 만드는 스크립트
```

## 내 컴퓨터에서 보기

`index.html`을 브라우저로 열면 바로 보여요. 주소로 열어 보고 싶으면 이 폴더에서 아래 명령을 실행하고
<http://localhost:8000>으로 들어가요.

```
python3 -m http.server 8000
```

## 인터넷에 올리기

- **Vercel:** 이 저장소를 불러오고 Framework Preset을 "Other"로 두면 돼요. 빌드 명령은 비워 둬요.
- **GitHub Pages:** 저장소의 Settings > Pages에서 `main` 브랜치의 `/ (root)`를 골라요.
  요금제에 따라 비공개 저장소에서는 Pages를 쓸 수 없을 수 있어요.

파일 경로가 모두 상대 경로라서 `https://이름.github.io/sugar-tower/` 같은 하위 주소에서도 그대로 동작해요.

## 고치는 법

| 바꾸고 싶은 것 | 고칠 곳 |
| --- | --- |
| 페이지의 글 | `index.html` |
| 색, 글자 크기, 배치 | `css/styles.css` (색은 맨 위 `:root`에 모여 있어요) |
| 체험 게임의 한도(20)와 목표(5장) | `js/demo.js`의 `LIMIT`, `GOAL` |
| 체험 게임에 나오는 음료 | `index.html`의 `data-demo` 구역에 있는 버튼 (`data-cubes`가 각설탕 개수) |
| 카드 그림, 이름, 각설탕 개수 | `tools/cards.py`를 고친 뒤 아래 순서로 다시 만들기 |

### 카드 그림과 인쇄 시트 다시 만들기

카드는 `tools/cards.py`의 `DRINKS`, `SPECIALS` 목록에서 만들어져요. 고친 뒤에 이렇게 실행해요.

```
pip install fonttools uharfbuzz brotli
python3 tools/build.py          # 카드 그림, 첫 화면 그림, 글꼴
python3 tools/build.py --pdf    # 위에 더해 인쇄 시트 PDF까지 (Chrome 또는 Chromium 필요)
```

카드 이름을 바꾸면 그림 파일 이름도 바뀌어요 (`Vitamin Drink`는 `vitamin-drink.svg`).
그럴 때는 `index.html`에 적힌 파일 경로와 이름도 함께 고치고, 예전 이름의 파일은 지워요.

카드 그림 속 글자는 도형으로 바뀌어 들어가요. 그림 파일은 페이지의 웹 글꼴을 쓸 수 없기 때문이에요.

## 게임 규칙 요약

- 카드 44장: 음료 16종이 2장씩, 특수 카드 3종이 4장씩
- 5장씩 받고, 음료 그림이 나를 보게 들어요
- 차례마다 한 장을 탑에 내고 각설탕 합계를 말해요
- 합계가 20을 넘으면 탑이 무너지고, 넘긴 사람이 2장을 뽑아요
- 손의 카드를 먼저 다 낸 사람이 이겨요

## 출처와 라이선스

- 설탕 양은 음료 355 ml 기준이고, 각설탕 1개를 설탕 약 4 g으로 계산했어요.
  출처: Harvard T.H. Chan School of Public Health, "How Sweet Is It?"; WHO, 비당류 감미료 사용 지침 (2023).
  인쇄해서 나눠 주기 전에 실제 제품의 영양성분표와 한 번 맞춰 보세요.
- 글꼴 **Baloo 2**는 SIL Open Font License 1.1을 따라요. 라이선스 전문은 `assets/fonts/OFL.txt`에 있어요.
