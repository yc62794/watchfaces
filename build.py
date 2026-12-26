# Builds the YC Watchfaces site: index, time-2, round-2, dot-matrix, galaxy-watch, how-it-works, changelog.
# Every text is given in English and Korean; the language switch in the top bar shows one.
#   python3 build.py   (writes the .html files next to this script)
import html, os
import math

HERE = os.path.dirname(os.path.abspath(__file__))
STORE_T2 = "https://apps.repebble.com/yc-time-2-watchface_bf26cab696034ffaa2dc831f"
STORE_DM = "https://apps.repebble.com/dot-matrix-face_2d85bc1e6d8b4e2fbb55435d"
STORE_R2 = "https://apps.repebble.com/yc-round-2-watchface_e4878fd6a7d349a190c39779"
PORTFOLIO = "https://yc62794.github.io/"
VERSION = "1.18.0"
GW_VERSION = "0.1.18"          # Galaxy Watch (Wear OS) version
GW_APK = f"assets/download/yc-round-watchface-{GW_VERSION}.apk"


def T(en, ko):
    """Both languages; CSS shows the chosen one."""
    return f'<span class="en">{en}</span><span class="ko" lang="ko">{ko}</span>'


def esc(s):
    return html.escape(s, quote=True)


NAV = [("index.html", ("Home", "홈")), ("time-2.html", ("Time 2", "Time 2")), ("round-2.html", ("Round 2", "Round 2")), ("dot-matrix.html", ("Dot Matrix", "도트 매트릭스")), ("galaxy-watch.html", ("Galaxy Watch", "갤럭시 워치")),
       ("how-it-works.html", ("How it's made", "제작 과정")), ("changelog.html", ("Changelog", "변경 내역"))]


GOOGLE_TAG = """<!-- Google tag (gtag.js); no cookies for visitors in the EEA, UK and Switzerland -->
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){dataLayer.push(arguments);}
gtag('consent', 'default', {ad_storage: 'denied', ad_user_data: 'denied', ad_personalization: 'denied', analytics_storage: 'denied', region: ['AT','BE','BG','HR','CY','CZ','DK','EE','FI','FR','DE','GR','HU','IE','IT','LV','LT','LU','MT','NL','PL','PT','RO','SK','SI','ES','SE','IS','LI','NO','GB','CH']});
gtag('js', new Date());
gtag('config', 'G-DQCKEGTHSQ');
</script>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-DQCKEGTHSQ"></script>"""


SITE = "https://yc62794.github.io/watchfaces/"
# Link previews (Discord, Reddit, KakaoTalk ...): each face page shows its own banner. The address must be a full one.
OG = {"time-2.html": "t2", "round-2.html": "r2", "dot-matrix.html": "dm", "galaxy-watch.html": "gw"}


def page(fname, title, body, desc, top=""):
    og = OG.get(fname, "home")
    ow, oh = (1120, 720) if og == "home" else (1440, 640)
    nav = "".join(
        f'<a href="{href}"{" class=\"on\"" if href == fname else ""}>{T(*lab)}</a>' for href, lab in NAV)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
{GOOGLE_TAG}
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="YC Watchfaces">
<meta property="og:url" content="{SITE}{"" if fname == "index.html" else fname}">
<meta property="og:image" content="{SITE}assets/og/{og}.jpg">
<meta property="og:image:width" content="{ow}">
<meta property="og:image:height" content="{oh}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" type="image/png" href="assets/favicon.png?v=2">
<link rel="apple-touch-icon" href="assets/apple-touch-icon.png">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/static/pretendard.min.css">
<link rel="preload" href="assets/fonts/YCDot-Scanline.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="site.css?v=20261226i">
<script>try{{var l=localStorage.getItem("yc-wf-lang")||((navigator.language||"").slice(0,2)==="ko"?"ko":"en");document.documentElement.dataset.lang=l;}}catch(e){{document.documentElement.dataset.lang="en";}}try{{document.documentElement.dataset.look=localStorage.getItem("yc-wf-look")||"";}}catch(e){{}}</script>
</head>
<body>
<header class="top">
  <a class="brand" href="index.html">YC <b>Watchfaces</b></a>
  <nav>{nav}</nav>
  <button class="lang" type="button" aria-label="Language / 언어"><span class="en">한국어</span><span class="ko" lang="ko">English</span></button>
</header>
{top}
<div class="dots" aria-hidden="true"><div></div></div>
<div class="oc-trail" data-pixel-trail data-size="16" data-fade="600" aria-hidden="true"></div>
<main>
{body}
</main>
<div class="pattern" aria-hidden="true"></div>
<footer>
<div class="fwrap">
  <p>{T("Designed by Ye-Chan Jeoung. Code written with an AI coding assistant (Claude) from his designs and specs.",
        "디자인 정예찬. 코드는 그의 디자인과 사양을 바탕으로 AI 코딩 도우미(Claude)가 작성했습니다.")}</p>
  <p>{T("Fonts: PixelFonts by mcer12 (MIT; the clock font, also the titles on this site), NanumSquare and NanumSquareRound by Naver, Galmuri by quiple (SIL OFL). Weather, sunrise / sunset and tide: Open-Meteo. Moving background: Paper Shaders.",
        "글꼴: PixelFonts (mcer12, MIT, 시계 숫자이자 이 사이트의 제목), 나눔스퀘어·나눔스퀘어라운드 (네이버), 갈무리 (quiple, SIL OFL). 날씨, 일출·일몰, 조석: Open-Meteo. 움직이는 배경: Paper Shaders.")}</p>
  <p><a href="{PORTFOLIO}">{T("Ye-Chan Jeoung — portfolio ↗", "정예찬 포트폴리오 ↗")}</a></p>
  <p class="sign"><span>© 2026 {T("Ye-Chan Jeoung", "정예찬")}</span><span>{T("Industrial Designer · South Korea", "산업디자이너 · 대한민국")}</span></p>
</div>
</footer>
<script src="assets/vendor/paper-shaders-0.0.84.js"></script>
{'<script src="assets/live/gw.js?v=20261226"></script>' if fname == "galaxy-watch.html" else ""}
<script src="site.js?v=20261226i"></script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "4e5f0f21d9114865952fa65a0bcf9203"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
'''


def shot(src, cap, cls="shot"):
    return f'<figure class="{cls}"><img src="{src}" alt="" loading="lazy"><figcaption>{cap}</figcaption></figure>'


# ---------------------------------------------------------------------------------------------
# Home
def home():
    feats = [
        (T("Dot matrix, scanline, rounded", "도트 매트릭스, 스캔라인, 라운드"),
         T("Big dot-matrix digits drawn as dots, scanlines or solid blocks, or a clean rounded font. Dark or light background.",
           "점, 스캔라인, 꽉 찬 블록으로 그리는 큰 도트 매트릭스 숫자, 또는 깔끔한 라운드 글꼴. 어두운 배경과 밝은 배경.")),
        (T("Four slots, ten complications", "네 칸, 열 가지 컴플리케이션"),
         T("Second clock, steps, heart rate, weather, date, high / low, sunrise / sunset, time to sunrise / sunset, moon phase and tide, in any slot.",
           "세계 시계, 걸음 수, 심박수, 날씨, 날짜, 최고/최저 기온, 일출·일몰, 일출·일몰까지 남은 시간, 달의 위상, 조석을 원하는 칸에.")),
        (T("Battery or daylight ring", "배터리 링 또는 일광 링"),
         T("The outer ring shows the battery, fading green to yellow to red, or the whole day as a 24-hour dial with the sun riding across it.",
           "바깥 링은 초록에서 노랑, 빨강으로 바뀌는 배터리를 보여주거나, 해가 지나가는 24시간 다이얼로 하루 전체를 보여줍니다.")),
        (T("Your own text, in any language", "어떤 언어로든 나만의 문구"),
         T("Rows above and below the time for the battery, weather, date, your next calendar event, or your own text. Korean, Japanese, and emoji are drawn as pixel pictures.",
           "시간 위아래 줄에 배터리, 날씨, 날짜, 다음 일정, 또는 나만의 문구. 한글, 일본어, 이모지는 픽셀 그림으로 그려 보냅니다.")),
        (T("Colours", "색상"),
         T("Hour, minute and each complication can take any of the 64 Pebble colours.",
           "시, 분, 각 컴플리케이션에 페블의 64가지 색 중 원하는 색을 지정할 수 있습니다.")),
        (T("Made from user requests", "사용자 요청으로 만든 기능"),
         T("High / low, sun times, the daylight ring, moon, tide and the text rows all came from people using the faces.",
           "최고/최저 기온, 일출·일몰, 일광 링, 달, 조석, 문구 줄은 모두 사용자들의 요청에서 나왔습니다.")
         + f' <a href="how-it-works.html#asked">{T("What they asked for →", "어떤 요청이었는지 →")}</a>'),
    ]
    pics = ["digits", "slots", "ring", "text", "colours", "requests"]   # made by tools/make_feats.py
    feat_html = "".join(f'<div class="feat"><img src="assets/feat/{pic}.webp" alt="" width="720" height="330" loading="lazy"><h3>{h}</h3><p>{p}</p></div>'
                        for pic, (h, p) in zip(pics, feats))
    body = f'''
<section class="hero">
  <h1>{T('YC <span class="hl">Watchfaces</span> for <span class="hl">Pebble</span> Smartwatches', '<span class="hl">페블</span> 스마트워치용 YC <span class="hl">워치페이스</span>')}</h1>
  <p class="lead">{T("YC Time 2 Watchface and YC Round 2 Watchface: dot-matrix time with complications you choose. Free on the Pebble app store.",
                    "YC Time 2 Watchface와 YC Round 2 Watchface: 직접 고르는 컴플리케이션과 도트 매트릭스 시계. 페블 앱 스토어에서 무료.")}</p>
  <div class="showcard">
  <video class="showcase" src="assets/showcase.mp4?v=1181" poster="assets/showcase-poster.jpg?v=1181" autoplay muted loop playsinline></video>
  <p class="get"><a class="btn" href="{STORE_T2}" target="_blank" rel="noopener">{T("Get it for Time 2 ↗", "Time 2용 받기 ↗")}</a><a class="btn" href="{STORE_R2}" target="_blank" rel="noopener">{T("Get it for Round 2 ↗", "Round 2용 받기 ↗")}</a></p>
  </div>
</section>

<section>
<div class="faces">
  <article class="face">
    <a href="time-2.html"><img src="assets/banner-t2.webp?v=1181" width="1440" height="640" alt="YC Time 2 Watchface"></a>
    <h2>YC Time 2 Watchface</h2>
    <p class="meta">Pebble Time 2 · 200 × 228 · v{VERSION}</p>
    <p>{T("The round design laid out for the rectangular Time 2: the ring, sun and comet follow its rounded corners. Has heart rate.",
          "원형 디자인을 사각형 Time 2에 맞게 다시 배치했습니다. 링, 해, 코멧이 둥근 모서리를 따라갑니다. 심박수 지원.")}</p>
    <p class="links"><a class="btn" href="time-2.html">{T("Details", "자세히")}</a><a class="btn ghost" href="{STORE_T2}" target="_blank" rel="noopener">{T("Pebble app store ↗", "페블 앱 스토어 ↗")}</a></p>
  </article>
  <article class="face">
    <a href="round-2.html"><img src="assets/banner-r2.webp?v=1181" width="1440" height="640" alt="YC Round 2 Watchface"></a>
    <h2>YC Round 2 Watchface</h2>
    <p class="meta">Pebble Round 2 · 260 × 260 · v{VERSION}</p>
    <p>{T("The original: a round face from a 2018 smartwatch design, made for the Galaxy Watch 4 first and now for the Round 2.",
          "원조 디자인: 2018년 스마트워치 디자인에서 나온 원형 페이스. 갤럭시 워치 4용으로 먼저 만들고 지금은 Round 2용으로.")}</p>
    <p class="links"><a class="btn" href="round-2.html">{T("Details", "자세히")}</a><a class="btn ghost" href="{STORE_R2}" target="_blank" rel="noopener">{T("Pebble app store ↗", "페블 앱 스토어 ↗")}</a></p>
  </article>
  <article class="face">
    <a href="dot-matrix.html"><img src="assets/banner-dm.webp" width="1440" height="640" alt="Dot Matrix Face"></a>
    <h2>Dot Matrix Face</h2>
    <p class="meta">Pebble Time 2 · 200 × 228 · v1.4.1 · {T("Where it started", "시작점")}</p>
    <p>{T("The first face, drawn from a layout made in InDesign: stacked dot-matrix time on the left, a dotted meter, and two or three complications on the right. Its dot-matrix font is the one both newer faces use.",
            "InDesign으로 만든 레이아웃에서 시작한 첫 페이스. 왼쪽에 세로로 쌓은 도트 매트릭스 시간, 점으로 된 게이지, 오른쪽에 두세 개의 컴플리케이션. 여기서 만든 도트 매트릭스 글꼴을 두 새 페이스가 그대로 씁니다.")}</p>
    <p class="links"><a class="btn" href="dot-matrix.html">{T("Details", "자세히")}</a><a class="btn ghost" href="{STORE_DM}" target="_blank" rel="noopener">{T("Pebble app store ↗", "페블 앱 스토어 ↗")}</a></p>
  </article>
  <article class="face">
    <a href="galaxy-watch.html"><img src="assets/banner-gw.webp?v=1181" width="1440" height="640" alt="YC Round Watchface for Galaxy Watch"></a>
    <h2>YC Round Watchface</h2>
    <p class="meta">{T("Galaxy Watch 4 and later", "갤럭시 워치 4 이상")} · v{GW_VERSION} · {T("Tested on Galaxy Watch 8", "갤럭시 워치 8에서 테스트 완료")}</p>
    <p>{T("The round design back on the Galaxy Watch, with a daylight ring, calendar events, and an always-on display. Tested and working on a Galaxy Watch 8. You install it from a computer.",
          "다시 갤럭시 워치로 돌아온 원형 디자인. 일광 링, 일정, 항상 켜짐 화면을 지원합니다. 갤럭시 워치 8에서 잘 작동하는 것을 확인했습니다. 설치에는 컴퓨터가 필요합니다.")}</p>
    <p class="links"><a class="btn" href="galaxy-watch.html">{T("Details", "자세히")}</a><a class="btn ghost" href="galaxy-watch.html#install">{T("How to install", "설치 방법")}</a></p>
  </article>
</div>
</section>

<section>
  <h2>{T("What they do", "기능")}</h2>
  <div class="feats">{feat_html}</div>
</section>

<section class="story">
  <h2>{T("Where it came from", "시작")}</h2>
  <a class="path" href="how-it-works.html">
    <ol><li><img src="assets/origin/2018-screen.png" alt="" loading="lazy"><b>2018</b></li><li><img src="assets/origin/2023-rounded.webp" alt="" loading="lazy"><b>2023</b></li><li class="rect"><img src="assets/dm/default.png" alt="" loading="lazy"><b>2026</b></li><li><img src="assets/r2/hero.png" alt="" loading="lazy"><b>2026</b></li><li class="rect"><img src="assets/t2/hero.png" alt="" loading="lazy"><b>2026</b></li><li><img src="assets/gw/hero.webp" alt="" loading="lazy"><b>2026</b></li></ol>
    <p>{T("One layout, from a 2018 school assignment to four watchfaces.", "2018년 학교 과제의 레이아웃 하나에서 네 개의 워치페이스까지.")} <span class="go">{T("See how it's made →", "제작 과정 보기 →")}</span></p>
  </a>
