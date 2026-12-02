#!/usr/bin/env python3
"""코드모드 #4 슬라이드(HTML, Minimal 테마, 1920x1080) 생성기. 출력은 정적 HTML 1개."""
import sys

TOTAL = 25
OUT = sys.argv[1]
SITE = "arduino-hado.vercel.app"
LOGO = "아두이노 코드모드"

CSS = """
:root{--font-main:'PretendardEmb','Apple SD Gothic Neo','Malgun Gothic','NanumGothic',sans-serif;}
*{box-sizing:border-box;margin:0;padding:0;word-break:keep-all;overflow-wrap:break-word}
html,body{background:#D1D5DB}
body{font-family:var(--font-main);color:#1A1A1A;padding-top:44px}

.slide-nav{position:fixed;top:0;left:0;right:0;background:#333;color:#fff;padding:8px 16px;z-index:100000;display:flex;gap:6px;align-items:center;flex-wrap:wrap;font-family:var(--font-main);font-size:14px}
.slide-nav a{color:#fff;background:#555;padding:4px 9px;border-radius:4px;text-decoration:none}
.slide-nav a:hover{background:#777}
.slide-nav .hint{color:#bbb;margin-left:12px}

.slide{width:1920px;height:1080px;padding:80px 100px;display:flex;flex-direction:column;justify-content:flex-start;box-sizing:border-box;overflow:hidden;position:relative;margin:0 0 24px 0;scroll-margin-top:44px;background:#FAFAFA}
.slide-cover,.slide-section,.slide-ending{background:#3B82F6;color:#fff;justify-content:center;align-items:center;text-align:center}

.slide-title{font-size:52px;font-weight:800;line-height:1.25;padding-bottom:20px;border-bottom:3px solid #3B82F6;margin-bottom:44px}
.content{flex:1;display:flex;flex-direction:column;justify-content:center;padding-bottom:70px}
.lead{font-size:38px;line-height:1.6;margin-bottom:36px}
.lead b{color:#3B82F6}
.mute{color:#6B7280}
.slide-footer{position:absolute;bottom:40px;left:60px}
.logo-text{font-size:20px;font-weight:700;letter-spacing:2px;color:#6B7280}
.on-dark .logo-text{color:rgba(255,255,255,.65)}
.slide-number{position:absolute;bottom:40px;right:60px;font-size:20px;color:#6B7280}

.cover-tag{font-size:22px;font-weight:600;color:rgba(255,255,255,.7);letter-spacing:6px;margin-bottom:40px}
.cover-title{font-size:84px;font-weight:800;line-height:1.2;margin-bottom:28px}
.cover-rule{width:72px;height:3px;background:rgba(255,255,255,.55);margin:0 auto 32px}
.cover-subtitle{font-size:36px;color:rgba(255,255,255,.85);margin-bottom:48px}
.cover-meta{font-size:24px;color:rgba(255,255,255,.7)}
.section-num{font-size:96px;font-weight:900;color:rgba(255,255,255,.3);display:block;margin-bottom:16px}
.section-title{font-size:64px;font-weight:800}
.section-rule{width:56px;height:3px;background:rgba(255,255,255,.55);margin:32px auto 0}
.ending-title{font-size:84px;font-weight:800;margin-bottom:24px}
.ending-subtitle{font-size:36px;color:rgba(255,255,255,.85);margin-bottom:48px}
.ending-contact{font-size:34px;font-weight:700;color:#fff;background:rgba(255,255,255,.18);padding:18px 44px;border-radius:10px;display:inline-block}

.agenda-list{display:flex;flex-direction:column;gap:40px;margin-top:8px}
.agenda-item{display:flex;align-items:center;gap:40px}
.agenda-num{font-size:60px;font-weight:900;color:#3B82F6;min-width:110px;line-height:1}
.agenda-text{font-size:42px;font-weight:700}
.agenda-sub{font-size:30px;color:#6B7280;font-weight:500;margin-left:16px}

.row{display:flex;gap:40px;align-items:stretch}
.grow{flex:1}
.card{background:#fff;border:2px solid #E5E7EB;border-radius:12px;padding:36px 40px;box-shadow:0 2px 12px rgba(0,0,0,.06)}
.pill{display:inline-block;font-size:26px;font-weight:700;padding:6px 20px;border-radius:999px;background:#E5E7EB;color:#6B7280;margin-bottom:20px}
.pill.new{background:#3B82F6;color:#fff}
.fn{font-family:ui-monospace,'SF Mono',Menlo,Consolas,monospace;font-size:60px;font-weight:700;color:#3B82F6;margin-bottom:12px}
.role{font-size:46px;font-weight:800;margin-bottom:12px}
.desc{font-size:32px;color:#6B7280;line-height:1.5}

.callout{border-left:8px solid #3B82F6;background:rgba(59,130,246,.08);padding:28px 40px;font-size:36px;line-height:1.6;border-radius:0 10px 10px 0}
.callout b{color:#3B82F6}
.copyhint{margin-top:32px;font-size:32px;color:#6B7280}
.copyhint b{color:#1A1A1A}

.code-box{background:#111827;color:#E5E7EB;border-radius:10px;padding:34px 48px;font-family:ui-monospace,'SF Mono',Menlo,Consolas,monospace;font-size:46px;line-height:1.55;white-space:pre;text-align:left}
.code-box.sm{font-size:38px}
.code-box.xs{font-size:32px;padding:26px 40px;line-height:1.55}
.code-box .k{color:#93C5FD}
.code-box .n{color:#FCD34D}
.code-box .c{color:#9CA3AF}

.grid3{display:grid;grid-template-columns:repeat(3,1fr);gap:32px}
.item{display:flex;align-items:center;gap:28px;background:#fff;border:2px solid #E5E7EB;border-radius:12px;padding:34px 36px}
.item .no{width:64px;height:64px;border-radius:50%;background:#3B82F6;color:#fff;font-size:34px;font-weight:800;display:flex;align-items:center;justify-content:center;flex-shrink:0}
.item .name{font-size:42px;font-weight:800;line-height:1.3}
.item .sub{font-size:28px;color:#6B7280}

.flow{display:flex;align-items:stretch;gap:24px}
.flow-box{flex:1;background:#fff;border:3px solid #E5E7EB;border-radius:12px;padding:34px 20px;text-align:center;font-size:36px;font-weight:800;line-height:1.4;display:flex;flex-direction:column;justify-content:center;gap:10px}
.flow-box.hl{border-color:#3B82F6}
.flow-box small{font-size:28px;font-weight:600;color:#6B7280;font-family:ui-monospace,'SF Mono',Menlo,Consolas,monospace}
.flow-arrow{align-self:center;font-size:56px;color:#3B82F6;font-weight:900}

.big-row{display:flex;align-items:center;gap:40px;margin-bottom:36px}
.bignum{text-align:center;min-width:300px}
.bignum .v{font-size:120px;font-weight:900;color:#3B82F6;line-height:1}
.bignum .t{font-size:32px;font-weight:700;color:#6B7280;margin-top:10px}
.gauge{flex:1;height:56px;background:#E5E7EB;border-radius:6px;position:relative;overflow:hidden}
.gauge i{display:block;height:100%;width:100%;background:#3B82F6;opacity:.85}
.gauge-labels{display:flex;justify-content:space-between;margin-top:8px;font-size:28px;font-weight:700;color:#6B7280}

.bar-row{display:flex;align-items:center;gap:32px;margin-bottom:30px}
.bar-num{font-size:64px;font-weight:900;color:#3B82F6;min-width:170px;text-align:right;line-height:1}
.bar-track{flex:1;height:64px;background:#E5E7EB;border-radius:6px;overflow:hidden}
.bar-fill{height:100%;background:#3B82F6;border-radius:6px}
.bar-desc{font-size:38px;font-weight:700;min-width:280px}

.zones{display:flex;height:230px;border-radius:8px;overflow:hidden}
.zone{display:flex;flex-direction:column;align-items:center;justify-content:center;font-size:56px;font-weight:800}
.zone small{font-size:44px;font-weight:700;margin-top:6px}
.z1{width:29.32%;background:rgba(59,130,246,.22)}
.z2{width:39.10%;background:rgba(59,130,246,.5)}
.z3{width:31.58%;background:#3B82F6;color:#fff}
.ticks{position:relative;height:60px;margin-top:14px;font-size:38px;font-weight:800;color:#6B7280}
.ticks span{position:absolute;top:0;transform:translateX(-50%)}
.ticks span.l{transform:none}
.ticks span.r{transform:translateX(-100%)}

.annot{display:flex;align-items:center;gap:48px;margin-bottom:24px}
.annot .code-box{flex:0 0 auto}
.annot .say{font-size:38px;font-weight:700}
.annot .say b{color:#3B82F6}

.cgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:36px}
.ccard{background:#fff;border:2px solid #E5E7EB;border-radius:12px;padding:40px 40px;display:flex;flex-direction:column}
.ccard .badge{align-self:flex-start;background:#3B82F6;color:#fff;font-size:34px;font-weight:800;padding:6px 22px;border-radius:999px;margin-bottom:22px}
.ccard .q{font-size:44px;font-weight:800;line-height:1.5;margin-bottom:20px}
.ccard .h{font-size:34px;color:#6B7280;line-height:1.55}
.ccard .code-box{font-size:36px;padding:26px 30px;margin-top:auto}
.ccard .h{margin-bottom:28px}

.recap{display:flex;flex-direction:column;gap:22px;margin-bottom:34px}
.recap-row{display:flex;align-items:center;gap:36px}
.term{font-family:ui-monospace,'SF Mono',Menlo,Consolas,monospace;font-size:40px;font-weight:700;color:#3B82F6;min-width:420px}
.term.plain{font-family:inherit}
.def{font-size:40px;font-weight:600}
.nums{display:flex;gap:36px}
.nums .card{flex:1;text-align:center;padding:26px}
.nums .v{font-size:56px;font-weight:900;color:#3B82F6}
.nums .t{font-size:30px;color:#6B7280;font-weight:700}

.chips{display:flex;gap:18px;flex-wrap:wrap;margin-top:34px}
.chip{background:#fff;border:2px solid #3B82F6;border-radius:999px;padding:10px 28px;font-size:34px;font-weight:700;display:flex;gap:14px;align-items:center}
.chip b{color:#3B82F6}
.chip .m{font-family:ui-monospace,'SF Mono',Menlo,Consolas,monospace}
.compact .item{padding:14px 30px}
.rgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:32px}
.rcard{background:#fff;border:2px solid #E5E7EB;border-radius:12px;padding:32px 34px}
.rcard .rt{font-size:28px;font-weight:800;color:#3B82F6;margin-bottom:12px}
.rcard .rq{font-size:36px;font-weight:800;line-height:1.45;margin-bottom:22px}
.rcard .rq .m,.rcard .ra .m{font-family:ui-monospace,'SF Mono',Menlo,Consolas,monospace;color:#3B82F6}
.rcard .ro{font-size:30px;line-height:1.55;margin-bottom:8px}
.rcard .ra{font-size:34px;font-weight:800;line-height:1.5;margin-bottom:14px}
.rcard .rd{font-size:29px;color:#6B7280;line-height:1.55}
.ttable{width:100%;border-collapse:collapse;font-size:26px;margin-bottom:26px}
.ttable th{text-align:left;color:#6B7280;font-weight:700;padding:8px 16px;border-bottom:2px solid #1A1A1A}
.ttable td{padding:9px 16px;border-bottom:1px solid #E5E7EB}
.ttable td:first-child{font-weight:800;color:#3B82F6;white-space:nowrap}
.ttable td:nth-child(2){font-weight:700}
.tcall{font-size:27px;line-height:1.55;padding:16px 28px}
.quiz-tag{font-size:30px;font-weight:800;color:#3B82F6;letter-spacing:4px;margin-bottom:12px}
.quiz-q{font-size:50px;font-weight:800;line-height:1.5;margin-bottom:40px}
.opts{display:grid;grid-template-columns:1fr 1fr;gap:28px}
.opt{display:flex;gap:24px;align-items:center;background:#fff;border:2px solid #E5E7EB;border-radius:12px;padding:30px 36px;font-size:40px;font-weight:600}
.opt .no{width:64px;height:64px;border-radius:50%;background:#3B82F6;color:#fff;display:flex;align-items:center;justify-content:center;font-size:34px;font-weight:800;flex-shrink:0}
.opt .m{font-family:ui-monospace,'SF Mono',Menlo,Consolas,monospace;font-size:36px}
.quiz-hint{margin-top:36px;font-size:32px;color:#6B7280}

.ans-row{display:flex;align-items:center;gap:56px;margin-bottom:40px}
.ans-no{font-size:170px;font-weight:900;color:#3B82F6;line-height:1}
.ans-text{font-size:56px;font-weight:800;line-height:1.35}
.ans-text .m{font-family:ui-monospace,'SF Mono',Menlo,Consolas,monospace;color:#3B82F6}

.teacher-tag{display:inline-block;background:#1A1A1A;color:#fff;font-size:26px;font-weight:700;padding:8px 22px;border-radius:6px;margin-bottom:22px;align-self:flex-start}
.tlist{list-style:none;display:flex;flex-direction:column;gap:26px}
.tlist li{font-size:27px;line-height:1.55;padding-left:36px;position:relative}
.tlist li::before{content:'—';position:absolute;left:0;color:#3B82F6;font-weight:800}
.tlist b{color:#3B82F6}

.logo-text,.slide-number,.slide-footer,.def,.term,.pill,.badge,.chip,.rt,.quiz-tag,.teacher-tag,.agenda-num,.bar-num,.bar-desc,.role,.fn{white-space:nowrap}
.recap-row{flex-wrap:nowrap}.recap-row .def{flex:0 0 auto}
.present-btn{background:#3B82F6;color:#fff;border:0;border-radius:4px;padding:4px 12px;font:700 14px var(--font-main);cursor:pointer;margin-left:8px}
body.present{padding-top:0;background:#000;overflow:hidden}
body.present .slide-nav,body.present .download-bar{display:none!important}
body.present .slide{display:none!important;position:fixed;left:0;top:0;margin:0;transform-origin:0 0}
body.present .slide.cur{display:flex!important}
.download-bar{width:1920px;padding:36px 0 80px;text-align:center;font-family:var(--font-main)}
.download-bar button{font-size:24px;font-weight:700;padding:16px 40px;background:#3B82F6;color:#fff;border:0;border-radius:8px;cursor:pointer}
.download-bar button:disabled{opacity:.5;cursor:wait}
.download-bar #downloadStatus{display:block;margin-top:14px;font-size:20px;color:#444}
"""


