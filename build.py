# Builds the YC Watchfaces site: index, time-2, round-2, dot-matrix, galaxy-watch, how-it-works, changelog.
# Every text is given in English and Korean; the language switch in the top bar shows one.
#   python3 build.py   (writes the .html files next to this script)
import html, os, re
import math
from PIL import Image       # pip install pillow: reads the size of each picture

HERE = os.path.dirname(os.path.abspath(__file__))
STORE_T2 = "https://apps.repebble.com/yc-time-2-watchface_bf26cab696034ffaa2dc831f"
STORE_DM = "https://apps.repebble.com/dot-matrix-face_2d85bc1e6d8b4e2fbb55435d"
STORE_R2 = "https://apps.repebble.com/yc-round-2-watchface_e4878fd6a7d349a190c39779"
PORTFOLIO = "https://yc62794.github.io/"
VERSION = "1.18.1"
GW_VERSION = "0.1.19"          # Galaxy Watch (Wear OS) version
GW_APK = f"assets/download/yc-round-watchface-{GW_VERSION}.apk"


def T(en, ko):
    """Both languages; CSS shows the chosen one."""
    return f'<span class="en">{en}</span><span class="ko" lang="ko">{ko}</span>'


def esc(s):
    return html.escape(s, quote=True)


NAV = [("index.html", ("Home", "홈")), ("time-2.html", ("Time 2", "Time 2")), ("round-2.html", ("Round 2", "Round 2")), ("dot-matrix.html", ("Dot Matrix", "도트 매트릭스")), ("galaxy-watch.html", ("Galaxy Watch", "갤럭시 워치")),
       ("how-it-works.html", ("How it's made", "제작 과정")), ("changelog.html", ("Changelog", "변경 내역"))]