</section>
'''
    return page("index.html", "YC Watchfaces for Pebble Smartwatches", body,
                "Documentation for YC Time 2 Watchface and YC Round 2 Watchface, dot-matrix Pebble watchfaces by Ye-Chan Jeoung.")


# ---------------------------------------------------------------------------------------------
# One page per face
COMPS_T2 = [
    (0, ("Second clock", "세계 시계"), ("A city code over its hour and minutes. Pick the city, or write your own 4-letter label.",
                                     "도시 코드와 그 도시의 시, 분. 도시를 고르거나 4글자 라벨을 직접 쓸 수 있습니다.")),
    (1, ("Steps", "걸음 수"), ("Steps today: 8.4K, 12K …", "오늘 걸음 수: 8.4K, 12K …")),
    (2, ("Heart rate", "심박수"), ("The latest reading from the Time 2's sensor. While shown, the face asks for a reading every 10 minutes.",
                                 "Time 2 센서의 최근 측정값. 표시 중에는 10분마다 측정을 요청합니다.")),
    (3, ("Weather", "날씨"), ("Icon and temperature where you are, from Open-Meteo every 30 minutes.",
                             "현재 위치의 날씨 아이콘과 기온. 30분마다 Open-Meteo에서 받아옵니다.")),
    (4, ("Date", "날짜"), ("Month, a calendar with the day, weekday.", "월, 날짜가 적힌 달력, 요일.")),
    (5, ("High / low", "최고 / 최저"), ("Today's high under a red arrow, low over a blue one.", "오늘의 최고 기온은 빨간 화살표, 최저 기온은 파란 화살표와 함께.")),
    (6, ("Sunrise / sunset", "일출 / 일몰"), ("Today's sunrise and sunset times.", "오늘의 일출, 일몰 시각.")),
    (7, ("Time to sunrise / sunset", "일출·일몰까지"), ("Whichever comes next, and how long until it (h:mm).", "다음에 올 일출 또는 일몰과 남은 시간 (시:분).")),
    (8, ("Moon phase", "달의 위상"), ("The moon as it looks tonight, with % lit or the phase name (Wax Gib, Full Moon …).",
                                    "오늘 밤의 달 모양과 밝은 부분의 %, 또는 위상 이름 (Wax Gib, Full Moon …).")),
    (9, ("Tide", "조석"), ("By the sea: water level low / mid / high and an arrow for rising or falling. Inland it shows --.",
                           "바닷가에서: 물 높이 낮음 / 중간 / 높음과 들물·날물 화살표. 내륙에서는 --로 표시됩니다.")),
]
# Round 2: no heart rate (no sensor), so the crops skip it.
COMPS_R2 = [c for c in COMPS_T2 if c[0] != 2]


# The labelled watch at the top of a face page. Every callout: colour, the point on the watch picture (px),
# the height of its label (0-100 % of the stage), title, text. The first half stands on the left.
# Wide screens: labels at the sides with a line to the point. Phones: numbered pins and a numbered list.
IG_W, IG_H, IG_WATCH_H = 1012, 590, 560


def pin(n, col, x=0, y=0, lean=0):
    # A map pin, 88 long, whose tip is at x, y; it leans by so many degrees and the number stays upright.
    a = math.radians(lean)
    cx, cy = 48 * math.sin(a), -48 * math.cos(a)
    return (f'<g transform="translate({x} {y})"><path transform="rotate({lean})" d="M0 0 C-5 -14 -24 -27 -24 -48 A24 24 0 1 1 24 -48 C24 -27 5 -14 0 0 Z" '
            f'fill="{col}" stroke="#101012" stroke-width="2.5" stroke-linejoin="round"/><circle cx="{cx:.1f}" cy="{cy:.1f}" r="16.5" fill="#17171a"/>'
            f'<text x="{cx:.1f}" y="{cy + 8:.1f}">{n}</text></g>')


def looks(face):
    names = [("dots", "Dots", "점", "'YC Dot Dots'"), ("scan", "Scanline", "스캔라인", "'YC Dot Scanline'"), ("bold", "Bold", "볼드", "'YC Dot Bold'"), ("round", "Rounded", "라운드", "'YC Rounded'")]
    bs = "".join(f'<button type="button" data-look="{k}"><b style="font-family:{f}" aria-hidden="true">10</b>{T(en, ko)}</button>' for k, en, ko, f in names if k != "round" or face != "dm")
    heart = {"t2": 1, "gw": 1}.get(face)
    mode = lambda k, v, en, ko: f'<button type="button" data-{k}="{v}">{T(en, ko)}</button>'
    ring = "" if face == "dm" else f'<div role="group" aria-label="Ring / 링">{mode("ring", "day", "Daylight ring", "일광 링")}{mode("ring", "batt", "Battery ring", "배터리 링")}</div>'
    clock = f'<div role="group" aria-label="Clock / 시간제">{mode("clock", "24", "24h", "24시간")}{mode("clock", "12", "12h", "12시간")}</div>'
    # what the clock shows, and what moving does to it
    en = "This clock is live: your time, " + ("the daylight where you are, " if face == "dm" else "") + "and the weather in your time zone's main city."
    ko = "실제로 움직이는 시계입니다. 지금 시각" + (", 낮과 밤의 길이, 그리고 " if face == "dm" else "과 ") + "시간대 대표 도시의 날씨를 보여 줍니다."
    if face in ("t2", "r2"):
        en += " The calendar events are made up, and always close to your time: one on now, one next, and one later. The top row shows the next one, or the battery with the battery ring."
        ko += " 일정은 예시이며 언제나 지금 시각에 맞춰 나옵니다. 지금 하는 일정, 다음 일정, 그리고 나중 일정입니다. 윗줄에는 다음 일정이 나오고, 배터리 링에서는 배터리 잔량이 나옵니다."
    en += (" Steps and heart rate go up" if heart else " Steps go up") + " when you move the mouse or scroll."
    ko += (" 마우스를 움직이거나 스크롤하면 걸음 수와 심박수가 올라갑니다." if heart else " 마우스를 움직이거나 스크롤하면 걸음 수가 올라갑니다.")
    if face != "dm":
        en += " The battery drains as you move, and charges when you stop."
        ko += " 움직이는 동안 배터리가 줄고, 멈추면 다시 충전됩니다."
    note = T(en, ko)
    return f'<div class="looks" role="group" aria-label="Look / 스타일">{bs}</div>\n  <div class="modes">{ring}{clock}</div>', f'<p class="livenote">{note}</p>'


# The live clock at the top of a face page. The middle is drawn by the face's own code (site.js, assets/live).
def live(face, h1, get):
    pick, note = looks(face)
    return f'''<section class="live live-{face}">
  {h1}
  <p class="lget">{get}</p>
  <div class="lring"><canvas class="edge" aria-hidden="true"></canvas><div class="lface"><canvas class="screen-live" data-face="{face}" aria-hidden="true"></canvas></div></div>
  {pick}
</section>
{note}'''


def infographic(img, size, name, calls, lean):
    w, h = size
    k = IG_WATCH_H / h
    x0, y0 = (IG_W - w * k) / 2, (IG_H - IG_WATCH_H) / 2
    half = (len(calls) + 1) // 2
    lines = dots = labels = ""
    for i, (col, (px, py), ly, title, text) in enumerate(calls):
        left = i < half
        tx, ty = x0 + px * k, y0 + py * k
        lx, yy = (272, ly * IG_H / 100) if left else (IG_W - 272, ly * IG_H / 100)
        mid = (lx + tx) / 2
        d = 1 if left else -1                                # the arrow points right from the left side, and back
        end = tx - 11 * d
        lines += (f'<path d="M{lx + 5 * d:.1f} {yy:.1f} C{mid:.1f} {yy:.1f} {mid:.1f} {ty:.1f} {end:.1f} {ty:.1f}" stroke="{col}"/>'
                  f'<path d="M{tx:.1f} {ty:.1f} l{-13 * d} -6.5 v13 z" fill="{col}" stroke="#101012" stroke-width="1" stroke-linejoin="round"/>'
                  f'<circle cx="{lx:.1f}" cy="{yy:.1f}" r="4.5" stroke="{col}"/>')
        dots += pin(i + 1, col, px, py, lean[i])
        labels += (f'<li class="{"l" if left else "r"}" style="--y:{ly}%;--c:{col}"><svg class="lp" viewBox="-27 -75 54 77" aria-hidden="true">{pin(i + 1, col)}</svg><b>{T(*title)}</b><span class="d">{T(*text)}</span></li>')
    return (f'<div class="ig"><div class="igwatch" style="--w:{w * k / IG_W * 100:.2f}%"><img src="{img}" width="{w}" height="{h}" alt="{name}"><svg class="pins" viewBox="0 0 {w} {h}" aria-hidden="true">{dots}</svg></div>'
            f'<svg class="lines" viewBox="0 0 {IG_W} {IG_H}" aria-hidden="true" fill="none" stroke-width="2">{lines}</svg><ol>{labels}</ol></div>')


GREEN, YELLOW, TEAL, WHITE, GREY, CYAN = "#35e835", "#ffe23d", "#2fd6a0", "#ffffff", "#b9b9c0", "#3fe6ff"


def face_calls(t2):
    pts = ([(176, 186), (57, 232), (95, 280), (72, 420), (98, 514), (400, 226), (242, 341), (402, 420), (334, 492)] if t2 else
           [(194, 203), (88, 233), (122, 277), (88, 386), (142, 452), (384, 229), (247, 328), (404, 372), (322, 449)])
    ys = [10, 30, 48, 65, 86, 15, 40, 63, 86]
    txt = [
        (GREEN, ("Top row", "윗줄"), ("Battery, weather, the date, or your own text", "배터리, 날씨, 날짜, 또는 나만의 문구")),
        (YELLOW, ("Sun or moon", "해 또는 달"), ("Your hour hand. At night, the moon in its real phase", "시침 역할. 밤에는 실제 위상의 달")),
        (TEAL, ("Four complications", "컴플리케이션 네 칸"), (f"Pick any of {10 if t2 else 9} for each corner", f"모서리마다 {10 if t2 else 9}가지 중 하나를 선택")),
        (CYAN, ("Event arcs", "일정 호"), ("Your calendar events, on the ring's dial", "캘린더 일정을 링의 눈금에 맞춰 표시")),
        (WHITE, ("Seconds comet", "초침 코멧"), ("Glides when you look, then fades away", "볼 때만 움직이고 서서히 사라짐")),
        (WHITE, ("Minute dot", "분 점"), ("Goes round once an hour", "한 시간에 한 바퀴")),
        (GREEN, ("Centre dot", "가운데 점"), ("Turns into a ring if your phone disconnects. AM / PM in 12-hour mode", "휴대폰 연결이 끊기면 고리 모양. 12시간 모드에서는 AM / PM")),
        (GREEN, ("Outer ring", "바깥 링"), ("Battery ring or daylight ring", "배터리 링 또는 일광 링")),
        (GREY, ("Bottom row", "아랫줄"), ("Your next event, the weather, or anything the top row can show", "다음 일정, 날씨, 또는 윗줄에 넣을 수 있는 모든 것")),
    ]
    return [(c, p, y, a, b) for (c, a, b), p, y in zip(txt, pts, ys)]


def dm_calls():
    return [
        (WHITE, (118, 229), 20, ("Big dot-matrix time", "큰 도트 매트릭스 시간"), ("Hours over minutes, in the font all the faces use", "시 아래에 분. 모든 페이스가 쓰는 글꼴의 시작")),
        (GREY, (142, 332), 48, ("Middle dash", "가운데 선"), ("Becomes AM / PM in 12-hour mode", "12시간 모드에서는 AM / PM")),
        (YELLOW, (66, 440), 73, ("Three looks", "세 가지 스타일"), ("Dots, Scanline, or Bold", "점, 스캔라인, 볼드")),
        (GREEN, (286, 154), 17, ("Meter", "게이지"), ("Battery or daylight", "배터리 또는 일광")),
        (WHITE, (404, 262), 42, ("Black or white", "검정 또는 흰색"), ("Set the left and right sides separately", "왼쪽과 오른쪽을 따로 설정")),
        (TEAL, (380, 392), 68, ("2 or 3 complications", "컴플리케이션 2~3칸"), ("You pick what each one shows", "칸마다 보여 줄 정보를 선택")),
    ]


def gw_calls():
    pts = [(194, 197), (63, 239), (99, 440), (195, 552), (398, 217), (252, 350), (426, 420), (318, 501)]
    ys = [15, 36, 61, 84, 15, 40, 63, 86]
    txt = [
        (GREEN, ("Top row", "윗줄"), ("Battery, weather, the date, or one of your watch's complications", "배터리, 날씨, 날짜, 또는 시계의 컴플리케이션")),
        (YELLOW, ("Sun or moon", "해 또는 달"), ("Your hour hand. At night, the moon in its real phase", "시침 역할. 밤에는 실제 위상의 달")),
        (TEAL, ("Four complications", "컴플리케이션 네 칸"), ("Built-in ones, or ones from your watch", "기본 제공 또는 시계의 컴플리케이션")),
        (WHITE, ("Seconds comet", "초침 코멧"), ("Goes round the edge once a minute", "1분에 한 바퀴 가장자리를 돕니다")),
        (WHITE, ("Minute dot", "분 점"), ("Goes round once an hour", "한 시간에 한 바퀴")),
        (GREEN, ("Centre dot", "가운데 점"), ("Shows the battery colour. AM / PM in 12-hour mode", "배터리 색. 12시간 모드에서는 AM / PM")),
        (GREEN, ("Outer ring", "바깥 링"), ("Battery ring or daylight ring", "배터리 링 또는 일광 링")),
        (GREY, ("Bottom row", "아랫줄"), ("The weather in words, or your next event", "날씨 설명 또는 다음 일정")),
    ]
    return [(c, p, y, a, b) for (c, a, b), p, y in zip(txt, pts, ys)]


def face_page(key):
    t2 = key == "t2"
    name = "YC Time 2 Watchface" if t2 else "YC Round 2 Watchface"
    store = STORE_T2 if t2 else STORE_R2
    a = f"assets/{key}/"
    comps = COMPS_T2 if t2 else COMPS_R2
    comp_html = "".join(
        f'<figure class="comp"><img src="{a}comp_{i}.png" alt="" loading="lazy"><figcaption><b>{T(*n)}</b>{T(*d)}</figcaption></figure>'
        for i, (_, n, d) in enumerate(comps))
    cls = "shots" + ("" if t2 else " round")
    curve = "" if t2 else "<p>" + T("Your text follows the edge of the screen: along the top, and along the bottom like a smile. Every letter turns to face the centre, and about 1.75 times as much fits as on a straight line. The battery, weather, and date stay straight.",
                                    "나만의 문구는 화면 가장자리를 따라 휘어집니다. 위쪽은 둥글게, 아래쪽은 웃는 입 모양으로. 글자마다 중심을 향해 기울고, 직선일 때보다 약 1.75배 더 들어갑니다. 배터리, 날씨, 날짜는 그대로 직선입니다.") + "</p>"
    curve_shot = "" if t2 else shot(a + "rows_curve.png", T("Long text, top and bottom", "긴 문구, 위와 아래"))
    intro = (T("Made for the Pebble Time 2 (200 × 228, colour). The round design with its ring, sun and seconds comet following the screen's rounded corners.",
               "Pebble Time 2 (200 × 228, 컬러)용. 링, 해, 초침 코멧이 화면의 둥근 모서리를 따라가도록 원형 디자인을 옮겼습니다.")
             if t2 else
             T("Made for the Pebble Round 2 (260 × 260, colour). The original round design, from the 2018 smartwatch and the Galaxy Watch 4 face.",
               "Pebble Round 2 (260 × 260, 컬러)용. 2018년 스마트워치와 갤럭시 워치 4 페이스에서 이어진 원조 원형 디자인."))
    body = f'''