def footer(dark=False):
    return f'<div class="slide-footer"><span class="logo-text">{LOGO}</span></div>'


def numtag(n):
    return f'<div class="slide-number">{n} / {TOTAL}</div>'


def body(n, title, inner):
    return (
        f'<div class="slide slide-body" id="slide-{n}">\n'
        f'  <h2 class="slide-title">{title}</h2>\n  <div class="content">\n{inner}\n  </div>\n  {footer()}\n  {numtag(n)}\n</div>'
    )


slides = []
import os
_here = os.path.dirname(os.path.abspath(__file__))
import base64
WIRING_IMG_B64 = base64.b64encode(open(os.path.join(_here, "..", "images", "wiring-codemode4-tinkercad.png"), "rb").read()).decode()
HINT = "<span style='font-size:34px;color:#6B7280;font-weight:600'>막혔다면 여기서 확인해요</span>"


def aline(html, plain, mark, width=48):
    pad = " " * max(2, width - len(plain))
    return html + pad + f'<span class="c">// {mark}</span>'


def chips(pairs):
    return '<div class="chips">' + "".join(
        f'<span class="chip"><b>{n}</b><span class="m">{v}</span></span>' for n, v in pairs) + "</div>"


def bar(num, pct, desc):
    return (f'<div class="bar-row"><span class="bar-num">{num}</span>'
            f'<div class="bar-track"><div class="bar-fill" style="width:{pct}%"></div></div>'
            f'<span class="bar-desc">{desc}</span></div>')


# 1 표지
slides.append(f"""<div class="slide slide-cover on-dark" id="slide-1">
  <div class="cover-content">
    <div class="cover-tag">CODE MODE #4</div>
    <h1 class="cover-title">빛으로 연주하는<br>악기를 만들어 보자!</h1>
    <div class="cover-rule"></div>
    <p class="cover-subtitle">손으로 빛을 가리면 소리가 바뀌는 🎵 빛 테레민을 만들어 봅니다</p>
    <div class="cover-meta">2026.12.05 · {LOGO}</div>
  </div>
  {footer()}
</div>""")