GOOGLE_TAG = """<!-- Owner switch: ?count=off stops counting this browser on both sites, ?count=on starts again -->
<script>
(function(){
  var q = /[?&]count=(on|off)(&|$)/.exec(location.search), off = false;
  try {
    if (q) q[1] === 'off' ? localStorage.setItem('nocount', '1') : localStorage.removeItem('nocount');
    off = localStorage.getItem('nocount') === '1';
  } catch (e) {}
  if (off) {
    window['ga-disable-G-DQCKEGTHSQ'] = true;
    var m = document.createElement('meta');
    m.httpEquiv = 'Content-Security-Policy';
    m.content = "script-src 'self' 'unsafe-inline' 'unsafe-eval' blob: data:";
    document.head.appendChild(m);
  }
  if (q) addEventListener('DOMContentLoaded', function(){
    var d = document.createElement('div');
    d.setAttribute('role', 'status');
    d.style.cssText = 'position:fixed;left:16px;right:16px;bottom:24px;z-index:9999;margin:auto;max-width:440px;padding:16px 20px;border-radius:14px;background:#f2f2ee;color:#161618;font:600 15px/1.5 Pretendard,sans-serif;text-align:center;box-shadow:0 8px 30px rgba(0,0,0,.4)';
    d.textContent = off ? '이 브라우저의 방문은 이제 집계되지 않습니다. / Visits from this browser are no longer counted.' : (q[1] === 'on' ? '이 브라우저의 방문을 다시 집계합니다. / Visits from this browser are counted again.' : '설정을 저장하지 못했습니다. / Could not save the setting in this browser.');
    document.body.appendChild(d);
    setTimeout(function(){ d.remove(); }, 9000);
  });
})();
</script>
<!-- Google tag (gtag.js); no cookies for visitors in the EEA, UK and Switzerland -->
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


# Side list of sections, as on the portfolio's case studies. It is made from each section's first <h2>.
# Shorter names for titles that are too long for the list:
SHORT = {
    "Outer ring: battery or daylight": ("Outer ring", "바깥 링"), "Meter: battery or daylight": ("Meter", "게이지"),
    "Rows above and below the time": ("Rows above and below", "위아래 줄"), "Screenshots from a real watch": ("Real screenshots", "실제 스크린샷"),
    "Have another model? Please check": ("Other watch models", "다른 모델"), "A school assignment": ("Timeline", "연혁"),
    "Where the dot-matrix font came from": ("The dot-matrix font", "도트 매트릭스 글꼴"), "From one design to two screens": ("One design, two screens", "두 가지 화면"),
    "Dot-matrix digits in three looks": ("Digits in three looks", "세 가지 숫자 스타일"), "Korean and emoji on a watch with English-only fonts": ("Korean and emoji", "한글과 이모지"),
    "Tide without a tide table": ("Tide", "조석"), "Sunrise without the phone": ("Sunrise without the phone", "휴대폰 없이 일출·일몰"), "Tested before the watch": ("Tested before the watch", "미리 테스트"),
    "YC Time 2 & YC Round 2": ("Time 2 & Round 2", "Time 2, Round 2"),
    "YC Time 2 Watchface": ("The watchfaces", "워치페이스"),
}


def side_list(body):
    """Gives every titled section an id, and returns the body and the list of links to them."""
    links, used = [], set(re.findall(r'<section[^>]* id="([^"]+)"', body))

    def one(m):
        attrs, inner = m[1], m[2]
        h = re.search(r"<h2[^>]*>(.*?)</h2>", inner, re.S)
        if 'class="ighead"' in attrs: en, label = "Overview", T("Overview", "한눈에 보기")
        elif h:
            e = re.search(r'<span class="en">(.*?)</span><span class="ko"', h[1], re.S)
            en = html.unescape(re.sub(r"<[^>]+>", "", e[1] if e else h[1]))
            label = T(*SHORT[en]) if en in SHORT else h[1]
        else: return m[0]
        i = re.search(r' id="([^"]+)"', attrs)
        if i: i = i[1]
        else:
            i = base = re.sub(r"[^a-z0-9]+", "-", html.unescape(SHORT.get(en, (en,))[0]).lower()).strip("-")
            n = 2
            while i in used: i, n = f"{base}-{n}", n + 1
            used.add(i); attrs += f' id="{i}"'
        links.append(f'<a href="#{i}"><i>{len(links) + 1:02d}</i><span>{label}</span></a>')
        return f"<section{attrs}>{inner}</section>"

    body = re.sub(r"<section([^>]*)>(.*?)</section>", one, body, flags=re.S)
    return body, f'<nav class="toc" aria-label="Sections / 목차"><small>{T("On this page", "이 페이지")}</small>{"".join(links)}</nav>'


def sized(text):
    """Tells the browser each picture's shape before it loads, so the page doesn't move and links to a section land in the right place."""
    def one(m):
        src = re.search(r'src="(assets/[^"?]+)', m[1])
        if not src or re.search(r" (width|style)=", m[1]) or src[1].endswith(".svg"): return m[0]
        w, h = Image.open(os.path.join(HERE, src[1])).size
        return f'<img{m[1]} style="--ratio:{w}/{h}">'
    return re.sub(r"<img([^>]*)>", one, text)


def page(fname, title, title_ko, body, desc, top=""):
    body, toc = side_list(body)
    og = OG.get(fname, "home")
    ow, oh = (1120, 720) if og == "home" else (1440, 640)
    nav = "".join(
        f'<a href="{href}"{" class=\"on\" aria-current=\"page\"" if href == fname else ""}>{"<i class=\"pill\"></i>" if href == fname else ""}{T(*lab)}</a>' for href, lab in NAV)
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
{GOOGLE_TAG}
<meta name="viewport" content="width=device-width,initial-scale=1">
<title data-en="{esc(title)}" data-ko="{esc(title_ko)}">{esc(title)}</title>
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
<link rel="stylesheet" href="site.css?v=20270101a">
<script>try{{var l=localStorage.getItem("yc-wf-lang")||((navigator.language||"").slice(0,2)==="ko"?"ko":"en");document.documentElement.dataset.lang=l;if(l==="ko")document.title=document.querySelector("title").dataset.ko;}}catch(e){{document.documentElement.dataset.lang="en";}}try{{document.documentElement.dataset.look=localStorage.getItem("yc-wf-look")||"";}}catch(e){{}}</script>
</head>
<body>
<header class="top">
  <a class="brand" href="index.html">YC <b>Watchfaces</b></a>
  <nav>{nav}</nav>
  <button class="lang" type="button"><span class="en"><span class="sr">Change language: </span><span lang="ko">한국어</span></span><span class="ko"><span class="sr" lang="ko">언어 바꾸기: </span><span lang="en">English</span></span></button>
</header>
{top}
<div class="dots" aria-hidden="true"><div></div></div>
<div class="oc-trail" data-pixel-trail data-size="16" data-fade="600" aria-hidden="true"></div>
<main>
{toc}
<div class="mbody">
{body}
</div>
</main>
<div class="pattern" aria-hidden="true"></div>
<footer>
<div class="fwrap">
  <p>{T("Designed by Ye-Chan Jeoung. Code written with an AI coding assistant (Claude) from my designs and specs.",
        "디자인: 정예찬. 코드는 제 디자인과 사양을 바탕으로 AI 코딩 도우미(Claude)가 작성했습니다.")}</p>
  <p>{T("Fonts: PixelFonts by mcer12 (MIT; the clock font, also the titles on this site), NanumSquare and NanumSquareRound by Naver, Galmuri by quiple (SIL OFL). Weather, sunrise / sunset, and tide: Open-Meteo. Moving background: Paper Shaders.",
        "글꼴: PixelFonts (mcer12, MIT, 시계 숫자와 이 사이트의 제목), 나눔스퀘어·나눔스퀘어라운드 (네이버), 갈무리 (quiple, SIL OFL). 날씨, 일출·일몰, 조석: Open-Meteo. 움직이는 배경: Paper Shaders.")}</p>
  <p><a href="{PORTFOLIO}">{T("Ye-Chan Jeoung — portfolio ↗", "정예찬 포트폴리오 ↗")}</a></p>
  <p class="sign"><span>© 2026 {T("Ye-Chan Jeoung", "정예찬")}</span><span>{T("Industrial Designer · South Korea", "산업디자이너 · 대한민국")}</span></p>
</div>
</footer>
<script src="assets/vendor/paper-shaders-0.0.84.js"></script>
{'<script src="assets/live/gw.js?v=20261226"></script>' if fname == "galaxy-watch.html" else ""}
<script src="site.js?v=20270101b"></script>
<!-- Cloudflare Web Analytics --><script type='module' src='https://static.cloudflareinsights.com/beacon.min.js' data-cf-beacon='{{"token": "4e5f0f21d9114865952fa65a0bcf9203"}}'></script><!-- End Cloudflare Web Analytics -->
</body>
</html>
'''


def video(attrs, label):
    """A silent, looping video. site.js plays it (not when the visitor asks for reduced motion) and works the pause button."""
    return (f'<div class="vid"><video {attrs} muted loop playsinline preload="metadata" aria-labelledby="{label}"></video>'
            f'<button class="vidbtn" type="button" hidden><i></i><span class="sr vpause">{T("Pause the video", "동영상 일시정지")}</span><span class="sr vplay">{T("Play the video", "동영상 재생")}</span></button></div>')


def shot(src, cap, cls="shot"):
    return f'<figure class="{cls}"><img src="{src}" alt="" loading="lazy"><figcaption>{cap}</figcaption></figure>'


# ---------------------------------------------------------------------------------------------
# Home
def home():
    feats = [
        (T("Dot matrix, scanline, rounded", "도트 매트릭스, 스캔라인, 라운드"),
         T("Big dot-matrix digits drawn as dots, scanlines or solid blocks, or a clean rounded font. Dark or light background.",
           "큰 도트 매트릭스 숫자를 도트, 스캔라인, 볼드로 표시하거나, 깔끔한 라운드 글꼴을 고를 수 있습니다. 배경은 어둡게도 밝게도 바꿀 수 있습니다.")),
        (T("Four slots, up to ten complications", "네 칸, 최대 열 가지 컴플리케이션"),
         T("Second clock, steps, heart rate, weather, date, high / low, sunrise / sunset, time to sunrise / sunset, moon phase, and tide, in any slot. The Round 2 has no heart rate sensor, so it has nine.",
           "컴플리케이션은 시계 화면에 표시하는 작은 정보입니다. 세계 시계, 걸음 수, 심박수, 날씨, 날짜, 최고/최저 기온, 일출·일몰, 일출·일몰까지 남은 시간, 달의 위상, 조석 중에서 원하는 것을 네 칸에 골라 넣을 수 있습니다. Round 2는 심박 센서가 없어 아홉 가지입니다.")),
        (T("Battery or daylight ring", "배터리 링 또는 일광 링"),
         T("The outer ring shows the battery, fading green to yellow to red, or the whole day as a 24-hour dial with the sun riding across it.",
           "바깥 링에는 배터리나 낮 시간을 표시합니다. 배터리는 줄어들수록 초록, 노랑, 빨강으로 바뀌고, 일광 링에서는 해가 24시간 동안 링을 한 바퀴 돕니다.")),
        (T("Your own text, in any language", "한글도 표시되는 나만의 문구"),
         T("Rows above and below the time for the battery, weather, date, your next calendar event, or your own text. Korean, Japanese, and emoji are drawn as pixel pictures.",
           "시간 위아래 줄에 배터리, 날씨, 날짜, 다음 일정, 원하는 문구를 넣을 수 있습니다. 한글, 일본어, 이모지도 픽셀 글꼴로 표시됩니다.")),
        (T("Colors", "색상"),
         T("Hour, minute, and each complication can take any of the 64 Pebble colors.",
           "시와 분, 컴플리케이션마다 페블의 64가지 색 중에서 원하는 색을 고를 수 있습니다.")),
        (T("Made from user requests", "사용자 의견으로 만든 기능"),
         T("High / low, sun times, the daylight ring, moon, tide, and the text rows all came from people using the faces.",
           "최고/최저 기온, 일출·일몰, 일광 링, 달, 조석, 문구 줄은 모두 사용자들이 요청해 주신 기능입니다.")
         + f' <a href="how-it-works.html#asked">{T("What they asked for →", "요청 내용 보기 →")}</a>'),
    ]
    pics = ["digits", "slots", "ring", "text", "colours", "requests"]   # made by tools/make_feats.py
    feat_html = "".join(f'<div class="feat"><img src="assets/feat/{pic}.webp" alt="" width="720" height="330" loading="lazy"><h3>{h}</h3><p>{p}</p></div>'
                        for pic, (h, p) in zip(pics, feats))
    body = f'''
<section class="hero">
  <h1>{T('YC <span class="hl">Watchfaces</span> for <span class="hl">Pebble</span> and <span class="hl">Galaxy&nbsp;Watch</span>', '<span class="hl">페블</span>과 <span class="hl">갤럭시 워치</span>용 YC <span class="hl">워치페이스</span>')}</h1>
  <p class="lead">{T("Dot-matrix time with complications you choose. Three faces are free on the Pebble app store, and one is for Galaxy Watch, installed from a computer.",
                    "도트 매트릭스 숫자로 시간을 보여 주고, 화면에 표시할 정보는 직접 고를 수 있습니다. 페블용 세 가지는 페블 앱 스토어에서 무료로 받을 수 있고, 갤럭시 워치용은 컴퓨터로 설치합니다.")}</p>
  <div class="showcard">
  {video('class="showcase" src="assets/showcase.mp4?v=1181" poster="assets/showcase-poster.jpg?v=1181" width="1120" height="720"', "vid-text")}
  <span class="sr" id="vid-text">{T("Silent video, 24 hours in 60 seconds. On the left, YC Time 2 Watchface as designed, with white scanline digits on black. On the right, YC Round 2 Watchface with its own settings: a white background, a red hour, and a blue minute.",
                                   "24시간을 60초로 보여 주는 소리 없는 동영상입니다. 왼쪽은 기본 스타일의 YC Time 2 Watchface로, 검은 배경에 흰색 스캔라인 숫자입니다. 오른쪽은 설정을 바꾼 YC Round 2 Watchface로, 흰 배경에 시는 빨간색, 분은 파란색입니다.")}</span>
  <p class="get"><a class="btn" href="{STORE_T2}" target="_blank" rel="noopener">{T("Get it for Time 2 ↗", "Time 2용 받기 ↗")}</a><a class="btn" href="{STORE_R2}" target="_blank" rel="noopener">{T("Get it for Round 2 ↗", "Round 2용 받기 ↗")}</a><a class="btn ghost" href="galaxy-watch.html">{T("For Galaxy Watch", "갤럭시 워치용")}</a></p>
  </div>
</section>

<section>
<div class="faces">
  <article class="face">
    <a href="time-2.html"><img src="assets/banner-t2.webp?v=1181" width="1440" height="640" alt="YC Time 2 Watchface"></a>
    <h2>YC Time 2 Watchface</h2>
    <p class="meta">Pebble Time 2 · 200 × 228 · v{VERSION}</p>
    <p>{T("The round design laid out for the rectangular Time 2: the ring, sun, and comet follow its rounded corners. It also shows your heart rate.",
          "원형 디자인을 사각형인 Time 2에 맞게 다시 배치했습니다. 링과 해, 초침 혜성이 화면의 둥근 모서리를 따라 움직입니다. 심박수도 볼 수 있습니다.")}</p>
    <p class="links"><a class="btn" href="time-2.html">{T("Details", "자세히")}</a><a class="btn ghost" href="{STORE_T2}" target="_blank" rel="noopener">{T("Pebble app store ↗", "페블 앱 스토어 ↗")}</a></p>
  </article>
  <article class="face">
    <a href="round-2.html"><img src="assets/banner-r2.webp?v=1181" width="1440" height="640" alt="YC Round 2 Watchface"></a>
    <h2>YC Round 2 Watchface</h2>
    <p class="meta">Pebble Round 2 · 260 × 260 · v{VERSION}</p>
    <p>{T("The original: a round face from a 2018 smartwatch design, made for the Galaxy Watch 4 first and now for the Round 2.",
          "2018년에 디자인한 스마트워치에서 시작한 원형 워치페이스입니다. 갤럭시 워치 4용으로 먼저 만들었고, 이후 Round 2에 맞게 다시 만들었습니다.")}</p>
    <p class="links"><a class="btn" href="round-2.html">{T("Details", "자세히")}</a><a class="btn ghost" href="{STORE_R2}" target="_blank" rel="noopener">{T("Pebble app store ↗", "페블 앱 스토어 ↗")}</a></p>
  </article>
  <article class="face">
    <a href="dot-matrix.html"><img src="assets/banner-dm.webp" width="1440" height="640" alt="Dot Matrix Face"></a>
    <h2>Dot Matrix Face</h2>
    <p class="meta">Pebble Time 2 · 200 × 228 · v1.4.2 · {T("Where it started", "시작점")}</p>
    <p>{T("The first face, drawn from a layout made in InDesign: stacked dot-matrix time on the left, a dotted meter, and two or three complications on the right. Its dot-matrix font is the one both newer faces use.",
            "InDesign으로 그린 레이아웃을 바탕으로 만든 첫 페블 워치페이스입니다. 왼쪽에는 도트 매트릭스 숫자로 시와 분을 위아래로 쌓고, 가운데에는 점으로 된 게이지, 오른쪽에는 컴플리케이션 두세 개를 넣었습니다. 이때 만든 도트 매트릭스 글꼴을 이후의 워치페이스에도 사용했습니다.")}</p>
    <p class="links"><a class="btn" href="dot-matrix.html">{T("Details", "자세히")}</a><a class="btn ghost" href="{STORE_DM}" target="_blank" rel="noopener">{T("Pebble app store ↗", "페블 앱 스토어 ↗")}</a></p>
  </article>
  <article class="face">
    <a href="galaxy-watch.html"><img src="assets/banner-gw.webp?v=1181" width="1440" height="640" alt="YC Round Watchface for Galaxy Watch"></a>
    <h2>{T("YC Round Watchface for Galaxy&nbsp;Watch", "갤럭시 워치용 YC Round Watchface")}</h2>
    <p class="meta">{T("Galaxy Watch 4 and later, with One UI 8 Watch or later", "갤럭시 워치 4 이상, One UI 8 Watch 이상")} · v{GW_VERSION} · {T("Tested on Galaxy Watch 8", "갤럭시 워치 8에서 테스트 완료")}</p>
    <p>{T("The round design back on the Galaxy Watch, with a daylight ring, calendar events, and an always-on display. Tested and working on a Galaxy Watch 8. You install it from a computer.",
          "원형 디자인을 다시 갤럭시 워치용으로 만들었습니다. 일광 링, 일정, 항상 켜짐 화면을 지원하며, 갤럭시 워치 8에서 잘 작동하는 것을 확인했습니다. 설치하려면 컴퓨터가 필요합니다.")}</p>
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
    <ol><li><img src="assets/origin/2018-screen.png" alt="" loading="lazy"><b>2018</b><span>{T("School project", "학교 과제")}</span></li><li><img src="assets/origin/2023-rounded.webp" alt="" loading="lazy"><b>2023</b><span>{T("Galaxy Watch&nbsp;4", "갤럭시 워치&nbsp;4")}</span></li><li class="rect"><img src="assets/dm/default.png" alt="" loading="lazy"><b>2026</b><span>{T("Dot Matrix", "도트 매트릭스")}</span></li><li><img src="assets/r2/hero.png" alt="" loading="lazy"><b>2026</b><span>{T("Round 2", "Round 2")}</span></li><li class="rect"><img src="assets/t2/hero.png" alt="" loading="lazy"><b>2026</b><span>{T("Time 2", "Time 2")}</span></li><li><img src="assets/gw/hero.webp" alt="" loading="lazy"><b>2026</b><span>{T("Galaxy Watch", "갤럭시 워치")}</span></li></ol>
    <p>{T("One layout, from a 2018 school assignment to four watchfaces.", "2018년 학교 과제로 만든 레이아웃 하나가 네 개의 워치페이스로 이어졌습니다.")} <span class="go">{T("See how it's made →", "제작 과정 보기 →")}</span></p>
  </a>
</section>
'''
    return page("index.html", "YC Watchfaces for Pebble and Galaxy Watch", "페블과 갤럭시 워치용 YC 워치페이스", body,
                "Documentation for YC Time 2 Watchface and YC Round 2 Watchface, dot-matrix Pebble watchfaces by Ye-Chan Jeoung.")


# ---------------------------------------------------------------------------------------------
# One page per face
COMPS_T2 = [
    (0, ("Second clock", "세계 시계"), ("A city code over its hour and minutes. Pick the city, or write your own 4-letter label.",
                                     "도시 코드와 그 도시의 시각입니다. 도시를 고르거나 네 글자 이름을 직접 입력할 수 있습니다.")),
    (1, ("Steps", "걸음 수"), ("Steps today: 8.4K, 12K …", "오늘 걸음 수: 8.4K, 12K …")),
    (2, ("Heart rate", "심박수"), ("The latest reading from the Time 2's sensor. While shown, the face asks for a reading every 10 minutes.",
                                 "Time 2 센서로 가장 최근에 잰 값입니다. 화면에 표시하는 동안에는 10분마다 새로 측정합니다.")),
    (3, ("Weather", "날씨"), ("Icon and temperature where you are, from Open-Meteo every 30 minutes.",
                             "현재 위치의 날씨 아이콘과 기온입니다. 30분마다 Open-Meteo에서 받아옵니다.")),
    (4, ("Date", "날짜"), ("Month, a calendar with the day, weekday.", "월, 달력 모양 안의 날짜, 요일입니다.")),
    (5, ("High / low", "최고 / 최저"), ("Today's high under a red arrow, low over a blue one.", "오늘의 최고 기온은 빨간 화살표, 최저 기온은 파란 화살표와 함께 표시합니다.")),
    (6, ("Sunrise / sunset", "일출 / 일몰"), ("Today's sunrise and sunset times.", "오늘의 일출과 일몰 시각입니다.")),
    (7, ("Time to sunrise / sunset", "일출·일몰까지"), ("Whichever comes next, and how long until it (h:mm).", "일출과 일몰 중 먼저 오는 쪽과 그때까지 남은 시간입니다(시:분).")),
    (8, ("Moon phase", "달의 위상"), ("The moon as it looks tonight, with % lit or the phase name (Wax Gib, Full Moon …).",
                                    "오늘 밤의 달 모양입니다. 밝은 부분의 비율(%)이나 위상 이름(Wax Gib, Full Moon …)을 함께 표시합니다.")),
    (9, ("Tide", "조석"), ("By the sea: water level low / mid / high and an arrow for rising or falling. Inland it shows --.",
                           "바닷가에서는 물 높이(낮음 / 중간 / 높음)와 물이 들어오는지 나가는지를 화살표로 표시합니다. 내륙에서는 --로 나옵니다.")),
]
# Round 2: no heart rate (no sensor), so the crops skip it.
COMPS_R2 = [c for c in COMPS_T2 if c[0] != 2]


# The labeled watch at the top of a face page. Every callout: color, the point on the watch picture (px),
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
    names = [("dots", "Dots", "도트", "'YC Dot Dots'"), ("scan", "Scanline", "스캔라인", "'YC Dot Scanline'"), ("bold", "Bold", "볼드", "'YC Dot Bold'"), ("round", "Rounded", "라운드", "'YC Rounded'")]
    bs = "".join(f'<button type="button" data-look="{k}"><b style="font-family:{f}" aria-hidden="true">10</b>{T(en, ko)}</button>' for k, en, ko, f in names if k != "round" or face != "dm")
    heart = {"t2": 1, "gw": 1}.get(face)
    mode = lambda k, v, en, ko: f'<button type="button" data-{k}="{v}">{T(en, ko)}</button>'
    what, wko = ("meter", "게이지") if face == "dm" else ("ring", "링")
    ring = f'<div role="group" aria-label="{what.capitalize()} / {wko}">{mode("ring", "day", "Daylight " + what, "일광 " + wko)}{mode("ring", "batt", "Battery " + what, "배터리 " + wko)}</div>'
    clock = f'<div role="group" aria-label="Clock / 시간제">{mode("clock", "24", "24h", "24시간")}{mode("clock", "12", "12h", "12시간")}</div>'
    # which values are real, and which are only there to show the face
    en = ("<b>Real:</b> your time, " + ("the daylight where you are, " if face == "dm" else "") + "and the weather in your time zone's main city. <b>Just for show:</b> "
          + {"t2": "calendar events, steps, heart rate, and battery.", "r2": "calendar events, steps, and battery.", "gw": "steps, heart rate, and battery.", "dm": "steps and the battery meter."}[face]
          + (" Scroll the page or move the mouse to change the steps" + (", heart rate, and battery." if heart else " and the battery meter." if face == "dm" else " and battery.")))
    ko = ("<b>실제 값:</b> 지금 시각" + (", 낮과 밤의 길이" if face == "dm" else "") + ", 해당 시간대의 대표 도시 날씨. <b>예시:</b> "
          + ("일정, " if face in ("t2", "r2") else "") + "걸음 수" + (", 심박수" if heart else "") + (", 배터리 게이지" if face == "dm" else ", 배터리") + ". 화면을 스크롤하거나 마우스를 움직이면 "
          + ("걸음 수와 심박수가 올라가고 배터리가 줄어듭니다." if heart else "걸음 수가 올라가고 배터리 게이지가 줄어듭니다." if face == "dm" else "걸음 수가 올라가고 배터리가 줄어듭니다."))
    note = T(en, ko)
    return f'<div class="looks" role="group" aria-label="Look / 스타일">{bs}</div>\n  <div class="modes">{ring}{clock}</div>', f'<p class="livenote">{note}</p>'


# The live clock at the top of a face page. The middle is drawn by the face's own code (site.js, assets/live).
def live(face, h1, get):
    pick, note = looks(face)
    say = (T("Live preview of the watch face, showing your current time. The look, meter, and clock buttons below change it.", "현재 시각을 보여 주는 워치페이스 미리보기입니다. 아래의 스타일, 게이지, 시간제 버튼으로 모습을 바꿀 수 있습니다.") if face == "dm" else
           T("Live preview of the watch face, showing your current time. The look, ring, and clock buttons below change it.", "현재 시각을 보여 주는 워치페이스 미리보기입니다. 아래의 스타일, 링, 시간제 버튼으로 모습을 바꿀 수 있습니다."))
    return f'''<section class="live live-{face}">
  {h1}
  <p class="lget">{get}</p>
  <div class="lring" role="img" aria-labelledby="live-text"><span class="sr" id="live-text">{say}</span><canvas class="edge" aria-hidden="true"></canvas><div class="lface"><canvas class="screen-live" data-face="{face}" aria-hidden="true"></canvas></div></div>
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
        (YELLOW, ("Sun or moon", "해 또는 달"), ("Your hour hand. At night, the moon in its real phase", "시침처럼 시각을 가리킵니다. 밤에는 그날의 달 모양으로 바뀝니다")),
        (TEAL, ("Four complications", "컴플리케이션 네 칸"), (f"Pick any of {10 if t2 else 9} for each corner", f"모서리마다 {10 if t2 else 9}가지 중 하나를 선택")),
        (CYAN, ("Event arcs", "링의 일정"), ("Your calendar events, on the ring's dial (off by default)", "캘린더 일정을 시간에 맞춰 링 안쪽에 표시(기본 꺼짐)")),
        (WHITE, ("Seconds comet", "초침 혜성"), ("Glides when you look, then fades away", "시계를 볼 때 움직이다가 서서히 사라집니다")),
        (WHITE, ("Minute dot", "분 점"), ("Goes around once an hour", "한 시간에 한 바퀴")),
        (GREEN, ("Center dot", "가운데 점"), ("Turns into a ring if your phone disconnects. AM / PM in 12-hour mode", "휴대폰 연결이 끊기면 고리 모양으로 바뀝니다. 12시간 모드에서는 AM / PM 표시")),
        (GREEN, ("Outer ring", "바깥 링"), ("Battery ring or daylight ring", "배터리 링 또는 일광 링")),
        (GREY, ("Bottom row", "아랫줄"), ("Your next event, the weather, or anything the top row can show", "다음 일정, 날씨, 또는 윗줄에 넣을 수 있는 모든 것")),
    ]
    return [(c, p, y, a, b) for (c, a, b), p, y in zip(txt, pts, ys)]


def dm_calls():
    return [
        (WHITE, (118, 229), 20, ("Big dot-matrix time", "큰 도트 매트릭스 시간"), ("Hours over minutes, in the font all the faces use", "위에는 시, 아래에는 분. 모든 워치페이스에 사용하는 글꼴이 여기서 시작됐습니다")),
        (GREY, (142, 332), 48, ("Middle dash", "가운데 선"), ("Becomes AM / PM in 12-hour mode", "12시간 모드에서는 AM / PM 표시")),
        (YELLOW, (66, 440), 73, ("Three looks", "세 가지 스타일"), ("Dots, Scanline, or Bold", "도트, 스캔라인, 볼드")),
        (GREEN, (286, 154), 17, ("Meter", "게이지"), ("Battery or daylight", "배터리 또는 일광")),
        (WHITE, (404, 262), 42, ("Black or white", "검정 또는 흰색"), ("Set the left and right sides separately", "왼쪽과 오른쪽을 따로 설정")),
        (TEAL, (380, 392), 68, ("2 or 3 complications", "컴플리케이션 2~3칸"), ("You pick what each one shows", "칸마다 보여 줄 정보를 선택")),
    ]


def gw_calls():
    pts = [(194, 197), (63, 239), (99, 440), (195, 552), (398, 217), (252, 350), (426, 420), (318, 501)]
    ys = [15, 36, 61, 84, 15, 40, 63, 86]
    txt = [
        (GREEN, ("Top row", "윗줄"), ("Battery, weather, the date, or one of your watch's complications", "배터리, 날씨, 날짜, 또는 시계의 컴플리케이션")),
        (YELLOW, ("Sun or moon", "해 또는 달"), ("Your hour hand. At night, the moon in its real phase", "시침처럼 시각을 가리킵니다. 밤에는 그날의 달 모양으로 바뀝니다")),
        (TEAL, ("Four complications", "컴플리케이션 네 칸"), ("Built-in ones, or ones from your watch", "기본 컴플리케이션이나 시계에서 제공하는 컴플리케이션")),
        (WHITE, ("Seconds comet", "초침 혜성"), ("Goes around the edge once a minute", "1분에 한 바퀴씩 가장자리를 돕니다")),
        (WHITE, ("Minute dot", "분 점"), ("Goes around once an hour", "한 시간에 한 바퀴")),
        (GREEN, ("Center dot", "가운데 점"), ("Shows the battery color. AM / PM in 12-hour mode", "배터리 색으로 표시됩니다. 12시간 모드에서는 AM / PM 표시")),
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
    curve = "" if t2 else "<p>" + T("Your text follows the edge of the screen: along the top, and along the bottom like a smile. Every letter turns to face the center, and about 1.75 times as much fits as on a straight line. The battery, weather, and date stay straight.",
                                    "나만의 문구는 화면 가장자리를 따라 둥글게 나옵니다. 위쪽 문구는 위로, 아래쪽 문구는 아래로 휘어집니다. 직선일 때보다 글자가 약 1.75배 더 들어갑니다. 배터리, 날씨, 날짜는 직선으로 표시됩니다.") + "</p>"
    curve_shot = "" if t2 else shot(a + "rows_curve.png", T("Long text, top and bottom", "긴 문구, 위와 아래"))
    intro = (T("Made for the Pebble Time 2 (200 × 228, color). I adapted the round design to the rectangular screen, with the ring, sun, and seconds comet following its rounded corners.",
               "Pebble Time 2(200 × 228, 컬러)용입니다. 원형 디자인을 사각 화면에 맞게 옮겨, 링과 해, 초침 혜성이 둥근 모서리를 따라 움직입니다.")
             if t2 else
             T("Made for the Pebble Round 2 (260 × 260, color). The original round design, from the 2018 smartwatch and the Galaxy Watch 4 face.",
               "Pebble Round 2(260 × 260, 컬러)용입니다. 2018년에 디자인한 스마트워치와 갤럭시 워치 4 워치페이스에서 이어진 원형 디자인입니다."))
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
        "도트 매트릭스(기본)와 라운드 중에서 고를 수 있습니다. 도트 매트릭스에서는 시계 숫자와 작은 글씨를 각각 도트, 스캔라인(기본), 볼드로 바꿀 수 있습니다. 배경은 어두운 색과 밝은 색 두 가지입니다.")}</p>
  <div class="{cls}">
    {shot(a + "hero.png", T("Scanline", "스캔라인"))}
    {shot(a + "look_dots.png", T("Dots", "도트"))}
    {shot(a + "look_bold.png", T("Bold", "볼드"))}
    {shot(a + "look_rounded.png", T("Rounded", "라운드"))}
    {shot(a + "look_light.png", T("Light background", "밝은 배경"))}
    {shot(a + "colours.png", T("Your colors", "원하는 색상"))}
  </div>
  <p class="note">{(T("Colors: Hour, Minute, and each slot can be Auto (white on dark, black on light) or any of the 64 Pebble colors. Icons such as the RUNEN keep their own colors.",
                     "시와 분, 각 칸의 색은 자동으로 두거나 페블의 64가지 색 중에서 고를 수 있습니다. 자동일 때는 어두운 배경에서 흰색, 밝은 배경에서 검은색입니다. RUNKO 같은 아이콘의 색은 바뀌지 않습니다.")).replace("RUNEN", "runner, heart, and arrows" if t2 else "runner and arrows").replace("RUNKO", "달리는 사람, 하트, 화살표" if t2 else "달리는 사람, 화살표")}</p>
</section>

<section>
  <h2>{T("Complications", "컴플리케이션")}</h2>
  <p>{T("Each of the four slots (left and right, upper and lower) can show any of these, or nothing. The same one can go in more than one slot.",
        "컴플리케이션은 시계 화면에 표시하는 작은 정보입니다. 네 칸(왼쪽·오른쪽, 위·아래)마다 아래에서 하나씩 고르거나 비워 둘 수 있습니다. 같은 정보를 여러 칸에 넣어도 됩니다.")}</p>
  <div class="comps">{comp_html}</div>
  {"" if t2 else '<p class="note">' + T("No heart rate on the Round 2 (no sensor): its slot became the second clock.", "Round 2에는 심박 센서가 없어서, 심박수 대신 세계 시계를 넣었습니다.") + '</p>'}
</section>

<section>
  <h2>{T("Outer ring: battery or daylight", "바깥 링: 배터리 또는 일광")}</h2>
  <p>{T("<b>Battery</b> (default): the ring fills with the charge. Green down to 70%, fading to yellow at 30%, and to red at 10%. The battery icon, %, and center dot use the same color.",
        "<b>배터리</b>(기본): 남은 배터리만큼 링이 채워집니다. 70%까지는 초록이고, 30%에서 노랑, 10%에서 빨강이 됩니다. 배터리 아이콘과 숫자, 가운데 점도 같은 색으로 바뀝니다.")}</p>
  <p>{T("Turn on <b>Background ring</b> (off by default) and the used part stays as a gray ring, so you can see how much is gone as well as how much is left. It is only for the battery ring.",
        "<b>Background ring</b>(기본 꺼짐)를 켜면 사용한 부분이 회색으로 남아, 남은 양과 사용한 양을 함께 볼 수 있습니다. 배터리 링에서만 작동합니다.")}</p>
  <div class="{cls}">
    {shot(a + "bgring_off.png", T("45%, background ring off", "45%, 배경 링 끔"))}
    {shot(a + "bgring_on.png", T("Background ring on", "배경 링 켬"))}
    {shot(a + "bgring_light.png", T("On the light background", "밝은 배경에서"))}
  </div>
  <p>{T("<b>Daylight</b>: the ring becomes the whole day, noon at the top. Golden from sunrise to sunset, cobalt blue at night, pink around sunrise, and orange around sunset.",
        "<b>일광</b>: 링 전체가 하루 24시간을 나타내고, 맨 위가 정오입니다. 낮은 금색, 밤은 코발트 블루, 일출 무렵은 분홍색, 일몰 무렵은 주황색으로 표시합니다.")}</p>
  <p class="keynote ringnote">{T("<b>With the daylight ring, the hour marker (sun or moon) goes around once in 24 hours, not 12.</b> Noon is at the top, 6 PM on the right, midnight at the bottom, and 6 AM on the left. With the battery ring it moves like a normal 12-hour hand. The minute dot and the seconds comet are the same with both.",
        "<b>일광 링에서는 시 표시(해나 달)가 12시간이 아니라 24시간에 한 바퀴 돕니다.</b> 정오가 맨 위, 오후 6시가 오른쪽, 자정이 맨 아래, 오전 6시가 왼쪽입니다. 배터리 링에서는 일반 시침처럼 12시간에 한 바퀴 돕니다. 분 점과 초침 혜성은 두 링에서 똑같이 움직입니다.")}</p>
  <div class="{cls}">
    {shot(a + "daylight_0.png", T("07:31, just after sunrise", "07:31, 일출 직후"))}
    {shot(a + "daylight_1.png", T("13:05, day", "13:05, 낮"))}
    {shot(a + "daylight_2.png", T("22:40, night", "22:40, 밤"))}
  </div>
</section>

<section>
  <h2>{T("Rows above and below the time", "시간 위아래 줄")}</h2>
  <p>{T("Each row shows the battery icon and %, the weather in words, the date (WED 16 DEC or 16 DEC 2026), your next calendar event, your own text, or nothing.",
        "줄마다 배터리 아이콘과 잔량, 날씨 설명, 날짜(WED 16 DEC 또는 16 DEC 2026), 다음 일정, 나만의 문구 중 하나를 넣거나 비워 둘 수 있습니다.")}</p>
  <p>{T(f"Your text can be static (up to {'13' if t2 else '12'} characters always fit) or scroll (up to 64): it glides once round and stops where it started, when the backlight turns on, on a wrist flick, all the time, or every 1 / 5 / 10 minutes. Korean, Japanese, and emoji work too.",
        f"문구는 고정하거나 흐르게 할 수 있습니다. 고정하면 {'13' if t2 else '12'}자까지, 흐르게 하면 64자까지 넣을 수 있습니다. 흐르는 문구는 백라이트가 켜질 때나 손목을 흔들 때, 또는 1 / 5 / 10분마다 한 번 지나간 뒤 처음 자리에 멈춥니다. 계속 흐르게 할 수도 있습니다. 한글, 일본어, 이모지도 사용할 수 있습니다.")}</p>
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
        "일정을 보여 주는 방법은 두 가지입니다. 하나만 켜도 되고 둘 다 켜도 됩니다. 처음에는 모두 꺼져 있습니다.")}</p>
  <p>{T("<b>Next calendar event</b> goes in the row above or below the time: when it starts and its name, up to 24 hours ahead. Long names scroll like your own text, and Korean names work too.",
        "<b>Next calendar event</b>는 시간 위나 아래 줄에 다음 일정을 표시합니다. 24시간 안에 시작하는 일정의 시작 시각과 이름이 나옵니다. 이름이 길면 나만의 문구처럼 흐르고, 한글 이름도 표시할 수 있습니다.")}</p>
  <p>{T("<b>Event arcs</b> draws your events as thin arcs just inside the ring. With the battery ring they show the next 12 hours, like a normal clock. With the daylight ring they show the next 24 hours, with noon at the top.",
        "<b>Event arcs</b>는 일정을 링 바로 안쪽에 얇은 곡선으로 표시합니다. 배터리 링에서는 일반 시계처럼 다음 12시간을, 일광 링에서는 정오가 맨 위인 다음 24시간을 보여 줍니다.")}</p>
  <div class="{cls}">
    {shot(a + "events_battery.png", T("Next event below, arcs for 12 hours", "아래에 다음 일정, 링에 12시간 일정"))}
    {shot(a + "events_daylight.png", T("Arcs on the daylight ring, 24 hours", "일광 링에 표시한 24시간 일정"))}
    {shot(a + "events_light.png", T("On the light background", "밝은 배경에서"))}
    {shot(a + "events_korean.png", T("A Korean event name", "한글 일정 이름"))}
  </div>
  <p class="note">{T("Events come from the calendars turned on in the Pebble app (2.0 or later), such as Google Calendar on your phone, and go only to your watch. All-day events are not shown. A new event can take a few minutes to appear. If the row says No calendar, allow Calendar for the face in the Pebble app.",
                     "일정은 페블 앱(2.0 이상)에서 켜 둔 캘린더(예: 휴대폰의 Google 캘린더)에서 가져와 시계로만 보냅니다. 종일 일정은 표시하지 않습니다. 새로 추가한 일정은 몇 분 뒤에 나타날 수 있습니다. No calendar라고 나오면 페블 앱에서 이 워치페이스의 캘린더 권한을 허용해 주세요.")}</p>
</section>

<section>
  <h2>{T("Seconds comet", "초침 혜성")}</h2>
  <div class="anatomy">
    <img src="{a}comet.webp" alt="" class="screen" loading="lazy">
    <div>
      <p>{T("The seconds run round the edge as a comet with a fading tail. By default it glides for 10 seconds when you flick your wrist or the light comes on, then fades away until you look again. That saves a lot of battery compared with gliding all day.",
            "초는 꼬리가 점점 흐려지는 혜성으로 표시되어 가장자리를 돕니다. 기본 설정에서는 손목을 흔들거나 라이트가 켜질 때 나타나 10초 동안 부드럽게 움직이다가 서서히 사라집니다. 하루 종일 움직이는 것보다 배터리를 훨씬 적게 사용합니다.")}</p>
      <ul>
        <li>{T("<b>Always gliding</b> — smooth all day, uses a lot of battery.", "<b>항상 부드럽게</b> — 하루 종일 움직이며, 배터리를 많이 사용합니다.")}</li>
        <li>{T("<b>Gliding when lit or flicked</b> — the default.", "<b>라이트가 켜지거나 손목을 흔들 때</b> — 기본 설정.")}</li>
        <li>{T("<b>Moves every second</b> — steps like a ticking hand, uses more battery.", "<b>1초마다</b> — 일반 초침처럼 1초에 한 칸씩 움직이며, 배터리를 더 사용합니다.")}</li>
        <li>{T("<b>Off</b> — saves the most battery.", "<b>끄기</b> — 배터리를 가장 많이 아낄 수 있습니다.")}</li>
      </ul>
    </div>
  </div>
</section>

<section>
  <h2>{T("When the time changes", "시간이 바뀔 때")}</h2>
  <p>{T("The big dot-matrix digits can move for half a second when they change: <b>Slide up</b> rolls the old digit out at the top while the new one follows from below, and <b>Dissolve</b> flips the dots one by one. Only the digits that change move. Off by default, because it uses a little more battery.",
        "큰 도트 매트릭스 숫자가 바뀔 때 0.5초짜리 애니메이션을 넣을 수 있습니다. <b>Slide up</b>은 이전 숫자가 위로 올라가고 새 숫자가 아래에서 따라 올라옵니다. <b>Dissolve</b>는 점이 하나씩 바뀝니다. 바뀌는 숫자만 움직입니다. 배터리를 조금 더 사용하기 때문에 처음에는 꺼져 있습니다.")}</p>
  <div class="shots">
    {shot(a + "change_slide.webp", T("Slide up, 9:59 → 10:00", "Slide up, 9:59 → 10:00"))}
    {shot(a + "change_dissolve.webp", T("Dissolve", "Dissolve"))}
  </div>
</section>

<section>
  <h2>{T("Settings", "설정")}</h2>
  <p>{T("Open the face's settings in the Pebble app on your phone.", "휴대폰의 페블 앱에서 워치페이스 설정을 여세요.")}</p>
  <ul class="cols">
    <li>{T("Style, clock digits, time change animation, background, outer ring, background ring, event arcs, seconds comet", "스타일, 시계 숫자, 시간이 바뀔 때의 애니메이션, 배경, 바깥 링, 배경 링, 링의 일정 표시, 초침 혜성")}</li>
    <li>{T("Four complication slots, their colors, Complication Text Style, moon text", "컴플리케이션 네 칸과 색상, 글씨 스타일(Complication Text Style), 달 표시 방식")}</li>
    <li>{T("Top and bottom rows, your texts, when scrolling text moves", "위아래 줄, 나만의 문구, 문구가 흐르는 때")}</li>
    <li>{T("Hour and minute colors, 12 / 24 hour, leading zero", "시·분 색상, 12 / 24시간, 시 앞의 0")}</li>
    <li>{T("Second clock city and label", "세계 시계의 도시와 표시 이름")}</li>
    <li>{T("Celsius or Fahrenheit", "섭씨 또는 화씨")}</li>
  </ul>
  <p class="note">{T("<b>Permissions:</b> the Pebble app asks for Location and Internet (weather and tide, and the settings page's Korean font), Health (HEALTH_EN), and Calendar (only for the event options). If the weather or steps stop after updating to 1.18.0 or later, allow them on the face's page in the Pebble app.".replace("HEALTH_EN", "steps and heart rate" if t2 else "steps"),
                     "<b>권한:</b> 페블 앱이 위치와 인터넷(날씨와 조석, 설정 화면의 한글 글꼴), 건강(HEALTH_KO), 캘린더(일정 옵션에만 사용) 권한을 요청합니다. 1.18.0 이상으로 업데이트한 뒤 날씨나 걸음 수가 나오지 않으면, 페블 앱의 워치페이스 화면에서 권한을 허용해 주세요.".replace("HEALTH_KO", "걸음 수와 심박수" if t2 else "걸음 수"))}</p>
  <p class="note">{T("The weather, high / low, sun times, and tide come from Open-Meteo (free, no account) using your phone's location. The tide is only fetched while a slot shows it, and is not for navigation.",
                     "날씨, 최고/최저 기온, 일출·일몰, 조석은 휴대폰 위치를 기준으로 Open-Meteo에서 받아옵니다(무료, 계정 불필요). 조석은 화면에 표시할 때만 받아옵니다. 항해용으로는 사용하지 마세요.")}</p>
</section>
'''
    fname = "time-2.html" if t2 else "round-2.html"
    return page(fname, f"{name} — YC Watchfaces", f"{name} — YC 워치페이스", body, f"{name}: features, complications, and settings.", live(key, "<h1>" + name.replace("Time 2", '<span class="hl">Time 2</span>').replace("Round 2", '<span class="hl">Round 2</span>') + "</h1>", f'<a class="btn" href="{store}" target="_blank" rel="noopener">{T("Get it on the Pebble app store ↗", "페블 앱 스토어에서 받기 ↗")}</a>'))


# ---------------------------------------------------------------------------------------------
# Dot Matrix Face
COMPS_DM = [
    (("Date", "날짜"), ("Month, day, and weekday (only the first Date slot shows the weekday).", "월, 일, 요일입니다. 요일은 첫 번째 날짜 칸에만 나옵니다.")),
    (("Steps", "걸음 수"), ("Steps today: 842, 8.4K, 12K …", "오늘 걸음 수: 842, 8.4K, 12K …")),
    (("Heart rate", "심박수"), ("The latest reading from the Time 2's sensor. While shown, the face asks for a reading every 10 minutes.", "Time 2 센서로 가장 최근에 잰 값입니다. 화면에 표시하는 동안에는 10분마다 새로 측정합니다.")),
    (("Battery", "배터리"), ("Charge left in %.", "남은 배터리를 %로 표시합니다.")),
    (("Temperature", "기온"), ("Where you are, every 30 minutes.", "현재 위치의 기온을 30분마다 받아옵니다.")),
    (("Weather", "날씨"), ("A dot-matrix icon (sun, moon, cloud, fog, rain, snow, storm …) with the temperature.", "도트 매트릭스 아이콘(해, 달, 구름, 안개, 비, 눈, 폭풍 …)과 기온을 함께 표시합니다.")),
    (("Sleep", "수면"), ("Hours slept last night.", "지난밤에 잔 시간입니다.")),
    (("Sunrise / sunset", "일출 / 일몰"), ("RISE or SET and the time of the next one.", "일출(RISE)과 일몰(SET) 중 먼저 오는 쪽의 시각입니다.")),
    (("Time to sunrise / sunset", "일출·일몰까지"), ("The sun on the horizon with an arrow (up: sunrise next) and the time left: 2:14, or 13H from 10 hours on.", "지평선 위의 해와 화살표, 남은 시간을 표시합니다. 화살표가 위를 향하면 다음은 일출입니다. 남은 시간은 2:14처럼 나오고, 10시간 이상이면 13H처럼 나옵니다.")),
    (("High", "최고"), ("Today's highest temperature.", "오늘의 최고 기온입니다.")),
    (("Low", "최저"), ("Today's lowest temperature.", "오늘의 최저 기온입니다.")),
    (("Moon phase", "달의 위상"), ("Tonight's moon (the dark side as a dotted outline) and % lit. Mirrored south of the equator.", "오늘 밤의 달 모양과 밝은 부분의 비율(%)입니다. 어두운 쪽은 점선으로 표시하고, 남반구에서는 좌우가 바뀝니다.")),
    (("Tide", "조석"), ("By the sea: the water level in an open box, LOW / MID / HIGH, and an arrow for rising or falling. Inland it shows --.", "바닷가에서는 상자 안의 물 높이와 LOW / MID / HIGH, 물이 들어오는지 나가는지를 화살표로 표시합니다. 내륙에서는 --로 나옵니다.")),
    (("Second clock", "세계 시계"), ("A city's 3-letter code, its time and AM / PM.", "세 글자 도시 코드와 그 도시의 시각, AM / PM입니다.")),
]


def dot_matrix():
    dm_comp_html = "".join(
        f'<figure class="comp"><img src="assets/dm/comp_{i}.png" alt="" loading="lazy"><figcaption><b>{T(*n)}</b>{T(*d)}</figcaption></figure>'
        for i, (n, d) in enumerate(COMPS_DM))
    body = f'''
<section class="ighead">
  <p class="igintro">{T("Made for the Pebble Time 2 (200 × 228, color). The first of the faces, and where the dot-matrix font was made.",
          "Pebble Time 2(200 × 228, 컬러)용입니다. 처음으로 만든 페블 워치페이스로, 도트 매트릭스 글꼴도 여기에서 시작했습니다.")}</p>
  <div class="igcard">
    {infographic("assets/dm/watch.webp", (462, 680), "Dot Matrix Face", dm_calls(), (-90, -90, -90, 40, 90, 90))}
    <p class="links"><a class="btn" href="{STORE_DM}" target="_blank" rel="noopener">{T("Get it on the Pebble app store ↗", "페블 앱 스토어에서 받기 ↗")}</a> <span class="meta">v1.4.2</span></p>
  </div>
</section>

<section>
  <h2>{T("From layout to watch", "레이아웃이 시계가 되기까지")}</h2>
  <div class="origin">
    <figure><img src="assets/dm/layout.png" alt=""><figcaption>{T("The original layout, made in InDesign (200 × 228)", "InDesign으로 만든 첫 레이아웃 (200 × 228)")}</figcaption></figure>
    <figure><img src="assets/dm/default.png" alt=""><figcaption>{T("The face on the watch", "시계에서 작동하는 모습")}</figcaption></figure>
  </div>
</section>

<section>
  <h2>{T("Looks", "스타일")}</h2>
  <p>{T("The clock digits, the complications, and the meter can each have their own look (since 1.4.0):", "시계 숫자, 컴플리케이션, 게이지의 스타일을 각각 고를 수 있습니다(1.4.0부터).")}</p>
  <ul>
    <li>{T("<b>Dots</b> (default): clean little squares with a gap around each.", "<b>도트</b>(기본): 작은 정사각형 점을 간격을 두고 찍습니다.")}</li>
    <li>{T("<b>Scanline</b>: each row of dots joins into a line.", "<b>스캔라인</b>: 점이 가로로 이어져 선이 됩니다.")}</li>
    <li>{T("<b>Bold</b>: solid blocks.", "<b>볼드</b>: 빈틈없이 꽉 찬 블록입니다.")}</li>
  </ul>
  <p>{T("In Scanline and Bold the meter's two columns become one bar.", "스캔라인과 볼드에서는 게이지의 두 줄이 하나의 막대로 합쳐집니다.")}</p>
  <div class="shots">
    {shot("assets/dm/look_dots.png", T("Dots", "도트"))}
    {shot("assets/dm/look_scanline.png", T("Scanline", "스캔라인"))}
    {shot("assets/dm/look_bold.png", T("Bold", "볼드"))}
    {shot("assets/dm/black.png", T("All black, 12-hour", "모두 검정, 12시간"))}
    {shot("assets/dm/white.png", T("All white", "모두 흰색"))}
  </div>
</section>

<section>
  <h2>{T("Complications", "컴플리케이션")}</h2>
  <p>{T("Choose 2 or 3 complications, and for each slot any of these, or nothing. All of them use the same short letters, up to four characters, centered. Empty slots are skipped and the space is shared out evenly.",
        "컴플리케이션은 시계 화면에 표시하는 작은 정보로, 두 개나 세 개를 넣을 수 있습니다. 칸마다 아래에서 하나씩 고르거나 비워 둘 수 있습니다. 글자는 최대 네 자이며, 높이를 맞춰 가운데에 정렬합니다. 빈칸이 있으면 나머지 간격을 고르게 맞춥니다.")}</p>
  <div class="comps">{dm_comp_html}</div>
  <p class="note">{T("Times in complications are always 12-hour (7:24, and 1039 without the colon from 10 to 12 o'clock): a 24-hour time from 20:00 on would be wider than the 17-dot column. The main clock still follows your 12 / 24-hour setting.",
                     "컴플리케이션의 시각은 항상 12시간제로 나옵니다(7:24, 10–12시는 콜론 없이 1039). 24시간제에서는 20:00부터 글자가 칸보다 넓어지기 때문입니다. 큰 시계는 12 / 24시간 설정에 따라 바뀝니다.")}</p>
  <div class="shots">
    {shot("assets/dm/comp_sun_daylight.png", T("Sunset · time to sunset · high", "일몰 · 일몰까지 · 최고"))}
    {shot("assets/dm/comp_moon_tide.png", T("Low · moon · tide", "최저 · 달 · 조석"))}
    {shot("assets/dm/comp_city_two.png", T("Two: second clock · heart rate", "두 개: 세계 시계 · 심박수"))}
  </div>
</section>

<section>
  <h2>{T("Meter: battery or daylight", "게이지: 배터리 또는 일광")}</h2>
  <p>{T("<b>Battery</b> (default): green from the bottom for the charge left, red above for what is used.",
        "<b>배터리</b>(기본): 아래쪽 초록은 남은 양, 위쪽 빨강은 사용한 양입니다.")}</p>
  <p>{T("<b>Daylight</b> (1.4.0): the 56 rows become 24 hours, midnight at the top. Yellow from sunrise to sunset, cobalt blue at night, pink around sunrise, and orange around sunset, the same colors as the YC faces' daylight ring. The time now is one bright row. Until the phone has sent today's sun times, 06:00 and 18:00 are used.",
        "<b>일광</b>(1.4.0): 게이지의 56줄이 24시간을 나타내고, 맨 위가 자정입니다. 낮은 노란색, 밤은 코발트 블루, 일출 무렵은 분홍색, 일몰 무렵은 주황색입니다. 지금 시각은 밝은 줄로 표시합니다. 휴대폰에서 오늘의 일출·일몰 시각을 받기 전에는 06:00과 18:00을 기준으로 합니다.")}</p>
  <div class="shots">
    {shot("assets/dm/default.png", T("Battery, 72%", "배터리, 72%"))}
    {shot("assets/dm/meter_15.png", T("Battery, 15%", "배터리, 15%"))}
    {shot("assets/dm/meter_day.png", T("Daylight, 10:09", "일광, 10:09"))}
  </div>
</section>

<section>
  <h2>{T("Change animation", "바뀔 때 애니메이션")}</h2>
  <p>{T("Only what changes moves, for about half a second: a time digit, AM / PM, a line of text or an icon. <b>Scroll</b> (default) rolls the old dots up a dot row at a time while the new ones come up from below. <b>Dissolve</b> flips each dot from old to new at its own random moment. Or turn it off.",
        "시간 숫자, AM / PM, 글자, 아이콘 중 바뀌는 부분만 약 0.5초 동안 움직입니다. <b>스크롤</b>(기본)은 이전 점이 한 줄씩 위로 올라가고 새 점이 아래에서 올라옵니다. <b>디졸브</b>는 점이 제각각 다른 순간에 바뀝니다. 애니메이션을 끌 수도 있습니다.")}</p>
  <div class="shots">
    {shot("assets/dm/anim_scroll.png", T("Scroll, halfway: 10:09 → 10:10", "스크롤, 중간: 10:09 → 10:10"))}
    {shot("assets/dm/anim_dissolve.png", T("Dissolve, halfway", "디졸브, 중간"))}
  </div>
</section>

<section>
  <h2>{T("Settings", "설정")}</h2>
  <p>{T("Open the face's settings in the Pebble app on your phone.", "휴대폰의 페블 앱에서 워치페이스 설정을 여세요.")}</p>
  <ul class="cols">
    <li>{T("Number of complications (2 or 3) and what each slot shows", "컴플리케이션 수(2개 또는 3개)와 칸마다 표시할 정보")}</li>
    <li>{T("Second clock city (28 cities, daylight saving included)", "세계 시계 도시 (28개 도시, 서머타임 포함)")}</li>
    <li>{T("Meter: battery or daylight", "게이지: 배터리 또는 일광")}</li>
    <li>{T("Dots, Scanline or Bold for the clock, complications, and meter", "시계, 컴플리케이션, 게이지의 스타일: 도트, 스캔라인, 볼드")}</li>
    <li>{T("Left and right panels: black or white", "왼쪽, 오른쪽 패널: 검정 또는 흰색")}</li>
    <li>{T("Change animation: scroll, dissolve or off", "바뀔 때 애니메이션: 스크롤, 디졸브, 끄기")}</li>
    <li>{T("12 / 24 hour, leading zero", "12 / 24시간, 시 앞의 0")}</li>
    <li>{T("Celsius or Fahrenheit", "섭씨 또는 화씨")}</li>
  </ul>
  <p class="note">{T("The weather, high / low, sun times, and tide come from Open-Meteo (free, no account) using your phone's location, and are only fetched while a slot (or the daylight meter) shows them. The moon is worked out on the watch. The tide is not for navigation.",
                     "날씨, 최고/최저 기온, 일출·일몰, 조석은 휴대폰 위치를 기준으로 Open-Meteo에서 받아옵니다(무료, 계정 불필요). 화면에 표시할 때만 받아오며, 달의 위상은 시계가 직접 계산합니다. 조석 정보는 항해용으로 사용하지 마세요.")}</p>
</section>

<section>
  <h2>{T("What came next", "다음 워치페이스")}</h2>
  <p>{T("The same dot font went into the <a href=\"round-2.html\">YC Round 2 Watchface</a> and the <a href=\"time-2.html\">YC Time 2 Watchface</a>, where it gained scanline and bold looks.",
        "같은 도트 글꼴이 <a href=\"round-2.html\">YC Round 2 Watchface</a>와 <a href=\"time-2.html\">YC Time 2 Watchface</a>로 이어졌고, 여기에서 스캔라인과 볼드 스타일이 추가되었습니다.")}</p>
</section>
'''
    return page("dot-matrix.html", "Dot Matrix Face — YC Watchfaces", "Dot Matrix Face — YC 워치페이스", body, "Dot Matrix Face: the first YC Pebble watchface, where the dot-matrix font started. Features, complications, and settings.", live("dm", '<h1><span class="hl">Dot Matrix</span> Face</h1>', f'<a class="btn" href="{STORE_DM}" target="_blank" rel="noopener">{T("Get it on the Pebble app store ↗", "페블 앱 스토어에서 받기 ↗")}</a>'))


# ---------------------------------------------------------------------------------------------
# How it's made (file name kept so old links still work)
def how():
    items = [
        (T("Where the dot-matrix font came from", "도트 매트릭스 글꼴의 시작"),
         T("The first Pebble face started with a layout drawn in InDesign for the Time 2: big stacked digits made of dots, a red / green battery stripe, and space for complications. The digits came from PixelFonts by mcer12, a 3D 21 × 11 bold dot font. Each glyph was turned into a grid of cells in C, so the watch draws every dot itself instead of using a font file, and the dot size, spacing, and look are all up to the code. The Dot Matrix Face was built on it first; the same digits and letters are now in all four faces.",
           "첫 페블 워치페이스는 InDesign으로 그린 Time 2 레이아웃에서 시작했습니다. 큰 도트 숫자를 위아래로 쌓고, 빨강과 초록으로 된 배터리 줄과 컴플리케이션 자리를 넣었습니다. 숫자는 mcer12의 PixelFonts 중 3D 21 × 11 볼드 도트 글꼴을 바탕으로 했습니다. 글자를 격자 데이터로 바꿔 C 코드에 넣었기 때문에, 시계가 글꼴 파일 없이 점을 하나씩 직접 그립니다. 점의 크기와 간격, 모양도 코드에서 바꿀 수 있습니다. 도트 매트릭스 워치페이스에 처음 사용했고, 지금은 갤럭시 워치용까지 네 워치페이스 모두 같은 글자를 사용합니다."),
         "assets/dm/layout.png", "assets/dm/default.png"),
        (T("From one design to two screens", "디자인 하나를 두 가지 화면에"),
         T("The Round 2 face is the original round layout. For the Time 2, everything that went around the edge (the ring, the sun and moon, the minute dot, and the comet) follows a rounded rectangle instead: a clock angle is turned into the point where a hand at that angle would cross the track, so 3 o'clock is still the middle of the right edge. The screen's corners are rounded a little tighter than the ring.",
           "원래의 원형 레이아웃은 Round 2에 사용했습니다. Time 2에서는 가장자리를 도는 링, 해와 달, 분 점, 혜성이 모두 둥근 사각형을 따라 움직입니다. 시곗바늘을 테두리까지 길게 늘였을 때 닿는 자리에 표시하기 때문에, 3시는 그대로 오른쪽 가운데입니다. 화면 모서리는 링보다 조금 덜 둥글게 했습니다."),
         "assets/t2/hero.png", "assets/r2/hero.png"),
        (T("Dot-matrix digits in three looks", "세 가지 스타일의 도트 매트릭스 숫자"),
         T("Every digit and letter is a grid of cells. The same grid is drawn as small dots with gaps, as scanlines (solid across, a gap between rows, like an old LCD) or as solid blocks, so one font gives three looks and the digits never move. The small text uses 9- and 5-dot pixel fonts.",
           "숫자와 글자는 모두 격자 데이터입니다. 같은 격자를 떨어진 점으로 그리면 도트, 가로로 이어 그리면 옛날 LCD 같은 스캔라인, 빈틈없이 채우면 볼드가 됩니다. 글꼴 하나로 세 가지 스타일을 만들 수 있고, 스타일을 바꿔도 숫자의 위치는 그대로입니다. 작은 글씨는 높이가 9도트와 5도트인 픽셀 글꼴입니다."),
         "assets/t2/look_dots.png", "assets/t2/look_bold.png"),
        (T("Korean and emoji on a watch with English-only fonts", "영문 글꼴만 있는 시계에 한글과 이모지 표시하기"),
         T("The watch fonts only have English letters, numbers, and symbols. So when your text has anything else, the settings page (running in the phone's browser) draws it with the Galmuri pixel font into a small one-bit picture, column by column, and the phone sends it to the watch in 192-byte parts. The watch stores it and draws it in the chosen text look, like any other text.",
           "시계에 넣은 글꼴에는 영문, 숫자, 기호만 있습니다. 문구에 다른 글자가 있으면 휴대폰의 설정 페이지에서 갈무리 픽셀 글꼴을 사용해 작은 흑백 그림으로 바꿉니다. 휴대폰은 이 그림을 192바이트씩 나눠 시계로 보냅니다. 시계는 받은 그림을 저장해 두고, 다른 글씨와 같은 스타일로 표시합니다."),
         "assets/t2/rows_korean.png", "assets/r2/rows_korean.png"),
        (T("The daylight ring", "일광 링"),
         T("Sunrise and sunset come with the weather. The ring is drawn as night all around, the day on top of it, then the 30 minutes either side of sunrise and sunset. Noon sits at the top, so the sun climbs the left side in the morning and comes down the right in the evening. One set of colors works on both the dark and the light background.",
           "일출과 일몰 시각은 날씨와 함께 받아옵니다. 링 전체를 밤 색으로 칠하고 그 위에 낮을, 다시 그 위에 일출·일몰 전후 30분을 그립니다. 맨 위가 정오라서, 해는 아침에 왼쪽에서 올라가고 저녁에 오른쪽으로 내려갑니다. 어두운 배경과 밝은 배경에서 같은 색을 사용합니다."),
         "assets/t2/daylight_0.png", "assets/r2/daylight_2.png"),
        (T("Tide without a tide table", "조석표 없이 조석 표시하기"),
         T("While a slot shows the tide, the phone asks Open-Meteo's marine data for the sea level where you are, hour by hour for about three days, finds the highs and lows (refined between the hours), and sends just their times. The watch does the rest: between a high and a low the water follows half a cosine, the top quarter reads HIGH, the bottom quarter LOW, the rest MID, and the next event tells it whether the water is rising. It keeps working for a day or two without the phone.",
           "조석을 화면에 넣으면 휴대폰이 Open-Meteo에서 현재 위치의 해수면 높이를 약 3일 치 받아옵니다. 이 값으로 만조와 간조 시각을 계산해 시계로 보내고, 나머지는 시계가 처리합니다. 만조와 간조 사이의 물 높이를 코사인 곡선으로 계산해 높은 쪽 4분의 1은 HIGH, 낮은 쪽 4분의 1은 LOW, 나머지는 MID로 표시합니다. 다음에 만조가 오는지 간조가 오는지에 따라 화살표 방향도 정합니다. 휴대폰 없이도 하루 이틀은 계속 볼 수 있습니다."),
         "assets/t2/moon_tide.png", "assets/r2/moon_tide.png"),
        (T("Tested before the watch", "시계에 올리기 전에 테스트"),
         T("The drawing code also builds on a normal computer against a stand-in for the Pebble SDK. Every change renders test frames and checks hundreds of things: nothing touches the edge tracks, the time stays centered, the widest dates and values fit, the colors fade the right way, each tide state looks different, the phone code sends the right messages. The settings page is tested in a real browser. Then it goes to the emulator and the watch.",
           "화면을 그리는 코드는 일반 컴퓨터에서도 실행할 수 있습니다. 코드를 바꿀 때마다 테스트 화면을 그려 수백 가지 항목을 확인합니다. 글자가 링을 가리지 않는지, 시간이 가운데에 있는지, 가장 긴 날짜와 값도 들어가는지, 색이 제대로 바뀌는지, 조석 상태가 구분되는지, 휴대폰이 올바른 메시지를 보내는지 등입니다. 설정 페이지는 실제 브라우저에서 테스트하고, 마지막으로 에뮬레이터와 실제 시계에서 확인합니다."),
         None, None),
        (T("Back to the Galaxy Watch", "다시 갤럭시 워치로"),
         T("Someone with a Galaxy Watch 8 saw the Pebble faces and wanted one. A Pebble face is a C program, but Wear OS doesn't let a face run its own code: it is a layout described in XML, and the watch draws it. So the round design was written again from scratch in that format. The dot-matrix glyphs became small font files, one set for each look, made from the same grid of cells. The seconds comet went back to the edge of the screen, with its length, thickness, and fade measured from the 2018 Illustrator file.",
           "페블 워치페이스를 본 갤럭시 워치 8 사용자의 요청으로 시작했습니다. 페블 워치페이스는 C로 만든 프로그램이지만, Wear OS 워치페이스는 코드를 실행할 수 없고 XML로 작성한 레이아웃을 시계가 대신 그립니다. 그래서 원형 디자인을 이 형식에 맞춰 처음부터 다시 만들었습니다. 도트 매트릭스 글자는 같은 격자를 사용해 스타일마다 작은 글꼴 파일로 만들었습니다. 초침 혜성은 원래대로 화면 맨 가장자리에 두고, 길이와 두께, 흐려지는 정도를 2018년 Illustrator 파일에 맞췄습니다."),
         "assets/gw/hero.webp", "assets/gw/mixed.webp"),
        (T("Sunrise without the phone", "휴대폰 없이 일출·일몰 계산하기"),
         T("On the Pebble, the phone sends the sunrise and sunset times. On Wear OS, a complication can show the next one, but the ring can't use it, and the face isn't told where it is. It does know the date and the time zone, so the daylight ring works the times out on the watch: how far north or south the sun is that day, then how long it stays up at that latitude. The place is a point in the middle of the time zone, or the nearest of 24 cities. Checked against an astronomy library through a whole year, the cities came out within about 5 minutes.",
           "페블에서는 휴대폰이 일출·일몰 시각을 보내 줍니다. Wear OS에서는 컴플리케이션으로 다음 일출이나 일몰을 볼 수 있지만, 링에는 그 값을 사용할 수 없고 워치페이스가 현재 위치를 알 수도 없습니다. 하지만 날짜와 시간대는 알 수 있어서 시계가 직접 계산하게 했습니다. 날짜로 태양의 위치를 구하고, 위도에 따라 낮의 길이를 계산합니다. 위치는 시간대의 가운데쯤으로 정하거나, 24개 도시 중 가까운 곳을 고를 수 있습니다. 1년 치 결과를 천문 계산 라이브러리와 비교했을 때, 도시별 오차는 약 5분 이내였습니다."),
         "assets/gw/day_0.webp", "assets/gw/day_2.webp"),
    ]
    # Where the design came from: one watch screen that changes shape as you scroll through the stages.
    # (year, screen shape, pictures on the screen, title, text, tools)
    stages = [
        ("2018", "round", ["assets/origin/2018-screen.png", "assets/origin/2018-watch.webp"], T("A school assignment", "학교 과제"),
         T("A round smartwatch for a summer design assignment. Big hours stacked over big minutes, small readouts on both sides. The YC faces still use that layout.",
           "여름 방학 과제로 디자인한 원형 스마트워치입니다. 가운데에 시와 분을 크게 쌓고, 양옆에 작은 정보를 넣었습니다. YC 워치페이스는 지금도 이 레이아웃을 사용합니다."),
         "Fusion 360 · Illustrator"),
        ("2023", "round", ["assets/origin/2023-rounded.webp", "assets/origin/2023-dots.webp"], T("On a real watch", "실제 시계에서 작동"),
         T("The same screen, rebuilt for a Galaxy Watch 4 in two versions: rounded and dot digits. Those became the two styles of the YC faces.",
           "같은 화면을 갤럭시 워치 4용으로 다시 만들었습니다. 라운드와 도트 숫자 두 가지 버전을 만들었고, 이 두 가지가 지금 YC 워치페이스의 스타일이 되었습니다."),
         "WatchFace Studio"),
        ("2026", "square", ["assets/dm/default.png"], T("The first Pebble face", "첫 페블 워치페이스"),
         T("The Dot Matrix Face, a new layout for the rectangular Time 2: stacked digits, a battery stripe, and complications beside it. The dot-matrix font started here.",
           "사각형인 Time 2에 맞춰 새로 만든 Dot Matrix Face입니다. 숫자를 위아래로 쌓고, 그 옆에 배터리 줄과 컴플리케이션을 넣었습니다. 도트 매트릭스 글꼴도 이때 만들었습니다."),
         "InDesign · C"),
        ("2026", "round", ["assets/r2/hero.png"], T("The round layout returns", "다시 원형 레이아웃으로"),
         T("The 2018 layout and the new font come together for the Pebble Round 2.",
           "2018년의 레이아웃에 새 도트 매트릭스 글꼴을 더해 Pebble Round 2용으로 만들었습니다."),
         "C · JavaScript"),
        ("2026", "rect", ["assets/t2/hero.png"], T("Round design, square screen", "원형 디자인을 사각 화면에"),
         T("On the Time 2, the ring, the sun, and the seconds comet follow the rounded corners instead of a circle.",
           "Time 2에서는 링과 해, 초침 혜성이 화면의 둥근 모서리를 따라 움직입니다."),
         "C · JavaScript"),
        ("2026", "round", ["assets/gw/hero.webp"], T("Back to the Galaxy Watch", "다시 갤럭시 워치로"),
         T("Someone with a Galaxy Watch 8 wanted one, so the design went back to where it first ran, written again from scratch. <a href=\"galaxy-watch.html\">See the face →</a>",
           "갤럭시 워치 8 사용자의 요청으로, 처음 만들었던 갤럭시 워치용을 다시 만들었습니다. 코드는 처음부터 새로 작성했습니다. <a href=\"galaxy-watch.html\">워치페이스 보기 →</a>"),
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
        ("t2/colours", "1.9.0", T("A different color for the hour", "시 숫자만 다른 색으로"),
         T("Went further than the hour: the hour, the minute, and every complication now each take any of the 64 Pebble colors.",
           "시뿐 아니라 분과 모든 컴플리케이션에 각각 페블의 64가지 색을 지정할 수 있게 했습니다.")),
        ("t2/sun_set", "1.10.0", T("High / low, sun times, and time to sunset", "최고/최저 기온, 일출·일몰 시각, 일몰까지 남은 시간"),
         T("I asked what the sun times were for. The answer was photography: planning around golden hour. All three became complications, including the countdown.",
           "일출·일몰 시각이 필요한 이유를 물었더니, 사진 찍기 좋은 골든 아워를 맞추기 위해서라고 했습니다. 그래서 남은 시간까지 세 가지를 모두 컴플리케이션으로 추가했습니다.")),
        ("t2/rows_text", "1.11.0", T("The battery is shown twice", "배터리가 두 번 나와요"),
         T("The ring already showed it, so the icon at the top was wasted space. I asked what should go there instead, and the row became a choice: battery, weather, your own text, or nothing.",
           "링에 이미 배터리가 나오니 위쪽 아이콘은 없어도 된다는 의견이었습니다. 대신 무엇을 넣으면 좋을지 물어본 뒤, 배터리, 날씨, 나만의 문구 중 하나를 넣거나 비워 둘 수 있게 했습니다.")),
        ("t2/daylight_1", "1.13.0", T("Show daylight on the ring, not battery", "링에 배터리 대신 낮 시간 표시"),
         T("Added as a second ring rather than a replacement, so nobody lost the battery. Noon sits at the top, and sunrise and sunset get their own colors.",
           "배터리 링은 그대로 두고, 일광 링을 추가해 고를 수 있게 했습니다. 맨 위가 정오이고, 일출과 일몰은 서로 다른 색으로 표시합니다.")),
        ("t2/moon_tide", "1.13.0", T("The date above the time, a moon phase, a tide", "시간 위의 날짜, 달의 위상, 조석"),
         T("The date comes in two formats, above or below the time. The moon shows its real phase. The tide stays simple on purpose: low, mid or high, and which way it is going.",
           "날짜는 두 가지 형식으로 시간 위나 아래에 넣을 수 있습니다. 달은 그날의 실제 모양으로 나옵니다. 조석은 한눈에 알아볼 수 있도록 낮음·중간·높음과 방향만 표시합니다.")),
        ("t2/look_bold", "1.14.0", T("Make every complication the same size", "컴플리케이션 크기 맞추기"),
         T("At first I said no: they already share the same box. Looking again, I found the real problem. The numbers inside sat at slightly different heights, 3 px off on the Time 2 and up to 6 px on the Round 2. Now they line up.",
           "칸의 크기가 이미 모두 같아서 처음에는 바꾸지 않았습니다. 그런데 다시 살펴보니 칸 안의 숫자 높이가 Time 2에서는 3 px, Round 2에서는 최대 6 px씩 어긋나 있었습니다. 지금은 모두 나란히 맞췄습니다.")),
        ("t2/hero", "1.15.0", T("Battery life dropped", "배터리가 빨리 닳아요"),
         T("One user's battery stats pointed to the heart rate, so it is now read every 10 minutes, not 5. Later I found something bigger: the gliding seconds comet redrew the whole face 10 times a second, all day. Now it glides only while you are looking.",
           "한 사용자의 배터리 통계를 보니 심박수 측정이 원인 같아서, 측정 간격을 5분에서 10분으로 늘렸습니다. 나중에 더 큰 원인을 찾았습니다. 초침 혜성을 부드럽게 움직이려고 하루 종일 1초에 10번씩 화면 전체를 다시 그리고 있었습니다. 지금은 시계를 볼 때만 움직입니다.")),
        ("r2/hero", None, T("The phone's battery on the watch", "시계에 휴대폰 배터리 표시"),
         T("The watch can't read it by itself, and I wasn't sure it would work reliably, so I left it out.",
           "시계가 휴대폰의 배터리를 직접 읽을 수 없고, 안정적으로 작동하기도 어려워 넣지 않았습니다.")),
    ]
    ask_html = "".join(
        f'<article class="ask"><img src="assets/{im}.png" alt="" loading="lazy"><div><h3>{q}</h3><p>{a}</p>'
        + (f'<p class="tagv">{T("Added in", "추가된 버전")} {ver}</p>' if ver and ver not in ("1.14.0", "1.15.0") else
           f'<p class="tagv">{T("Changed in", "변경된 버전")} {ver}</p>' if ver else
           f'<p class="tagv no">{T("Not changed", "바꾸지 않음")}</p>') + '</div></article>'
        for im, ver, q, a in asks)
    body = f'''
<section class="hero small">
  <h1 class="hl">{T("How it's made", "제작 과정")}</h1>
  <p class="lead">{T("Where the faces came from, and how the problems along the way were solved.", "워치페이스가 어떻게 시작됐는지, 만들면서 생긴 문제를 어떻게 해결했는지 정리했습니다.")}</p>
</section>
{"".join(out)}
<section id="asked" class="asked">
  <h2>{T("Asked for, and built", "요청과 결정")}</h2>
  <p class="lead">{T("What people asked for on Reddit and by email, and what I did about it. One of them I decided against.", "레딧과 이메일로 받은 요청을 어떻게 반영했는지 정리했습니다. 한 가지는 넣지 않기로 했습니다.")}</p>
  <div class="asks">{ask_html}</div>
</section>
'''
    return page("how-it-works.html", "How it's made — YC Watchfaces", "제작 과정 — YC 워치페이스", body, "How the YC watchfaces for Pebble and Galaxy Watch are made.")


# ---------------------------------------------------------------------------------------------
# Galaxy Watch (Wear OS): download, install guide, customizing
def galaxy_watch():
    a = "assets/gw/"
    # {braces} mark the parts people replace with what their own watch shows. key: which address box fills them in (site.js)
    mine = lambda c, key="": esc(c).replace("{", f'<mark class="mine"{f" data-fill={key}" if key else ""}>').replace("}", "</mark>")
    cmd = lambda c, key="": (f'<div class="cmdrow"><pre class="cmd"><code>{mine(c, key)}</code></pre>'
                             f'<button class="copy" type="button" hidden>{T("Copy", "복사")}</button></div>')
    m = lambda c: f'<mark class="mine">{c}</mark>'
    do = lambda *items: '<ol class="do">' + "".join(f"<li>{i}</li>" for i in items) + "</ol>"
    # what the terminal answers when it worked, with the guide's example numbers (no real addresses or codes)
    sees = lambda out: f'<div class="sees"><span>{T("When it works, the terminal shows", "잘 되면 터미널에 이렇게 나옵니다")}</span><pre><code>{out}</code></pre></div>'
    # an address box: whatever is typed here goes into the commands below it
    fill = lambda key, eg, en, ko: (f'<label class="fill" hidden><span>{T(en, ko)}</span>'
                                    f'<input type="text" data-addr="{key}" placeholder="{eg}" autocomplete="off" autocapitalize="off" spellcheck="false" maxlength="24" aria-describedby="msg-{key}"></label>'
                                    f'<p class="fillmsg" id="msg-{key}" data-msg="{key}" role="status"></p>')
    # simplified drawings of the two watch screens, to show which number is which
    screen = lambda rows, en, ko: (f'<figure class="wscreen"><div>{"".join(rows)}</div><figcaption>{T(en, ko)}</figcaption></figure>')
    # drawn Windows folder windows (no real screenshots: those show someone's own files)
    APKF, ZIPF, OUTF = f"yc-round-watchface-{GW_VERSION}.apk", "platform-tools-latest-windows.zip", "platform-tools-latest-windows"
    kinds = {"zip": ("Compressed File (ZIP)", "압축 파일(ZIP)"), "dir": ("File folder", "파일 폴더"), "apk": ("APK File", "APK 파일"),
             "exe": ("Application", "응용 프로그램"), "dll": ("Application extension", "응용 프로그램 확장")}
    apk_kb = f"{-(-os.path.getsize(os.path.join(HERE, GW_APK)) // 1024):,} KB"
    row = lambda kind, name, size="", cls="": (f'<div class="xrow {cls}"><span class="xname"><i class="xi {kind}"></i><span>{name}</span></span>'
                                               f'<span class="xtype">{T(*kinds[kind])}</span><span class="xsize">{size}</span></div>')
    DL = T("Downloads", "다운로드")
    win = lambda path, rows, extra="": (f'<div class="xwin" aria-hidden="true"><div class="xbar"><i class="xi dir"></i><b>{path[-1]}</b><span class="xbtn"><i></i><i></i><i></i></span></div>'
                                        f'<div class="xpath">{"<em>›</em>".join(f"<span>{x}</span>" for x in path)}</div>'
                                        f'<div class="xrow xhead"><span class="xname">{T("Name", "이름")}</span><span class="xtype">{T("Type", "유형")}</span><span class="xsize">{T("Size", "크기")}</span></div>'
                                        f'{"".join(rows)}{extra}</div>')
    mock = lambda body, en, ko: f'<figure class="xmock">{body}<figcaption>{T(en, ko)}</figcaption></figure>'
    r_zip, r_out, r_apk = (lambda c="": row("zip", ZIPF, "7,997 KB", c)), (lambda c="": row("dir", OUTF, "", c)), (lambda c="": row("apk", APKF, apk_kb, c))
    tools = [row("exe", "adb.exe", "8,457 KB"), row("dll", "AdbWinApi.dll", "106 KB"), row("dll", "AdbWinUsbApi.dll", "72 KB"), row("exe", "fastboot.exe", "2,461 KB")]
    inside = [DL, OUTF, "platform-tools"]
    # the arrow from the watch face down into the folder
    hop = '<span class="xhop"><svg viewBox="0 0 46 46" width="46" height="46" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M10 7C40 5 44 34 8 36M17 28L7 36L18 43"/></svg></span>'
    # the same arrow for a short folder name: it starts after the longer file name above
    hop2 = '<span class="xhop"><svg viewBox="0 0 142 46" width="142" height="46" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M106 7C138 5 138 36 106 36L8 36M18 28L7 36L18 44"/></svg></span>'
    drop = lambda name, hop=hop: row("dir", name, "", "into").replace(f"<span>{name}</span>", f"<span>{name}</span>{hop}")      # a folder with the arrow going into it
    down = lambda en, ko: f'<div class="xarrow" aria-hidden="true"><span>↓</span><small>{T(en, ko)}</small></div>'
    menu = ('<div class="xmenu">' + "".join(f'<span{c}>{T(*t)}</span>' for t, c in [
        (("View", "보기"), ""), (("Sort by", "정렬 기준"), ""), (("New", "새로 만들기"), ""), (("Properties", "속성"), ""), (("Open in Terminal", "터미널에서 열기"), ' class="on"'), (("Show more options", "추가 옵션 표시"), "")]) + "</div>")
    steps = [
        (T("Turn on developer mode on the watch", "시계에서 개발자 모드 켜기"),
         "<p>" + T("This opens a hidden menu on the watch, called Developer options, so your computer can send the watch face to it. In step 7 you turn its two switches back off.",
                   "컴퓨터에서 시계로 워치페이스를 보낼 수 있게 시계의 숨은 메뉴인 개발자 옵션을 여는 단계입니다. 여기서 켠 스위치 두 개는 7단계에서 다시 끕니다.") + "</p>"
         + do(T("On the watch, open <b>Settings → About watch → Software information</b>.", "시계에서 <b>설정 → 워치 정보 → 소프트웨어 정보</b>를 여세요."),
              T("Tap <b>Software version</b> quickly, again and again, until a message says developer mode is on.", "개발자 모드가 켜졌다는 안내가 나올 때까지 <b>소프트웨어 버전</b>을 빠르게 여러 번 누르세요."),
              T("On the watch, go back to the first <b>Settings</b> screen and scroll to the very bottom. Tap <b>Developer options</b>, which is new there.", "시계의 <b>설정</b> 첫 화면으로 돌아가 맨 아래까지 내리세요. 새로 생긴 <b>개발자 옵션</b>을 누르세요."),
              T("In Developer options, turn on the <b>ADB debugging</b> switch.", "개발자 옵션에서 <b>ADB 디버깅</b> 스위치를 켜세요."),
              T("On the watch, open <b>Settings → Connections → Wi-Fi</b> and connect to the <b>same Wi-Fi as your computer</b>.", "시계에서 <b>설정 → 연결 → Wi-Fi</b>를 열고 <b>컴퓨터와 같은 Wi-Fi</b>에 연결하세요."),
              T("Go back to <b>Settings → Developer options</b> and turn on the <b>Wireless debugging</b> switch. If the watch asks whether to allow it, tap <b>Allow</b>.", "<b>설정 → 개발자 옵션</b>으로 돌아가 <b>무선 디버깅</b> 스위치를 켜세요. 시계에서 허용할지 물으면 <b>허용</b>을 누르세요."))),
        (T("Download two files on the computer and put them together", "컴퓨터에 파일 두 개를 받아 한 폴더에 넣기"),
         "<p>" + T("The pictures are drawings of a Windows folder. Your computer may look a little different, and it may hide endings such as <b>.zip</b> and <b>.exe</b>.",
                   "그림은 Windows 폴더를 본떠 그린 것입니다. 실제 화면은 조금 다를 수 있고, <b>.zip</b>이나 <b>.exe</b> 같은 끝부분은 안 보일 수도 있습니다.") + "</p>"
         + do(T('Open Google\'s <a href="https://developer.android.com/tools/releases/platform-tools" target="_blank" rel="noopener">SDK Platform-Tools page ↗</a>, click the download link for the computer you are using (<b>Windows, Mac, or Linux</b>), and accept the terms. You get a zip file in your <b>Downloads</b> folder. On Windows it is called <b>platform-tools-latest-windows.zip</b>; on a Mac the name ends in <b>darwin</b>, and on Linux in <b>linux</b>. Inside it is <b>adb</b>, Google\'s free tool that sends the watch face to the watch.',
                '구글의 <a href="https://developer.android.com/tools/releases/platform-tools" target="_blank" rel="noopener">SDK Platform-Tools 페이지 ↗</a>에서 <b>Windows, Mac, Linux</b> 중 지금 쓰는 컴퓨터에 맞는 다운로드 링크를 누르고 약관에 동의하세요. <b>다운로드</b> 폴더에 zip 파일이 생깁니다. Windows용 이름은 <b>platform-tools-latest-windows.zip</b>이고, Mac용은 끝이 <b>darwin</b>, Linux용은 <b>linux</b>입니다. 그 안에 워치페이스를 시계로 보내 주는 구글의 무료 도구 <b>adb</b>가 들어 있습니다.')
              + mock(win([DL], [r_zip("on")]), "The Downloads folder after downloading Platform-Tools", "Platform-Tools를 받은 뒤의 다운로드 폴더"),
              T("Unzip the Platform-Tools zip file. On Windows, right-click the zip file, choose <b>Extract All</b>, and click <b>Extract</b> in the window that opens. On a Mac, double-click the zip file. On Linux, right-click the zip file and choose <b>Extract</b>.",
                "받은 Platform-Tools zip 파일의 압축을 푸세요. Windows에서는 zip 파일을 마우스 오른쪽 버튼으로 눌러 <b>압축 풀기</b>를 고르고, 열리는 창에서 <b>압축 풀기</b> 버튼을 누르세요. Mac에서는 zip 파일을 두 번 클릭하세요. Linux에서는 zip 파일을 마우스 오른쪽 버튼으로 눌러 압축 풀기를 고르세요.")
              + mock(win([DL], [r_out("on"), r_zip()]), "After unzipping, the Downloads folder has a new folder called <b>platform-tools-latest-windows</b>. On a Mac, or with some unzip programs, the new folder is called <b>platform-tools</b>.", "압축을 풀면 다운로드 폴더에 <b>platform-tools-latest-windows</b>라는 새 폴더가 생깁니다. Mac이나 일부 압축 프로그램에서는 새 폴더 이름이 <b>platform-tools</b>입니다."),
              T(f'Download the <a href="{GW_APK}" download>watch face file</a>. It is called <b>{APKF}</b> and also goes to your <b>Downloads</b> folder. <b>Don\'t open or unzip the watch face file</b>, even if your computer shows it as a zip file.',
                f'<a href="{GW_APK}" download>워치페이스 파일</a>을 받으세요. 이름은 <b>{APKF}</b>이고, 이 파일도 <b>다운로드</b> 폴더에 생깁니다. 압축 파일처럼 보여도 <b>워치페이스 파일은 열거나 압축을 풀지 마세요.</b>')
              + mock(win([DL], [r_apk("on"), r_out(), r_zip()]), "The Downloads folder after downloading the watch face file", "워치페이스 파일을 받은 뒤의 다운로드 폴더"),
              T("Move the watch face file into the <b>platform-tools</b> folder, the folder that has <b>adb</b> in it. First, drag the watch face file onto the <b>platform-tools-latest-windows</b> folder and drop it. Then double-click <b>platform-tools-latest-windows</b> to open it, drag the watch face file onto the <b>platform-tools</b> folder, and drop it. If step b gave you a folder called <b>platform-tools</b> instead, just drag the watch face file onto that folder, and you are done.",
                "워치페이스 파일을 <b>adb</b>가 들어 있는 <b>platform-tools</b> 폴더로 옮기세요. 먼저 워치페이스 파일을 끌어서 <b>platform-tools-latest-windows</b> 폴더 위에 놓으세요. 그다음 <b>platform-tools-latest-windows</b>를 두 번 클릭해 열고, 워치페이스 파일을 끌어서 <b>platform-tools</b> 폴더 위에 놓으세요. b에서 생긴 폴더 이름이 <b>platform-tools</b>라면, 워치페이스 파일을 그 폴더 위에 한 번만 끌어다 놓으면 끝입니다.")
              + mock(win([DL], [r_apk("gone"), drop(OUTF), r_zip()])
                     + down("Open platform-tools-latest-windows, then drag the file onto platform-tools", "platform-tools-latest-windows를 열고 파일을 platform-tools로 끌기") + win([DL, OUTF], [r_apk("gone"), drop("platform-tools", hop2)])
                     + down("Open platform-tools to check: the watch face file and adb are both there", "platform-tools를 열어 확인하기: 워치페이스 파일과 adb가 둘 다 있습니다") + win(inside, [r_apk("on")] + tools),
                     "Drag twice: first onto <b>platform-tools-latest-windows</b>, then onto <b>platform-tools</b>", "두 번 끌어 옮기기: 먼저 <b>platform-tools-latest-windows</b>로, 그다음 <b>platform-tools</b>로")
              + "<p>" + T("<b>On Windows you can cut and paste instead of dragging:</b> right-click the watch face file and choose <b>Cut</b>. Open the <b>platform-tools</b> folder that has <b>adb</b> in it, right-click an empty spot in that folder, and choose <b>Paste</b>.",
                          "<b>Windows에서는 끄는 대신 잘라내서 붙여 넣어도 됩니다.</b> 워치페이스 파일을 마우스 오른쪽 버튼으로 눌러 <b>잘라내기</b>를 고르세요. <b>adb</b>가 있는 <b>platform-tools</b> 폴더를 열고, 그 폴더 안의 빈 곳을 마우스 오른쪽 버튼으로 눌러 <b>붙여넣기</b>를 고르세요.") + "</p>")),
        (T("Open a terminal in the platform-tools folder", "platform-tools 폴더에서 터미널 열기"),
         "<p>" + T("A terminal is a window on your computer where you enter a command and press <b>Enter</b> to run it. You can copy every command from this page. Follow the line for your computer:",
                   "터미널은 컴퓨터에서 명령을 입력하고 <b>Enter</b>를 눌러 실행하는 창입니다. 명령은 모두 이 페이지에서 복사할 수 있습니다. 내 컴퓨터에 맞는 줄을 따라 하세요.") + "</p>"
         + '<ul class="os">'
         + "<li>" + T("<b>Windows 11:</b> open the <b>platform-tools</b> folder that has <b>adb</b> in it. Right-click an empty spot in the folder and choose <b>Open in Terminal</b>.", "<b>Windows 11:</b> <b>adb</b>가 있는 <b>platform-tools</b> 폴더를 여세요. 폴더 안의 빈 곳을 마우스 오른쪽 버튼으로 누르고 <b>터미널에서 열기</b>를 고르세요.")
         + mock(win(inside, [r_apk()] + tools, menu), "Right-click the empty space below the files, not a file", "파일이 아니라 파일 아래의 빈 곳을 누르세요") + "</li>"
         + "<li>" + T("<b>Windows 10, or if you don't see Open in Terminal:</b> open the <b>platform-tools</b> folder that has <b>adb</b> in it. Hold the <b>Shift</b> key, right-click an empty spot in the folder, and choose <b>Open PowerShell window here</b>. The PowerShell window is your terminal.", "<b>Windows 10이거나 ‘터미널에서 열기’가 안 보일 때:</b> <b>adb</b>가 있는 <b>platform-tools</b> 폴더를 여세요. <b>Shift</b> 키를 누른 채 폴더 안의 빈 곳을 마우스 오른쪽 버튼으로 누르고 <b>여기에 PowerShell 창 열기</b>를 고르세요. 이때 열리는 PowerShell 창이 터미널입니다.") + "</li>"
         + "<li>" + T("<b>Mac or Linux:</b> open the <b>Terminal</b> app and type <b>cd</b> and a space. Drag the <b>platform-tools</b> folder that has <b>adb</b> in it into the Terminal window, then press Enter.", "<b>Mac 또는 Linux:</b> <b>터미널</b> 앱을 열고 <b>cd</b>와 띄어쓰기 한 칸을 입력하세요. <b>adb</b>가 있는 <b>platform-tools</b> 폴더를 터미널 창으로 끌어다 놓고 Enter를 누르세요.") + "</li></ul>"
         + "<p>" + T("Now check that the terminal is in the right folder. Click <b>Copy</b> below, click inside the terminal window, paste, and press Enter. To paste, press <b>Ctrl+V</b> on Windows, <b>Cmd+V</b> on a Mac, or <b>Ctrl+Shift+V</b> on Linux.", "터미널이 맞는 폴더에서 열렸는지 확인해 보세요. 아래의 <b>복사</b>를 누르고, 터미널 창 안을 클릭한 다음, 붙여 넣고 Enter를 누르세요. 붙여 넣기는 Windows에서 <b>Ctrl+V</b>, Mac에서 <b>Cmd+V</b>, Linux에서 <b>Ctrl+Shift+V</b>입니다.") + "</p>" + cmd("./adb version")
         + sees("Android Debug Bridge version …")
         + '<p class="note">' + T("Keep the terminal window open. Steps 4, 5, and 6 use the same window.", "터미널 창은 닫지 마세요. 4, 5, 6단계에서도 같은 창을 씁니다.") + "</p>"),
        (T("Pair the watch with the computer", "시계와 컴퓨터 페어링하기"),
         '<div class="withscreen"><div>'
         + do(T("On the watch, open <b>Settings → Developer options → Wireless debugging</b>. Tap the words <b>Wireless debugging</b>, not the switch, to open its screen.", "시계에서 <b>설정 → 개발자 옵션 → 무선 디버깅</b>을 여세요. 스위치가 아니라 <b>무선 디버깅</b>이라는 글자를 눌러야 화면이 열립니다."),
              T("On the Wireless debugging screen, tap <b>Pair new device</b>. The watch shows a <b>6-digit code</b> and an <b>IP address and port</b>: a long number with a colon (:) near the end.", "무선 디버깅 화면에서 <b>새 기기 등록</b>을 누르세요. 시계에 <b>6자리 코드</b>와 <b>IP 주소 및 포트</b>가 나옵니다. IP 주소 및 포트는 끝부분에 콜론(:)이 있는 긴 숫자입니다."),
              T("<b>Keep the Pair new device screen open on the watch until step 4 is finished.</b> If the watch goes dark, tap its screen. If the Pair new device screen has closed, tap <b>Pair new device</b> again and use the new code and the new IP address and port.", "<b>4단계가 끝날 때까지 시계의 새 기기 등록 화면을 열어 두세요.</b> 시계 화면이 어두워지면 화면을 누르세요. 새 기기 등록 화면이 닫혔다면 <b>새 기기 등록</b>을 다시 누르고, 새로 나온 코드와 IP 주소 및 포트를 쓰세요."))
         + "</div>" + screen([f'<b>{T("Pair new device", "새 기기 등록")}</b>', f'<small>{T("Pairing code", "페어링 코드")}</small>', m("482913"), f'<small>{T("IP address and port", "IP 주소 및 포트")}</small>', m("192.168.0.10:37123")],
                             "Simplified drawing of the watch's Pair new device screen, with example numbers", "시계의 새 기기 등록 화면을 간단히 그린 그림 (예시 숫자)") + "</div>"
         + '<p class="keynote">' + T(f"<b>The {m('blue')} numbers are only examples. Don't type them.</b> Use the 6-digit code and the IP address and port on <b>your own watch's screen</b>. After you type your IP address and port in the box below, the command shows yours instead of the example.",
                                     f"<b>{m('파란색')} 숫자는 예시일 뿐이니 그대로 입력하지 마세요.</b> <b>내 시계 화면</b>에 나오는 6자리 코드와 IP 주소 및 포트를 쓰세요. 아래 칸에 내 IP 주소 및 포트를 입력하면 명령의 예시 숫자가 내 숫자로 바뀝니다.") + "</p>"
         + fill("pair", "192.168.0.10:37123", "Type the IP address and port from your watch's Pair new device screen here, with the dots and the colon. The command below then fills itself in:", "내 시계의 새 기기 등록 화면에 나오는 IP 주소 및 포트를 점과 콜론까지 여기에 입력하세요. 아래 명령에 자동으로 들어갑니다.")
         + "<p>" + T("Copy the command below, paste it into the terminal, and press Enter:", "아래 명령을 복사해 터미널에 붙여 넣고 Enter를 누르세요.") + "</p>" + cmd("./adb pair {192.168.0.10:37123}", "pair")
         + "<p>" + T("The terminal then asks for the pairing code. Type the <b>6-digit code</b> from your watch's screen into the terminal and press Enter.", "터미널에서 페어링 코드(pairing code)를 물어봅니다. 내 시계 화면에 나오는 <b>6자리 코드</b>를 터미널에 입력하고 Enter를 누르세요.") + "</p>"
         + sees(mine("Enter pairing code: {482913}") + "\n" + mine("Successfully paired to {192.168.0.10:37123} …", "pair"))),
        (T("Connect to the watch", "시계에 연결하기"),
         "<p>" + T("Step 4 only registered your computer with the watch. Step 5 connects them. It needs a <b>different IP address and port</b> from the one in step 4.", "4단계에서는 시계에 컴퓨터를 등록하기만 했고, 5단계에서 실제로 연결합니다. 4단계와는 <b>다른 IP 주소 및 포트</b>를 써야 합니다.") + "</p>"
         + '<div class="withscreen"><div>'
         + do(T("On the watch, look at the main <b>Wireless debugging</b> screen. If the <b>Pair new device</b> screen is still open, go back one screen. If you are somewhere else, open <b>Settings → Developer options → Wireless debugging</b>.", "시계에서 <b>무선 디버깅</b> 첫 화면을 보세요. <b>새 기기 등록</b> 화면이 아직 열려 있으면 한 화면 뒤로 가세요. 다른 화면이라면 <b>설정 → 개발자 옵션 → 무선 디버깅</b>을 여세요."),
              T("Find the <b>IP address and port</b> on the Wireless debugging screen. The part before the colon (:) is the same as in step 4, but the <b>number after the colon is different</b>.", "무선 디버깅 화면에서 <b>IP 주소 및 포트</b>를 찾으세요. 콜론(:) 앞부분은 4단계와 같지만 <b>콜론 뒤의 숫자가 다릅니다.</b>"))
         + "</div>" + screen([f'<b>{T("Wireless debugging", "무선 디버깅")}</b>', f'<small>{T("IP address and port", "IP 주소 및 포트")}</small>', m("192.168.0.10:41567"), f'<small>{T("Pair new device", "새 기기 등록")}</small>'],
                             "Simplified drawing of the watch's Wireless debugging screen, with example numbers", "시계의 무선 디버깅 화면을 간단히 그린 그림 (예시 숫자)") + "</div>"
         + fill("conn", "192.168.0.10:41567", "Type the IP address and port from your watch's Wireless debugging screen here, with the dots and the colon. The command below then fills itself in:", "내 시계의 무선 디버깅 화면에 나오는 IP 주소 및 포트를 점과 콜론까지 여기에 입력하세요. 아래 명령에 자동으로 들어갑니다.")
         + "<p>" + T("Copy the command below, paste it into the terminal, and press Enter:", "아래 명령을 복사해 터미널에 붙여 넣고 Enter를 누르세요.") + "</p>" + cmd("./adb connect {192.168.0.10:41567}", "conn")
         + sees(mine("connected to {192.168.0.10:41567}", "conn"))
         + '<p class="note">' + T("If the terminal shows <b>already connected to</b> instead, that is fine too. If the watch asks whether to allow debugging, tap <b>Allow</b> on the watch.", "터미널에 <b>already connected to</b>라고 나와도 괜찮습니다. 시계에서 디버깅을 허용할지 물으면 시계에서 <b>허용</b>을 누르세요.") + "</p>"),
        (T("Install the watch face", "워치페이스 설치하기"),
         "<p>" + T("Copy the command below, paste it into the terminal, and press Enter. The IP address and port you typed in step 5 are already in it. If the Copy button is gray, fill in the box in step 5 first. Then wait until the terminal shows <b>Success</b>.", "아래 명령을 복사해 터미널에 붙여 넣고 Enter를 누르세요. 5단계에서 입력한 IP 주소 및 포트가 이미 들어가 있습니다. 복사 버튼이 회색이면 5단계의 칸을 먼저 채우세요. 그다음 터미널에 <b>Success</b>가 나올 때까지 기다리세요.") + "</p>"
         + cmd(f"./adb -s {{192.168.0.10:41567}} install yc-round-watchface-{GW_VERSION}.apk", "conn")
         + sees('Performing Streamed Install\n<b class="ok">Success</b>')),
        (T("Choose the watch face and turn developer switches off", "워치페이스를 고르고 개발자 스위치 끄기"),
         do(T("On the watch, go back to the watch face, the screen that shows the time. Press and hold the middle of that screen.", "시계에서 시간이 나오는 화면으로 돌아간 다음, 화면 가운데를 길게 누르세요."),
            T("Swipe left until you reach the end, and tap <b>Add watch face</b>. Scroll down the list and tap <b>YC Round Watchface</b>.", "끝까지 왼쪽으로 밀고 <b>시계 화면 추가</b>를 누르세요. 목록을 내려 <b>YC Round Watchface</b>를 찾아 누르세요."),
            T("On the watch, open <b>Settings → Developer options</b> and turn off <b>Wireless debugging</b> and <b>ADB debugging</b>. YC Round Watchface stays on the watch.", "시계에서 <b>설정 → 개발자 옵션</b>을 열고 <b>무선 디버깅</b>과 <b>ADB 디버깅</b>을 끄세요. YC Round Watchface는 시계에 그대로 남아 있습니다."))),
    ]
    helps = [
        (("Step 1: I can't find Developer options on the watch", "1단계: 시계에 개발자 옵션이 안 보여요"), ("On the watch, open <b>Settings → About watch → Software information</b> again and tap <b>Software version</b> quickly until a message says developer mode is on. Then go back to the first <b>Settings</b> screen and scroll to the very bottom.", "시계에서 <b>설정 → 워치 정보 → 소프트웨어 정보</b>를 다시 열고, 개발자 모드가 켜졌다는 안내가 나올 때까지 <b>소프트웨어 버전</b>을 빠르게 누르세요. 그다음 <b>설정</b> 첫 화면으로 돌아가 맨 아래까지 내리세요.")),
        (("Step 3: the terminal says “./adb” or “.” is not recognized, or no such file or directory: ./adb", "3단계: 터미널에 “./adb” 또는 “.”을(를) 인식할 수 없다거나, no such file or directory: ./adb라고 나와요"), ("The terminal is open in the wrong folder. Close the terminal window. Open the <b>platform-tools</b> folder, check that you can see <b>adb</b> in it, and do step 3 again from there. If you get the same message on Windows, type <b>powershell</b> into the terminal, press Enter, and run <b>./adb version</b> again.", "터미널이 다른 폴더에서 열린 것입니다. 터미널 창을 닫으세요. <b>platform-tools</b> 폴더를 열어 <b>adb</b>가 보이는지 확인하고, 그 폴더에서 3단계를 다시 하세요. Windows에서 같은 메시지가 또 나오면 터미널에 <b>powershell</b>을 입력하고 Enter를 누른 뒤, <b>./adb version</b>을 다시 실행하세요.")),
        (("Step 4: the terminal doesn't show Successfully paired", "4단계: 터미널에 Successfully paired가 안 나와요"), ("The watch shows a new 6-digit code and a new IP address and port every time you open <b>Pair new device</b>, and the old ones stop working. On the watch, open <b>Pair new device</b> again, keep that screen open, and do step 4 again with the new code and the new IP address and port. Also check that the watch and the computer are on the same Wi-Fi.", "시계에서 <b>새 기기 등록</b>을 열 때마다 6자리 코드와 IP 주소 및 포트가 새로 나오고, 예전 것은 쓸 수 없습니다. 시계에서 <b>새 기기 등록</b>을 다시 열어 그 화면을 켜 둔 채로, 새 코드와 새 IP 주소 및 포트로 4단계를 다시 하세요. 시계와 컴퓨터가 같은 Wi-Fi에 있는지도 확인하세요.")),
        (("Step 5: the terminal doesn't show connected to", "5단계: 터미널에 connected to가 안 나와요"), ("Check three things. The IP address and port in the step 5 box are the ones on the watch's main <b>Wireless debugging</b> screen, not the ones from step 4. The watch's screen is on. The watch and the computer are on the same Wi-Fi. If the computer uses a VPN, turn it off. Guest, school, and work Wi-Fi often block this connection. If you are on one of those, connect both the watch and the computer to home Wi-Fi or to a phone's hotspot, and start again from step 4.", "세 가지를 확인하세요. 첫째, 5단계 칸에 4단계의 것이 아니라 시계의 <b>무선 디버깅</b> 첫 화면에 나오는 IP 주소 및 포트를 입력했나요? 둘째, 시계 화면이 켜져 있나요? 셋째, 시계와 컴퓨터가 같은 Wi-Fi에 있나요? 컴퓨터에서 VPN을 쓰고 있다면 끄세요. 손님용, 학교, 회사 Wi-Fi에서는 이 연결이 막혀 있는 경우가 많습니다. 그럴 때는 시계와 컴퓨터를 모두 집 Wi-Fi나 휴대폰 핫스팟에 연결하고 4단계부터 다시 하세요.")),
        (("The watch keeps dropping Wi-Fi", "시계의 Wi-Fi가 자꾸 끊겨요"), ("The watch turns Wi-Fi off to save battery while it is connected to your phone by Bluetooth. On the watch, turn Bluetooth off before step 4, and turn it back on after step 7.", "시계는 휴대폰과 블루투스로 연결되어 있으면 배터리를 아끼려고 Wi-Fi를 끕니다. 4단계 전에 시계에서 블루투스를 끄고, 7단계가 끝나면 다시 켜세요.")),
        (("Step 6: the terminal says more than one device/emulator", "6단계: 터미널에 more than one device/emulator라고 나와요"), ("Part of the command is missing: <b>-s</b> and the IP address and port after it. Use the <b>Copy</b> button in step 6 to copy the whole command, and run it again.", "명령에서 <b>-s</b>와 그 뒤의 IP 주소 및 포트가 빠진 것입니다. 6단계의 <b>복사</b> 버튼으로 명령 전체를 복사해 다시 실행하세요.")),
        (("Step 6: the terminal says No such file or directory", "6단계: 터미널에 No such file or directory라고 나와요"), (f"The watch face file isn't in the <b>platform-tools</b> folder that has <b>adb</b> in it, or the file has a different name. Move the file there as in step 2 d. If you downloaded the watch face file twice, its name may end in <b>(1)</b>. In that case, rename the file to <b>yc-round-watchface-{GW_VERSION}.apk</b>. Then run the command in step 6 again.", f"워치페이스 파일이 <b>adb</b>가 있는 <b>platform-tools</b> 폴더에 없거나, 파일 이름이 다른 것입니다. 2단계 d처럼 파일을 그 폴더로 옮기세요. 워치페이스 파일을 두 번 받았다면 이름 끝에 <b>(1)</b>이 붙었을 수 있습니다. 그럴 때는 파일 이름을 <b>yc-round-watchface-{GW_VERSION}.apk</b>로 바꾸세요. 그다음 6단계의 명령을 다시 실행하세요.")),
        (("Step 6: the terminal says failed to install with no reason, or device not found", "6단계: 터미널에 이유 없이 failed to install이라고 나오거나 device not found라고 나와요"), ("The watch probably isn't connected anymore. Tap the watch's screen to turn it on, and check that the watch is on the same Wi-Fi as the computer. Then do steps 5 and 6 again. The IP address and port on the watch may have changed, so type them into the step 5 box again.", "시계 연결이 끊겼을 가능성이 큽니다. 시계 화면을 눌러 켜고, 시계가 컴퓨터와 같은 Wi-Fi에 있는지 확인하세요. 그다음 5단계와 6단계를 다시 하세요. 시계의 IP 주소 및 포트가 바뀌었을 수 있으니 5단계 칸에 다시 입력하세요.")),
    ]
    help_html = "".join(f"<details><summary>{T(*q)}</summary><p>{T(*a_)}</p></details>" for q, a_ in helps)
    from urllib.parse import quote
    mail = lambda sub, text: esc(f"mailto:yc62794@gmail.com?subject={quote(sub)}&body={quote(text)}")
    mail_en = mail(f"Galaxy Watch face {GW_VERSION} feedback", "Watch model:\r\nWear OS / One UI Watch version:\r\n\r\nWhat I noticed:\r\n\r\n(Please attach a photo if you can.)")
    mail_ko = mail(f"갤럭시 워치페이스 {GW_VERSION} 의견", "시계 모델:\r\nWear OS / One UI Watch 버전:\r\n\r\n의견:\r\n\r\n(가능하면 사진을 첨부해 주세요.)")
    stuck_en = mail("Galaxy Watch face: help with installing", "Step number:\r\nWatch model:\r\nWindows, Mac, or Linux:\r\n\r\nWhat I see:\r\n\r\n(Please attach a screenshot of the terminal.)")
    stuck_ko = mail("갤럭시 워치페이스 설치 문의", "단계 번호:\r\n시계 모델:\r\nWindows / Mac / Linux:\r\n\r\n보이는 내용:\r\n\r\n(터미널 스크린샷을 첨부해 주세요.)")
    # what the terminal looks like after steps 3 to 6, with the guide's example numbers (drawn as text, so it is sharp and follows the version)
    ps = '<span class="ps">PS C:\\…\\platform-tools&gt;</span> '
    adb = '<span class="exe">./adb</span>'      # PowerShell's own colors
    shots = [
        (3, ps + adb + " version", "Android Debug Bridge version …"),
        (4, ps + adb + mine(" pair {192.168.0.10:37123}"), mine("Enter pairing code: {482913}") + "\nSuccessfully paired to 192.168.0.10:37123 [guid=adb-…]"),
        (5, ps + adb + mine(" connect {192.168.0.10:41567}"), "connected to 192.168.0.10:41567"),
        (6, ps + adb + ' <span class="ps">-s</span>' + mine(f" {{192.168.0.10:41567}} install yc-round-watchface-{GW_VERSION}.apk"), 'Performing Streamed Install\n<b class="ok">Success</b>'),
    ]
    term = "".join(f'<div class="tstep"><span class="tn">{T(f"Step {n}", f"{n}단계")}</span><pre><code>{c}\n{r}</code></pre></div>' for n, c, r in shots)
    term = (f'<figure class="term"><div class="xbar"><i class="xi cmdi">&gt;_</i><b>{T("Example: the whole terminal after steps 3 to 6", "예시: 3~6단계를 마친 터미널 전체 모습")}</b><span class="xbtn" aria-hidden="true"><i></i><i></i><i></i></span></div>{term}'
            f'<figcaption>{T("There is nothing to do here. This example is for comparing with your own terminal after step 6. Your terminal shows your own code and IP addresses and ports instead of the example ones. In step 5, <b>already connected to</b> is fine too.", "여기서 할 일은 없습니다. 6단계까지 마친 뒤 내 터미널과 비교해 보는 예시입니다. 내 터미널에는 예시 대신 내 코드와 IP 주소 및 포트가 나옵니다. 5단계에서 <b>already connected to</b>라고 나와도 괜찮습니다.")}</figcaption></figure>')
    # the sample sits between steps 6 and 7, without a number of its own
    step_li = [f'<li><h3>{h}</h3>{b}</li>' for h, b in steps]
    step_html = "".join(step_li[:6]) + f'<li class="between">{term}</li>' + "".join(step_li[6:])
    comps = [("heart", ("Heart rate", "심박수"), ("The latest reading from the watch's sensor.", "시계 센서로 가장 최근에 잰 값입니다.")),
             ("steps", ("Steps", "걸음 수"), ("Steps today: 842, 3457, 12K …", "오늘 걸음 수: 842, 3457, 12K …")),
             ("weather", ("Weather", "날씨"), ("Icon and temperature, from the watch's own weather.", "시계의 날씨 정보를 사용한 아이콘과 기온입니다.")),
             ("date", ("Date", "날짜"), ("Month, a calendar with the day, weekday.", "월, 달력 모양 안의 날짜, 요일입니다.")),
             ("watch", ("From your watch", "시계의 컴플리케이션"), ("World clock, sunrise / sunset, battery, and anything else your watch and its apps offer, in the face's font.", "세계 시계, 일출·일몰, 배터리 등 시계와 앱에서 제공하는 정보를 이 워치페이스의 글꼴로 표시합니다."))]
    comp_html = "".join(f'<figure class="comp"><img src="{a}comp_{i}.png" alt="" loading="lazy"><figcaption><b>{T(*n)}</b>{T(*d)}</figcaption></figure>' for i, n, d in comps)
    body = f'''
<section class="ighead">
  <p class="igintro">{T("My 2023 Galaxy Watch 4 face, reborn. That design moved to the Pebble Round 2 and grew there, and now it is back on the Galaxy Watch with most of what it gained.",
          "2023년에 만든 갤럭시 워치 4 워치페이스를 새로 만들었습니다. 이 디자인을 Pebble Round 2용으로 발전시키면서 추가한 기능도 대부분 넣었습니다.")}</p>
  <div class="igcard">
    {infographic(a + "watch.webp", (500, 700), "YC Round Watchface", gw_calls(), (-40, -90, -90, -135, 90, 90, 90, 135))}
    <p class="links"><a class="btn" href="{GW_APK}" download>{T("Download APK (3.4 MB)", "APK 받기 (3.4 MB)")}</a><a class="btn ghost" href="#install">{T("How to install", "설치 방법")}</a></p>
    <p class="meta igmeta">{T("Galaxy Watch 4 and later, with One UI 8 Watch or later", "갤럭시 워치 4 이상, One UI 8 Watch 이상")} · v{GW_VERSION} · {T("Tested on Galaxy Watch 8", "갤럭시 워치 8에서 테스트 완료")}</p>
  </div>
</section>

<section class="showsec">
  <div class="showcard">
  {video(f'class="showcase gwvideo" src="{a}showcase.mp4?v=1182" poster="{a}showcase-poster.jpg?v=1182" width="1200" height="720"', "vid-text")}
  <p class="note gwcap" id="vid-text">{T("24 hours in 60 seconds: the default look on the left, and one with its own settings on the right.", "60초로 보는 24시간. 왼쪽은 기본 스타일, 오른쪽은 설정을 바꾼 모습입니다.")}</p>
  </div>
</section>

<section>
  <p class="testnote">{T("<b>Tested and working on a real Galaxy Watch 8.</b> Other models have not been tried yet. Apart from the photos and screenshots near the end, the pictures on this page were drawn on a computer, so some things may look a little different. It is not on Google Play; you install it from a computer.",
                         "<b>실제 갤럭시 워치 8에서 테스트했고 잘 작동합니다.</b> 다른 모델은 아직 확인하지 못했습니다. 아래쪽의 실제 사진과 스크린샷을 뺀 나머지 그림은 컴퓨터로 그린 것이라 실제와 조금 다르게 보일 수 있습니다. 구글 플레이에는 올라와 있지 않아 컴퓨터로 설치해야 합니다.")}</p>
  <p>{T("<b>Made for the Galaxy Watch 4 and later</b>, including the Classic, Pro, FE, and Ultra models. The watch needs the One UI 8 Watch (Wear OS 6) update or newer; check in Settings → About watch → Software information. The Galaxy Watch 3 and older can't use it. It should also work on other round watches with Wear OS 6 or newer, but it has only been tested on a Galaxy Watch 8.",
        "<b>갤럭시 워치 4 이상용입니다.</b> 클래식, 프로, FE, 울트라 모델에서도 사용할 수 있습니다. One UI 8 Watch (Wear OS 6) 이상으로 업데이트되어 있어야 하며, 시계의 설정 → 워치 정보 → 소프트웨어 정보에서 확인할 수 있습니다. 갤럭시 워치 3 이하에서는 사용할 수 없습니다. Wear OS 6 이상인 다른 원형 시계에서도 작동할 수 있지만, 지금까지는 갤럭시 워치 8에서만 테스트했습니다.")}</p>
</section>

<section>
  <h2>{T("Looks", "스타일")}</h2>
  <p>{T("Scanline (default), Dots, Bold, or Rounded, on a dark or light background.", "스캔라인(기본), 도트, 볼드, 라운드 중에서 고를 수 있습니다. 배경은 어두운 색과 밝은 색 두 가지입니다.")}</p>
  <div class="shots">
    {shot(a + "hero.webp", T("Scanline", "스캔라인"))}
    {shot(a + "dots.webp", T("Dots", "도트"))}
    {shot(a + "bold.webp", T("Bold", "볼드"))}
    {shot(a + "round.webp", T("Rounded", "라운드"))}
    {shot(a + "light.webp", T("Light background", "밝은 배경"))}
    {shot(a + "amber.webp", T("Colored clock", "색을 넣은 시계"))}
  </div>
  <p class="note">{T("Clock colors: white, green, amber, cyan, pink, or red on dark; black, blue, or red on light.", "시계 색상은 어두운 배경에서 흰색, 초록, 주황, 하늘색, 분홍, 빨강, 밝은 배경에서 검정, 파랑, 빨강 중에 고를 수 있습니다.")}</p>
</section>

<section>
  <h2>{T("Complications", "컴플리케이션")}</h2>
  <p>{T("Complications are the small pieces of information on a watchface. Each of the four slots (left and right, upper and lower) can show one of the built-in ones, one from your watch, or nothing. The same one can go in more than one slot.",
        "컴플리케이션은 시계 화면에 표시하는 작은 정보입니다. 네 칸(왼쪽·오른쪽, 위·아래)마다 기본 컴플리케이션이나 시계에서 제공하는 컴플리케이션을 고르거나 비워 둘 수 있습니다. 같은 정보를 여러 칸에 넣어도 됩니다.")}</p>
  <div class="comps">{comp_html}</div>
  <p class="note gwnote">{T("One from your watch covers the built-in one in that slot. Set it back to empty to see the built-in one again.", "시계에서 제공하는 컴플리케이션을 고르면 그 칸의 기본 컴플리케이션 대신 표시됩니다. 다시 비우면 기본 컴플리케이션이 나옵니다.")}</p>
</section>

<section>
  <h2>{T("Outer ring: battery or daylight", "바깥 링: 배터리 또는 일광")}</h2>
  <p>{T("<b>Battery</b> (default): the ring fills with the charge. Green down to 70%, fading to yellow at 30%, and to red at 10%. The battery icon, %, and center dot use the same color.",
        "<b>배터리</b>(기본): 남은 배터리만큼 링이 채워집니다. 70%까지는 초록이고, 30%에서 노랑, 10%에서 빨강이 됩니다. 배터리 아이콘과 숫자, 가운데 점도 같은 색으로 바뀝니다.")}</p>
  <p>{T("<b>Daylight</b>: the ring becomes the whole day, noon at the top. Golden from sunrise to sunset, cobalt blue at night, pink around sunrise, and orange around sunset.",
        "<b>일광</b>: 링 전체가 하루 24시간을 나타내고, 맨 위가 정오입니다. 낮은 금색, 밤은 코발트 블루, 일출 무렵은 분홍색, 일몰 무렵은 주황색으로 표시합니다.")}</p>
  <p class="keynote ringnote">{T("<b>With the daylight ring, the hour marker (sun or moon) goes around once in 24 hours, not 12.</b> Noon is at the top, 6 PM on the right, midnight at the bottom, and 6 AM on the left. With the battery ring it moves like a normal 12-hour hand. The minute dot and the seconds comet are the same with both.",
        "<b>일광 링에서는 시 표시(해나 달)가 12시간이 아니라 24시간에 한 바퀴 돕니다.</b> 정오가 맨 위, 오후 6시가 오른쪽, 자정이 맨 아래, 오전 6시가 왼쪽입니다. 배터리 링에서는 일반 시침처럼 12시간에 한 바퀴 돕니다. 분 점과 초침 혜성은 두 링에서 똑같이 움직입니다.")}</p>
  <div class="shots">
    {shot(a + "day_0.webp", T("07:45, sunrise", "07:45, 일출"))}
    {shot(a + "day_1.webp", T("13:05, day", "13:05, 낮"))}
    {shot(a + "day_2.webp", T("22:40, night", "22:40, 밤"))}
  </div>
  <p class="note">{T("The watch works out sunrise and sunset itself, from the date and a place. Auto uses the middle of your time zone, so it can be off by a few minutes in Korea and by more in large time zones. Pick the nearest of 24 cities for better times.",
                     "일출·일몰은 날짜와 위치로 시계가 직접 계산합니다. ‘자동’은 시간대의 가운데쯤을 기준으로 계산하기 때문에 한국에서는 몇 분, 넓은 시간대에서는 그보다 더 차이가 날 수 있습니다. 24개 도시 중 가까운 곳을 고르면 더 정확합니다.")}</p>
  <p>{T("Turn on <b>Background ring</b> (off by default) and the used part of the battery ring stays as a gray ring, so you can see how much is gone as well as how much is left. It is only for the battery ring, and it is hidden on the always-on display.",
        "<b>배경 링</b>(기본 꺼짐)을 켜면 배터리 링에서 사용한 부분이 회색으로 남아, 남은 양과 사용한 양을 함께 볼 수 있습니다. 배터리 링에서만 작동하고, 항상 켜짐 화면에는 나오지 않습니다.")}</p>
  <div class="shots">
    {shot(a + "bgring_off.webp", T("45%, background ring off", "45%, 배경 링 끔"))}
    {shot(a + "bgring_on.webp", T("Background ring on", "배경 링 켬"))}
    {shot(a + "bgring_light.webp", T("On the light background", "밝은 배경에서"))}
  </div>
</section>

<section>
  <h2>{T("Rows above and below the time", "시간 위아래 줄")}</h2>
  <p>{T("Each row shows the battery icon and %, the weather in words, the date (WED 23 DEC), or nothing. Each is also a complication slot, so it can show your next calendar event or anything else your watch offers. That text follows the edge of the screen.",
        "줄마다 배터리 아이콘과 잔량, 날씨 설명, 날짜(WED 23 DEC) 중 하나를 넣거나 비워 둘 수 있습니다. 다음 일정처럼 시계에서 제공하는 컴플리케이션도 넣을 수 있으며, 이 글자는 화면 가장자리를 따라 둥글게 나옵니다.")}</p>
  <div class="shots">
    {shot(a + "row_event.webp", T("Next calendar event", "다음 일정"))}
    {shot(a + "row_date.webp", T("Date above, battery below", "위에 날짜, 아래에 배터리"))}
    {shot(a + "row_blank.webp", T("Both blank", "둘 다 비움"))}
    {shot(a + "mixed.webp", T("A bit of everything", "여러 설정을 바꾼 모습"))}
  </div>
</section>

<section>
  <h2>{T("Seconds comet", "초침 혜성")}</h2>
  <div class="anatomy">
    <img src="{a}comet.webp" alt="" class="screen" loading="lazy">
    <div>
      <p>{T("The seconds run round the very edge as a comet with a fading tail, the way it was drawn in 2018. It is made of dots in the Scanline and Dots looks, and is a smooth gradient in Bold and Rounded. Or pick one of the two for every look. (Sped up here.)",
            "2018년 디자인처럼, 초는 꼬리가 점점 흐려지는 혜성으로 표시되어 맨 가장자리를 돕니다. 스캔라인과 도트 스타일에서는 점으로, 볼드와 라운드에서는 매끄러운 그라데이션으로 나옵니다. 둘 중 하나로 고정할 수도 있습니다. (이 화면에서는 실제보다 빠르게 움직입니다.)")}</p>
      <ul>
        <li>{T("<b>Gliding</b> — the default.", "<b>부드럽게</b> — 기본 설정.")}</li>
        <li>{T("<b>Every second</b> — steps like a ticking hand.", "<b>1초마다</b> — 일반 초침처럼 1초에 한 칸씩 움직입니다.")}</li>
        <li>{T("<b>Off</b>", "<b>끄기</b>")}</li>
      </ul>
    </div>
  </div>
</section>

<section>
  <h2>{T("When the time changes", "시간이 바뀔 때")}</h2>
  <p>{T("The big digits can move for half a second when they change: <b>Slide up</b> rolls the old digit out at the top while the new one follows from below, and <b>Dissolve</b> flips the dots one by one. Only the digits that change move. Off by default, and for the Scanline, Dots, and Bold looks. It is new in 0.1.18 and has not been checked on a real watch yet.",
        "큰 숫자가 바뀔 때 0.5초짜리 애니메이션을 넣을 수 있습니다. <b>위로 밀기</b>는 이전 숫자가 위로 올라가고 새 숫자가 아래에서 따라 올라옵니다. <b>디졸브</b>는 점이 하나씩 바뀝니다. 바뀌는 숫자만 움직입니다. 처음에는 꺼져 있으며, 스캔라인, 도트, 볼드 스타일에서 작동합니다. 0.1.18에 새로 추가한 기능이라 실제 시계에서는 아직 확인하지 못했습니다.")}</p>
  <div class="shots">
    {shot(a + "change_slide.webp", T("Slide up, 9:59 → 10:00", "위로 밀기, 9:59 → 10:00"))}
    {shot(a + "change_dissolve.webp", T("Dissolve", "디졸브"))}
  </div>
</section>

<section>
  <h2>{T("Always-on display", "항상 켜짐 화면")}</h2>
  <p>{T("The big time, the ring, and a dot for the hour, dimmed on black to save battery. With the daylight ring, the dot follows the 24-hour dial too.", "배터리를 아끼기 위해 검은 배경에 시간과 링, 시를 나타내는 점만 어둡게 표시합니다. 일광 링에서는 이 점도 24시간에 한 바퀴 돕니다.")}</p>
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
    <li>{T("Look, theme, and clock color", "스타일, 테마 및 시계 색상")}</li>
    <li>{T("Seconds comet and its style", "초 표시와 혜성 모양")}</li>
    <li>{T("Time change animation", "시간이 바뀔 때 애니메이션")}</li>
    <li>{T("Ring, background ring, and the city for sunrise and sunset", "바깥 링, 배경 링, 일출·일몰 도시")}</li>
    <li>{T("Built-in complication for each of the four slots", "네 칸 각각의 기본 컴플리케이션")}</li>
    <li>{T("Built-in information for the top and bottom rows", "위아래 줄의 기본 정보")}</li>
    <li>{T("Complications from your watch, for all six places", "시계에서 제공하는 컴플리케이션 (여섯 자리 모두 가능)")}</li>
  </ul>
</section>

<section id="install">
  <h2>{T("Install guide", "설치 방법")}</h2>
  <p class="pcfirst">{T("<b>You need a computer for this, not a phone.</b> Windows, Mac, or Linux all work. If you are reading this on your phone, open this page on your computer.",
        "<b>휴대폰이 아니라 컴퓨터가 필요합니다.</b> Windows, Mac, Linux 모두 됩니다. 지금 휴대폰으로 보고 있다면 컴퓨터에서 이 페이지를 여세요.")}</p>
  <p>{T("Never done this before? That's fine. You download two files, then copy a few short commands that send the watch face from your computer to your watch over Wi-Fi. Do steps 1 to 7 in order. After each command, check that the terminal shows what this guide shows before you go on.",
        "처음이어도 괜찮습니다. 파일 두 개를 받은 다음, 짧은 명령 몇 개를 복사해서 컴퓨터에서 시계로 Wi-Fi를 통해 워치페이스를 보내면 됩니다. 1단계부터 7단계까지 순서대로 하세요. 명령을 실행할 때마다 터미널에 이 안내와 같은 내용이 나오는지 확인하고 넘어가세요.")}</p>
  <div class="need3">
    <h3>{T("Before you start", "준비물")}</h3>
    <ul>
      <li>{T("A <b>Galaxy Watch 4 or later</b> with One UI 8 Watch or later, charged. To check the version on the watch, open Settings → About watch → Software information.", "One UI 8 Watch 이상이 설치된 <b>갤럭시 워치 4 이상</b>. 충전해 두세요. 버전은 시계의 설정 → 워치 정보 → 소프트웨어 정보에서 확인할 수 있습니다.")}</li>
      <li>{T("A <b>Windows, Mac, or Linux computer</b>, with this page open on it so you can copy the commands. Tapping the APK on your phone won't install it on the watch.", "<b>Windows, Mac, 또는 Linux 컴퓨터</b>. 명령을 복사할 수 있게 이 페이지도 컴퓨터에서 여세요. 휴대폰에서 APK를 눌러도 시계에는 설치되지 않습니다.")}</li>
      <li>{T("<b>The same Wi-Fi</b> for the watch and the computer. A computer connected by cable to that Wi-Fi's router works too.", "시계와 컴퓨터가 함께 쓸 <b>같은 Wi-Fi</b>. 컴퓨터는 그 Wi-Fi 공유기에 케이블로 연결되어 있어도 됩니다.")}</li>
    </ul>
  </div>
  <p class="keynote">{T(f"<b>Numbers in {m('blue')} are only examples.</b> In steps 4 and 5 you type the numbers from your own watch's screen into a box, and the commands then change to your numbers. Never change the white parts of a command.",
        f"<b>{m('파란색')} 숫자는 예시입니다.</b> 4단계와 5단계에서 내 시계 화면에 나오는 숫자를 칸에 입력하면 명령이 내 숫자로 바뀝니다. 명령의 흰색 부분은 바꾸지 마세요.")}</p>
  <ol class="steps">{step_html}</ol>
  <h3 id="install-help">{T("If something goes wrong", "잘 안 될 때")}</h3>
  <p>{T("Click the line that matches your problem to see what to do.", "내 상황과 같은 줄을 누르면 해결 방법이 나옵니다.")}</p>
  <div class="helps">{help_html}</div>
  <p class="note">{T(f'Still stuck? <a href="{stuck_en}">Email me</a> with the step number and a screenshot of the terminal.', f'그래도 안 되면 몇 단계인지와 터미널 스크린샷을 <a href="{stuck_ko}">이메일로 보내 주세요.</a>')}</p>
  <p class="note">{T("<b>To update to a newer version later:</b> on the watch, turn ADB debugging and Wireless debugging back on. Download the new watch face file from this page and move it into the platform-tools folder that has adb in it. Then do steps 3, 5, 6, and 7 again. If step 5 doesn't connect, do step 4 and then step 5.",
                     "<b>나중에 업데이트할 때:</b> 시계에서 ADB 디버깅과 무선 디버깅을 다시 켜세요. 이 페이지에서 새 워치페이스 파일을 받아 adb가 있는 platform-tools 폴더로 옮기세요. 그다음 3, 5, 6, 7단계를 다시 하세요. 5단계에서 연결이 안 되면 4단계를 한 다음 5단계를 하세요.")}</p>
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
  <h2>{T("Have another model? Please check", "다른 모델을 사용하신다면 확인해 주세요")}</h2>
  <div class="testing">
    {shot(a + "real_scan.webp", T("Running on a real Galaxy Watch 8", "실제 갤럭시 워치 8에서 실행 중"))}
    <div>
  <ul>
    <li>{T("Do heart rate, steps, and weather show real numbers?", "심박수, 걸음 수, 날씨에 실제 값이 나오나요?")}</li>
    <li>{T("Do the setting options show pictures, not empty circles?", "설정 항목이 빈 원이 아니라 그림으로 보이나요?")}</li>
    <li>{T("Is all the text centered, with nothing cut off or overlapping?", "글자가 모두 가운데에 있고, 잘리거나 겹치는 곳은 없나요?")}</li>
    <li>{T("Do all four looks and the light theme work?", "네 가지 스타일과 밝은 테마가 모두 제대로 나오나요?")}</li>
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
    return page("galaxy-watch.html", "YC Round Watchface for Galaxy Watch — YC Watchfaces", "갤럭시 워치용 YC Round Watchface — YC 워치페이스", body, "YC Round Watchface for the Galaxy Watch 4 and later, tested on a Galaxy Watch 8: download, install guide, and settings.", live("gw", "<h1>YC <span class=\"hl\">Round Watchface</span> <span>for <span class=\"hl\">Galaxy&nbsp;Watch</span></span></h1>", f'<a class="btn" href="{GW_APK}" download>{T("Download APK (3.4 MB)", "APK 받기 (3.4 MB)")}</a><a class="btn ghost" href="#install">{T("How to install", "설치 방법")}</a><span class="need">{T("Galaxy Watch 4 or later, with One UI 8 Watch or later", "갤럭시 워치 4 이상, One UI 8 Watch 이상")}</span>'))


# ---------------------------------------------------------------------------------------------
# Changelog
# Release dates: the Pebble app store's for the Pebble faces, the day the download went up for the Galaxy Watch.
# A version that never had its own store release says which one it came with.
DATES = {
    "yc": {"1.18.1": "12-28", "1.18.0": "12-25", "1.17.0": "12-25", "1.16.0": "12-24", "1.15.1": "12-22", "1.15.0": "12-22", "1.14.0": "12-22", "1.13.1": "12-19", "1.13.0": "12-15",
           "1.12.2": "12-14", "1.12.1": "+1.12.2", "1.12.0": "+1.12.2", "1.11.0": "+1.12.2", "1.10.0": "12-13", "1.9.0": "12-13", "1.8.0": "12-13", "1.0 – 1.7": "11-05/12-13"},
    "gw": {"0.1.19": "12-26", "0.1.18": "12-26", "0.1.17": "12-25", "0.1.16": "12-25", "0.1.13": "12-25", "0.1.12": "12-24", "0.1.11": "12-24", "0.1.8": "12-24", "0.1.7": "12-24", "0.1.6": "12-23"},
    "dm": {"1.4.2": "12-26", "1.4.1": "12-19", "1.4.0": "12-18", "1.3.0": "11-05", "1.0 – 1.2": "10-31"},
}


def when(face, ver):
    d = DATES[face][ver]
    if d[0] == "+":
        return f'<span class="when">{T("with " + d[1:], d[1:] + "에 포함")}</span>'
    parts = [tuple(map(int, x.split("-"))) for x in d.split("/")]
    mon = {10: "Oct", 11: "Nov", 12: "Dec"}
    en = " – ".join(f"{day} {mon[m]}" for m, day in parts) + " 2026"
    ko = "2026. " + " – ".join(f"{m}. {day}." for m, day in parts)
    return f'<span class="when">{T(en, ko)}</span>'


def changelog():
    rows = [
        ("1.18.1", ("The settings page has a new look, in the style of the Pebble app. The setting for the small text is now called Complication Text Style on both faces. American spelling in the settings. The watchface looks the same, and saved settings stay as they are.",
                    "설정 화면을 페블 앱과 비슷한 모습으로 바꿨습니다. 작은 글씨의 스타일을 고르는 설정은 두 워치페이스 모두 Complication Text Style로 이름을 통일했습니다. 설정의 영어 표기도 미국식으로 바꿨습니다. 워치페이스의 모습과 저장된 설정은 그대로입니다.")),
        ("1.18.0", ("Calendar events: the next event in the row above or below the time, and event arcs inside the ring. Two separate options, both off by default. Round 2: the ring sits a little further out, to make room for the arcs. The face now uses the Pebble app's new permissions, so <b>please allow them again after updating</b> to keep the weather and steps.",
                    "캘린더 일정 추가. 시간 위나 아래 줄에 다음 일정을 표시하거나, 링 안쪽에 일정을 표시할 수 있습니다(둘 다 기본 꺼짐). Round 2에서는 일정이 들어갈 자리를 만들려고 링을 조금 더 바깥으로 옮겼습니다. 페블 앱의 권한 방식이 바뀌어, <b>업데이트한 뒤 권한을 다시 허용</b>해야 날씨와 걸음 수가 계속 나옵니다.")),
        ("1.17.0", ("New option: When the time changes. The big dot-matrix digits can slide up or dissolve (off by default).",
                    "새 설정: 시간이 바뀔 때. 큰 도트 매트릭스 숫자가 위로 올라가거나(Slide up) 점이 하나씩 바뀝니다(Dissolve). 기본은 꺼짐입니다.")),
        ("1.16.0", ("New option: Background ring. The used part of the battery ring stays visible in gray (off by default). Clearer explanation of the daylight ring in the settings.",
                    "새 설정: 배경 링. 배터리 링에서 사용한 부분이 회색으로 남습니다(기본 꺼짐). 설정에 있는 일광 링 설명도 더 알기 쉽게 고쳤습니다.")),
        ("1.15.1", ("The seconds comet fades in quickly and fades away smoothly.", "초침 혜성이 빠르게 나타나고 서서히 사라집니다.")),
        ("1.15.0", ("Easier on the battery: the seconds comet glides for 10 seconds when you flick your wrist or the light comes on, then disappears. This is the new default, also for watches that were on the old Gliding setting. Always gliding, every second, and off can still be chosen.",
                    "배터리 절약: 손목을 흔들거나 라이트가 켜질 때 초침 혜성이 10초 동안 움직인 뒤 사라집니다. 새로운 기본 설정으로, 이전에 '부드럽게'를 사용하던 시계도 이 설정으로 바뀝니다. '항상 부드럽게', '1초마다', '끄기'도 고를 수 있습니다.")),
        ("1.14.0", ("Complication numbers and icons line up with each other. Round 2: your own text follows the curve of the screen, top and bottom, and fits about 1.75 times as much (<b>if it still looks straight, open the settings and tap Save once</b>).",
                    "컴플리케이션의 숫자와 아이콘 높이를 나란히 맞췄습니다. Round 2에서는 나만의 문구가 화면 가장자리를 따라 둥글게 나오고, 글자가 약 1.75배 더 들어갑니다. <b>그대로 직선으로 나오면 설정을 열고 저장을 한 번 눌러 주세요.</b>")),
        ("1.13.1", ("Daylight ring colors: night in a clearer cobalt blue, sunrise in pink so it stands apart from the golden day. Time 2: heart rate read every 10 minutes instead of 5, to save battery.",
                    "일광 링의 밤은 더 선명한 코발트 블루로, 일출은 금색인 낮과 구분되도록 분홍색으로 바꿨습니다. Time 2에서는 배터리를 아끼기 위해 심박수 측정 간격을 5분에서 10분으로 늘렸습니다.")),
        ("1.13.0", ("Daylight ring (24-hour dial). Date in the top / bottom rows. Moon phase and tide complications. New battery colors (green to 70%). Scanline is the default look.",
                    "24시간을 보여 주는 일광 링, 위아래 줄의 날짜, 달의 위상과 조석 컴플리케이션을 추가했습니다. 배터리 색을 바꿨고(70%까지 초록), 기본 스타일은 스캔라인으로 바뀌었습니다.")),
        ("1.12.2", ("Scrolling text also starts when the backlight turns on, however it is woken (double tap, button).",
                    "백라이트가 켜질 때(두 번 탭, 버튼)에도 흐르는 문구가 움직입니다.")),
        ("1.12.1", ("Korean, Japanese, and other text drawn with the Galmuri pixel font: sharp, one dot per stroke.",
                    "한글과 일본어 등을 갈무리 픽셀 글꼴로 그려 더 또렷해졌습니다.")),
        ("1.12.0", ("Korean, Japanese, and emoji in your text, drawn by the settings page as pictures.",
                    "나만의 문구에 한글, 일본어, 이모지를 사용할 수 있습니다. 설정 페이지에서 그림으로 바꿔 시계로 보냅니다.")),
        ("1.11.0", ("Rows above and below the time: battery, weather in words, your own text (static or scrolling) or empty. Battery and weather can swap.",
                    "시간 위아래 줄에 배터리, 날씨 설명, 나만의 문구(고정 또는 흐르게)를 넣거나 비워 둘 수 있습니다. 배터리와 날씨의 위치도 바꿀 수 있습니다.")),
        ("1.10.0", ("High / low, sunrise / sunset, and time to sunrise / sunset complications. The Round 2 gets four selectable slots like the Time 2.",
                    "최고/최저 기온, 일출·일몰, 일출·일몰까지 남은 시간 컴플리케이션을 추가했습니다. Round 2에서도 Time 2처럼 네 칸의 정보를 고를 수 있습니다.")),
        ("1.9.0", ("Colors for the hour, minute, and each complication. Store names: YC Time 2 Watchface and YC Round 2 Watchface.",
                   "시와 분, 컴플리케이션의 색을 각각 바꿀 수 있습니다. 스토어 이름을 YC Time 2 Watchface, YC Round 2 Watchface로 바꿨습니다.")),
        ("1.8.0", ("Clock digit looks: Dots, Scanline or Bold.", "시계 숫자 스타일로 도트, 스캔라인, 볼드를 고를 수 있습니다.")),
        ("1.0 – 1.7", ("The first releases: dot-matrix and rounded styles, battery ring, sun and moon hour marker, seconds comet, second clock, steps, heart rate (Time 2), weather, date, light theme, and text looks. From 1.9.0 the two faces share version numbers.",
                       "초기 버전들: 도트 매트릭스와 라운드 스타일, 배터리 링, 해와 달 시침 표시, 초침 혜성, 세계 시계, 걸음 수, 심박수(Time 2), 날씨, 날짜, 밝은 테마, 글씨 스타일. 1.9.0부터 두 워치페이스의 버전 번호가 같습니다.")),
    ]
    li = "".join(f'<li><div><span class="ver">{v}</span>{when("yc", v)}</div><p>{T(*t)}</p></li>' for v, t in rows)
    body = f'''
<section class="hero small">
  <h1 class="hl">{T("Changelog", "변경 내역")}</h1>
  <p class="lead">{T("The two YC Pebble faces are updated together with the same version numbers.", "페블용 YC 워치페이스 두 가지는 같은 버전 번호로 함께 업데이트합니다.")}</p>
  <p class="links"><a class="btn ghost" href="#yc">Time 2 &amp; Round 2</a><a class="btn ghost" href="#gw">{T("Galaxy Watch", "갤럭시 워치")}</a><a class="btn ghost" href="#dm">Dot Matrix</a></p>
</section>
<section id="yc"><h2>YC Time 2 &amp; YC Round 2</h2><ol class="log">{li}</ol></section>
<section id="gw"><h2>{T("Galaxy Watch", "갤럭시 워치")}</h2><ol class="log"><li><div><span class="ver">0.1.19</span>{when("gw", "0.1.19")}</div><p>{T("Clearer Korean names for the settings. The theme names are now in Korean too.", "한국어 설정 이름을 더 알기 쉽게 다듬었습니다. 테마 이름도 이제 한국어로 나옵니다.")}</p></li><li><div><span class="ver">0.1.18</span>{when("gw", "0.1.18")}</div><p>{T("New option: When the time changes. The big digits can slide up or dissolve, like on the Pebble faces (off by default).", "새 설정: 시간이 바뀔 때. 페블 워치페이스처럼 큰 숫자가 위로 올라가거나 점이 하나씩 바뀝니다(기본 꺼짐).")}</p></li><li><div><span class="ver">0.1.17</span>{when("gw", "0.1.17")}</div><p>{T("Complication text in the top and bottom rows follows the edge of the screen, like on the Round 2, so more of it fits. The built-in battery, weather, and date stay straight.", "위아래 줄의 컴플리케이션 글자가 Round 2처럼 화면 가장자리를 따라 휘어지고, 더 길게 들어갑니다. 기본 배터리, 날씨, 날짜는 그대로 직선입니다.")}</p></li><li><div><span class="ver">0.1.16</span>{when("gw", "0.1.16")}</div><p>{T("Korean text in complications now fits: long names go onto two or three lines, and nothing is clipped in the top and bottom rows. Korean letters are now built in, NanumSquare in Scanline, Dots, and Bold, and NanumSquareRound in Rounded.", "컴플리케이션의 한글이 이제 잘리지 않습니다. 긴 이름은 두세 줄로 나뉘고, 위아래 줄에서도 글자가 잘리지 않습니다. 한글 글꼴을 넣었습니다. 스캔라인, 도트, 볼드는 나눔스퀘어, 라운드는 나눔스퀘어라운드입니다.")}</p></li><li><div><span class="ver">0.1.13</span>{when("gw", "0.1.13")}</div><p>{T("New option: Background ring. The used part of the battery ring stays visible in gray (off by default). The clock dots now tighten right after updating; before, some watches kept the old ones until a restart.", "새 설정: 배경 링. 배터리 링에서 사용한 부분이 회색으로 남습니다 (기본 꺼짐). 업데이트하면 시간의 점 간격이 바로 바뀝니다. 전에는 재시작해야 바뀌는 시계가 있었습니다.")}</p></li><li><div><span class="ver">0.1.12</span>{when("gw", "0.1.12")}</div><p>{T("The Dots look has smaller gaps, so the clock, icons, and small text are easier to read. The always-on display now switches to the simple screen on the Galaxy Watch 8 that had the problem.", "도트 스타일의 점 간격을 좁혀 시간, 아이콘, 작은 글자가 더 잘 읽힙니다. 문제가 있던 갤럭시 워치 8에서 항상 켜짐 화면이 이제 간단한 화면으로 바뀝니다.")}</p></li><li><div><span class="ver">0.1.11</span>{when("gw", "0.1.11")}</div><p>{T("Complications can be changed on the watch again; tapping a slot did nothing before. Shorter setting titles that fit the round screen. Now needs Wear OS 6 (One UI 8 Watch). The always-on display dims but still shows the full face; that is not fixed yet.", "시계에서 컴플리케이션을 바꿀 수 있습니다. 전에는 칸을 눌러도 아무 반응이 없었습니다. 둥근 화면에서 잘리던 설정 제목을 줄였습니다. 이제 Wear OS 6 (One UI 8 Watch)이 필요합니다. 항상 켜짐 화면은 어두워지지만 전체 화면이 그대로 나오며, 아직 고치는 중입니다.")}</p></li><li><div><span class="ver">0.1.8</span>{when("gw", "0.1.8")}</div><p>{T("The battery turned red and empty just below 75%; its colors are right again. A fix to test for the always-on display, which could stay bright and frozen on Wear OS 6. Clearer theme pictures in the settings.", "배터리가 75% 아래로 내려가면 빨갛고 비어 보이던 문제를 고쳤습니다. Wear OS 6에서 항상 켜짐 화면으로 바뀌지 않고 밝은 채로 멈추던 문제의 수정안을 넣었습니다(테스트 중). 설정의 테마 그림도 알아보기 쉽게 바꿨습니다.")}</p></li><li><div><span class="ver">0.1.7</span>{when("gw", "0.1.7")}</div><p>{T("Every setting option now has a picture; in the phone app they were empty circles. Sharper small text. The city list is last in the settings.", "모든 설정 항목에 그림을 넣었습니다. 휴대폰 앱에서 빈 원으로 보이던 문제를 고쳤습니다. 작은 글씨가 더 또렷해졌고, 도시 목록은 설정의 맨 끝으로 옮겼습니다.")}</p></li><li><div><span class="ver">0.1.6</span>{when("gw", "0.1.6")}</div><p>{T("First public test version, for the Galaxy Watch 4 and later: four looks, dark and light themes, battery or daylight ring, the 2018 design's seconds comet in dots or as a gradient, six complication slots, and an always-on screen.", "갤럭시 워치 4 이상을 위한 첫 공개 테스트 버전: 네 가지 스타일, 어두운 테마와 밝은 테마, 배터리 링 또는 일광 링, 2018년 디자인의 초침 혜성(도트 또는 그라데이션), 컴플리케이션 여섯 칸, 항상 켜짐 화면.")}</p></li></ol></section>
<section id="dm"><h2>Dot Matrix Face</h2><ol class="log"><li><div><span class="ver">1.4.2</span>{when("dm", "1.4.2")}</div><p>{T("The Dots style is sharper: every dot is now a clean square with a small gap around it, instead of a small dot with a soft glow. The clock, the complications, and the meter are brighter and easier to read.", "도트 스타일이 더 선명해졌습니다. 은은하게 번지던 작은 점을 간격이 있는 깔끔한 정사각형으로 바꿨습니다. 시계 숫자, 컴플리케이션, 게이지가 더 밝고 읽기 쉬워졌습니다.")}</p></li><li><div><span class="ver">1.4.1</span>{when("dm", "1.4.1")}</div><p>{T("Heart rate now shows a number most of the time: a reading every 10 minutes while shown, the latest one from the past hour in between, updated as soon as a new reading arrives. Daylight meter in the new colors: cobalt blue night, pink sunrise.", "심박수가 비어 보이는 일이 줄었습니다. 표시하는 동안 10분마다 측정하고, 그 사이에는 지난 1시간 안에 잰 가장 최근 값을 보여 줍니다. 일광 게이지의 색도 바꿨습니다. 밤은 코발트 블루, 일출은 분홍색입니다.")}</p></li><li><div><span class="ver">1.4.0</span>{when("dm", "1.4.0")}</div><p>{T("Dots, Scanline or Bold for the clock digits, the complications, and the meter, each on its own. New complications: sunrise / sunset, time to sunrise / sunset, high, low, moon phase, tide, and a second clock. All complication text short and even, centered; 2 or 3 complications with even spacing. Daylight meter as an option.", "시계 숫자, 컴플리케이션, 게이지의 스타일을 각각 도트, 스캔라인, 볼드 중에서 고를 수 있습니다. 일출·일몰, 일출·일몰까지 남은 시간, 최고·최저 기온, 달의 위상, 조석, 세계 시계 컴플리케이션을 추가했습니다. 컴플리케이션은 2개나 3개를 고를 수 있고, 글자 높이와 간격을 고르게 맞췄습니다. 일광 게이지도 선택할 수 있습니다.")}</p></li><li><div><span class="ver">1.3.0</span>{when("dm", "1.3.0")}</div><p>{T("Up to three complications (date, steps, heart rate, battery, temperature, weather with icon, sleep), change animation (scroll or dissolve), black or white panels, 12 / 24 hour.",
  "컴플리케이션을 세 개까지 넣을 수 있습니다(날짜, 걸음 수, 심박수, 배터리, 기온, 아이콘이 있는 날씨, 수면). 바뀔 때 애니메이션(스크롤 또는 디졸브), 검은색과 흰색 패널, 12 / 24시간 설정도 추가했습니다.")}</p></li><li><div><span class="ver">1.0 – 1.2</span>{when("dm", "1.0 – 1.2")}</div><p>{T("The first releases. 1.2.1 added weather icons next to the temperature.", "초기 버전들입니다. 1.2.1에서 기온 옆에 날씨 아이콘을 추가했습니다.")}</p></li></ol></section>
'''
    return page("changelog.html", "Changelog — YC Watchfaces", "변경 내역 — YC 워치페이스", body, "What changed in each version of the YC Pebble watchfaces.")


if __name__ == "__main__":
    for name, text in [("index.html", home()), ("time-2.html", face_page("t2")), ("round-2.html", face_page("r2")),
                       ("dot-matrix.html", dot_matrix()), ("galaxy-watch.html", galaxy_watch()), ("how-it-works.html", how()), ("changelog.html", changelog())]:
        with open(os.path.join(HERE, name), "w", encoding="utf-8", newline="\n") as f:
            f.write(sized(text))
        print("wrote", name)