<section class="ighead">
  <p class="igintro">{intro}</p>
  <div class="igcard">
    {infographic(a + "watch.webp?v=1180", (462, 680) if t2 else (472, 656), name, face_calls(t2), (-25, -70, -90, -100, -140, 90, 90, 90, 135))}
    <p class="links"><a class="btn" href="{store}" target="_blank" rel="noopener">{T("Get it on the Pebble app store ↗", "페블 앱 스토어에서 받기 ↗")}</a> <span class="meta">v{VERSION}</span></p>
  </div>
</section>

<section>
  <h2>{T("Looks", "스타일")}</h2>
  <p>{T("Dot matrix (default) or Rounded. In the dot matrix style the clock digits and the small text can each be Dots, Scanline (default) or Bold. Dark or light background.",
        "도트 매트릭스(기본) 또는 라운드. 도트 매트릭스에서는 시계 숫자와 작은 글씨를 각각 점, 스캔라인(기본), 볼드로 고를 수 있습니다. 어두운 배경 또는 밝은 배경.")}</p>
  <div class="{cls}">
    {shot(a + "hero.png", T("Scanline", "스캔라인"))}
    {shot(a + "look_dots.png", T("Dots", "점"))}
    {shot(a + "look_bold.png", T("Bold", "볼드"))}
    {shot(a + "look_rounded.png", T("Rounded", "라운드"))}
    {shot(a + "look_light.png", T("Light background", "밝은 배경"))}
    {shot(a + "colours.png", T("Your colours", "원하는 색상"))}
  </div>
  <p class="note">{T("Colours: Hour, Minute and each slot can be Auto (white on dark, black on light) or any of the 64 Pebble colours. Icons such as the runner, heart and arrows keep their own colours.",
                     "색상: 시, 분, 각 칸을 자동(어두운 배경엔 흰색, 밝은 배경엔 검정) 또는 페블의 64가지 색 중 하나로. 달리는 사람, 하트, 화살표 같은 아이콘은 고유 색을 유지합니다.")}</p>
</section>

<section>
  <h2>{T("Complications", "컴플리케이션")}</h2>
  <p>{T("Each of the four slots (left and right, upper and lower) can show any of these, or nothing. The same one can go in more than one slot.",
        "네 칸(왼쪽·오른쪽, 위·아래)마다 아래 중 하나를 고르거나 비워 둘 수 있습니다. 같은 것을 여러 칸에 넣어도 됩니다.")}</p>
  <div class="comps">{comp_html}</div>
  {"" if t2 else '<p class="note">' + T("No heart rate on the Round 2 (no sensor): its slot became the second clock.", "Round 2에는 심박 센서가 없어 심박수 대신 세계 시계가 들어갔습니다.") + '</p>'}
</section>

<section>
  <h2>{T("Outer ring: battery or daylight", "바깥 링: 배터리 또는 일광")}</h2>
  <p>{T("<b>Battery</b> (default): the ring fills with the charge. Green down to 70 %, fading to yellow at 30 % and to red at 10 %. The battery icon, % and centre dot use the same colour.",
        "<b>배터리</b>(기본): 충전량만큼 링이 채워집니다. 70 %까지 초록, 30 %에서 노랑, 10 %에서 빨강으로 바뀝니다. 배터리 아이콘, %, 가운데 점도 같은 색입니다.")}</p>
  <p>{T("Turn on <b>Background ring</b> (off by default) and the used part stays as a grey ring, so you can see how much is gone as well as how much is left. It is only for the battery ring.",
        "<b>Background ring</b>(기본 꺼짐)를 켜면 사용한 부분이 회색 링으로 남아, 남은 양과 쓴 양을 함께 볼 수 있습니다. 배터리 링에서만 쓰입니다.")}</p>
  <div class="{cls}">
    {shot(a + "bgring_off.png", T("45 %, background ring off", "45 %, 배경 링 끔"))}
    {shot(a + "bgring_on.png", T("Background ring on", "배경 링 켬"))}
    {shot(a + "bgring_light.png", T("On the light background", "밝은 배경에서"))}
  </div>
  <p>{T("<b>Daylight</b>: the ring becomes the whole day, noon at the top. Golden from sunrise to sunset, cobalt blue at night, pink around sunrise and orange around sunset.",
        "<b>일광</b>: 링이 하루 전체가 되고 정오가 맨 위입니다. 일출부터 일몰까지 금색, 밤은 코발트 블루, 일출 무렵은 분홍색, 일몰 무렵은 주황색.")}</p>
  <p class="keynote ringnote">{T("<b>With the daylight ring, the hour marker (sun or moon) goes round once in 24 hours, not 12.</b> Noon is at the top, 6 PM on the right, midnight at the bottom, and 6 AM on the left. With the battery ring it moves like a normal 12-hour hand. The minute dot and the seconds comet are the same with both.",
        "<b>일광 링에서는 시 표시(해나 달)가 12시간이 아니라 24시간에 한 바퀴 돕니다.</b> 정오가 맨 위, 오후 6시가 오른쪽, 자정이 맨 아래, 오전 6시가 왼쪽입니다. 배터리 링에서는 일반 시침처럼 12시간에 한 바퀴 돕니다. 분 점과 초침 코멧은 두 링에서 똑같이 움직입니다.")}</p>
  <div class="{cls}">
    {shot(a + "daylight_0.png", T("07:31, just after sunrise", "07:31, 일출 직후"))}
    {shot(a + "daylight_1.png", T("13:05, day", "13:05, 낮"))}
    {shot(a + "daylight_2.png", T("22:40, night", "22:40, 밤"))}
  </div>
</section>

<section>
  <h2>{T("Rows above and below the time", "시간 위아래 줄")}</h2>
  <p>{T("Each row shows the battery icon and %, the weather in words, the date (WED 16 DEC or 16 DEC 2026), your next calendar event, your own text, or nothing.",
        "각 줄에 배터리 아이콘과 %, 날씨 설명, 날짜 (WED 16 DEC 또는 16 DEC 2026), 다음 일정, 나만의 문구를 넣거나 비워 둘 수 있습니다.")}</p>
  <p>{T(f"Your text can be static (up to {'13' if t2 else '12'} characters always fit) or scroll (up to 64): it glides once round and stops where it started, when the backlight turns on, on a wrist flick, all the time, or every 1 / 5 / 10 minutes. Korean, Japanese and emoji work too.",
        f"문구는 고정(최대 {'13' if t2 else '12'}자까지 항상 들어감) 또는 흐르게(최대 64자) 할 수 있습니다. 백라이트가 켜질 때, 손목을 흔들 때, 항상, 또는 1 / 5 / 10분마다 한 바퀴 흐른 뒤 처음 자리에 멈춥니다. 한글, 일본어, 이모지도 됩니다.")}</p>
  {curve}
  <div class="{cls}">
    {shot(a + "rows_date.png", T("Date above and below", "위아래에 날짜"))}
    {shot(a + "rows_text.png", T("Your text", "나만의 문구"))}
    {shot(a + "rows_korean.png", T("Korean and emoji", "한글과 이모지"))}
    {curve_shot}
  </div>
</section>

<section id="calendar">
  <h2>{T("Calendar events", "캘린더 일정")}</h2>
  <p>{T("Two options, each with its own setting, so you can use one, both, or neither. Both are off by default.",
        "두 가지 옵션이 따로 있어 하나만, 둘 다, 또는 아무것도 쓰지 않을 수 있습니다. 둘 다 기본은 꺼짐입니다.")}</p>
  <p>{T("<b>Next calendar event</b> goes in the row above or below the time: when it starts and its name, up to 24 hours ahead. Long names scroll like your own text, and Korean names work too.",
        "<b>Next calendar event</b>는 시간 위나 아래 줄에 들어갑니다. 24시간 안에 시작하는 다음 일정의 시작 시각과 이름을 보여 줍니다. 긴 이름은 나만의 문구처럼 흐르고, 한글 이름도 됩니다.")}</p>
  <p>{T("<b>Event arcs</b> draws your events as thin arcs just inside the ring. With the battery ring they show the next 12 hours, like a normal clock. With the daylight ring they show the next 24 hours, with noon at the top.",
        "<b>Event arcs</b>는 일정을 링 바로 안쪽에 얇은 호로 그립니다. 배터리 링에서는 일반 시계처럼 다음 12시간을, 일광 링에서는 정오가 맨 위인 다음 24시간을 보여 줍니다.")}</p>
  <div class="{cls}">
    {shot(a + "events_battery.png", T("Next event below, arcs for 12 hours", "아래에 다음 일정, 12시간 호"))}
    {shot(a + "events_daylight.png", T("Arcs on the daylight ring, 24 hours", "일광 링의 24시간 호"))}
    {shot(a + "events_light.png", T("On the light background", "밝은 배경에서"))}
    {shot(a + "events_korean.png", T("A Korean event name", "한글 일정 이름"))}
  </div>
  <p class="note">{T("Events come from the calendars turned on in the Pebble app (2.0 or later), such as Google Calendar on your phone, and go only to your watch. All-day events are not shown. A new event can take a few minutes to appear. If the row says No calendar, allow Calendar for the face in the Pebble app.",
                     "일정은 페블 앱(2.0 이상)에서 켜 둔 캘린더(예: 휴대폰의 Google 캘린더)에서 가져오며, 시계로만 보냅니다. 종일 일정은 표시하지 않습니다. 새 일정은 나타나는 데 몇 분 걸릴 수 있습니다. 줄에 No calendar라고 나오면 페블 앱에서 이 페이스의 캘린더 권한을 허용하세요.")}</p>
</section>

<section>
  <h2>{T("Seconds comet", "초침 코멧")}</h2>
  <div class="anatomy">
    <img src="{a}comet.webp" alt="" class="screen" loading="lazy">
    <div>
      <p>{T("The seconds run round the edge as a comet with a fading tail. By default it glides for 10 seconds when you flick your wrist or the light comes on, then fades away until you look again. That saves a lot of battery compared with gliding all day.",
            "초는 꼬리가 흐려지는 코멧이 되어 가장자리를 돕니다. 기본 설정에서는 손목을 흔들거나 라이트가 켜질 때 10초 동안 부드럽게 움직이다가 서서히 사라지고, 다시 볼 때 나타납니다. 하루 종일 움직일 때보다 배터리를 훨씬 덜 씁니다.")}</p>
      <ul>
        <li>{T("<b>Always gliding</b> — smooth all day, uses a lot of battery.", "<b>항상 부드럽게</b> — 하루 종일 움직이며, 배터리를 많이 씁니다.")}</li>
        <li>{T("<b>Gliding when lit or flicked</b> — the default.", "<b>라이트가 켜지거나 손목을 흔들 때</b> — 기본 설정.")}</li>
        <li>{T("<b>Moves every second</b> — steps like a ticking hand, uses more battery.", "<b>1초마다</b> — 똑딱이는 초침처럼 움직이며, 배터리를 더 씁니다.")}</li>
        <li>{T("<b>Off</b> — saves the most battery.", "<b>끄기</b> — 배터리를 가장 아낍니다.")}</li>
      </ul>
    </div>
  </div>
</section>

<section>
  <h2>{T("When the time changes", "시간이 바뀔 때")}</h2>
  <p>{T("The big dot-matrix digits can move for half a second when they change: <b>Slide up</b> rolls the old digit out at the top while the new one follows from below, and <b>Dissolve</b> flips the dots one by one. Only the digits that change move. Off by default, because it uses a little more battery.",
        "큰 도트 매트릭스 숫자가 바뀔 때 0.5초 동안 움직이게 할 수 있습니다. <b>Slide up</b>은 옛 숫자가 위로 빠져나가고 새 숫자가 아래에서 따라 올라오며, <b>Dissolve</b>는 점이 하나씩 바뀝니다. 바뀌는 숫자만 움직입니다. 배터리를 조금 더 쓰기 때문에 기본은 꺼짐입니다.")}</p>
  <div class="shots">
    {shot(a + "change_slide.webp", T("Slide up, 9:59 → 10:00", "Slide up, 9:59 → 10:00"))}
    {shot(a + "change_dissolve.webp", T("Dissolve", "Dissolve"))}
  </div>
</section>

<section>
  <h2>{T("Settings", "설정")}</h2>
  <p>{T("Open the face's settings in the Pebble app on your phone.", "휴대폰의 페블 앱에서 페이스 설정을 엽니다.")}</p>
  <ul class="cols">
    <li>{T("Style, clock digits, time change animation, background, outer ring, background ring, event arcs, seconds comet", "스타일, 시계 숫자, 시간 변경 애니메이션, 배경, 바깥 링, 배경 링, 일정 호, 초침 코멧")}</li>
    <li>{T("Four complication slots, their colours, text look, moon text", "컴플리케이션 네 칸과 색상, 글씨 스타일, 달 표시 방식")}</li>
    <li>{T("Top and bottom rows, your texts, when scrolling text moves", "위아래 줄, 나만의 문구, 흐르는 문구의 시점")}</li>
    <li>{T("Hour and minute colours, 12 / 24 hour, leading zero", "시·분 색상, 12 / 24시간, 시 앞의 0")}</li>
    <li>{T("Second clock city and label", "세계 시계 도시와 라벨")}</li>
    <li>{T("Celsius or Fahrenheit", "섭씨 또는 화씨")}</li>
  </ul>
  <p class="note">{T("<b>Permissions:</b> the Pebble app asks for Location and Internet (weather and tide, and the settings page's Korean font), Health (HEALTH_EN), and Calendar (only for the event options). If the weather or steps stop after updating to 1.18.0, allow them on the face's page in the Pebble app.".replace("HEALTH_EN", "steps and heart rate" if t2 else "steps"),
                     "<b>권한:</b> 페블 앱이 위치와 인터넷(날씨와 조석, 설정 화면의 한글 글꼴), 건강(HEALTH_KO), 캘린더(일정 옵션에만 사용) 권한을 묻습니다. 1.18.0으로 업데이트한 뒤 날씨나 걸음 수가 나오지 않으면 페블 앱의 페이스 화면에서 권한을 허용하세요.".replace("HEALTH_KO", "걸음 수와 심박수" if t2 else "걸음 수"))}</p>
  <p class="note">{T("The weather, high / low, sun times and tide come from Open-Meteo (free, no account) using your phone's location. The tide is only fetched while a slot shows it, and is not for navigation.",
                     "날씨, 최고/최저, 일출·일몰, 조석은 휴대폰 위치로 Open-Meteo(무료, 계정 불필요)에서 받아옵니다. 조석은 칸에 표시할 때만 받아오며, 항해용이 아닙니다.")}</p>