# 수업 시작 전에 코드를 받을 사이트를 먼저 열어 둔다.
slides.append(body(0, "🌐 수업 사이트를 먼저 열어 주세요", f"""  <p class="lead">브라우저 <b>주소창</b>에 아래 주소를 입력해 주세요.</p>
  <div class="callout" style="text-align:center;padding:36px;margin-bottom:42px">
    <a href="https://{SITE}" target="_blank" rel="noopener noreferrer" onclick="event.stopPropagation()" style="font-size:68px;font-weight:800;letter-spacing:1px;color:#2563EB;text-decoration:none;white-space:nowrap">{SITE}</a>
  </div>
  <div class="agenda-list">
    <div class="agenda-item"><span class="agenda-num">01</span><span class="agenda-text">주소를 입력하고 접속해 주세요<span class="agenda-sub">검색창 대신 브라우저 맨 위의 주소창에 입력해요. 로그인은 필요 없어요.</span></span></div>
    <div class="agenda-item"><span class="agenda-num">02</span><span class="agenda-text">오늘 수업 ‘빛 테레민’을 확인해 주세요<span class="agenda-sub">선생님이 안내하는 단계의 코드를 찾아 주세요.</span></span></div>
    <div class="agenda-item"><span class="agenda-num">03</span><span class="agenda-text">코드를 복사해서 아두이노에 붙여 넣어 주세요<span class="agenda-sub">사이트는 닫지 말고 수업이 끝날 때까지 열어 두세요.</span></span></div>
  </div>"""))

# 목차
slides.append(body(2, "오늘의 순서", """  <div class="agenda-list">
    <div class="agenda-item"><span class="agenda-num">01</span><span class="agenda-text">지난 시간 복습 &amp; 회로 연결<span class="agenda-sub">퀴즈 3문제, 조도센서와 부저 연결하기</span></span></div>
    <div class="agenda-item"><span class="agenda-num">02</span><span class="agenda-text">⭐ 1~2단계<span class="agenda-sub">부저로 소리 내기, 나만의 멜로디</span></span></div>
    <div class="agenda-item"><span class="agenda-num">03</span><span class="agenda-text">⭐⭐⭐ 3~5단계<span class="agenda-sub">빛으로 소리 높이 조절하기, 도·미·솔, 조용하게 만들기</span></span></div>
    <div class="agenda-item"><span class="agenda-num">04</span><span class="agenda-text">🏆 도전 미션 · 나만의 3음 악기 &amp; 퀴즈<span class="agenda-sub">숫자를 바꿔서 내 마음대로 연주해요</span></span></div>
  </div>"""))

# 복습 (지난 시간 가변저항 퀴즈 재사용)
slides.append(body(0, "🔁 지난 시간 복습", """  <div class="rgrid">
    <div class="rcard"><div class="rt">Q1</div><div class="rq">다음 중 LED의 <b>밝기를 조절하는 명령어</b>는?</div>
      <div class="ro">① <span class="m">analogRead()</span></div><div class="ro">② <span class="m">digitalRead()</span></div><div class="ro">③ <span class="m">analogWrite()</span></div><div class="ro">④ <span class="m">delay()</span></div></div>
    <div class="rcard"><div class="rt">Q2</div><div class="rq"><span class="m">analogWrite(ledPin, 255);</span> LED는 어떻게 될까요?</div>
      <div class="ro">① 완전히 꺼진다</div><div class="ro">② 아주 어둡게 켜진다</div><div class="ro">③ 가장 밝게 켜진다</div><div class="ro">④ 센서값을 읽는다</div></div>
    <div class="rcard"><div class="rt">Q3</div><div class="rq"><span class="m">if (sensorValue &gt; 500)</span> 의 뜻은?</div>
      <div class="ro">① 센서값이 500보다 작다면</div><div class="ro">② 센서값이 500보다 크다면</div><div class="ro">③ LED를 500번 켠다</div><div class="ro">④ 500초 기다린다</div></div>
  </div>
  <p class="quiz-hint" style="margin-top:28px">힌트: <b>&lt;</b> 는 “작다”, <b>&gt;</b> 는 “크다” 예요.</p>"""))

slides.append(body(0, "✅ 복습 정답", """  <div class="rgrid">
    <div class="rcard"><div class="rt">Q1</div><div class="ra">③ analogWrite()</div><div class="rd">지난 시간엔 <b>숫자</b>로 LED 밝기를 바꿨어요. 오늘은 숫자로 <b>소리 높이</b>를 바꿔요!</div></div>
    <div class="rcard"><div class="rt">Q2</div><div class="ra">③ 가장 밝게 켜진다</div><div class="rd">숫자가 클수록 밝았죠? 오늘도 <b>숫자가 클수록 높은 소리</b>가 나요.</div></div>
    <div class="rcard"><div class="rt">Q3</div><div class="ra">② 센서값이 500보다 크다면</div><div class="rd"><b>&gt;</b> 는 “크다”예요. 오늘은 <b>&lt;</b> (작다)를 쓸 거예요.</div></div>
  </div>"""))

# 3 새 명령어
slides.append(body(3, "오늘 새로 만날 명령어", """  <div class="row" style="margin-bottom:22px">
    <div class="card grow" style="border-color:#3B82F6">
      <span class="pill new">NEW ✨</span>
      <div class="fn">tone()</div>
      <div class="role">소리 내기</div>
      <div class="desc">부저에서 <b>숫자 높이</b>의 소리를 내요</div>
    </div>
    <div class="card grow" style="border-color:#3B82F6">
      <span class="pill new">NEW ✨</span>
      <div class="fn">noTone()</div>
      <div class="role">소리 끄기</div>
      <div class="desc">울리고 있는 소리를 멈춰요</div>
    </div>
  </div>
  <div class="card" style="margin-bottom:22px"><span class="pill">다시 만나요</span><div class="desc" style="font-size:36px;margin-top:10px"><b style="color:#1A1A1A">analogRead()</b> 센서 숫자 읽기 &nbsp;·&nbsp; <b style="color:#1A1A1A">map()</b> 숫자 범위 바꾸기 &nbsp;·&nbsp; <b style="color:#1A1A1A">else if</b> 구간 나누기</div></div>
  <div class="callout">오늘 꼭 기억할 것: <b>tone(핀, 숫자)</b> → 숫자가 클수록 <b>높은 소리</b>!</div>"""))

# 4 준비물
slides.append(body(4, "🔧 준비물", """  <div class="grid3" style="margin-bottom:40px">
    <div class="item"><span class="no">1</span><div><div class="name">Arduino UNO</div><div class="sub">1개</div></div></div>
    <div class="item"><span class="no">2</span><div><div class="name">조도센서(CDS)</div><div class="sub">1개</div></div></div>
    <div class="item"><span class="no">3</span><div><div class="name">1kΩ 저항</div><div class="sub">1개</div></div></div>
    <div class="item"><span class="no">4</span><div><div class="name">피에조 부저</div><div class="sub">1개</div></div></div>
    <div class="item"><span class="no">5</span><div><div class="name">브레드보드</div><div class="sub">1개</div></div></div>
    <div class="item"><span class="no">6</span><div><div class="name">점퍼선</div><div class="sub">필요한 만큼</div></div></div>
  </div>
  <p class="lead mute">다 챙겼으면 손을 들어 주세요 ✋</p>"""))

# 5 조도센서 연결
slides.append(body(5, "🔧 조도센서 연결하기", """  <p class="lead">조도센서는 빛이 <b>밝을수록 숫자가 커지게</b> 연결해요.</p>
  <div class="flow" style="margin-bottom:44px">
    <div class="flow-box hl">5V</div><div class="flow-arrow">→</div>
    <div class="flow-box">조도센서<br>(CDS)</div><div class="flow-arrow">→</div>
    <div class="flow-box hl">A0<small>여기서 숫자를 읽어요</small></div><div class="flow-arrow">→</div>
    <div class="flow-box">1kΩ<br>저항</div><div class="flow-arrow">→</div>
    <div class="flow-box hl">GND</div>
  </div>
  <div class="callout">조도센서는 <b>다리 방향이 없어요</b>. 어느 쪽을 꽂아도 괜찮아요.<br>조도센서와 저항이 <b>만나는 곳</b>에서 A0 선으로 숫자를 읽어요!</div>"""))

# 6 부저 연결
slides.append(body(6, "🔔 부저 연결하기", """  <p class="lead">이번에는 부저를 <b>8번 핀</b>에 연결해요.</p>
  <div class="flow" style="margin-bottom:44px">
    <div class="flow-box hl">8번 핀</div><div class="flow-arrow">→</div>
    <div class="flow-box">부저<br>+ 표시 다리</div><div class="flow-arrow">→</div>
    <div class="flow-box">부저<br>반대쪽 다리</div><div class="flow-arrow">→</div>
    <div class="flow-box hl">GND</div>
  </div>
  <div class="callout"><b>+ 표시</b>가 있는 다리를 8번 핀 쪽으로 꽂아요.<br>부저는 소리가 나는 <b>동그란 부분이 위</b>로 오게 놓아요.</div>"""))