</section>
'''
    fname = "time-2.html" if t2 else "round-2.html"
    return page(fname, f"{name} — YC Watchfaces", body, f"{name}: features, complications and settings.", live(key, f"<h1>{name}</h1>", f'<a class="btn" href="{store}" target="_blank" rel="noopener">{T("Get it on the Pebble app store ↗", "페블 앱 스토어에서 받기 ↗")}</a>'))


# ---------------------------------------------------------------------------------------------
# Dot Matrix Face
COMPS_DM = [
    (("Date", "날짜"), ("Month, day and weekday (only the first Date slot shows the weekday).", "월, 일, 요일 (요일은 첫 번째 날짜 칸에만).")),
    (("Steps", "걸음 수"), ("Steps today: 842, 8.4K, 12K …", "오늘 걸음 수: 842, 8.4K, 12K …")),
    (("Heart rate", "심박수"), ("The latest reading from the Time 2's sensor. While shown, the face asks for a reading every 10 minutes.", "Time 2 센서의 최근 측정값. 표시 중에는 10분마다 측정을 요청합니다.")),
    (("Battery", "배터리"), ("Charge left in %.", "남은 배터리 %.")),
    (("Temperature", "기온"), ("Where you are, every 30 minutes.", "현재 위치의 기온, 30분마다.")),
    (("Weather", "날씨"), ("A dot-matrix icon (sun, moon, cloud, fog, rain, snow, storm …) with the temperature.", "도트 매트릭스 아이콘(해, 달, 구름, 안개, 비, 눈, 폭풍 …)과 기온.")),
    (("Sleep", "수면"), ("Hours slept last night.", "지난밤 잔 시간.")),
    (("Sunrise / sunset", "일출 / 일몰"), ("RISE or SET and the time of the next one.", "다음에 올 일출(RISE) 또는 일몰(SET)과 그 시각.")),
    (("Time to sunrise / sunset", "일출·일몰까지"), ("The sun on the horizon with an arrow (up: sunrise next) and the time left: 2:14, or 13H from 10 hours on.", "지평선의 해와 화살표(위: 다음은 일출)와 남은 시간: 2:14, 10시간 이상은 13H.")),
    (("High", "최고"), ("Today's highest temperature.", "오늘의 최고 기온.")),
    (("Low", "최저"), ("Today's lowest temperature.", "오늘의 최저 기온.")),
    (("Moon phase", "달의 위상"), ("Tonight's moon (the dark side as a dotted outline) and % lit. Mirrored south of the equator.", "오늘 밤의 달(어두운 쪽은 점선 테두리)과 밝은 부분 %. 남반구에서는 좌우가 바뀝니다.")),
    (("Tide", "조수"), ("By the sea: the water level in an open box, LOW / MID / HIGH, and an arrow for rising or falling. Inland it shows --.", "바닷가에서: 위가 열린 상자 속 물 높이, LOW / MID / HIGH, 들물·날물 화살표. 내륙에서는 --.")),
    (("Second clock", "세계 시계"), ("A city's 3-letter code, its time and AM / PM.", "도시 3글자 코드, 그 도시의 시각과 AM / PM.")),
]


def dot_matrix():
    dm_comp_html = "".join(
        f'<figure class="comp"><img src="assets/dm/comp_{i}.png" alt="" loading="lazy"><figcaption><b>{T(*n)}</b>{T(*d)}</figcaption></figure>'
        for i, (n, d) in enumerate(COMPS_DM))
    body = f'''
<section class="ighead">
  <p class="igintro">{T("Made for the Pebble Time 2 (200 × 228, colour). The first of the faces, and where the dot-matrix font was made.",
          "Pebble Time 2 (200 × 228, 컬러)용. 첫 번째 페이스이자 도트 매트릭스 글꼴이 시작된 곳입니다.")}</p>
  <div class="igcard">
    {infographic("assets/dm/watch.webp", (462, 680), "Dot Matrix Face", dm_calls(), (-90, -90, -90, 40, 90, 90))}
    <p class="links"><a class="btn" href="{STORE_DM}" target="_blank" rel="noopener">{T("Get it on the Pebble app store ↗", "페블 앱 스토어에서 받기 ↗")}</a> <span class="meta">v1.4.1</span></p>
  </div>
</section>

<section>
  <h2>{T("From layout to watch", "레이아웃에서 시계로")}</h2>
  <div class="origin">
    <figure><img src="assets/dm/layout.png" alt=""><figcaption>{T("The original layout, made in InDesign (200 × 228)", "처음 레이아웃, InDesign으로 제작 (200 × 228)")}</figcaption></figure>
    <figure><img src="assets/dm/default.png" alt=""><figcaption>{T("The face on the watch", "시계에 올린 페이스")}</figcaption></figure>
  </div>
</section>

<section>
  <h2>{T("Looks", "스타일")}</h2>
  <p>{T("Since 1.4.0 the clock digits, the complications and the meter can each be drawn as Dots (default, as designed: a small core with a soft halo), Scanline (each row of dots joins into a line) or Bold (solid blocks), like the YC faces. In Scanline and Bold the meter's two columns become one bar.",
        "1.4.0부터 시계 숫자, 컴플리케이션, 게이지를 각각 점(기본, 원래 디자인: 작은 점과 부드러운 테두리), 스캔라인(한 줄의 점이 선으로 이어짐), 볼드(꽉 찬 블록)로 그릴 수 있습니다. YC 페이스와 같은 방식입니다. 스캔라인과 볼드에서는 게이지의 두 줄이 하나의 막대가 됩니다.")}</p>
  <div class="shots">
    {shot("assets/dm/look_dots.png", T("Dots", "점"))}
    {shot("assets/dm/look_scanline.png", T("Scanline", "스캔라인"))}
    {shot("assets/dm/look_bold.png", T("Bold", "볼드"))}
    {shot("assets/dm/black.png", T("All black, 12-hour", "모두 검정, 12시간"))}
    {shot("assets/dm/white.png", T("All white", "모두 흰색"))}
  </div>
</section>

<section>
  <h2>{T("Complications", "컴플리케이션")}</h2>
  <p>{T("Choose 2 or 3 complications, and for each slot any of these, or nothing. All of them use the same short letters, up to four characters, centred. Empty slots are skipped and the space is shared out evenly.",
        "컴플리케이션을 2개 또는 3개로 고르고, 칸마다 아래 중 하나를 고르거나 비워 둘 수 있습니다. 모두 같은 높이의 짧은 글자(최대 4자)로 가운데 정렬됩니다. 빈칸은 건너뛰고 간격을 고르게 나눕니다.")}</p>
  <div class="comps">{dm_comp_html}</div>
  <p class="note">{T("Times in complications are always 12-hour (7:24, and 1039 without the colon from 10 to 12 o'clock): a 24-hour time from 20:00 on would be wider than the 17-dot column. The main clock still follows your 12 / 24-hour setting.",
                     "컴플리케이션의 시각은 항상 12시간제입니다 (7:24, 10–12시는 콜론 없이 1039). 24시간제로 20:00 이후는 17점 폭의 칸보다 넓어지기 때문입니다. 큰 시계는 12 / 24시간 설정을 그대로 따릅니다.")}</p>
  <div class="shots">
    {shot("assets/dm/comp_sun_daylight.png", T("Sunset · time to sunset · high", "일몰 · 일몰까지 · 최고"))}
    {shot("assets/dm/comp_moon_tide.png", T("Low · moon · tide", "최저 · 달 · 조수"))}
    {shot("assets/dm/comp_city_two.png", T("Two: second clock · heart rate", "두 개: 세계 시계 · 심박수"))}
  </div>
</section>

<section>
  <h2>{T("Meter: battery or daylight", "게이지: 배터리 또는 일광")}</h2>
  <p>{T("<b>Battery</b> (default): green from the bottom for the charge left, red above for what is used.",
        "<b>배터리</b>(기본): 아래부터 초록은 남은 양, 위의 빨강은 쓴 양.")}</p>
  <p>{T("<b>Daylight</b> (1.4.0): the 56 rows become 24 hours, midnight at the top. Yellow from sunrise to sunset, cobalt blue at night, pink around sunrise and orange around sunset, the same colours as the YC faces' daylight ring. The time now is one bright row. Until the phone has sent today's sun times, 06:00 and 18:00 are used.",
        "<b>일광</b>(1.4.0): 56줄이 위가 자정인 24시간이 됩니다. 일출부터 일몰까지 노랑, 밤은 코발트 블루, 일출 무렵은 분홍색, 일몰 무렵은 주황색으로 YC 페이스의 일광 링과 같은 색입니다. 지금 시각은 밝은 한 줄. 휴대폰이 오늘의 일출·일몰을 보내기 전에는 06:00과 18:00을 씁니다.")}</p>
  <div class="shots">
    {shot("assets/dm/default.png", T("Battery, 72 %", "배터리, 72 %"))}
    {shot("assets/dm/meter_15.png", T("Battery, 15 %", "배터리, 15 %"))}
    {shot("assets/dm/meter_day.png", T("Daylight, 10:09", "일광, 10:09"))}
  </div>
</section>

<section>
  <h2>{T("Change animation", "바뀔 때 애니메이션")}</h2>
  <p>{T("Only what changes moves, for about half a second: a time digit, AM / PM, a line of text or an icon. <b>Scroll</b> (default) rolls the old dots up a dot row at a time while the new ones come up from below. <b>Dissolve</b> flips each dot from old to new at its own random moment. Or turn it off.",
        "바뀌는 부분만 약 0.5초 동안 움직입니다: 시간 숫자, AM / PM, 글자 한 줄, 아이콘. <b>스크롤</b>(기본)은 옛 점이 한 줄씩 위로 올라가고 새 점이 아래에서 올라옵니다. <b>디졸브</b>는 점마다 각자 무작위 순간에 바뀝니다. 끌 수도 있습니다.")}</p>
  <div class="shots">
    {shot("assets/dm/anim_scroll.png", T("Scroll, halfway: 10:09 → 10:10", "스크롤, 중간: 10:09 → 10:10"))}
    {shot("assets/dm/anim_dissolve.png", T("Dissolve, halfway", "디졸브, 중간"))}
  </div>
</section>

<section>
  <h2>{T("Settings", "설정")}</h2>
  <p>{T("Open the face's settings in the Pebble app on your phone.", "휴대폰의 페블 앱에서 페이스 설정을 엽니다.")}</p>
  <ul class="cols">
    <li>{T("Number of complications (2 or 3) and what each slot shows", "컴플리케이션 수(2 또는 3)와 각 칸의 내용")}</li>
    <li>{T("Second clock city (28 cities, daylight saving included)", "세계 시계 도시 (28개 도시, 서머타임 포함)")}</li>
    <li>{T("Meter: battery or daylight", "게이지: 배터리 또는 일광")}</li>
    <li>{T("Dots, Scanline or Bold for the clock, complications and meter", "시계, 컴플리케이션, 게이지의 점 / 스캔라인 / 볼드")}</li>
    <li>{T("Left and right panels: black or white", "왼쪽, 오른쪽 패널: 검정 또는 흰색")}</li>
    <li>{T("Change animation: scroll, dissolve or off", "바뀔 때 애니메이션: 스크롤, 디졸브, 끄기")}</li>
    <li>{T("12 / 24 hour, leading zero", "12 / 24시간, 시 앞의 0")}</li>
    <li>{T("Celsius or Fahrenheit", "섭씨 또는 화씨")}</li>
  </ul>
  <p class="note">{T("The weather, high / low, sun times and tide come from Open-Meteo (free, no account) using your phone's location, and are only fetched while a slot (or the daylight meter) shows them. The moon is worked out on the watch. The tide is not for navigation.",
                     "날씨, 최고/최저, 일출·일몰, 조수는 휴대폰 위치로 Open-Meteo(무료, 계정 불필요)에서 받아오며, 칸(또는 일광 게이지)에 표시할 때만 받아옵니다. 달은 시계에서 직접 계산합니다. 조수는 항해용이 아닙니다.")}</p>
</section>

<section>
  <h2>{T("What came next", "그다음")}</h2>
  <p>{T("The same dot font went into the <a href=\"round-2.html\">YC Round 2 Watchface</a> and the <a href=\"time-2.html\">YC Time 2 Watchface</a>, where it gained scanline and bold looks.",
        "같은 도트 글꼴이 <a href=\"round-2.html\">YC Round 2 Watchface</a>와 <a href=\"time-2.html\">YC Time 2 Watchface</a>로 이어졌고, 거기서 스캔라인과 볼드 모양이 더해졌습니다.")}</p>