# 전체 회로 그림
slides.append(body(0, "🔌 전체 회로 한눈에 보기", """  <div class="row" style="align-items:center;gap:56px">
    <img src="data:image/png;base64,""" + WIRING_IMG_B64 + """" alt="전체 회로" style="height:700px;width:auto;flex:0 0 auto;border:2px solid #E5E7EB;border-radius:12px;background:#fff">
    <div class="grow">
      <div class="role" style="font-size:40px;margin-bottom:20px">✔ 다 연결했나요?</div>
      <div class="desc" style="font-size:32px;line-height:1.65;color:#1A1A1A">
        <b>1.</b> Arduino <b>5V</b> → 브레드보드 <b>+</b> 줄<br>
        <b>2.</b> Arduino <b>GND</b> → 브레드보드 <b>−</b> 줄<br>
        <b>3.</b> 조도센서: 한쪽 → <b>+</b> 줄, 다른 쪽 → <b>A0</b>로 가는 줄<br>
        <b>4.</b> 1kΩ 저항: 한쪽 → <b>A0</b>로 가는 줄, 다른 쪽 → <b>−</b> 줄<br>
        <b>5.</b> 부저: + 표시 다리 → <b>8번 핀</b>, 반대 다리 → <b>−</b> 줄<br>
        <span class="mute" style="font-size:28px">USB는 마지막에 꽂아요!</span>
      </div>
      <div class="callout" style="margin-top:28px;font-size:32px">이 회로로 <b>1~5단계를 끝까지</b> 해요.<br>이제부터는 <b>코드만</b> 바꿔요!</div>
    </div>
  </div>"""))

# 7 1단계
slides.append(body(7, "⭐ 1단계 · 부저로 도레미 소리 내기", """  <div class="callout" style="margin-bottom:40px">코드를 업로드하면 부저에서 <b>도 레 미 파 솔</b> 소리가 나요! 🎵<br>잘 들어 보세요. 소리가 점점 <b>높아지나요?</b><br><span class="mute" style="font-size:32px">소리가 안 나면 부저 + 다리가 8번 핀 쪽인지 확인해요.</span></div>
  <div class="annot"><div class="code-box sm"><span class="k">tone</span>(buzzerPin, <span class="n">262</span>);</div><div class="say">부저에서 <b>262</b> 높이의 소리를 내요 (도)</div></div>
  <div class="annot"><div class="code-box sm"><span class="k">delay</span>(<span class="n">500</span>);</div><div class="say"><b>0.5초</b> 동안 그대로 기다려요 <span class="mute" style="font-size:30px">(1000 = 1초)</span></div></div>
  <p class="copyhint">📋 전체 코드는 사이트에서 복사해요 → <b>""" + SITE + """</b> 의 1단계</p>"""))

# 8 소리 높이 숫자
slides.append(body(8, "🔎 숫자가 클수록 높은 소리!", """  <p class="lead">소리의 높이는 <b>숫자</b>로 정해요.</p>
  """ + bar(262, 50, "도") + bar(330, 63, "미") + bar(392, 75, "솔") + bar(523, 100, "높은 도") + """
  <div class="annot" style="margin-top:20px"><div class="code-box sm"><span class="k">tone</span>(buzzerPin, <span class="n">262</span>);</div><div class="say"><b>262</b> 높이의 소리를 내요</div></div>"""))

# 9 2단계 미션
slides.append(body(9, "⭐⭐ 2단계 · 빈칸을 채워 나만의 멜로디를 만들어요!", """  <div class="code-box sm" style="margin-bottom:28px"><span class="k">pinMode</span>(<span class="n">____</span>, OUTPUT);
<span class="k">tone</span>(buzzerPin, <span class="n">____</span>);   <span class="c">// 솔</span>
<span class="k">tone</span>(buzzerPin, <span class="n">____</span>);   <span class="c">// 높은 도</span>
<span class="k">delay</span>(<span class="n">____</span>);
<span class="k">tone</span>(<span class="n">____</span>, <span class="n">392</span>);</div>
  <div class="row" style="margin-bottom:8px">
    <div class="card grow"><div class="role" style="font-size:38px">다 채웠다면?</div><div class="desc" style="font-size:34px">숫자를 바꿔서<br><b style="color:#3B82F6">나만의 멜로디</b>를 만들어 보세요!</div></div>
    <div class="card grow"><div class="role" style="font-size:38px">생각해 보기 🤔</div><div class="desc" style="font-size:34px">delay 숫자가 커지면<br>소리는 어떻게 될까요?</div></div>
  </div>
  <p class="copyhint">📋 빈칸 코드는 사이트에서 복사해요 → <b>""" + SITE + """</b> 의 2단계</p>"""))

# 2단계 정답
slides.append(body(0, "✅ 2단계 정답 " + HINT, """  <div class="code-box xs" style="font-size:30px;padding:22px 36px">""" + "\n".join([
    '<span class="k">int</span> buzzerPin = 8;',
    '<span class="k">void</span> setup() {',
    aline('  <span class="k">pinMode</span>(<span class="n">buzzerPin</span>, OUTPUT);', '  pinMode(buzzerPin, OUTPUT);', '①', 40),
    '}',
    '<span class="k">void</span> loop() {',
    aline('  <span class="k">tone</span>(buzzerPin, <span class="n">392</span>);', '  tone(buzzerPin, 392);', '②', 40),
    aline('  <span class="k">tone</span>(buzzerPin, <span class="n">523</span>);', '  tone(buzzerPin, 523);', '③', 40),
    aline('  <span class="k">delay</span>(<span class="n">1000</span>);', '  delay(1000);', '④', 40),
    aline('  <span class="k">tone</span>(<span class="n">buzzerPin</span>, 392);', '  tone(buzzerPin, 392);', '⑤', 40),
    '  ...',
    '}',
]) + """</div>
  """ + chips([("①", "buzzerPin"), ("②", "392"), ("③", "523"), ("④", "1000"), ("⑤", "buzzerPin")])))

# 음 높이 숫자표 (2단계 나만의 멜로디, 도전 미션용)
slides.append(body(0, "🎵 음 높이 숫자표", """  <p class="lead">나만의 멜로디와 도전 미션에서 이 숫자를 골라서 써요.</p>
  <div class="row" style="margin-bottom:24px">
    <div class="card grow" style="text-align:center"><div class="desc">도</div><div class="fn" style="margin:6px 0 0;font-size:52px">262</div></div>
    <div class="card grow" style="text-align:center"><div class="desc">레</div><div class="fn" style="margin:6px 0 0;font-size:52px">294</div></div>
    <div class="card grow" style="text-align:center"><div class="desc">미</div><div class="fn" style="margin:6px 0 0;font-size:52px">330</div></div>
    <div class="card grow" style="text-align:center"><div class="desc">파</div><div class="fn" style="margin:6px 0 0;font-size:52px">349</div></div>
  </div>
  <div class="row" style="margin-bottom:28px">
    <div class="card grow" style="text-align:center"><div class="desc">솔</div><div class="fn" style="margin:6px 0 0;font-size:52px">392</div></div>
    <div class="card grow" style="text-align:center"><div class="desc">라</div><div class="fn" style="margin:6px 0 0;font-size:52px">440</div></div>
    <div class="card grow" style="text-align:center"><div class="desc">시</div><div class="fn" style="margin:6px 0 0;font-size:52px">494</div></div>
    <div class="card grow" style="text-align:center"><div class="desc">높은 도</div><div class="fn" style="margin:6px 0 0;font-size:52px">523</div></div>
  </div>
  <div class="callout">숫자가 클수록 <b>높은 소리</b>예요. 아무 숫자(예: 700)를 써도 소리는 나요!</div>"""))

# 10 3단계 흐름
slides.append(body(10, "⭐⭐⭐ 3단계 · 빛으로 소리 높이를 조절하자!", """  <p class="lead">조도센서에 손을 가까이 대면 소리가 <b>같이 변하도록</b> 만들어 봅니다!</p>
  <div class="flow">
    <div class="flow-box">🖐️<br>손으로 빛을<br>가려요</div><div class="flow-arrow">→</div>
    <div class="flow-box hl">빛의 숫자를<br>읽어요<small>analogRead</small></div><div class="flow-arrow">→</div>
    <div class="flow-box hl">소리 높이로<br>바꿔요<small>map</small></div><div class="flow-arrow">→</div>
    <div class="flow-box hl">부저가<br>울려요!<small>tone</small></div>
  </div>
  <p class="copyhint">📋 코드는 사이트에서 복사해요 → <b>""" + SITE + """</b> 의 3단계</p>"""))