</section>
'''
    return page("dot-matrix.html", "Dot Matrix Face — YC Watchfaces", body, "Dot Matrix Face: the first YC Pebble watchface, where the dot-matrix font started. Features, complications and settings.", live("dm", "<h1>Dot Matrix Face</h1>", f'<a class="btn" href="{STORE_DM}" target="_blank" rel="noopener">{T("Get it on the Pebble app store ↗", "페블 앱 스토어에서 받기 ↗")}</a>'))


# ---------------------------------------------------------------------------------------------
# How it's made (file name kept so old links still work)
def how():
    items = [
        (T("Where the dot-matrix font came from", "도트 매트릭스 글꼴의 시작"),
         T("The first Pebble face started with a layout drawn in InDesign for the Time 2: big stacked digits made of dots, a red / green battery stripe and space for complications. The digits came from PixelFonts by mcer12, a 3D 21 × 11 bold dot font. Each glyph was turned into a grid of cells in C, so the watch draws every dot itself instead of using a font file, and the dot size, spacing and look are all up to the code. The Dot Matrix Face was built on it first; the same glyph data now runs in all three faces.",
           "첫 페블 페이스는 InDesign으로 그린 Time 2 레이아웃에서 시작했습니다. 점으로 된 큰 세로 숫자, 빨강/초록 배터리 줄, 컴플리케이션 자리. 숫자는 mcer12의 PixelFonts 중 3D 21 × 11 볼드 도트 글꼴에서 가져왔습니다. 글자마다 C 코드 안의 칸 격자로 바꿔서, 시계가 글꼴 파일 대신 점 하나하나를 직접 그리고 점 크기, 간격, 모양을 코드에서 정합니다. 도트 매트릭스 페이스가 이것으로 먼저 만들어졌고, 같은 글자 데이터가 지금 세 페이스 모두에 쓰입니다."),
         "assets/dm/layout.png", "assets/dm/default.png"),
        (T("From one design to two screens", "디자인 하나로 두 개의 화면"),
         T("The Round 2 face is the original round layout. For the Time 2, everything that went round the edge (the ring, the sun and moon, the minute dot and the comet) follows a rounded rectangle instead: a clock angle is turned into the point where a hand at that angle would cross the track, so 3 o'clock is still the middle of the right edge. The screen's corners are rounded a little tighter than the ring.",
           "Round 2 페이스가 원래의 원형 레이아웃입니다. Time 2에서는 테두리를 도는 모든 것(링, 해와 달, 분 점, 코멧)이 둥근 사각형을 따라갑니다. 시계 각도를 그 각도의 바늘이 트랙과 만나는 지점으로 바꾸기 때문에 3시는 여전히 오른쪽 가운데입니다. 화면 모서리는 링보다 조금 더 작게 둥글립니다."),
         "assets/t2/hero.png", "assets/r2/hero.png"),
        (T("Dot-matrix digits in three looks", "세 가지 모양의 도트 매트릭스 숫자"),
         T("Every digit and letter is a grid of cells. The same grid is drawn as small dots with gaps, as scanlines (solid across, a gap between rows, like an old LCD) or as solid blocks, so one font gives three looks and the digits never move. The small text uses 9- and 5-dot pixel fonts.",
           "모든 숫자와 글자는 칸의 격자입니다. 같은 격자를 간격 있는 작은 점, 스캔라인(가로로는 꽉 차고 줄 사이에 틈, 옛 LCD처럼), 꽉 찬 블록으로 그리기 때문에 하나의 글꼴로 세 가지 모양이 나오고 숫자 위치는 변하지 않습니다. 작은 글씨는 9도트, 5도트 픽셀 글꼴입니다."),
         "assets/t2/look_dots.png", "assets/t2/look_bold.png"),
        (T("Korean and emoji on a watch with English-only fonts", "영문 글꼴뿐인 시계에 한글과 이모지"),
         T("The watch fonts only have English letters, numbers and symbols. So when your text has anything else, the settings page (running in the phone's browser) draws it with the Galmuri pixel font into a small one-bit picture, column by column, and the phone sends it to the watch in 192-byte parts. The watch stores it and draws it in the chosen text look, like any other text.",
           "시계 글꼴에는 영문, 숫자, 기호만 있습니다. 그래서 문구에 다른 글자가 있으면 설정 페이지(휴대폰 브라우저에서 실행)가 갈무리 픽셀 글꼴로 작은 1비트 그림을 열 단위로 그리고, 휴대폰이 192바이트씩 나눠 시계로 보냅니다. 시계는 그것을 저장했다가 다른 글씨처럼 선택한 글씨 스타일로 그립니다."),
         "assets/t2/rows_korean.png", "assets/r2/rows_korean.png"),
        (T("The daylight ring", "일광 링"),
         T("Sunrise and sunset come with the weather. The ring is drawn as night all round, the day on top of it, then the 30 minutes either side of sunrise and sunset. Noon sits at the top, so the sun climbs the left side in the morning and comes down the right in the evening. One set of colours works on both the dark and the light background.",
           "일출, 일몰 시각은 날씨와 함께 옵니다. 링 전체를 밤으로 칠하고, 그 위에 낮을, 다시 그 위에 일출·일몰 전후 30분을 그립니다. 정오가 맨 위라서 해는 아침에 왼쪽으로 올라가고 저녁에 오른쪽으로 내려갑니다. 어두운 배경과 밝은 배경 모두 같은 색을 씁니다."),
         "assets/t2/daylight_0.png", "assets/r2/daylight_2.png"),
        (T("Tide without a tide table", "조석표 없이 조석 표시"),
         T("While a slot shows the tide, the phone asks Open-Meteo's marine data for the sea level where you are, hour by hour for about three days, finds the highs and lows (refined between the hours), and sends just their times. The watch does the rest: between a high and a low the water follows half a cosine, the top quarter reads HIGH, the bottom quarter LOW, the rest MID, and the next event tells it whether the water is rising. It keeps working for a day or two without the phone.",
           "칸에 조석이 표시되면 휴대폰이 Open-Meteo 해양 데이터에서 현재 위치의 해수면 높이를 약 3일치 시간별로 받아, 만조와 간조(시간 사이까지 보정)를 찾고 그 시각만 시계로 보냅니다. 나머지는 시계가 계산합니다. 만조와 간조 사이의 물 높이를 코사인 반 주기로 보고, 위 4분의 1은 HIGH, 아래 4분의 1은 LOW, 나머지는 MID, 다음 만조·간조로 들물인지 날물인지 판단합니다. 휴대폰 없이도 하루 이틀은 계속 표시됩니다."),
         "assets/t2/moon_tide.png", "assets/r2/moon_tide.png"),
        (T("Tested before the watch", "시계에 올리기 전에 테스트"),
         T("The drawing code also builds on a normal computer against a stand-in for the Pebble SDK. Every change renders test frames and checks hundreds of things: nothing touches the edge tracks, the time stays centred, the widest dates and values fit, the colours fade the right way, each tide state looks different, the phone code sends the right messages. The settings page is tested in a real browser. Then it goes to the emulator and the watch.",
           "그리는 코드는 페블 SDK 대신 쓰는 모의 환경으로 일반 컴퓨터에서도 빌드됩니다. 바꿀 때마다 테스트 화면을 그리고 수백 가지를 확인합니다. 테두리 트랙을 침범하지 않는지, 시간이 가운데인지, 가장 긴 날짜와 값이 들어가는지, 색이 올바르게 바뀌는지, 조석 상태마다 모양이 다른지, 휴대폰 코드가 올바른 메시지를 보내는지. 설정 페이지는 실제 브라우저에서 테스트합니다. 그다음 에뮬레이터와 실제 시계로 확인합니다."),
         None, None),
        (T("Back to the Galaxy Watch", "다시 갤럭시 워치로"),
         T("Someone with a Galaxy Watch 8 saw the Pebble faces and wanted one. A Pebble face is a C program, but Wear OS doesn't let a face run its own code: it is a layout described in XML, and the watch draws it. So the round design was written again from scratch in that format. The dot-matrix glyphs became small font files, one set for each look, made from the same grid of cells. The seconds comet went back to the edge of the screen, with its length, thickness and fade measured from the 2018 Illustrator file.",
           "갤럭시 워치 8을 쓰는 분이 페블 페이스를 보고 갖고 싶어 했습니다. 페블 페이스는 C 프로그램이지만, Wear OS 페이스는 자체 코드를 실행할 수 없고 XML로 적은 레이아웃을 시계가 그려 줍니다. 그래서 원형 디자인을 그 형식으로 처음부터 다시 작성했습니다. 도트 매트릭스 글자는 같은 칸 격자로 스타일마다 한 벌씩 작은 글꼴 파일로 만들었습니다. 초침 코멧은 다시 화면 맨 가장자리로 돌아갔고, 길이, 두께, 흐려지는 정도는 2018년 Illustrator 파일에서 그대로 쟀습니다."),
         "assets/gw/hero.webp", "assets/gw/mixed.webp"),
        (T("Sunrise without the phone", "휴대폰 없이 일출·일몰"),
         T("On the Pebble, the phone sends the sunrise and sunset times. On Wear OS, a complication can show the next one, but the ring can't use it, and the face isn't told where it is. It does know the date and the time zone, so the daylight ring works the times out on the watch: how far north or south the sun is that day, then how long it stays up at that latitude. The place is a point in the middle of the time zone, or the nearest of 24 cities. Checked against an astronomy library through a whole year, the cities came out within about 5 minutes.",
           "페블에서는 휴대폰이 일출·일몰 시각을 보내 줍니다. Wear OS에서는 컴플리케이션으로 다음 일출이나 일몰을 볼 수는 있지만, 링은 그 값을 쓸 수 없고 페이스는 지금 어디에 있는지도 알 수 없습니다. 대신 날짜와 시간대는 알기 때문에 시계가 직접 계산합니다. 그날 태양이 적도에서 남북으로 얼마나 벗어나 있는지, 그 위도에서 해가 얼마나 오래 떠 있는지를 구합니다. 위치는 시간대의 가운데쯤이거나 24개 도시 중 가까운 곳입니다. 1년 치를 천문 계산 라이브러리와 비교했을 때 도시들의 오차는 약 5분 이내였습니다."),
         "assets/gw/day_0.webp", "assets/gw/day_2.webp"),
    ]
    # Where the design came from: one watch screen that changes shape as you scroll through the stages.
    # (year, screen shape, pictures on the screen, title, text, tools)
    stages = [
        ("2018", "round", ["assets/origin/2018-screen.png", "assets/origin/2018-watch.webp"], T("A school assignment", "학교 과제"),
         T("A round smartwatch for a summer design assignment. Big hours stacked over big minutes, small readouts on both sides. The YC faces still use that layout.",
           "여름 디자인 과제로 만든 원형 스마트워치. 가운데에 큰 시와 분을 위아래로 쌓고, 양옆에 작은 정보를 두었습니다. YC 페이스는 지금도 이 레이아웃을 씁니다."),
         "Fusion 360 · Illustrator"),
        ("2023", "round", ["assets/origin/2023-rounded.webp", "assets/origin/2023-dots.webp"], T("On a real watch", "실제 시계 위로"),
         T("The same screen, rebuilt for a Galaxy Watch 4 in two versions: rounded and dot digits. Those became the two styles of the YC faces.",
           "같은 화면을 갤럭시 워치 4용으로 다시 만들었습니다. 라운드와 도트 숫자, 두 가지 버전이 있었고, 이것이 YC 페이스의 두 가지 스타일이 되었습니다."),
         "WatchFace Studio"),
        ("2026", "square", ["assets/dm/default.png"], T("The first Pebble face", "첫 페블 페이스"),
         T("The Dot Matrix Face, a new layout for the rectangular Time 2: stacked digits, a battery stripe, and complications beside it. The dot-matrix font started here.",
           "사각형 Time 2를 위한 새 레이아웃, 도트 매트릭스 페이스. 위아래로 쌓은 숫자와 배터리 줄, 그 옆의 컴플리케이션. 도트 매트릭스 글꼴이 여기서 시작되었습니다."),
         "InDesign · C"),
        ("2026", "round", ["assets/r2/hero.png"], T("The round layout returns", "돌아온 원형 레이아웃"),
         T("The 2018 layout and the new font come together for the Pebble Round 2.",
           "2018년의 레이아웃과 새 글꼴이 Pebble Round 2에서 만났습니다."),
         "C · JavaScript"),
        ("2026", "rect", ["assets/t2/hero.png"], T("Round design, square screen", "원형 디자인을 사각 화면에"),
         T("On the Time 2, the ring, the sun, and the seconds comet follow the rounded corners instead of a circle.",
           "Time 2에서는 링과 해, 초침 코멧이 원 대신 둥근 모서리를 따라갑니다."),
         "C · JavaScript"),
        ("2026", "round", ["assets/gw/hero.webp"], T("Back to the Galaxy Watch", "다시 갤럭시 워치로"),
         T("Someone with a Galaxy Watch 8 wanted one, so the design went back to where it first ran, written again from scratch.",
           "갤럭시 워치 8을 쓰는 분이 갖고 싶어 해서, 처음 작동했던 시계로 돌아갔습니다. 코드는 처음부터 다시 썼습니다."),
         "Watch Face Format (XML)"),
    ]
    screens = "".join(f'<div class="scr{" on" if n == 0 else ""}">' + "".join(f'<img src="{im}" alt="">' for im in ims) + "</div>"
                      for n, (_, _, ims, _, _, _) in enumerate(stages))
    steps = "".join(f'<li class="stage{" on" if n == 0 else ""}" data-shape="{shape}"><p class="yr">{year}</p><h2>{h}</h2><p>{p}</p><p class="meta">{tools}</p></li>'
                    for n, (year, shape, _, h, p, tools) in enumerate(stages))
    out = [f'<section class="stages"><div class="stagewatch" aria-hidden="true"><div class="dial" data-shape="round"><div class="glass">{screens}</div></div></div>'
           f'<ol>{steps}</ol></section>']
    for i, (h, p, im1, im2) in enumerate(items, 1):
        pics = ""
        if im1:
            pics = f'<div class="pair"><img src="{im1}" alt="" loading="lazy"><img src="{im2}" alt="" loading="lazy"></div>'
        out.append(f'<section class="how"><div class="num">{i:02d}</div><div><h2>{h}</h2><p>{p}</p></div>{pics}</section>')
    # What people asked for on Reddit and by email, retold without names. ver None = not changed.
    asks = [
        ("t2/colours", "1.9.0", T("A different colour for the hour", "시 숫자만 다른 색으로"),
         T("Went further than the hour: the hour, the minute and every complication now each take any of the 64 Pebble colours.",
           "시뿐 아니라 분과 모든 컴플리케이션에 각각 페블의 64가지 색을 지정할 수 있게 했습니다.")),
        ("t2/sun_set", "1.10.0", T("High / low, sun times, and time to sunset", "최고/최저 기온, 일출·일몰 시각, 일몰까지 남은 시간"),
         T("I asked what the sun times were for. The answer was photography: planning around golden hour. All three became complications, including the countdown.",
           "일출·일몰 시각을 어디에 쓰는지 물어봤더니, 사진을 찍을 때 골든 아워를 맞추기 위해서였습니다. 남은 시간까지 세 가지 모두 컴플리케이션으로 넣었습니다.")),
        ("t2/rows_text", "1.11.0", T("The battery is shown twice", "배터리가 두 번 표시된다"),
         T("The ring already showed it, so the icon at the top was wasted space. I asked what should go there instead, and the row became a choice: battery, weather, your own text, or nothing.",
           "링에 이미 나오니 위쪽 배터리 아이콘은 낭비라는 의견이었습니다. 대신 무엇이 있으면 좋을지 묻고, 그 줄을 배터리, 날씨, 나만의 문구, 비움 중에서 고르게 바꿨습니다.")),
        ("t2/daylight_1", "1.13.0", T("Show daylight on the ring, not battery", "링에 배터리 대신 낮 시간을"),
         T("Added as a second ring rather than a replacement, so nobody lost the battery. Noon sits at the top, and sunrise and sunset get their own colours.",
           "배터리 링을 없애지 않고 두 번째 링으로 추가했습니다. 정오가 맨 위이고, 일출과 일몰은 각각 다른 색입니다.")),
        ("t2/moon_tide", "1.13.0", T("The date above the time, a moon phase, a tide", "시간 위의 날짜, 달의 위상, 조석"),
         T("The date comes in two formats, above or below the time. The moon shows its real phase. The tide stays simple on purpose: low, mid or high, and which way it is going.",
           "날짜는 두 가지 형식으로 시간 위나 아래에 넣을 수 있습니다. 달은 실제 위상을 보여줍니다. 조석은 일부러 단순하게, 낮음·중간·높음과 방향만 표시합니다.")),
        ("t2/hero", "1.15.0", T("Battery life dropped", "배터리가 빨리 닳는다"),
         T("One user's battery stats pointed to the heart rate, so it is now read every 10 minutes, not 5. Later I found something bigger: the gliding seconds comet redrew the whole face 10 times a second, all day. Now it glides only while you are looking.",
           "한 사용자의 배터리 통계에서 심박수가 원인으로 보여, 5분 대신 10분마다 재도록 바꿨습니다. 나중에 더 큰 원인을 찾았습니다. 부드럽게 움직이는 초침 코멧이 하루 종일 1초에 10번씩 화면 전체를 다시 그리고 있었습니다. 이제는 보고 있을 때만 움직입니다.")),
        ("t2/look_bold", "1.14.0", T("Make every complication the same size", "컴플리케이션 크기를 모두 같게"),
         T("At first I said no: they already share the same box. Looking again, I found the real problem. The numbers inside sat at slightly different heights, 3 px off on the Time 2 and up to 6 px on the Round 2. Now they line up.",
           "처음에는 이미 모두 같은 크기의 칸 안에 있다고 보고 바꾸지 않았습니다. 다시 살펴보니 진짜 문제가 있었습니다. 칸 안의 숫자 높이가 Time 2에서는 3 px, Round 2에서는 최대 6 px씩 어긋나 있었습니다. 이제 나란히 맞습니다.")),
        ("r2/hero", None, T("The phone's battery on the watch", "시계에 휴대폰 배터리 표시"),
         T("The watch can't read it by itself, and I wasn't sure it would work reliably, so I left it out.",
           "시계가 직접 읽을 수 없고, 안정적으로 작동할지 확신할 수 없어 넣지 않았습니다.")),
    ]
    ask_html = "".join(
        f'<article class="ask"><img src="assets/{im}.png" alt="" loading="lazy"><div><h3>{q}</h3><p>{a}</p>'
        + (f'<p class="tagv">{T("Added in", "추가된 버전")} {ver}</p>' if ver and ver not in ("1.14.0", "1.15.0") else
           f'<p class="tagv">{T("Changed in", "변경된 버전")} {ver}</p>' if ver else
           f'<p class="tagv no">{T("Not changed", "바꾸지 않음")}</p>') + '</div></article>'
        for im, ver, q, a in asks)
    body = f'''