# 11 map
slides.append(body(11, "🧠 map()은 숫자의 범위를 바꿔 줘요", """  <div class="code-box" style="margin-bottom:32px"><span class="k">map</span>(sensorValue, 0, 1023, <span class="n">200, 1000</span>);</div>
  <div class="row" style="margin-bottom:32px">
    <div class="card grow" style="text-align:center"><div class="fn" style="margin:0 0 10px;font-size:44px">sensorValue</div><div class="desc">지금 읽은<br>빛의 숫자</div></div>
    <div class="card grow" style="text-align:center"><div class="fn" style="margin:0 0 10px;font-size:44px">0, 1023</div><div class="desc">빛의 숫자가 가질 수 있는<br><b>범위</b></div></div>
    <div class="card grow" style="text-align:center;border-color:#3B82F6"><div class="fn" style="margin:0 0 10px;font-size:44px">200, 1000</div><div class="desc">부저가 낼 소리 높이의<br><b>범위</b></div></div>
  </div>
  <div class="callout">0~1023 숫자를 <b>200~1000 숫자로</b> 바꿔 줘요. <b>외우지 않아도 돼요!</b><br>빛이 밝을수록 숫자가 크니까 <b>밝을수록 높은 소리</b>가 나요.</div>"""))

# 11-2 map 예시
slides.append(body(0, "🔍 이렇게 바뀌어요", """  <div class="row" style="align-items:center;margin-bottom:34px">
    <div class="card grow" style="text-align:center;padding:26px 10px"><div class="desc">빛의 숫자</div><div class="fn" style="margin:6px 0 0;font-size:52px">0</div><div class="flow-arrow" style="font-size:40px">↓</div><div class="fn" style="margin:0;font-size:52px">200</div><div class="desc">가장 낮은 소리</div></div>
    <div class="card grow" style="text-align:center;padding:26px 10px"><div class="desc">빛의 숫자</div><div class="fn" style="margin:6px 0 0;font-size:52px">256</div><div class="flow-arrow" style="font-size:40px">↓</div><div class="fn" style="margin:0;font-size:52px">400</div><div class="desc">낮은 소리</div></div>
    <div class="card grow" style="text-align:center;padding:26px 10px;border-color:#3B82F6"><div class="desc">빛의 숫자</div><div class="fn" style="margin:6px 0 0;font-size:52px">512</div><div class="flow-arrow" style="font-size:40px">↓</div><div class="fn" style="margin:0;font-size:52px">600</div><div class="desc">중간 소리</div></div>
    <div class="card grow" style="text-align:center;padding:26px 10px"><div class="desc">빛의 숫자</div><div class="fn" style="margin:6px 0 0;font-size:52px">768</div><div class="flow-arrow" style="font-size:40px">↓</div><div class="fn" style="margin:0;font-size:52px">800</div><div class="desc">높은 소리</div></div>
    <div class="card grow" style="text-align:center;padding:26px 10px"><div class="desc">빛의 숫자</div><div class="fn" style="margin:6px 0 0;font-size:52px">1023</div><div class="flow-arrow" style="font-size:40px">↓</div><div class="fn" style="margin:0;font-size:52px">1000</div><div class="desc">가장 높은 소리</div></div>
  </div>
  <div class="callout">손으로 가리면 숫자가 <b>작아져서 낮은 소리</b>, 불빛을 비추면 숫자가 <b>커져서 높은 소리</b>가 나요.</div>"""))

# 시리얼 모니터 (기준 숫자 찾기)
slides.append(body(0, "📝 시리얼 모니터로 우리 교실 숫자 찾기", """  <div class="compact" style="display:flex;flex-direction:column;gap:14px;margin-bottom:26px">
    <div class="item"><span class="no">1</span><div class="name" style="font-size:36px">3단계 코드를 업로드해요 <span class="sub">(빛의 숫자를 화면에 보내 줘요)</span></div></div>
    <div class="item"><span class="no">2</span><div class="name" style="font-size:36px">도구 → <b>시리얼 모니터</b>를 열어요 <span class="sub">(속도 9600)</span></div></div>
    <div class="item"><span class="no">3</span><div class="name" style="font-size:36px">손으로 <b>꽉 가렸을 때</b> 숫자를 적어요</div></div>
    <div class="item"><span class="no">4</span><div class="name" style="font-size:36px">손을 떼고 <b>가장 밝을 때</b> 숫자를 적어요</div></div>
  </div>
  <div class="callout">이 숫자는 4단계에서 <b>기준 숫자</b>를 정할 때 써요. 교실 밝기마다 숫자가 달라요!<br><span class="mute" style="font-size:30px">코드에 새로 생긴 <b>Serial</b> 두 줄은 숫자를 화면에 보여 주는 줄이에요. 외우지 않아도 돼요.</span></div>"""))

# 3단계 정답
slides.append(body(0, "✅ 3단계 정답 " + HINT, """  <div class="code-box xs">""" + "\n".join([
    aline('<span class="k">pinMode</span>(<span class="n">buzzerPin</span>, <span class="n">OUTPUT</span>);', 'pinMode(buzzerPin, OUTPUT);', '① ②'),
    aline('<span class="k">int</span> sensorValue = <span class="k">analogRead</span>(<span class="n">sensorPin</span>);', 'int sensorValue = analogRead(sensorPin);', '③'),
    aline('<span class="k">int</span> pitch = <span class="k">map</span>(sensorValue, 0, <span class="n">1023</span>, 200, <span class="n">1000</span>);', 'int pitch = map(sensorValue, 0, 1023, 200, 1000);', '④ ⑤'),
    aline('<span class="k">tone</span>(<span class="n">buzzerPin</span>, <span class="n">pitch</span>);', 'tone(buzzerPin, pitch);', '⑥ ⑦'),
    '<span class="k">delay</span>(50);',
]) + """</div>
  """ + chips([("①", "buzzerPin"), ("②", "OUTPUT"), ("③", "sensorPin"), ("④", "1023"), ("⑤", "1000"), ("⑥", "buzzerPin"), ("⑦", "pitch")])))

# 12 4단계 3구간
slides.append(body(12, "🔥 4단계 · 빛의 세기에 따라 도·미·솔!", """  <p class="lead">빛의 숫자에 따라 소리를 <b>3가지</b>로 나눠요.</p>
  <div class="zones">
    <div class="zone z1" style="width:22%">어두우면<small>도 (262)</small></div>
    <div class="zone z2" style="width:38%">중간이면<small>미 (330)</small></div>
    <div class="zone z3" style="width:40%">밝으면<small>솔 (392)</small></div>
  </div>
  <div class="ticks"><span class="l" style="left:0">0</span><span style="left:22%">100</span><span style="left:60%">400</span><span class="r" style="left:100%">1023</span></div>
  <p class="copyhint" style="margin-top:44px">📋 코드는 사이트에서 복사해요 → <b>""" + SITE + """</b> 의 4단계<br><span style="font-size:28px">기준 숫자 100과 400은 우리 교실에서 찾은 숫자에 맞게 바꿔도 돼요.</span></p>"""))

# 13 else if
slides.append(body(13, "🔥 4단계 핵심 줄 · else if", """  <div class="annot"><div class="code-box sm"><span class="k">if</span> (sensorValue &lt; 100) {</div><div class="say"><b>100</b>보다 작다면 (어두움)</div></div>
  <div class="annot"><div class="code-box sm">} <span class="k">else if</span> (sensorValue &lt; 400) {</div><div class="say">아니고, <b>400</b>보다 작다면 (중간)</div></div>
  <div class="annot" style="margin-bottom:40px"><div class="code-box sm">} <span class="k">else</span> {</div><div class="say">둘 다 아니라면 (밝음)</div></div>
  <div class="callout"><b>else if</b> = “아니고, 이렇다면”<br>위에서부터 <b>차례로</b> 물어봐요!</div>"""))

# 4단계 정답
slides.append(body(0, "✅ 4단계 정답 " + HINT, """  <div class="code-box xs" style="font-size:30px;padding:22px 36px">""" + "\n".join([
    aline('<span class="k">pinMode</span>(<span class="n">buzzerPin</span>, <span class="n">OUTPUT</span>);', 'pinMode(buzzerPin, OUTPUT);', '① ②'),
    aline('<span class="k">int</span> sensorValue = <span class="k">analogRead</span>(<span class="n">sensorPin</span>);', 'int sensorValue = analogRead(sensorPin);', '③'),
    aline('<span class="k">if</span> (sensorValue &lt; <span class="n">100</span>) {', 'if (sensorValue < 100) {', '④'),
    aline('  <span class="k">tone</span>(buzzerPin, <span class="n">262</span>);', '  tone(buzzerPin, 262);', '⑤'),
    aline('} <span class="k">else if</span> (<span class="n">sensorValue</span> &lt; <span class="n">400</span>) {', '} else if (sensorValue < 400) {', '⑥ ⑦'),
    aline('  <span class="k">tone</span>(buzzerPin, <span class="n">330</span>);', '  tone(buzzerPin, 330);', '⑧'),
    '} <span class="k">else</span> {',
    aline('  <span class="k">tone</span>(<span class="n">buzzerPin</span>, <span class="n">392</span>);', '  tone(buzzerPin, 392);', '⑨ ⑩'),
    '}',
    '<span class="k">delay</span>(100);',
]) + """</div>
  """ + chips([("①", "buzzerPin"), ("②", "OUTPUT"), ("③", "sensorPin"), ("④", "100"), ("⑤", "262"), ("⑥", "sensorValue"), ("⑦", "400"), ("⑧", "330"), ("⑨", "buzzerPin"), ("⑩", "392")])))

# 14 5단계
slides.append(body(14, "🔥 5단계 · 손으로 꽉 가리면 조용! 🤫", """  <p class="lead">아주 어두울 때는 소리를 <b>꺼요</b>. 그다음부터 도·미·솔이에요.</p>
  <div class="zones">
    <div class="zone" style="width:14%;background:rgba(107,114,128,.28);font-size:34px">조용<small style="font-size:30px">noTone</small></div>
    <div class="zone" style="width:20%;background:rgba(59,130,246,.22);font-size:46px">도<small>262</small></div>
    <div class="zone" style="width:30%;background:rgba(59,130,246,.45);font-size:46px">미<small>330</small></div>
    <div class="zone" style="width:36%;background:rgba(59,130,246,.75);color:#fff;font-size:46px">솔<small>392</small></div>
  </div>
  <div class="ticks"><span class="l" style="left:0">0</span><span style="left:14%">30</span><span style="left:34%">100</span><span style="left:64%">400</span><span class="r" style="left:100%">1023</span></div>
  <p class="copyhint" style="margin-top:44px">📋 코드는 사이트에서 복사해요 → <b>""" + SITE + """</b> 의 5단계<br><span style="font-size:28px">새 명령어 <b>noTone(buzzerPin)</b> = 소리 끄기. if 안에서 쓰면 손으로 가렸을 때 조용해져요.</span></p>"""))

# 5단계 정답
slides.append(body(0, "✅ 5단계 정답 " + HINT, """  <div class="code-box xs" style="font-size:30px;padding:22px 36px">""" + "\n".join([
    aline('<span class="k">pinMode</span>(<span class="n">buzzerPin</span>, OUTPUT);', 'pinMode(buzzerPin, OUTPUT);', '①'),
    aline('<span class="k">if</span> (sensorValue &lt; <span class="n">30</span>) {', 'if (sensorValue < 30) {', '②'),
    aline('  <span class="n">noTone</span>(buzzerPin);', '  noTone(buzzerPin);', '③'),
    aline('} <span class="k">else if</span> (sensorValue &lt; <span class="n">100</span>) {', '} else if (sensorValue < 100) {', '④'),
    aline('  <span class="k">tone</span>(buzzerPin, <span class="n">262</span>);', '  tone(buzzerPin, 262);', '⑤'),
    aline('} <span class="k">else if</span> (sensorValue &lt; <span class="n">400</span>) {', '} else if (sensorValue < 400) {', '⑥'),
    aline('  <span class="k">tone</span>(buzzerPin, <span class="n">330</span>);', '  tone(buzzerPin, 330);', '⑦'),
    '} <span class="k">else</span> {',
    aline('  <span class="k">tone</span>(<span class="n">buzzerPin</span>, <span class="n">392</span>);', '  tone(buzzerPin, 392);', '⑧ ⑨'),
    '}',
]) + """</div>
  """ + chips([("①", "buzzerPin"), ("②", "30"), ("③", "noTone"), ("④", "100"), ("⑤", "262"), ("⑥", "400"), ("⑦", "330"), ("⑧", "buzzerPin"), ("⑨", "392")])))

# 도전 미션
slides.append(body(17, "🏆 도전 미션", """  <p class="lead">모든 단계를 성공했다면 도전해 보세요!</p>
  <div class="cgrid">
    <div class="ccard"><span class="badge">도전 1</span><div class="q">경계 숫자를 바꿔 보세요</div><div class="h">4단계의 100과 400을 다른 숫자로 바꾸면 어떻게 될까요?</div><div class="code-box"><span class="n">50</span>  /  <span class="n">200</span></div></div>
    <div class="ccard"><span class="badge">도전 2 🔥</span><div class="q">소리의 범위를 넓혀 보세요</div><div class="h">3단계 map의 200, 1000을 바꾸면 소리가 어떻게 달라질까요?</div><div class="code-box"><span class="k">map</span>(sensorValue,<br>    0, 1023, <span class="n">100, 2000</span>)</div></div>
    <div class="ccard"><span class="badge">도전 3 🔥</span><div class="q">반응 속도를 바꿔 보세요</div><div class="h">3단계 마지막 delay(50)을 바꾸면 소리가 어떻게 변할까요?</div><div class="code-box"><span class="k">delay</span>(<span class="n">500</span>);</div></div>
  </div>"""))

# 도전 미션 해답
slides.append(body(0, "✅ 도전 미션 해답 " + HINT, """  <div class="cgrid" style="grid-template-columns:repeat(3,minmax(0,1fr));gap:28px">
    <div class="ccard"><span class="badge">도전 1</span><div class="q">밝은 쪽이 넓어져요</div><div class="h">50보다 작으면 <b>도</b>, 200보다 작으면 <b>미</b>, 나머지는 <b>솔</b>이에요. <b>솔</b>이 나는 구간이 더 넓어져요.</div><div class="code-box" style="font-size:26px;padding:24px 22px"><span class="k">if</span> (sensorValue &lt; <span class="n">50</span>)<br><span class="k">else if</span> (sensorValue &lt; <span class="n">200</span>)</div></div>
    <div class="ccard"><span class="badge">도전 2 🔥</span><div class="q">낮은 소리는 더 낮게, 높은 소리는 더 높게</div><div class="h">범위가 넓어져서 가장 어두울 때는 <b>아주 낮은 소리(100)</b>, 가장 밝을 때는 <b>아주 높은 소리(2000)</b>가 나요.</div><div class="code-box" style="font-size:26px;padding:24px 22px"><span class="k">map</span>(sensorValue,<br>    0, 1023, <span class="n">100, 2000</span>)</div></div>
    <div class="ccard"><span class="badge">도전 3 🔥</span><div class="q">소리가 늦게 바뀌어요</div><div class="h">0.5초마다 한 번만 빛을 읽어서, 손을 움직여도 <b>소리가 뚝뚝 늦게</b> 따라와요. 숫자가 작을수록 <b>빠르게</b> 반응해요.</div><div class="code-box" style="font-size:26px;padding:24px 22px"><span class="k">delay</span>(<span class="n">500</span>);  <span class="c">// 느림</span><br><span class="k">delay</span>(<span class="n">50</span>);   <span class="c">// 빠름</span></div></div>
  </div>"""))

# 나만의 3음 악기 (혼자 하는 활동, 시간이 남을 때)
slides.append(body(0, "🎶 시간이 남았다면 · 나만의 3음 악기", """  <p class="lead">혼자서 <b>나만의 소리 3개</b>로 빛 악기를 만들어 봐요! (8분)</p>
  <div class="grid3" style="margin-bottom:34px">
    <div class="item"><span class="no">1</span><div><div class="name">소리 3개 고르기</div><div class="sub">음 높이표에서 마음에 드는 숫자 3개를 골라요</div></div></div>
    <div class="item"><span class="no">2</span><div><div class="name">코드 숫자 바꾸기</div><div class="sub">4단계의 262 · 330 · 392를 내 숫자로 바꿔요</div></div></div>
    <div class="item"><span class="no">3</span><div><div class="name">연주해 보기</div><div class="sub">손으로 빛을 가리며 연주하고 선생님께 들려 주세요</div></div></div>
  </div>
  <div class="callout"><b>빨리 끝났다면?</b> 5단계처럼 <b>noTone</b>으로 조용한 구간도 넣어 보세요!</div>"""))