<section class="hero small">
  <h1>{T("How it's made", "제작 과정")}</h1>
  <p class="lead">{T("Where the faces came from, and how the problems along the way were solved.", "페이스의 시작과, 만들면서 만난 몇 가지 문제, 그리고 그 해결 방법.")}</p>
</section>
{"".join(out)}
<section id="asked" class="asked">
  <h2>{T("Asked for, and built", "요청과 결정")}</h2>
  <p class="lead">{T("What people asked for on Reddit and by email, and what I did about it. One of them I decided against.", "레딧과 이메일로 받은 요청과 그에 대한 결정. 한 가지는 하지 않기로 했습니다.")}</p>
  <div class="asks">{ask_html}</div>
</section>
'''
    return page("how-it-works.html", "How it's made — YC Watchfaces", body, "How the YC watchfaces for Pebble and Galaxy Watch are made.")


# ---------------------------------------------------------------------------------------------
# Galaxy Watch (Wear OS): download, install guide, customizing
def galaxy_watch():
    a = "assets/gw/"
    # {braces} mark the parts people replace with what their own watch shows
    mine = lambda c: esc(c).replace("{", '<mark class="mine">').replace("}", "</mark>")
    cmd = lambda c: f'<pre class="cmd"><code>{mine(c)}</code></pre>'
    m = lambda c: f'<mark class="mine">{c}</mark>'
    steps = [
        (T("Get the watch ready", "시계 준비하기"),
         "<p>" + T("On the watch, open <b>Settings → About watch → Software information</b> and tap <b>Software version</b> until it says developer mode is on. Then open <b>Settings → Developer options</b> and turn on <b>ADB debugging</b> and <b>Wireless debugging</b>. Connect the watch to the same Wi-Fi as your computer. If it keeps dropping Wi-Fi, turn off Bluetooth on the watch while you install.",
                   "시계에서 <b>설정 → 워치 정보 → 소프트웨어 정보</b>로 들어가 개발자 모드가 켜졌다는 안내가 나올 때까지 <b>소프트웨어 버전</b>을 여러 번 누르세요. 그다음 <b>설정 → 개발자 옵션</b>에서 <b>ADB 디버깅</b>과 <b>무선 디버깅</b>을 켜세요. 시계를 컴퓨터와 같은 Wi-Fi에 연결하세요. Wi-Fi가 자꾸 끊기면 설치하는 동안 시계의 블루투스를 꺼 두세요.") + "</p>"),
        (T("Get the computer ready", "컴퓨터 준비하기"),
         "<p>" + T(f'Download <a href="https://developer.android.com/tools/releases/platform-tools" target="_blank" rel="noopener">SDK Platform-Tools ↗</a> from Google and unzip it. Download the <a href="{GW_APK}" download>YC Round Watch Face APK</a> and move it into the same <b>platform-tools</b> folder, next to <b>adb</b>. <b>Do not unzip or open the APK</b>, even if your computer shows it as a zip file. Open a terminal in that folder: on Windows, right-click inside the folder and choose <b>Open in Terminal</b>.',
                   f'구글의 <a href="https://developer.android.com/tools/releases/platform-tools" target="_blank" rel="noopener">SDK Platform-Tools ↗</a>를 받아 압축을 푸세요. <a href="{GW_APK}" download>YC Round Watch Face APK</a>를 받아 같은 <b>platform-tools</b> 폴더로 옮기세요. 압축 파일처럼 보여도 <b>APK는 압축을 풀거나 열지 마세요.</b> 그 폴더에서 터미널을 여세요. Windows에서는 폴더 안을 마우스 오른쪽 버튼으로 누르고 <b>터미널에서 열기</b>를 고르면 됩니다.') + "</p>"),
        (T("Pair", "페어링하기"),
         "<p>" + T("On the watch, open <b>Wireless debugging → Pair new device</b>. It shows a <b>6-digit code</b> and an <b>IP address and port</b>. Keep that screen open, and type this with the IP address and port from your watch:",
                   "시계에서 <b>무선 디버깅 → 새 기기 등록</b>을 여세요. <b>6자리 코드</b>와 <b>IP 주소 및 포트</b>가 나옵니다. 그 화면을 켜 둔 채로, 시계에 나온 IP 주소와 포트를 넣어 입력하세요.") + "</p>" + cmd("./adb pair {192.168.0.10:37123}")
         + "<p>" + T("It then asks for the code. Type the 6 digits from the same screen:", "그러면 코드를 물어봅니다. 같은 화면에 있는 6자리 숫자를 입력하세요.") + "</p>" + cmd("Enter pairing code: {482913}")),
        (T("Connect", "연결하기"),
         "<p>" + T("On the watch, go back one screen to <b>Wireless debugging</b>. It shows an IP address and port here too, but the <b>number after the colon is different</b> from step 3. Use this new one:",
                   "시계에서 한 화면 뒤로 가서 <b>무선 디버깅</b> 첫 화면을 보세요. 여기에도 IP 주소와 포트가 있지만 <b>콜론(:) 뒤의 숫자가 3단계와 다릅니다.</b> 이번에는 이 숫자를 쓰세요.") + "</p>" + cmd("./adb connect {192.168.0.10:41567}")),
        (T("Install", "설치하기"),
         "<p>" + T("Use the <b>same address as in step 4</b>. It tells the computer which device to install on:", "<b>4단계와 같은 주소</b>를 넣으세요. 어느 기기에 설치할지 알려 주는 부분입니다.") + "</p>" + cmd(f"./adb -s {{192.168.0.10:41567}} install yc-round-watchface-{GW_VERSION}.apk")
         + "<p>" + T("When it says <b>Success</b>, the face is installed.", "<b>Success</b>가 나오면 설치된 것입니다.") + "</p>"
         + '<p class="note">' + T("If it says <b>more than one device/emulator</b>, the address after <b>-s</b> is missing. If it says <b>No such file or directory</b>, the APK isn't in the platform-tools folder: move it there, next to adb, and check that its name matches.", "<b>more than one device/emulator</b>라고 나오면 <b>-s</b>와 그 뒤의 주소가 빠진 것입니다. <b>No such file or directory</b>라고 나오면 APK가 platform-tools 폴더에 없는 것입니다. adb가 있는 그 폴더로 옮기고 파일 이름이 같은지 확인하세요.") + "</p>"),
        (T("Put it on", "적용하기"),
         "<p>" + T("Long-press the current watch face, swipe to the end, and add <b>YC Round Watchface</b>. Then turn <b>ADB debugging</b> and <b>Wireless debugging</b> back off.",
                   "지금 쓰는 워치페이스를 길게 누르고 끝까지 넘겨 <b>YC Round Watchface</b>를 추가하세요. 그다음 <b>ADB 디버깅</b>과 <b>무선 디버깅</b>을 다시 끄세요.") + "</p>"),
    ]
    from urllib.parse import quote
    mail = lambda sub, text: esc(f"mailto:yc62794@gmail.com?subject={quote(sub)}&body={quote(text)}")
    mail_en = mail(f"Galaxy Watch face {GW_VERSION} feedback", "Watch model:\r\nWear OS / One UI Watch version:\r\n\r\nWhat I noticed:\r\n\r\n(Please attach a photo if you can.)")
    mail_ko = mail(f"갤럭시 워치페이스 {GW_VERSION} 의견", "시계 모델:\r\nWear OS / One UI Watch 버전:\r\n\r\n의견:\r\n\r\n(가능하면 사진을 첨부해 주세요.)")
    step_html = "".join(f'<li><h3>{h}</h3>{b}</li>' for h, b in steps)
    comps = [("heart", ("Heart rate", "심박수"), ("The latest reading from the watch's sensor.", "시계 센서의 최근 측정값.")),
             ("steps", ("Steps", "걸음 수"), ("Steps today: 842, 3457, 12K …", "오늘 걸음 수: 842, 3457, 12K …")),
             ("weather", ("Weather", "날씨"), ("Icon and temperature, from the watch's own weather.", "시계의 날씨 정보로 보여 주는 아이콘과 기온.")),
             ("date", ("Date", "날짜"), ("Month, a calendar with the day, weekday.", "월, 날짜가 적힌 달력, 요일.")),
             ("watch", ("From your watch", "시계의 컴플리케이션"), ("World clock, sunrise / sunset, battery, and anything else your watch and its apps offer, in the face's font.", "세계 시계, 일출·일몰, 배터리 등 시계와 앱이 제공하는 것을 이 페이스의 글꼴로."))]
    comp_html = "".join(f'<figure class="comp"><img src="{a}comp_{i}.png" alt="" loading="lazy"><figcaption><b>{T(*n)}</b>{T(*d)}</figcaption></figure>' for i, n, d in comps)
    body = f'''
<section class="ighead">
  <p class="igintro">{T("My 2023 Galaxy Watch 4 face, reborn. That design moved to the Pebble Round 2 and grew there, and now it is back on the Galaxy Watch with most of what it gained.",
          "2023년에 만든 갤럭시 워치 4 페이스가 새롭게 태어났습니다. 그 디자인이 Pebble Round 2로 옮겨가 발전했고, 이제 그동안 더해진 기능 대부분과 함께 갤럭시 워치로 돌아왔습니다.")}</p>
  <div class="igcard">
    {infographic(a + "watch.webp", (500, 700), "YC Round Watchface", gw_calls(), (-40, -90, -90, -135, 90, 90, 90, 135))}
    <p class="links"><a class="btn" href="{GW_APK}" download>{T("Download APK (3.4 MB)", "APK 받기 (3.4 MB)")}</a><a class="btn ghost" href="#install">{T("How to install", "설치 방법")}</a></p>
    <p class="meta igmeta">{T("Galaxy Watch 4 and later", "갤럭시 워치 4 이상")} · v{GW_VERSION} · {T("Tested on Galaxy Watch 8", "갤럭시 워치 8에서 테스트 완료")}</p>
  </div>
</section>

<section class="showsec">
  <div class="showcard">
  <video class="showcase gwvideo" src="{a}showcase.mp4?v=1182" poster="{a}showcase-poster.jpg?v=1182" width="1200" height="720" autoplay muted loop playsinline aria-label="YC Round Watchface: 24 hours in 60 seconds"></video>
  <p class="note gwcap">{T("24 hours in 60 seconds: the default look on the left, and one with its own settings on the right.", "60초로 보는 24시간. 왼쪽은 기본 스타일, 오른쪽은 설정을 바꾼 모습입니다.")}</p>
  </div>
</section>

<section>
  <p class="testnote">{T("<b>Tested and working on a real Galaxy Watch 8.</b> Other models have not been tried yet. Apart from the photos and screenshots near the end, the pictures on this page were drawn on a computer, so some things may look a little different. It is not on Google Play; you install it from a computer.",
                         "<b>실제 갤럭시 워치 8에서 테스트했고 잘 작동합니다.</b> 다른 모델은 아직 확인하지 못했습니다. 아래쪽의 실제 사진과 스크린샷을 뺀 나머지 그림은 컴퓨터로 그린 것이라 실제와 조금 다르게 보일 수 있습니다. 구글 플레이에는 없으며 컴퓨터로 설치해야 합니다.")}</p>
  <p>{T("<b>Made for the Galaxy Watch 4 and later</b>, including the Classic, Pro, FE, and Ultra models. The watch needs the One UI 8 Watch (Wear OS 6) update or newer; check in Settings → About watch → Software information. The Galaxy Watch 3 and older can't use it. It should also work on other round watches with Wear OS 6 or newer, but it has only been tested on a Galaxy Watch 8.",
        "<b>갤럭시 워치 4 이상용입니다.</b> 클래식, 프로, FE, 울트라 모델도 됩니다. One UI 8 Watch (Wear OS 6) 이상으로 업데이트되어 있어야 하며, 시계의 설정 → 워치 정보 → 소프트웨어 정보에서 확인할 수 있습니다. 갤럭시 워치 3 이하에서는 쓸 수 없습니다. Wear OS 6 이상인 다른 원형 시계에서도 작동할 것으로 보이지만, 지금까지는 갤럭시 워치 8에서만 테스트했습니다.")}</p>
</section>

<section>
  <h2>{T("Looks", "스타일")}</h2>
  <p>{T("Scanline (default), Dots, Bold, or Rounded, on a dark or light background.", "스캔라인(기본), 점, 볼드, 라운드. 어두운 배경 또는 밝은 배경.")}</p>
  <div class="shots">
    {shot(a + "hero.webp", T("Scanline", "스캔라인"))}
    {shot(a + "dots.webp", T("Dots", "점"))}
    {shot(a + "bold.webp", T("Bold", "볼드"))}
    {shot(a + "round.webp", T("Rounded", "라운드"))}
    {shot(a + "light.webp", T("Light background", "밝은 배경"))}
    {shot(a + "amber.webp", T("Coloured clock", "색을 넣은 시계"))}
  </div>
  <p class="note">{T("Clock colours: white, green, amber, cyan, pink, or red on dark; black, blue, or red on light.", "시계 색상: 어두운 배경은 흰색, 초록, 주황, 하늘색, 분홍, 빨강. 밝은 배경은 검정, 파랑, 빨강.")}</p>
</section>