# 오늘 배운 것
slides.append(body(18, "📖 오늘 배운 것", """  <div class="recap">
    <div class="recap-row"><span class="term">tone()</span><span class="def">숫자 높이의 소리를 내요</span></div>
    <div class="recap-row"><span class="term">noTone()</span><span class="def">소리를 꺼요</span></div>
    <div class="recap-row"><span class="term">map()</span><span class="def">빛의 숫자를 소리 높이로 바꿔요</span></div>
    <div class="recap-row"><span class="term">if / else if</span><span class="def">빛의 세기로 구간을 나눠요</span></div>
  </div>
  <div class="nums">
    <div class="card"><div class="t">빛의 숫자(analogRead)</div><div class="v">0 ~ 1023</div></div>
    <div class="card"><div class="t">tone의 소리 높이</div><div class="v">숫자가 클수록 높은 소리</div></div>
  </div>"""))


def quiz(n, k, q, opts, hint=""):
    items = "".join(f'<div class="opt"><span class="no">{i+1}</span><span>{o}</span></div>' for i, o in enumerate(opts))
    h = f'<p class="quiz-hint">{hint}</p>' if hint else ""
    return (
        f'<div class="slide slide-body" id="slide-{n}">\n'
        f'  <div class="content">\n  <div class="quiz-tag">QUIZ {k}</div>\n  <div class="quiz-q">{q}</div>\n'
        f'  <div class="opts">{items}</div>\n  {h}\n  </div>\n  {footer()}\n  {numtag(n)}\n</div>'
    )


slides.append(quiz(19, 1, "다음 중 부저에서 <b style='color:#3B82F6'>소리를 내는 명령어</b>는 무엇일까요?",
                   ['<span class="m">analogRead()</span>', '<span class="m">delay()</span>',
                    '<span class="m">tone()</span>', '<span class="m">map()</span>']))
slides.append(quiz(20, 2, "<span style='font-family:ui-monospace,Menlo,monospace;color:#3B82F6'>tone(buzzerPin, 523);</span><br><span style='font-family:ui-monospace,Menlo,monospace;color:#3B82F6'>tone(buzzerPin, 262);</span><br>어느 쪽이 더 <b>높은 소리</b>일까요?",
                   ["262가 더 높다", "523이 더 높다", "둘이 같다", "소리가 안 난다"]))
slides.append(quiz(21, 3, "<span style='font-family:ui-monospace,Menlo,monospace;color:#3B82F6'>noTone(buzzerPin);</span><br>이 코드는 무엇을 할까요?",
                   ["소리를 켠다", "소리를 끈다", "소리를 크게 한다", "핀 번호를 바꾼다"]))

# 마무리
slides.append(f"""<div class="slide slide-ending on-dark" id="slide-22">
  <div class="ending-content">
    <h2 class="ending-title">수고했어요! 👏</h2>
    <div class="section-rule" style="margin:0 auto 32px"></div>
    <p class="ending-subtitle">코드는 언제든 사이트에서 다시 볼 수 있어요</p>
    <div class="ending-contact">{SITE}</div>
  </div>
  {footer()}
</div>""")


def answer(n, k, no, text, extra):
    return (
        f'<div class="slide slide-body" id="slide-{n}">\n'
        f'  <div class="content">\n  <div class="quiz-tag">✅ QUIZ {k} 정답</div>\n'
        f'  <div class="ans-row"><span class="ans-no">{no}</span><div class="ans-text">{text}</div></div>\n'
        f'  {extra}\n  </div>\n  {footer()}\n  {numtag(n)}\n</div>'
    )


slides.append(answer(24, 1, "③", '<span class="m">tone()</span>',
                     '<div class="code-box" style="margin-bottom:32px"><span class="k">tone</span>(buzzerPin, 262);</div><div class="callout">부저에서 <b>숫자 높이</b>의 소리를 낼 수 있어요!</div>'))
slides.append(answer(25, 2, "②", "523이 더 높다",
                     '<div class="nums"><div class="card"><div class="t">262</div><div class="v">도</div></div><div class="card"><div class="t">523</div><div class="v">높은 도</div></div></div>'))
slides.append(answer(26, 3, "②", "소리를 끈다",
                     '<div class="callout"><b>tone</b> = 소리 켜기 &nbsp;·&nbsp; <b>noTone</b> = 소리 끄기</div>'))

# 강사용 메모 2장
slides.append(f"""<div class="slide slide-body" id="slide-0">
  <span class="teacher-tag">강사용 · 학생에게 보여주지 마세요</span>
  <h2 class="slide-title">강사용 메모 ① 수업 포인트</h2>
  <ul class="tlist">
    <li><b>복습 퀴즈</b>는 지난 시간(가변저항) 퀴즈 3개를 그대로 썼어요. 정답은 바로 다음 슬라이드예요.</li>
    <li><b>단계 정답 슬라이드(2·3·4·5단계 바로 뒤)</b>와 <b>도전 미션 해답</b>은 아이들이 막혔거나 도전이 끝난 뒤에만 넘겨 보여 주세요.</li>
    <li><b>부저는 수동(피에조) 부저여야 소리 높이가 바뀌어요.</b> 한 가지 소리만 나는 능동 부저가 섞였는지 수업 전에 1단계 코드로 한 개씩 확인해 주세요. 피에조는 낮은 소리(200~300대)가 작게 들려요. 고장이 아니니 귀를 가까이 대 보게 해 주세요.</li>
    <li><b>조도센서는 밝을수록 숫자가 커져요</b>(5V↔조도센서↔A0↔저항↔GND). 손으로 가리면 숫자·소리가 내려가요. 실물로 한 번 가려 보세요.</li>
    <li><b>기준 숫자(4단계 100·400, 5단계 30·100·400)는 1kΩ 저항 기준 대략값이에요</b>(틴커캐드 실측 6~679). 실물 밝은 교실은 약 250 예상이라 ‘솔’은 휴대폰 손전등을 비춰야 날 수 있어요. 3단계 시리얼 모니터로 아이들이 직접 찾게 해 주세요. <b>저항이 10kΩ이면 숫자가 3배 이상 커져요.</b> 수업 전에 확인하고 안 맞으면 숫자만 바꿔요.</li>
    <li><b>tone()은 noTone()이나 다음 tone()이 나올 때까지 계속 울려요.</b> 그래서 1·2단계에서 같은 음을 연달아 쓰지 않았어요(소리가 이어져 들려요).</li>
    <li><b>map()은 문법 문제로 내지 않아요.</b> “빛의 0~1023 숫자를 소리 높이 200~1000 숫자로 바꿔주는 코드”라고만 설명해요. 예시 5개(0→200, 256→400, 512→600, 768→800, 1023→1000)는 슬라이드에 있어요.</li>
    <li><b>소리가 시끄러울 수 있어요.</b> 소리 내는 시간을 정하거나 부저를 손으로 감싸게 해 주세요.</li>
      </ul>
  {footer()}
  {numtag(0)}
</div>""")

slides.append(f"""<div class="slide slide-body" id="slide-0">
  <span class="teacher-tag">강사용 · 학생에게 보여주지 마세요</span>
  <h2 class="slide-title">강사용 메모 ② 시간 운영 (계획 109분 → 실제 80분 안팎)</h2>
  <table class="ttable dense">
    <tr><th>시간</th><th>내용</th><th>메모</th></tr>
    <tr><td>7분</td><td>지난 시간 복습</td><td>퀴즈 3문제 + 정답</td></tr>
    <tr><td>12분</td><td>회로 연결</td><td>늘어나기 쉬워요 (CDS+저항 분압, 부저 + 방향)</td></tr>
    <tr><td>10분</td><td>1단계</td><td>도레미파솔 듣기 · 부저 소리 확인</td></tr>
    <tr><td>15분</td><td>2단계</td><td>빈칸 5개 + 나만의 멜로디</td></tr>
    <tr><td>17분</td><td>3단계</td><td>map 짧게 · 시리얼 모니터로 교실 숫자 찾기 3분</td></tr>
    <tr><td>17분</td><td>4단계</td><td>else if 설명 5분 포함 · 빈칸 10개</td></tr>
    <tr><td>8분</td><td>5단계</td><td>noTone 새 명령어 · 빈칸 9개</td></tr>
    <tr><td>10분</td><td>도전 미션</td><td>신축 구간 · 3개 모두 도전 · 빨리 끝난 학생부터</td></tr>
    <tr><td>8분</td><td>나만의 3음 악기</td><td>신축 구간 · 혼자 하기 · 음 높이표 보고 숫자 바꾸기</td></tr>
    <tr><td>5분</td><td>퀴즈 + 정리</td><td>합계 109분 (필수 86 + 신축 23)</td></tr>
  </table>
  <div class="callout tcall" style="margin-bottom:14px"><b>지난 수업 실제:</b> 80분 계획이 약 60분에 끝났어요(계획의 75%). 이번엔 혼자 하는 활동만으로 109분을 짰어요. 80분 안팎 예상이에요. 끝나고 단계별 실제 시간을 알려 주세요.</div>
  <div class="callout tcall"><b>늦어지면:</b> 나만의 3음 악기 생략 → 도전 미션 생략 → 5단계 생략 순서로 · 막힌 학생은 정답 슬라이드로 바로 &nbsp;|&nbsp; <b>빨리 끝나면:</b> 도전 2·3, 나만의 3음 악기에 noTone 넣기</div>
  {footer()}
  {numtag(0)}
</div>""")