<section>
  <h2>{T("Complications", "컴플리케이션")}</h2>
  <p>{T("Each of the four slots (left and right, upper and lower) can show one of the built-in complications, one from your watch, or nothing. The same one can go in more than one slot.",
        "네 칸(왼쪽·오른쪽, 위·아래)마다 기본 컴플리케이션이나 시계의 컴플리케이션을 고르거나 비워 둘 수 있습니다. 같은 것을 여러 칸에 넣어도 됩니다.")}</p>
  <div class="comps">{comp_html}</div>
  <p class="note gwnote">{T("One from your watch covers the built-in one in that slot. Set it back to empty to see the built-in one again.", "시계의 컴플리케이션을 고르면 그 칸의 기본 컴플리케이션을 덮습니다. 다시 비우면 기본 컴플리케이션이 나옵니다.")}</p>
</section>

<section>
  <h2>{T("Outer ring: battery or daylight", "바깥 링: 배터리 또는 일광")}</h2>
  <p>{T("<b>Battery</b> (default): the ring fills with the charge. Green down to 70 %, fading to yellow at 30 % and to red at 10 %. The battery icon, % and centre dot use the same colour.",
        "<b>배터리</b>(기본): 충전량만큼 링이 채워집니다. 70 %까지 초록, 30 %에서 노랑, 10 %에서 빨강으로 바뀝니다. 배터리 아이콘, %, 가운데 점도 같은 색입니다.")}</p>
  <p>{T("<b>Daylight</b>: the ring becomes the whole day, noon at the top. Golden from sunrise to sunset, cobalt blue at night, pink around sunrise and orange around sunset.",
        "<b>일광</b>: 링이 하루 전체가 되고 정오가 맨 위입니다. 일출부터 일몰까지 금색, 밤은 코발트 블루, 일출 무렵은 분홍색, 일몰 무렵은 주황색.")}</p>
  <p class="keynote ringnote">{T("<b>With the daylight ring, the hour marker (sun or moon) goes round once in 24 hours, not 12.</b> Noon is at the top, 6 PM on the right, midnight at the bottom, and 6 AM on the left. With the battery ring it moves like a normal 12-hour hand. The minute dot and the seconds comet are the same with both.",
        "<b>일광 링에서는 시 표시(해나 달)가 12시간이 아니라 24시간에 한 바퀴 돕니다.</b> 정오가 맨 위, 오후 6시가 오른쪽, 자정이 맨 아래, 오전 6시가 왼쪽입니다. 배터리 링에서는 일반 시침처럼 12시간에 한 바퀴 돕니다. 분 점과 초침 코멧은 두 링에서 똑같이 움직입니다.")}</p>
  <div class="shots">
    {shot(a + "day_0.webp", T("07:45, sunrise", "07:45, 일출"))}
    {shot(a + "day_1.webp", T("13:05, day", "13:05, 낮"))}
    {shot(a + "day_2.webp", T("22:40, night", "22:40, 밤"))}
  </div>
  <p class="note">{T("The watch works out sunrise and sunset itself, from the date and a place. Auto uses the middle of your time zone, so it can be off by a few minutes in Korea and by more in large time zones. Pick the nearest of 24 cities for better times.",
                     "일출·일몰은 날짜와 위치로 시계가 직접 계산합니다. 자동은 시간대의 가운데쯤을 기준으로 하므로 한국에서는 몇 분, 넓은 시간대에서는 그보다 더 차이 날 수 있습니다. 24개 도시 중 가까운 곳을 고르면 더 정확합니다.")}</p>
  <p>{T("Turn on <b>Background ring</b> (off by default) and the used part of the battery ring stays as a grey ring, so you can see how much is gone as well as how much is left. It is only for the battery ring, and it is hidden on the always-on display.",
        "<b>배경 링</b>(기본 꺼짐)을 켜면 배터리 링에서 사용한 부분이 회색 링으로 남아, 남은 양과 쓴 양을 함께 볼 수 있습니다. 배터리 링에서만 쓰이고, 항상 켜짐 화면에는 나오지 않습니다.")}</p>
  <div class="shots">
    {shot(a + "bgring_off.webp", T("45 %, background ring off", "45 %, 배경 링 끔"))}
    {shot(a + "bgring_on.webp", T("Background ring on", "배경 링 켬"))}
    {shot(a + "bgring_light.webp", T("On the light background", "밝은 배경에서"))}
  </div>
</section>

<section>
  <h2>{T("Rows above and below the time", "시간 위아래 줄")}</h2>
  <p>{T("Each row shows the battery icon and %, the weather in words, the date (WED 23 DEC), or nothing. Each is also a complication slot, so it can show your next calendar event or anything else your watch offers. That text follows the edge of the screen.",
        "각 줄에 배터리 아이콘과 %, 날씨 설명, 날짜 (WED 23 DEC)를 넣거나 비워 둘 수 있습니다. 컴플리케이션 칸이기도 해서 다음 일정 등 시계가 제공하는 것도 넣을 수 있습니다. 이 글자는 화면 가장자리를 따라 휘어집니다.")}</p>
  <div class="shots">
    {shot(a + "row_event.webp", T("Next calendar event", "다음 일정"))}
    {shot(a + "row_date.webp", T("Date above, battery below", "위에 날짜, 아래에 배터리"))}
    {shot(a + "row_blank.webp", T("Both blank", "둘 다 비움"))}
    {shot(a + "mixed.webp", T("A bit of everything", "이것저것 바꾼 모습"))}
  </div>
</section>

<section>
  <h2>{T("Seconds comet", "초침 코멧")}</h2>
  <div class="anatomy">
    <img src="{a}comet.webp" alt="" class="screen" loading="lazy">
    <div>
      <p>{T("The seconds run round the very edge as a comet with a fading tail, the way it was drawn in 2018. It is made of dots in the Scanline and Dots looks, and is a smooth gradient in Bold and Rounded. Or pick one of the two for every look. (Sped up here.)",
            "초는 2018년 디자인 그대로 꼬리가 흐려지는 코멧이 되어 맨 가장자리를 돕니다. 스캔라인과 점 스타일에서는 도트로, 볼드와 라운드에서는 매끄러운 그라데이션으로 나옵니다. 둘 중 하나로 고정할 수도 있습니다. (여기서는 빠르게 재생됩니다.)")}</p>
      <ul>
        <li>{T("<b>Gliding</b> — the default.", "<b>부드럽게</b> — 기본 설정.")}</li>
        <li>{T("<b>Every second</b> — steps like a ticking hand.", "<b>1초마다</b> — 똑딱이는 초침처럼 움직입니다.")}</li>
        <li>{T("<b>Off</b>", "<b>끄기</b>")}</li>
      </ul>
    </div>
  </div>
</section>

<section>
  <h2>{T("When the time changes", "시간이 바뀔 때")}</h2>
  <p>{T("The big digits can move for half a second when they change: <b>Slide up</b> rolls the old digit out at the top while the new one follows from below, and <b>Dissolve</b> flips the dots one by one. Only the digits that change move. Off by default, and for the Scanline, Dots, and Bold looks. It is new in 0.1.18 and has not been checked on a real watch yet.",
        "큰 숫자가 바뀔 때 0.5초 동안 움직이게 할 수 있습니다. <b>위로 밀기</b>는 옛 숫자가 위로 빠져나가고 새 숫자가 아래에서 따라 올라오며, <b>점으로 바뀌기</b>는 점이 하나씩 바뀝니다. 바뀌는 숫자만 움직입니다. 기본은 꺼짐이고, 스캔라인, 도트, 볼드 스타일에서 작동합니다. 0.1.18에 새로 넣은 기능이라 실제 시계에서는 아직 확인하지 못했습니다.")}</p>
  <div class="shots">
    {shot(a + "change_slide.webp", T("Slide up, 9:59 → 10:00", "위로 밀기, 9:59 → 10:00"))}
    {shot(a + "change_dissolve.webp", T("Dissolve", "점으로 바뀌기"))}
  </div>
</section>

<section>
  <h2>{T("Always-on display", "항상 켜짐 화면")}</h2>
  <p>{T("The big time, the ring, and a dot for the hour, dimmed on black to save battery. With the daylight ring, the dot follows the 24-hour dial too.", "큰 시간, 링, 시를 나타내는 점만 검은 배경에 어둡게 보여 배터리를 아낍니다. 일광 링에서는 이 점도 24시간 다이얼을 따라 움직입니다.")}</p>
  <p class="note">{T("If your watch keeps showing the full face when it dims, please tell me the watch model and its software version.", "화면이 어두워져도 전체 화면이 그대로 나오면 시계 모델과 소프트웨어 버전을 알려 주세요.")}</p>
  <div class="shots">
    {shot(a + "ambient.webp", T("Battery ring", "배터리 링"))}
    {shot(a + "aod_day.webp", T("Daylight ring", "일광 링"))}
    {shot(a + "aod_round.webp", T("Rounded", "라운드"))}
  </div>
</section>

<section>
  <h2>{T("Settings", "설정")}</h2>
  <p>{T("Long-press the watch face and tap <b>Customize</b>, then swipe sideways to move between the settings. Or use the Galaxy Wearable app on your phone: the built-in information is under <b>Style</b>, and the complications from your watch have their own tab.", "워치페이스를 길게 누르고 <b>꾸미기</b>를 누른 다음, 옆으로 넘기며 설정을 고르세요. 휴대폰의 Galaxy Wearable 앱에서도 바꿀 수 있습니다. 기본 정보는 <b>스타일</b> 탭에, 시계의 컴플리케이션은 <b>컴플리케이션</b> 탭에 있습니다.")}</p>
  <ul class="cols">
    <li>{T("Look, theme and clock color", "스타일, 테마 및 시계 색상")}</li>
    <li>{T("Seconds comet and its style", "초 표시와 코멧 모양")}</li>
    <li>{T("Time change animation", "시간이 바뀔 때 애니메이션")}</li>
    <li>{T("Ring, background ring, and the city for sunrise and sunset", "바깥 링, 배경 링, 일출·일몰 도시")}</li>
    <li>{T("Built-in complication for each of the four slots", "네 칸 각각의 기본 컴플리케이션")}</li>
    <li>{T("Built-in information for the top and bottom rows", "위아래 줄의 기본 정보")}</li>
    <li>{T("Complications from your watch, for all six places", "여섯 자리 모두에 넣을 수 있는 시계의 컴플리케이션")}</li>
  </ul>
</section>

<section id="install">
  <h2>{T("Install", "설치 방법")}</h2>
  <p>{T("You need a Windows, Mac, or Linux computer. An APK for a watch can't be installed by tapping it on the phone. ",
        "Windows, Mac, 또는 Linux 컴퓨터가 필요합니다. 시계용 APK는 휴대폰에서 눌러서 설치할 수 없습니다. ")}</p>
  <p class="keynote">{T(f"<b>Numbers in {m('blue')} are only examples.</b> Replace them with the numbers your own watch shows. Type everything in white exactly as it is.",
        f"<b>{m('파란색')} 숫자는 예시입니다.</b> 내 시계에 나오는 숫자로 바꿔 입력하세요. 흰색 부분은 그대로 입력하면 됩니다.")}</p>
  <ol class="steps">{step_html}</ol>
  <p class="note">{T("To update later, download the new APK and repeat steps 1 to 5. Your watch may not need pairing again.",
                     "나중에 업데이트할 때는 새 APK를 받아 1~5단계를 다시 하세요. 페어링은 다시 하지 않아도 될 수 있습니다.")}</p>
</section>

<section>
  <h2>{T("Screenshots from a real watch", "실제 시계 스크린샷")}</h2>
  <p>{T("Taken on a Galaxy Watch 8. The orange dot on the left belongs to the watch, not the face.", "갤럭시 워치 8에서 찍은 화면입니다. 왼쪽 주황색 점은 워치페이스가 아니라 시계가 표시하는 것입니다.")}</p>
  <div class="shots">
    {shot(a + "shot_scan.webp", T("Scanline", "스캔라인"))}
    {shot(a + "shot_dots.webp", T("Dots", "도트"))}
    {shot(a + "shot_light.webp", T("Light background, red clock", "밝은 배경, 빨간 시계"))}
    {shot(a + "shot_bgring.webp", T("Battery ring with background ring, at midnight", "배경 링을 켠 배터리 링, 자정"))}
  </div>
</section>
<section>
  <h2>{T("Found by testing", "테스트로 찾은 문제")}</h2>
  <div class="testing">
    {shot(a + "real_day.webp", T("0.1.7 with a bug: red battery at 74%", "0.1.7의 버그: 74%인데 빨간 배터리"))}
    <div>
  <p>{T("Some problems only show up on a real watch. In this photo the battery is red and empty at 74%, when it should be green. I check each report and work on it for the next version.", "실제 시계에서만 보이는 문제가 있습니다. 이 사진에서는 배터리가 74%인데 초록색이 아니라 빨갛고 비어 있습니다. 알려 주신 문제는 하나씩 확인해서 다음 버전에 반영합니다.")}</p>
  <ul>
    <li><b>{T("Red battery at 74%", "74%인데 빨간 배터리")}</b>: {T("fixed in 0.1.8.", "0.1.8에서 고쳤습니다.")}</li>
    <li><b>{T("Always-on display showing the full face", "항상 켜짐 화면에 전체 화면이 나옴")}</b>: {T("now switches to the simple screen on the watch that had the problem.", "문제가 있던 시계에서 이제 간단한 화면으로 바뀝니다.")}</li>
    <li><b>{T("Complications that wouldn't open on the watch", "시계에서 열리지 않던 컴플리케이션")}</b>: {T("fixed in 0.1.11. The option pictures were too big for the watch.", "0.1.11에서 고쳤습니다. 설정 항목의 그림이 시계가 허용하는 크기보다 컸습니다.")}</li>
    <li><b>{T("Korean text cut off in complications", "컴플리케이션에서 잘리던 한글")}</b>: {T("fixed in 0.1.16. The watch was using its own font, too big for the space.", "0.1.16에서 고쳤습니다. 시계 기본 글꼴이 자리에 비해 너무 크게 나왔습니다.")}</li>
    <li><b>{T("Empty circles in the phone app", "휴대폰 앱의 빈 원")}</b>: {T("fixed in 0.1.7. Every option has a picture.", "0.1.7에서 고쳤습니다. 모든 항목에 그림이 나옵니다.")}</li>
  </ul>
    </div>
  </div>
</section>
<section>
  <h2>{T("Have another model? Please check", "다른 모델에서 쓰신다면 봐 주세요")}</h2>
  <div class="testing">
    {shot(a + "real_scan.webp", T("Running on a real Galaxy Watch 8", "실제 갤럭시 워치 8에서 실행 중"))}
    <div>
  <ul>
    <li>{T("Do heart rate, steps, and weather show real numbers?", "심박수, 걸음 수, 날씨에 실제 값이 나오나요?")}</li>
    <li>{T("Do the setting options show pictures, not empty circles?", "설정 항목이 빈 원이 아니라 그림으로 보이나요?")}</li>
    <li>{T("Is all the text centred, with nothing cut off or overlapping?", "글자가 모두 가운데에 있고, 잘리거나 겹치는 곳은 없나요?")}</li>
    <li>{T("Do all four looks and the light theme work?", "네 가지 스타일과 밝은 테마가 모두 되나요?")}</li>
    <li>{T("With the ring set to Daylight, do sunrise and sunset look right for where you are?", "바깥 링을 일광으로 바꾸면 지금 있는 곳의 일출·일몰과 맞나요?")}</li>
    <li>{T("Can you change a complication, and set it back to empty? Does the bottom row show your next calendar event when you pick it?", "컴플리케이션을 바꾸고 다시 비울 수 있나요? 아래쪽 줄에 다음 일정을 고르면 제대로 나오나요?")}</li>
    <li>{T("Does the always-on screen show just the dimmed time, ring, and hour dot?", "항상 켜짐 화면에 어두운 시간, 링, 시 점만 나오나요?")}</li>
  </ul>
  <p>{T("Email me what you find, good or bad. A photo of the watch and its model name help the most.", "좋은 점이든 문제점이든 이메일로 알려 주세요. 시계 사진과 모델명을 함께 보내 주시면 가장 도움이 됩니다.")}</p>
  <p class="links"><a class="btn en" href="{mail_en}">Send feedback by email</a><a class="btn ko" lang="ko" href="{mail_ko}">이메일로 의견 보내기</a></p>
  <p class="note">yc62794@gmail.com</p>
    </div>
  </div>
</section>
'''
    return page("galaxy-watch.html", "Galaxy Watch — YC Watchfaces", body, "YC Round Watchface for the Galaxy Watch 4 and later, tested on a Galaxy Watch 8: download, install guide, and settings.", live("gw", "<h1>YC Round Watchface <span>for Galaxy&nbsp;Watch</span></h1>", f'<a class="btn" href="{GW_APK}" download>{T("Download APK (3.4 MB)", "APK 받기 (3.4 MB)")}</a><a class="btn ghost" href="#install">{T("How to install", "설치 방법")}</a>'))


# ---------------------------------------------------------------------------------------------
# Changelog
def changelog():
    rows = [
        ("1.18.0", ("Calendar events: the next event in the row above or below the time, and event arcs inside the ring. Two separate options, both off by default. Round 2: the ring sits a little further out, to make room for the arcs. The face now uses the Pebble app's new permissions, so please allow them again after updating to keep the weather and steps.",
                    "캘린더 일정: 시간 위나 아래 줄에 다음 일정, 링 안쪽에 일정 호. 서로 다른 두 옵션이며 둘 다 기본 꺼짐. Round 2: 호가 들어갈 자리를 위해 링이 조금 더 바깥으로 이동. 페블 앱의 새 권한 방식을 쓰므로, 업데이트한 뒤 날씨와 걸음 수가 계속 나오도록 권한을 다시 허용해 주세요.")),
        ("1.17.0", ("New option: When the time changes. The big dot-matrix digits can slide up or dissolve (off by default).",
                    "새 설정: 시간이 바뀔 때. 큰 도트 매트릭스 숫자가 위로 올라가거나(Slide up) 점이 하나씩 바뀜(Dissolve) (기본 꺼짐).")),
        ("1.16.0", ("New option: Background ring. The used part of the battery ring stays visible in grey (off by default). Clearer explanation of the daylight ring in the settings.",
                    "새 설정: 배경 링. 배터리 링에서 사용한 부분이 회색으로 남음 (기본 꺼짐). 설정의 일광 링 설명을 더 알기 쉽게 고침.")),
        ("1.15.1", ("The seconds comet fades in quickly and fades away smoothly.", "초침 코멧이 빠르게 나타나고 서서히 사라집니다.")),
        ("1.15.0", ("Easier on the battery: the seconds comet glides for 10 seconds when you flick your wrist or the light comes on, then disappears. This is the new default, also for watches that were on the old Gliding setting. Always gliding, every second, and off can still be chosen.",
                    "배터리 절약: 손목을 흔들거나 라이트가 켜질 때 초침 코멧이 10초 동안 움직인 뒤 사라집니다. 새 기본 설정이며, 이전에 '부드럽게'를 쓰던 시계도 이 설정으로 바뀝니다. 항상 부드럽게, 1초마다, 끄기도 고를 수 있습니다.")),
        ("1.14.0", ("Complication numbers and icons line up with each other. Round 2: your own text follows the curve of the screen, top and bottom, and fits about 1.75 times as much (if it still looks straight, open the settings and tap Save once).",
                    "컴플리케이션의 숫자와 아이콘 높이를 서로 나란히 맞춤. Round 2: 나만의 문구가 화면의 위아래 곡선을 따라 휘고, 약 1.75배 더 들어감 (여전히 직선이면 설정을 열고 저장을 한 번 누르세요).")),
        ("1.13.1", ("Daylight ring colours: night in a clearer cobalt blue, sunrise in pink so it stands apart from the golden day. Time 2: heart rate read every 10 minutes instead of 5, to save battery.",
                    "일광 링 색: 밤은 더 선명한 코발트 블루, 일출은 금색 낮과 구별되도록 분홍색. Time 2: 배터리를 아끼려고 심박수를 5분 대신 10분마다 측정.")),
        ("1.13.0", ("Daylight ring (24-hour dial). Date in the top / bottom rows. Moon phase and tide complications. New battery colours (green to 70 %). Scanline is the default look.",
                    "일광 링 (24시간 다이얼). 위아래 줄에 날짜. 달의 위상, 조석 컴플리케이션. 새 배터리 색 (70 %까지 초록). 스캔라인이 기본 스타일.")),
        ("1.12.2", ("Scrolling text also starts when the backlight turns on, however it is woken (double tap, button).",
                    "백라이트가 켜질 때(두 번 탭, 버튼)에도 흐르는 문구가 움직입니다.")),
        ("1.12.1", ("Korean, Japanese and other text drawn with the Galmuri pixel font: sharp, one dot per stroke.",
                    "한글, 일본어 등을 갈무리 픽셀 글꼴로 그려 획마다 한 점씩 또렷하게.")),
        ("1.12.0", ("Korean, Japanese and emoji in your text, drawn by the settings page as pictures.",
                    "나만의 문구에 한글, 일본어, 이모지. 설정 페이지가 그림으로 그려 보냅니다.")),
        ("1.11.0", ("Rows above and below the time: battery, weather in words, your own text (static or scrolling) or empty. Battery and weather can swap.",
                    "시간 위아래 줄: 배터리, 날씨 설명, 나만의 문구(고정 또는 흐르게), 빈칸. 배터리와 날씨 위치 교체 가능.")),
        ("1.10.0", ("High / low, sunrise / sunset and time to sunrise / sunset complications. The Round 2 gets four selectable slots like the Time 2.",
                    "최고/최저, 일출·일몰, 일출·일몰까지 남은 시간 컴플리케이션. Round 2도 Time 2처럼 네 칸을 고를 수 있게.")),
        ("1.9.0", ("Colours for the hour, minute and each complication. Store names: YC Time 2 Watchface and YC Round 2 Watchface.",
                   "시, 분, 각 컴플리케이션 색상. 스토어 이름을 YC Time 2 Watchface, YC Round 2 Watchface로.")),
        ("1.8.0", ("Clock digit looks: Dots, Scanline or Bold.", "시계 숫자 스타일: 점, 스캔라인, 볼드.")),
        ("1.0 – 1.7", ("The first releases: dot-matrix and rounded styles, battery ring, sun and moon hour marker, seconds comet, second clock, steps, heart rate (Time 2), weather, date, light theme and text looks. From 1.9.0 the two faces share version numbers.",
                       "초기 버전들: 도트 매트릭스와 라운드 스타일, 배터리 링, 해와 달 시침 표시, 초침 코멧, 세계 시계, 걸음 수, 심박수(Time 2), 날씨, 날짜, 밝은 테마, 글씨 스타일. 1.9.0부터 두 페이스의 버전 번호가 같습니다.")),
    ]
    li = "".join(f'<li><span class="ver">{v}</span><p>{T(*t)}</p></li>' for v, t in rows)
    body = f'''
<section class="hero small">
  <h1>{T("Changelog", "변경 내역")}</h1>
  <p class="lead">{T("The two YC faces are updated together with the same version numbers.", "두 YC 페이스는 같은 버전 번호로 함께 업데이트됩니다.")}</p>
</section>
<section><h2>YC Time 2 &amp; YC Round 2</h2><ol class="log">{li}</ol></section>
<section><h2>{T("Galaxy Watch", "갤럭시 워치")}</h2><ol class="log"><li><span class="ver">0.1.18</span><p>{T("New option: When the time changes. The big digits can slide up or dissolve, like on the Pebble faces (off by default).", "새 설정: 시간이 바뀔 때. 페블 페이스처럼 큰 숫자가 위로 밀려 올라가거나 점이 하나씩 바뀝니다 (기본 꺼짐).")}</p></li><li><span class="ver">0.1.17</span><p>{T("Complication text in the top and bottom rows follows the edge of the screen, like on the Round 2, so more of it fits. The built-in battery, weather, and date stay straight.", "위아래 줄의 컴플리케이션 글자가 Round 2처럼 화면 가장자리를 따라 휘어지고, 더 길게 들어갑니다. 기본 배터리, 날씨, 날짜는 그대로 직선입니다.")}</p></li><li><span class="ver">0.1.16</span><p>{T("Korean text in complications now fits: long names go onto two or three lines, and nothing is clipped in the top and bottom rows. Korean letters are now built in, NanumSquare in Scanline, Dots, and Bold, and NanumSquareRound in Rounded.", "컴플리케이션의 한글이 이제 잘리지 않습니다. 긴 이름은 두세 줄로 나뉘고, 위아래 줄에서도 글자가 잘리지 않습니다. 한글 글꼴을 넣었습니다. 스캔라인, 도트, 볼드는 나눔스퀘어, 라운드는 나눔스퀘어라운드입니다.")}</p></li><li><span class="ver">0.1.13</span><p>{T("New option: Background ring. The used part of the battery ring stays visible in grey (off by default). The clock dots now tighten right after updating; before, some watches kept the old ones until a restart.", "새 설정: 배경 링. 배터리 링에서 사용한 부분이 회색으로 남습니다 (기본 꺼짐). 업데이트하면 시간의 점 간격이 바로 바뀝니다. 전에는 재시작해야 바뀌는 시계가 있었습니다.")}</p></li><li><span class="ver">0.1.12</span><p>{T("The Dots look has smaller gaps, so the clock, icons, and small text are easier to read. The always-on display now switches to the simple screen on the Galaxy Watch 8 that had the problem.", "도트 스타일의 점 간격을 좁혀 시간, 아이콘, 작은 글자가 더 잘 읽힙니다. 문제가 있던 갤럭시 워치 8에서 항상 켜짐 화면이 이제 간단한 화면으로 바뀝니다.")}</p></li><li><span class="ver">0.1.11</span><p>{T("Complications can be changed on the watch again; tapping a slot did nothing before. Shorter setting titles that fit the round screen. Now needs Wear OS 6 (One UI 8 Watch). The always-on display dims but still shows the full face; that is not fixed yet.", "시계에서 컴플리케이션을 바꿀 수 있습니다. 전에는 칸을 눌러도 아무 반응이 없었습니다. 둥근 화면에서 잘리던 설정 제목을 줄였습니다. 이제 Wear OS 6 (One UI 8 Watch)이 필요합니다. 항상 켜짐 화면은 어두워지지만 전체 화면이 그대로 나오며, 아직 고치는 중입니다.")}</p></li><li><span class="ver">0.1.8</span><p>{T("The battery turned red and empty just below 75%; its colors are right again. A fix to test for the always-on display, which could stay bright and frozen on Wear OS 6. Clearer theme pictures in the settings.", "배터리가 75% 아래로 내려가면 빨갛고 비어 보이던 문제를 고쳤습니다. Wear OS 6에서 항상 켜짐 화면으로 바뀌지 않고 밝은 채로 멈추던 문제의 수정안을 넣었습니다(테스트 중). 설정의 테마 그림도 알아보기 쉽게 바꿨습니다.")}</p></li><li><span class="ver">0.1.7</span><p>{T("Every setting option now has a picture; in the phone app they were empty circles. Sharper small text. The city list is last in the settings.", "모든 설정 항목에 그림을 넣었습니다. 휴대폰 앱에서 빈 원으로 보이던 문제를 고쳤습니다. 작은 글씨가 더 또렷해졌고, 도시 목록은 설정의 맨 끝으로 옮겼습니다.")}</p></li><li><span class="ver">0.1.6</span><p>{T("First public test version, for the Galaxy Watch 4 and later: four looks, dark and light themes, battery or daylight ring, the 2018 design's seconds comet in dots or as a gradient, six complication slots, and an always-on screen.", "갤럭시 워치 4 이상을 위한 첫 공개 테스트 버전: 네 가지 스타일, 어두운 테마와 밝은 테마, 배터리 링 또는 일광 링, 2018년 디자인의 초침 코멧(도트 또는 그라데이션), 컴플리케이션 여섯 칸, 항상 켜짐 화면.")}</p></li></ol></section>
<section><h2>Dot Matrix Face</h2><ol class="log"><li><span class="ver">1.4.1</span><p>{T("Heart rate now shows a number most of the time: a reading every 10 minutes while shown, the latest one from the past hour in between, updated as soon as a new reading arrives. Daylight meter in the new colours: cobalt blue night, pink sunrise.", "심박수가 대부분 숫자로 보입니다: 표시 중에는 10분마다 측정, 그 사이에는 지난 1시간의 최근 값, 새 측정값이 오면 바로 표시. 일광 게이지 새 색: 코발트 블루 밤, 분홍 일출.")}</p></li><li><span class="ver">1.4.0</span><p>{T("Dots, Scanline or Bold for the clock digits, the complications and the meter, each on its own. New complications: sunrise / sunset, time to sunrise / sunset, high, low, moon phase, tide and a second clock. All complication text short and even, centred; 2 or 3 complications with even spacing. Daylight meter as an option.", "시계 숫자, 컴플리케이션, 게이지를 각각 점, 스캔라인, 볼드로. 새 컴플리케이션: 일출·일몰, 일출·일몰까지 남은 시간, 최고·최저 기온, 달의 위상, 조수, 두 번째 시계. 컴플리케이션 글자를 짧고 고르게, 가운데 정렬. 컴플리케이션 2개 또는 3개, 고른 간격. 일광 게이지 선택 가능.")}</p></li><li><span class="ver">1.3.0</span><p>{T("Up to three complications (date, steps, heart rate, battery, temperature, weather with icon, sleep), change animation (scroll or dissolve), black or white panels, 12 / 24 hour.",
  "최대 세 개의 컴플리케이션 (날짜, 걸음 수, 심박수, 배터리, 기온, 아이콘이 있는 날씨, 수면), 바뀔 때 애니메이션 (스크롤 또는 디졸브), 검정 또는 흰색 패널, 12 / 24시간.")}</p></li></ol></section>
'''
    return page("changelog.html", "Changelog — YC Watchfaces", body, "What changed in each version of the YC Pebble watchfaces.")


if __name__ == "__main__":
    for name, text in [("index.html", home()), ("time-2.html", face_page("t2")), ("round-2.html", face_page("r2")),
                       ("dot-matrix.html", dot_matrix()), ("galaxy-watch.html", galaxy_watch()), ("how-it-works.html", how()), ("changelog.html", changelog())]:
        with open(os.path.join(HERE, name), "w", encoding="utf-8") as f:
            f.write(text)
        print("wrote", name)