CSS += ".ttable.dense{font-size:23px;margin-bottom:16px}.ttable.dense td,.ttable.dense th{padding:4px 14px}"
import re
# 퀴즈 정답은 부록으로 몰지 않고 각 문제 바로 뒤에 둔다 (수업 중 바로 넘겨 보여주기 위해)
_quizzes = [x for x in slides if re.search(r'class="quiz-tag">QUIZ \d<', x)]
_answers = [x for x in slides if '✅ QUIZ' in x]
_rest = [x for x in slides if x not in _quizzes and x not in _answers]
assert len(_quizzes) == len(_answers) == 3
_at = next(i for i, x in enumerate(_rest) if '오늘 배운 것' in x and 'slide-title' in x)
_inter = [y for pair in zip(_quizzes, _answers) for y in pair]
slides[:] = _rest[:_at + 1] + _inter + _rest[_at + 1:]
TOTAL = len(slides)
for _i, _s in enumerate(slides, 1):
    _s = re.sub(r'id="slide-\d+"', f'id="slide-{_i}"', _s, count=1)
    _s = re.sub(r'<div class="slide-number">\d+ / \d+</div>', f'<div class="slide-number">{_i} / {TOTAL}</div>', _s)
    slides[_i - 1] = _s


FONT_B64 = base64.b64encode(open(os.path.join(_here, "..", "assets", "PretendardVariable.woff2"), "rb").read()).decode()
FONT_FACE = "@font-face{font-family:'PretendardEmb';src:url(data:font/woff2;base64," + FONT_B64 + ") format('woff2');font-weight:45 920;font-style:normal;font-display:block}"

PRESENT_JS = """
(function () {
  var slides = [].slice.call(document.querySelectorAll('.slide')), cur = 0, on = false;
  function fit() {
    var s = Math.min(window.innerWidth / 1920, window.innerHeight / 1080);
    var x = (window.innerWidth - 1920 * s) / 2, y = (window.innerHeight - 1080 * s) / 2;
    slides[cur].style.transform = 'translate(' + x + 'px,' + y + 'px) scale(' + s + ')';
  }
  function show(i) {
    cur = Math.max(0, Math.min(slides.length - 1, i));
    slides.forEach(function (el, k) { el.classList.toggle('cur', k === cur); if (k !== cur) el.style.transform = ''; });
    fit();
    try { history.replaceState(null, '', '#slide-' + (cur + 1)); } catch (e) {}
  }
  function startIndex() {
    var m = /slide-(\\d+)/.exec(location.hash);
    if (m) return Math.min(slides.length, Math.max(1, +m[1])) - 1;
    return Math.max(0, Math.min(slides.length - 1, Math.round(window.scrollY / (1080 + 24))));
  }
  function enter(i) {
    on = true; document.body.classList.add('present');
    var d = document.documentElement;
    if (d.requestFullscreen) d.requestFullscreen().catch(function () {});
    show(i);
  }
  function exit() {
    var keep = cur; on = false; document.body.classList.remove('present');
    slides.forEach(function (el) { el.classList.remove('cur'); el.style.transform = ''; });
    if (document.fullscreenElement && document.exitFullscreen) document.exitFullscreen();
    window.scrollTo(0, slides[keep].offsetTop - 44);
  }
  document.getElementById('presentBtn').addEventListener('click', function () { enter(startIndex()); });
  window.addEventListener('resize', function () { if (on) fit(); });
  document.addEventListener('click', function (e) {
    if (!on) return;
    if (e.clientX < window.innerWidth * 0.25) show(cur - 1); else show(cur + 1);
  });
  document.addEventListener('keydown', function (e) {
    var isP = e.code === 'KeyP' || e.key === 'p' || e.key === 'P' || e.key === 'ㅔ';
    var isF = e.code === 'KeyF' || e.key === 'f' || e.key === 'F' || e.key === 'ㄹ';
    if (!on) { if (isP && !e.ctrlKey && !e.metaKey && !e.altKey) { enter(startIndex()); } return; }
    var k = e.key;
    if (k === 'ArrowRight' || k === 'ArrowDown' || k === 'PageDown' || k === ' ' || k === 'Enter') { e.preventDefault(); show(cur + 1); }
    else if (k === 'ArrowLeft' || k === 'ArrowUp' || k === 'PageUp' || k === 'Backspace') { e.preventDefault(); show(cur - 1); }
    else if (k === 'Home') { show(0); } else if (k === 'End') { show(slides.length - 1); }
    else if (k === 'Escape') { exit(); }
    else if (isF) {
      if (document.fullscreenElement) document.exitFullscreen(); else if (document.documentElement.requestFullscreen) document.documentElement.requestFullscreen().catch(function () {});
    }
  });
})();
"""

nav = "".join(f'<a href="#slide-{i}">{i}</a>' for i in range(1, TOTAL + 1))

JS = """
document.getElementById('downloadBtn').addEventListener('click', async function() {
  const btn = this;
  const status = document.getElementById('downloadStatus');
  btn.disabled = true;
  status.textContent = '준비 중...';

  try {
    const slides = document.querySelectorAll('.slide');
    const zip = new JSZip();

    for (let i = 0; i < slides.length; i++) {
      status.textContent = `슬라이드 처리 중: ${i + 1}/${slides.length}`;
      const slide = slides[i];

      const originalStyle = slide.getAttribute('style') || '';

      slide.style.position = 'fixed';
      slide.style.left = '0';
      slide.style.top = '0';
      slide.style.width = '1920px';
      slide.style.height = '1080px';
      slide.style.zIndex = '99999';
      slide.style.overflow = 'hidden';
      slide.style.margin = '0';

      await new Promise(r => setTimeout(r, 200));

      try {
        const png = await domtoimage.toPng(slide, {
          width: 1920,
          height: 1080
        });
        zip.file(`slide-${String(i+1).padStart(2,'0')}.png`, png.split(',')[1], {base64: true});
      } catch (slideErr) {
        console.warn(`Slide ${i+1} failed, retrying...`, slideErr);
        await new Promise(r => setTimeout(r, 500));
        const png = await domtoimage.toPng(slide, { width: 1920, height: 1080 });
        zip.file(`slide-${String(i+1).padStart(2,'0')}.png`, png.split(',')[1], {base64: true});
      }

      if (originalStyle) {
        slide.setAttribute('style', originalStyle);
      } else {
        slide.removeAttribute('style');
      }
    }

    status.textContent = 'ZIP 생성 중...';
    const blob = await zip.generateAsync({type: 'blob'});
    saveAs(blob, 'arduino-codemode4-presentation.zip');
    status.textContent = '✓ 다운로드 완료!';
  } catch (error) {
    console.error('Download failed:', error);
    status.textContent = '오류: ' + error.message;
  } finally {
    btn.disabled = false;
  }
});
"""

html = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=1920">
<title>코드모드 #4 · 조도센서로 빛 테레민 만들기</title>
<style>{FONT_FACE}
{CSS}</style>
</head>
<body>
<div class="slide-nav" id="slideNav"><span>Slide Navigator</span>{nav}<button class="present-btn" id="presentBtn">▶ 발표 모드 (P)</button><span class="hint">발표 모드: 방향키·스페이스로 넘기기, F 전체화면, Esc 종료</span></div>

{chr(10).join(slides)}

<div class="download-bar">
  <button id="downloadBtn">슬라이드 PNG 다운로드 (ZIP)</button>
  <span id="downloadStatus"></span>
</div>

<script src="https://cdn.jsdelivr.net/npm/dom-to-image-more@3.1.6/dist/dom-to-image-more.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/jszip@3.10.1/dist/jszip.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/file-saver@2.0.5/dist/FileSaver.min.js"></script>
<script>{JS}</script>
<script>{PRESENT_JS}</script>
</body>
</html>
"""

with open(OUT, "w", encoding="utf-8") as f:
    f.write(html)
print("wrote", OUT, len(html), "bytes,", TOTAL, "slides")
