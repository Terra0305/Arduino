#!/usr/bin/env python3
"""코드모드 프로젝트(3주) 슬라이드(HTML, Minimal 테마, 1920x1080) 생성기. 주차별 HTML 3개를 한 번에 만든다.
사용: cd slides/scripts && python3 gen_slides_project.py <출력 폴더(예: ../ppt)>"""
import sys

OUT_DIR = sys.argv[1]
TOTAL = 0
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


import os, re, base64
_here = os.path.dirname(os.path.abspath(__file__))

# ---------- 프로젝트 덱 공통 CSS / JS / 부품 ----------
CSS += """
.roadmap{display:flex;align-items:stretch;gap:22px}
.rm-step{flex:1;background:#fff;border:3px solid #E5E7EB;border-radius:16px;padding:30px 30px 26px;display:flex;flex-direction:column;gap:12px;position:relative}
.rm-step.now{border-color:#3B82F6;box-shadow:0 6px 22px rgba(59,130,246,.22)}
.rm-step .wk{font-size:28px;font-weight:800;color:#3B82F6;letter-spacing:2px}
.rm-step .tt{font-size:44px;font-weight:800;line-height:1.3}
.rm-step .ds{font-size:30px;color:#4B5563;line-height:1.5}
.rm-step .out{margin-top:auto;font-size:28px;font-weight:800;background:rgba(59,130,246,.1);color:#1D4ED8;padding:12px 18px;border-radius:10px}
.rm-step .here{position:absolute;top:-18px;right:24px;background:#3B82F6;color:#fff;font-size:26px;font-weight:800;padding:6px 20px;border-radius:999px}
.rm-arrow{align-self:center;font-size:56px;color:#3B82F6;font-weight:900}
.rlgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px}
.rl{background:#fff;border:3px solid #E5E7EB;border-radius:16px;padding:28px 26px}
.rl .ic{font-size:72px;line-height:1}
.rl .nm{font-size:42px;font-weight:800;margin:12px 0 10px}
.rl ul{list-style:none;font-size:28px;line-height:1.6;color:#374151}
.rl li::before{content:'• ';color:#3B82F6;font-weight:800}
.chk{list-style:none;display:flex;flex-direction:column;gap:18px}
.chk li{font-size:38px;line-height:1.45;padding-left:70px;position:relative}
.chk li::before{content:'';position:absolute;left:0;top:6px;width:40px;height:40px;border:4px solid #3B82F6;border-radius:9px;background:#fff}
.chk li small{display:block;font-size:29px;color:#6B7280;font-weight:500}
.wtable{width:100%;border-collapse:collapse;font-size:36px}
.wtable th{background:#EFF6FF;color:#1D4ED8;font-weight:800;padding:14px 22px;text-align:left;border:2px solid #DBEAFE}
.wtable td{padding:12px 22px;border:2px solid #E5E7EB;background:#fff;vertical-align:middle;line-height:1.4}
.wtable td.k{font-weight:800;white-space:nowrap;background:#F9FAFB}
.wtable td.line{height:74px}
.wtable.sm{font-size:32px}
.wtable.sm td,.wtable.sm th{padding:11px 20px}
.ideagrid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px}
.idea{background:#fff;border:2px solid #E5E7EB;border-radius:14px;padding:24px 26px}
.idea .nm{font-size:36px;font-weight:800;line-height:1.3}
.idea .io{font-size:26px;color:#1D4ED8;font-weight:700;margin:8px 0 6px}
.idea .ds{font-size:26px;color:#6B7280;line-height:1.45}
.idea .lv{font-size:26px;margin-top:8px}
.steps4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:22px}
.stp{background:#fff;border:2px solid #E5E7EB;border-radius:14px;padding:26px 26px}
.stp .n{width:60px;height:60px;border-radius:50%;background:#3B82F6;color:#fff;font-size:34px;font-weight:800;display:flex;align-items:center;justify-content:center;margin-bottom:14px}
.stp .t{font-size:38px;font-weight:800;line-height:1.3;margin-bottom:8px}
.stp .d{font-size:30px;color:#4B5563;line-height:1.5}
.timer{display:flex;align-items:center;justify-content:center;gap:48px}
.t-disp{font-size:190px;font-weight:900;color:#3B82F6;font-variant-numeric:tabular-nums;letter-spacing:6px;line-height:1}
.t-disp.end{color:#EF4444}
.t-btns{display:flex;flex-direction:column;gap:16px}
.t-btns button{font-family:inherit;font-size:30px;font-weight:700;padding:16px 36px;border-radius:12px;border:0;background:#3B82F6;color:#fff;cursor:pointer}
.t-btns button.ghost{background:#E5E7EB;color:#374151}
.big{font-size:44px;font-weight:800;line-height:1.5}
.pair{display:grid;grid-template-columns:1fr 1fr;gap:28px}
.tcol{background:#fff;border:3px solid #E5E7EB;border-radius:16px;padding:30px 34px}
.tcol h3{font-size:40px;font-weight:800;margin-bottom:16px}
.tcol h3 span{color:#3B82F6}
.tcol ul{list-style:none;font-size:33px;line-height:1.7}
.tcol li::before{content:'• ';color:#3B82F6;font-weight:800}
.ttable.dense{font-size:23px;margin-bottom:16px}
.ttable.dense td,.ttable.dense th{padding:4px 14px}
.warn{border-left:8px solid #EF4444;background:rgba(239,68,68,.08);padding:28px 40px;font-size:38px;line-height:1.6;border-radius:0 10px 10px 0}
.warn b{color:#DC2626}
"""


CSS += """
.aim,.done{display:flex;align-items:center;gap:22px;border-radius:14px;padding:18px 30px;font-size:35px;line-height:1.45}
.aim{background:#EFF6FF;border:3px solid #BFDBFE;margin-bottom:26px}
.done{background:#ECFDF5;border:3px solid #A7F3D0;margin-top:26px}
.aim-tag,.done-tag{flex-shrink:0;color:#fff;font-size:26px;font-weight:800;padding:8px 18px;border-radius:999px}
.aim-tag{background:#3B82F6}
.done-tag{background:#10B981}
.aim b{color:#1D4ED8}
.done b{color:#047857}
.ex{background:#FFFBEB;border:3px dashed #FCD34D;border-radius:14px;padding:20px 30px;font-size:32px;line-height:1.55}
.ex-tag{font-weight:800;color:#B45309;margin-right:10px}
.cmp{display:grid;grid-template-columns:1fr 1fr;gap:26px}
.cmpbox{border-radius:14px;padding:24px 30px;font-size:32px;line-height:1.55}
.cmpbox h4{font-size:34px;font-weight:800;margin-bottom:10px}
.cmpbox.bad{background:#FEF2F2;border:3px solid #FECACA}
.cmpbox.bad h4{color:#DC2626}
.cmpbox.good{background:#ECFDF5;border:3px solid #A7F3D0}
.cmpbox.good h4{color:#059669}
.mini4{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:18px}
.mini{background:#fff;border:2px solid #E5E7EB;border-radius:12px;padding:18px 20px}
.mini .h{font-size:30px;font-weight:800;margin-bottom:6px}
.mini .d{font-size:26px;color:#4B5563;line-height:1.5}
.tgd{width:100%;border-collapse:collapse;font-size:28px;margin-bottom:12px}
.tgd th{text-align:left;color:#6B7280;font-weight:700;padding:6px 14px;border-bottom:2px solid #1A1A1A}
.tgd td{padding:12px 16px;border-bottom:1px solid #E5E7EB;vertical-align:top;line-height:1.5}
.tgd td:first-child{font-weight:800;color:#3B82F6;width:23%}
.tgd td:nth-child(2){width:36%}
"""

TIMER_JS = """
(function () {
  function beep() {
    try {
      var C = window.AudioContext || window.webkitAudioContext; if (!C) return;
      var c = new C(), o = c.createOscillator(), g = c.createGain();
      o.type = 'sine'; o.frequency.value = 880; o.connect(g); g.connect(c.destination);
      g.gain.setValueAtTime(0.0001, c.currentTime); g.gain.exponentialRampToValueAtTime(0.4, c.currentTime + 0.05);
      g.gain.exponentialRampToValueAtTime(0.0001, c.currentTime + 1.2); o.start(); o.stop(c.currentTime + 1.3);
    } catch (e) {}
  }
  [].slice.call(document.querySelectorAll('.timer')).forEach(function (t) {
    var total = +t.getAttribute('data-sec'), left = total, h = null;
    var d = t.querySelector('.t-disp'), s = t.querySelector('.t-start'), r = t.querySelector('.t-reset');
    function fmt(x) { var m = Math.floor(x / 60), q = x % 60; return (m < 10 ? '0' : '') + m + ':' + (q < 10 ? '0' : '') + q; }
    function draw() { d.textContent = fmt(left); d.classList.toggle('end', left === 0); }
    function stop() { clearInterval(h); h = null; s.textContent = '▶ 시작'; }
    function tick() { left = Math.max(0, left - 1); draw(); if (left === 0) { stop(); s.textContent = '다시 ▶'; beep(); } }
    s.addEventListener('click', function (e) {
      e.stopPropagation();
      if (h) { stop(); } else { if (left === 0) { left = total; draw(); } h = setInterval(tick, 1000); s.textContent = '⏸ 멈춤'; }
    });
    r.addEventListener('click', function (e) { e.stopPropagation(); stop(); left = total; draw(); });
    t.addEventListener('click', function (e) { e.stopPropagation(); });
    draw();
  });
})();
"""


# ---------- 슬라이드 부품 ----------
def sl(title, inner):
    return body(0, title, inner)


def cover(tag, title, sub):
    return f"""<div class="slide slide-cover on-dark" id="slide-1">
  <div class="cover-content">
    <div class="cover-tag">{tag}</div>
    <h1 class="cover-title">{title}</h1>
    <div class="cover-rule"></div>
    <p class="cover-subtitle">{sub}</p>
    <div class="cover-meta">{LOGO}</div>
  </div>
  {footer()}
</div>"""


def ending(title, sub):
    return f"""<div class="slide slide-ending on-dark" id="slide-1">
  <div class="ending-content">
    <h2 class="ending-title">{title}</h2>
    <div class="section-rule" style="margin:0 auto 32px"></div>
    <p class="ending-subtitle">{sub}</p>
  </div>
  {footer()}
</div>"""


def roadmap(now):
    steps = [("1주차", "🎯 주제 정하고<br>계획 세우기", "무엇을 만들지 정하고,<br>역할을 나누고, 기획서를 써요", "결과: 기획서 완성"),
             ("2주차", "🔧 제대로<br>만들기", "회로와 코드를 만들어요.<br>막히면 물어보고, 먼저 끝나면 발표 PPT를 시작해요", "결과: 작동하는 작품"),
             ("3주차", "🎤 PPT 완성하고<br>발표하기", "작품을 보여 주고<br>친구들 앞에서 발표해요", "결과: 발표 + 시연")]
    out = []
    for i, (wk, tt, ds, ot) in enumerate(steps):
        cls = "rm-step now" if i == now else "rm-step"
        here = '<span class="here">지금 여기!</span>' if i == now else ""
        out.append(f'<div class="{cls}">{here}<div class="wk">{wk}</div><div class="tt">{tt}</div><div class="ds">{ds}</div><div class="out">{ot}</div></div>')
        if i < 2:
            out.append('<div class="rm-arrow">→</div>')
    return '<div class="roadmap">' + "".join(out) + "</div>"


def agenda(items):
    return '<div class="agenda-list">' + "".join(
        f'<div class="agenda-item"><span class="agenda-num">{i:02d}</span><span class="agenda-text">{t}<span class="agenda-sub">{sub}</span></span></div>'
        for i, (t, sub) in enumerate(items, 1)) + "</div>"


def checklist(items):
    li = "".join(f"<li>{x}</li>" for x in items)
    return f'<ul class="chk">{li}</ul>'


def wtable(headers, rows, cls=""):
    th = "".join(f"<th>{h}</th>" for h in headers)
    trs = ""
    for r in rows:
        tds = ""
        for j, c in enumerate(r):
            if c == "":
                tds += '<td class="line"></td>'
            elif j == 0:
                tds += f'<td class="k">{c}</td>'
            else:
                tds += f"<td>{c}</td>"
        trs += f"<tr>{tds}</tr>"
    return f'<table class="wtable {cls}"><tr>{th}</tr>{trs}</table>'


def stepcards(items, cols=4):
    cs = "".join(f'<div class="stp"><div class="n">{i}</div><div class="t">{t}</div><div class="d">{d}</div></div>'
                 for i, (t, d) in enumerate(items, 1))
    return f'<div class="steps4" style="grid-template-columns:repeat({cols},minmax(0,1fr))">{cs}</div>'


def timer(sec):
    m, s = divmod(sec, 60)
    return (f'<div class="timer" data-sec="{sec}"><div class="t-disp">{m:02d}:{s:02d}</div>'
            f'<div class="t-btns"><button class="t-start">▶ 시작</button><button class="t-reset ghost">↺ 처음으로</button></div></div>')


def quiz(k, q, opts, hint=""):
    items = "".join(f'<div class="opt"><span class="no">{i+1}</span><span>{o}</span></div>' for i, o in enumerate(opts))
    h = f'<p class="quiz-hint">{hint}</p>' if hint else ""
    return (f'<div class="slide slide-body" id="slide-0">\n  <div class="content">\n  <div class="quiz-tag">QUIZ {k}</div>\n  <div class="quiz-q">{q}</div>\n'
            f'  <div class="opts">{items}</div>\n  {h}\n  </div>\n  {footer()}\n  {numtag(0)}\n</div>')


def answer(k, no, text, extra):
    return (f'<div class="slide slide-body" id="slide-0">\n  <div class="content">\n  <div class="quiz-tag">✅ QUIZ {k} 정답</div>\n'
            f'  <div class="ans-row"><span class="ans-no">{no}</span><div class="ans-text">{text}</div></div>\n'
            f'  {extra}\n  </div>\n  {footer()}\n  {numtag(0)}\n</div>')


def teacher_list(title, items):
    li = "".join(f"<li>{x}</li>" for x in items)
    return f"""<div class="slide slide-body" id="slide-0">
  <span class="teacher-tag">강사용 · 학생에게 보여주지 마세요</span>
  <h2 class="slide-title">{title}</h2>
  <ul class="tlist">{li}</ul>
  {footer()}
  {numtag(0)}
</div>"""


def teacher_table(title, rows, notes):
    trs = "".join(f"<tr><td>{m}분</td><td>{a}</td><td>{b}</td></tr>" for m, a, b in rows)
    tot = sum(m for m, _, _ in rows)
    nt = "".join(f'<div class="callout tcall" style="margin-bottom:12px">{n}</div>' for n in notes)
    return f"""<div class="slide slide-body" id="slide-0">
  <span class="teacher-tag">강사용 · 학생에게 보여주지 마세요</span>
  <h2 class="slide-title">{title}</h2>
  <table class="ttable dense"><tr><th>시간</th><th>내용</th><th>메모</th></tr>{trs}
  <tr><td>{tot}분</td><td><b>합계</b></td><td></td></tr></table>
  {nt}
  {footer()}
  {numtag(0)}
</div>"""


def aim(t):
    return f'<div class="aim"><span class="aim-tag">📌 지금 할 일</span><span>{t}</span></div>'


def done(t):
    return f'<div class="done"><span class="done-tag">✅ 끝나면</span><span>{t}</span></div>'


def ex(t, tag="💡 예를 들면"):
    return f'<div class="ex"><span class="ex-tag">{tag}</span>{t}</div>'


def cmp(bad_title, bad, good_title, good):
    return (f'<div class="cmp"><div class="cmpbox bad"><h4>❌ {bad_title}</h4>{bad}</div>'
            f'<div class="cmpbox good"><h4>⭕ {good_title}</h4>{good}</div></div>')


def mini4(items):
    return '<div class="mini4">' + "".join(f'<div class="mini"><div class="h">{h}</div><div class="d">{d}</div></div>' for h, d in items) + '</div>'


def teacher_guide(base, rows, per=6):
    """슬라이드별 의도·멘트 안내(강사용). rows: [(슬라이드 제목, 의도, 이렇게 말해 주세요)]"""
    out = []
    chunks = [rows[i:i + per] for i in range(0, len(rows), per)]
    for n, ch in enumerate(chunks, 1):
        trs = "".join(f"<tr><td>{a}</td><td>{b}</td><td>{c}</td></tr>" for a, b, c in ch)
        out.append(f"""<div class="slide slide-body" id="slide-0">
  <span class="teacher-tag">강사용 · 학생에게 보여주지 마세요</span>
  <h2 class="slide-title">{base} ({n}/{len(chunks)})</h2>
  <table class="tgd"><tr><th>슬라이드</th><th>이 슬라이드의 의도</th><th>이렇게 말해 주세요</th></tr>{trs}</table>
  {footer()}
  {numtag(0)}
</div>""")
    return out


def deck1():
    s = []
    s.append(cover("CODE MODE PROJECT · 1주차", "우리 팀 아두이노<br>프로젝트를 시작해요!", "3주 동안 팀으로 작품 1개를 만들고 발표해요"))
    s.append(sl("🤔 이 프로젝트는 뭐예요?", """  <div class="grid3" style="margin-bottom:28px">
    <div class="card"><span class="pill new">무엇을?</span><div class="role" style="font-size:40px">작품 1개</div><div class="desc" style="font-size:30px">팀이 함께 <b>아두이노 작품</b>을 만들어요.<br>예) 어두워지면 저절로 켜지는 야간등</div></div>
    <div class="card"><span class="pill new">왜?</span><div class="role" style="font-size:40px">내 아이디어로</div><div class="desc" style="font-size:30px">지금까지 배운 코드를 <b>따라 하기</b>가 아니라 <b>내가 직접 생각해서</b> 써 봐요.</div></div>
    <div class="card"><span class="pill new">끝나면?</span><div class="role" style="font-size:40px">발표</div><div class="desc" style="font-size:30px">3주 뒤에 <b>친구들 앞에서</b> 작품을 보여 주고 설명해요.</div></div>
  </div>
  """ + ex("수업 시간에 <b>선생님이 준 코드</b>를 채웠다면, 이번에는 <b>우리가 코드를 직접 정해서</b> 만들어요.")))
    s.append(sl("🗺️ 3주 로드맵: 주마다 뭘 해요?", """  <div class="roadmap">
    <div class="rm-step now"><span class="here">지금 여기!</span><div class="wk">1주차 (오늘)</div><div class="tt">🎯 계획 세우기</div>
      <div class="ds">① 팀 이름 정하기<br>② 주제 정하기<br>③ 역할 나누기<br>④ 기획서 쓰기</div><div class="out">끝나면: 기획서 1장</div></div>
    <div class="rm-arrow">→</div>
    <div class="rm-step"><div class="wk">2주차</div><div class="tt">🔧 만들기</div>
      <div class="ds">① 회로 연결하기<br>② 코드 쓰기<br>③ 시험하고 고치기<br>④ 먼저 끝나면 PPT 시작</div><div class="out">끝나면: 작동하는 작품</div></div>
    <div class="rm-arrow">→</div>
    <div class="rm-step"><div class="wk">3주차</div><div class="tt">🎤 발표하기</div>
      <div class="ds">① PPT 완성하기<br>② 발표 연습하기<br>③ 팀 발표 (7분)<br>④ 서로 작품 체험</div><div class="out">끝나면: 프로젝트 끝!</div></div>
  </div>"""))
    s.append(sl("오늘의 순서: 오늘 끝나면 뭐가 남아요?", agenda([
        ("워밍업 퀴즈", "배운 명령어 4개를 떠올려요"),
        ("팀 이름 · 아이디어 회의", "팀 이름 1개, 아이디어 3개씩"),
        ("주제 · 역할 정하기", "주제 1개 + 역할 4개 (아이들이 직접)"),
        ("부품 시험 · 기획서 쓰기", "부품이 되는지 확인 + 기획서 1장"),
        ("틴커캐드 회로 스케치", "회로를 컴퓨터로 미리 그려 봐요"),
    ])))
    # 워밍업 퀴즈
    s.append(quiz(1, "센서가 보내는 값을 <b style='color:#3B82F6'>숫자(0~1023)로 읽는</b> 명령어는?",
                  ['<span class="m">digitalWrite()</span>', '<span class="m">analogRead()</span>', '<span class="m">tone()</span>', '<span class="m">delay()</span>']))
    s.append(answer(1, "②", '<span class="m">analogRead()</span>', '<div class="callout">조도센서, 가변저항처럼 <b>숫자로 변하는 센서</b>를 읽을 때 써요.</div>'))
    s.append(quiz(2, "<span style='font-family:ui-monospace,Menlo,monospace;color:#3B82F6'>tone(8, 262);</span><br>이 코드는 무엇을 할까요?",
                  ["LED를 켠다", "부저에서 소리를 낸다", "센서 값을 읽는다", "화면에 글자를 쓴다"]))
    s.append(answer(2, "②", "부저에서 소리를 낸다", '<div class="callout"><b>8번 핀</b>에 연결된 부저에서 <b>262</b> 높이의 소리(도)가 나요.</div>'))
    s.append(quiz(3, "버튼을 눌렀는지 <b style='color:#3B82F6'>알아보는</b> 명령어는?",
                  ['<span class="m">digitalWrite()</span>', '<span class="m">analogWrite()</span>', '<span class="m">digitalRead()</span>', '<span class="m">noTone()</span>']))
    s.append(answer(3, "③", '<span class="m">digitalRead()</span>', '<div class="callout">버튼은 눌렀는지 아닌지 <b>HIGH / LOW</b>로 알려 줘요.</div>'))
    s.append(quiz(4, "<span style='font-family:ui-monospace,Menlo,monospace;color:#3B82F6'>if (sensorValue &lt; 100)</span><br>이 코드의 뜻은 무엇일까요?",
                  ["센서값이 100보다 크다면", "센서값이 100보다 작다면", "100번 반복한다", "100초 기다린다"],
                  "힌트: <b>&lt;</b> 는 “작다”, <b>&gt;</b> 는 “크다” 예요."))
    s.append(answer(4, "②", "센서값이 100보다 작다면", '<div class="callout"><b>if</b> = “만약 ~라면”. 오늘부터 우리가 직접 이런 문장을 만들어요!</div>'))
    # 부품
    s.append(sl("🧰 부품은 두 종류: 입력 · 출력", """  <div class="pair">
    <div class="tcol"><h3>📥 입력 <span>= 아두이노의 눈·귀·손</span></h3>
      <p style="font-size:28px;color:#6B7280;margin-bottom:10px">밖의 정보를 <b>아두이노에게 알려 줘요.</b></p><ul>
      <li><b>버튼</b> → “눌렀어요!”</li>
      <li><b>가변저항</b> → “이만큼 돌렸어요” (숫자)</li>
      <li><b>조도센서</b> → “이만큼 밝아요” (숫자)</li></ul></div>
    <div class="tcol"><h3>📤 출력 <span>= 아두이노의 입·팔</span></h3>
      <p style="font-size:28px;color:#6B7280;margin-bottom:10px">아두이노가 <b>시킨 일을 해요.</b></p><ul>
      <li><b>LED</b> → 불을 켜요</li>
      <li><b>피에조 부저</b> → 소리를 내요</li>
      <li><b>LCD 화면</b> → 글자를 보여 줘요</li></ul></div>
  </div>
  """ + ex("<b>버튼(입력)</b>을 누르면 → <b>LED(출력)</b>가 켜져요. 입력 1~2개 + 출력 1~3개면 충분해요!")))
    s.append(sl("⚠️ 이번 프로젝트에서 쓰지 않는 부품", """  <div class="warn" style="margin-bottom:30px"><b>서보모터</b>(팔이 움직이는 모터)와 <b>초음파 센서</b>(거리를 재는 센서)는<br>고장 난 것이 많아서 <b>이번 프로젝트에서는 쓰지 않아요.</b></div>
  <div class="cmp">
    <div class="cmpbox bad"><h4>❌ 이런 주제는 안 돼요</h4>• 손을 가까이 대면 열리는 문 (초음파)<br>• 팔이 움직이는 로봇 (서보모터)</div>
    <div class="cmpbox good"><h4>⭕ 이렇게 바꿔 봐요</h4>• 빛을 가리면 소리가 꺼지는 문 알림 (조도센서)<br>• 돌리면 밝기가 변하는 로봇 눈 (가변저항 + LED)</div>
  </div>
  <p class="copyhint">다른 부품이 필요하면 <b>주제를 정하기 전에 선생님께 먼저</b> 물어봐요.</p>"""))
    s.append(sl("📖 명령어 정리 ① 부품 다루기", aim("프로젝트 중에 <b>코드가 기억 안 나면</b> 이 표를 봐요. 2주차에도 다시 보여 줄게요.") + wtable(["하고 싶은 일", "쓰는 명령어"], [
        ["핀을 입력/출력으로 정하기", '<span class="m">pinMode(핀, OUTPUT)</span>'],
        ["LED 켜기 / 끄기", '<span class="m">digitalWrite(ledPin, HIGH)</span> / <span class="m">LOW</span>'],
        ["LED 밝기 바꾸기 (~ 핀)", '<span class="m">analogWrite(ledPin, 0~255)</span>'],
        ["버튼 눌렀는지 읽기", '<span class="m">digitalRead(buttonPin)</span>'],
        ["센서 숫자 읽기 (0~1023)", '<span class="m">analogRead(sensorPin)</span>'],
        ["소리 내기 / 끄기", '<span class="m">tone(buzzerPin, 262)</span> / <span class="m">noTone(buzzerPin)</span>'],
        ["LCD에 글자 쓰기", '<span class="m">lcd.setCursor(0, 0)</span> → <span class="m">lcd.print("글자")</span>'],
    ], "sm")))
    s.append(sl("📖 명령어 정리 ② 생각하기", aim("<b>“만약 ~라면 ~해요”</b>를 코드로 쓰는 방법이에요.") + wtable(["하고 싶은 일", "쓰는 명령어"], [
        ["조건에 따라 다르게 하기", '<span class="m">if (…) { } else if (…) { } else { }</span>'],
        ["크다 / 작다 / 같다", '<span class="m">&gt;</span> &nbsp; <span class="m">&lt;</span> &nbsp; <span class="m">==</span>'],
        ["숫자 범위 바꾸기", '<span class="m">map(값, 0, 1023, 0, 255)</span>'],
        ["잠깐 기다리기 (1000 = 1초)", '<span class="m">delay(500)</span>'],
        ["숫자 저장하기", '<span class="m">int sensorValue = analogRead(sensorPin);</span>'],
        ["숫자 눈으로 확인하기", '<span class="m">Serial.println(sensorValue)</span> → 시리얼 모니터'],
        ["핀 번호에 이름 붙이기", '<span class="m">int ledPin = 9;</span> (맨 위에)'],
    ], "sm")))
    s.append(sl("💡 모든 작품은 “입력 → 생각 → 출력”이에요", """  <div class="flow" style="margin-bottom:24px">
    <div class="flow-box hl">📥 입력<small>조도센서</small></div><div class="flow-arrow">→</div>
    <div class="flow-box hl">🧠 생각<small>어두우면?</small></div><div class="flow-arrow">→</div>
    <div class="flow-box hl">📤 출력<small>LED 켜기</small></div>
  </div>
  <p class="lead" style="font-size:32px;margin-bottom:18px">우리가 만들었던 작품도 모두 이 공식이에요.</p>
  <div class="grid3" style="margin-bottom:24px">
    <div class="card"><div class="role" style="font-size:34px">자동 가로등</div><div class="desc" style="font-size:28px">조도센서 → 어두우면 → LED 켜기</div></div>
    <div class="card"><div class="role" style="font-size:34px">반응속도 게임</div><div class="desc" style="font-size:28px">버튼 → 누르면 → LED 켜기</div></div>
    <div class="card"><div class="role" style="font-size:34px">빛 테레민</div><div class="desc" style="font-size:28px">조도센서 → 밝을수록 → 높은 소리</div></div>
  </div>
  """ + done("우리 아이디어도 <b>“○○하면 ○○해요”</b> 한 문장으로 말할 수 있어야 해요!")))
    s.append(sl("✏️ 연습: 공식에 맞춰 말해 봐요", aim("빈칸에 들어갈 말을 <b>소리 내어</b> 말해 봐요. (정답은 다음 장)") + """
  <div class="recap" style="gap:26px;margin-bottom:10px">
    <div class="recap-row"><span class="term plain" style="min-width:0">1</span><span class="def"><b>버튼</b>을 누르면 → (&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;)가 켜져요</span></div>
    <div class="recap-row"><span class="term plain" style="min-width:0">2</span><span class="def"><b>가변저항</b>을 돌리면 → (&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;)가 변해요</span></div>
    <div class="recap-row"><span class="term plain" style="min-width:0">3</span><span class="def"><b>조도센서</b>가 어두우면 → (&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;)가 나요</span></div>
  </div>"""))
    s.append(sl("✅ 연습 정답 (이런 답도 맞아요)", """  <div class="recap" style="gap:26px;margin-bottom:26px">
    <div class="recap-row"><span class="term plain" style="min-width:0">1</span><span class="def">버튼을 누르면 → <b>LED</b>가 켜져요 <span class="mute">(부저가 울려요도 좋아요)</span></span></div>
    <div class="recap-row"><span class="term plain" style="min-width:0">2</span><span class="def">가변저항을 돌리면 → <b>LED 밝기</b>가 변해요 <span class="mute">(소리 높이도 좋아요)</span></span></div>
    <div class="recap-row"><span class="term plain" style="min-width:0">3</span><span class="def">조도센서가 어두우면 → <b>소리(부저)</b>가 나요 <span class="mute">(LED가 켜져요도 좋아요)</span></span></div>
  </div>
  <div class="callout">입력 하나에 출력은 <b>여러 가지</b>가 될 수 있어요. 그래서 아이디어가 무한히 나와요!</div>"""))
    s.append(sl("🏷️ 팀 이름과 약속을 정해요", aim("<b>3분 동안</b> 팀 이름 1개, 구호 1줄, 약속 1개를 종이에 써요.") + """
  <div class="grid3" style="margin-bottom:22px">
    <div class="item"><span class="no">1</span><div><div class="name">팀 이름</div><div class="sub">예) 번쩍팀, 불빛탐험대</div></div></div>
    <div class="item"><span class="no">2</span><div><div class="name">팀 구호</div><div class="sub">예) “빛으로 세상을 밝힌다!”</div></div></div>
    <div class="item"><span class="no">3</span><div><div class="name">팀 약속 1가지</div><div class="sub">예) 한 사람이 혼자 다 하지 않기</div></div></div>
  </div>
  """ + done("활동지 1쪽 맨 위 <b>팀 이름 · 구호 · 약속</b> 칸을 채웠어요.")))
    s.append(sl("💬 아이디어 회의 (15분)", aim("<b>종이 한 장</b>에 아이디어를 쓰고, 친구들과 돌려 읽고, 하나로 정해요.") + stepcards([
        ("혼자 쓰기 (3분)", "종이에 아이디어 <b>3개</b>를 <b>“○○하면 ○○하는 ○○”</b>로 써요"),
        ("돌려 읽기 (4분)", "종이를 옆으로 돌려 읽고 <b>마음에 드는 곳에 ★</b> (한 사람 ★ 3개)"),
        ("2개로 줄이기 (5분)", "★이 많은 것 중에서 <b>후보 2개</b>를 골라요"),
        ("투표 (3분)", "<b>1명 1표</b>, 손을 들어서 하나로 정해요"),
    ]) + ex("종이에 이렇게 써요 → <b>“방이 어두워지면 LED가 켜지는 야간등”</b>", "✍️ 쓰는 예")))
    ideas1 = [("🌙 스마트 야간등", "조도센서 → LED", "어두워지면 저절로 켜져요", "⭐"), ("🎨 무드등", "가변저항 → LED 밝기", "돌리는 만큼 밝기가 변해요", "⭐"),
              ("🔔 어두움 경고기", "조도센서 → 부저", "너무 어두우면 삐삐 알려 줘요", "⭐⭐"), ("🚦 신호등 + 건널목 버튼", "버튼 → LED 3개", "버튼을 누르면 신호가 바뀌어요", "⭐⭐"),
              ("⚡ 반응속도 대결", "버튼 2개 → LED 2개", "누가 더 빨리 누르나 겨뤄요", "⭐⭐"), ("🎹 가변저항 피아노", "가변저항 → 부저", "돌려서 도레미 소리를 내요", "⭐⭐")]
    ideas2 = [("📟 밝기 측정기", "조도센서 → LCD", "밝기 숫자와 말을 화면에 보여 줘요", "⭐⭐"), ("😊 기분 LCD", "조도센서 → LCD", "밝으면 웃는 얼굴, 어두우면 졸린 얼굴", "⭐⭐"),
              ("🔐 비밀 버튼 잠금", "버튼 → LED", "순서대로 누르면 초록불이 켜져요", "⭐⭐⭐"), ("🥁 리듬 게임", "버튼 → LED + 부저", "불이 켜지면 빨리 눌러요", "⭐⭐⭐"),
              ("🌈 빛 악기 업그레이드", "조도센서 → 부저 + LED", "소리와 불빛이 같이 변해요", "⭐⭐⭐"), ("✨ 우리만의 아이디어", "자유", "위에 없는 새 아이디어를 내 봐요!", "?")]
    def idea_slide(title, items):
        cards = "".join(f'<div class="idea"><div class="nm">{n}</div><div class="io">{io}</div><div class="ds">{d}</div><div class="lv">난이도 {lv}</div></div>' for n, io, d, lv in items)
        return sl(title, aim("아이디어가 안 떠오르면 <b>여기서 골라서 바꿔도 돼요.</b> (그대로 만들어도 OK)") + f'<div class="ideagrid">{cards}</div>')
    s.append(idea_slide("💡 아이디어 뱅크 ① (쉬운 것)", ideas1))
    s.append(idea_slide("💡 아이디어 뱅크 ② (조금 어려운 것)", ideas2))
    s.append(sl("🎯 우리 아이디어, 만들 수 있을까? (3가지 질문)", aim("후보 아이디어를 <b>3가지 질문</b>으로 검사해요. 아래는 두 아이디어를 검사한 예예요.") + wtable(["질문", "스마트 야간등", "로봇 청소기"], [
        ["1. 가진 부품으로 만들 수 있나요?", "⭕ 조도센서 + LED", "❌ 모터·거리센서가 없어요"],
        ["2. 3주 안에 끝낼 수 있나요?", "⭕ 코드가 짧아요", "❌ 너무 커요"],
        ["3. 발표할 때 재미있나요?", "⭕ 손으로 가리면 켜져요!", "⭕ 재미있어요"],
        ["결과", "<b>만들어요!</b>", "<b>작게 바꿔요</b> (예: 바닥이 어두우면 소리)"],
    ], "sm") + done("우리 후보 2개를 이렇게 <b>검사</b>해서 더 잘 되는 것을 골라요.")))
    s.append(sl("✂️ 크게 말고 “작게 시작”해요 (3단계 목표)", aim("우리 아이디어를 <b>⭐ → ⭐⭐ → ⭐⭐⭐</b> 3칸으로 나눠 써요. ⭐만 되어도 발표할 수 있어요!") + """
  <div class="cgrid">
    <div class="ccard"><span class="badge">⭐ 기본</span><div class="q">꼭 완성해요</div><div class="h">이것만 되면 <b>작품이 돼요.</b></div><div class="code-box" style="font-size:28px">어두우면 LED 켜기</div></div>
    <div class="ccard"><span class="badge">⭐⭐ 도전</span><div class="q">되면 하나 더</div><div class="h">기본이 끝나면 <b>기능 1개</b>를 더 붙여요.</div><div class="code-box" style="font-size:28px">어두운 정도에 따라<br>밝기 3단계</div></div>
    <div class="ccard"><span class="badge">⭐⭐⭐ 꾸미기</span><div class="q">멋지게 꾸미기</div><div class="h"><b>종이 상자, 스티커</b>로 작품답게!</div><div class="code-box" style="font-size:28px">종이 상자 + 스티커</div></div>
  </div>
  <p class="copyhint">왜 나눠요? 3주 안에 <b>확실히 끝내려고</b> 그래요. 처음부터 다 하려다 못 끝내는 경우가 제일 많아요.</p>"""))
    s.append(sl("📝 주제를 정해요 (5분)", aim("<b>우리 팀 주제 1개</b>를 정해서 선생님께 말해요.") + stepcards([
        ("후보 2개 꺼내기", "아이디어 회의에서 나온 <b>후보 2개</b>"),
        ("3가지 질문 검사", "부품 · 3주 · 재미 — 각각 ⭕❌ 체크"),
        ("하나 고르기", "⭕이 많은 것으로. 같으면 <b>투표</b>"),
        ("한 문장으로 말하기", "<b>“○○하면 ○○하는 ○○”</b> 선생님께 말해요"),
    ]) + done("주제와 한 문장이 정해졌어요. 활동지 1쪽 <b>① 이름, ② 한 문장</b>에 써요.")))
    # 역할
    s.append(sl("🎭 역할은 왜 나눠요? 누가 뭘 해요?", aim("한 사람이 다 하면 <b>다른 친구들이 배울 수 없어요.</b> 그래서 <b>역할을 나눠서</b> 모두가 일을 맡아요.") + wtable(["역할", "1주차 (오늘)", "2주차", "3주차"], [
        ["💻 코드", "코드 문장 쓰기", "코드 쓰고 업로드", "코드 핵심 설명"],
        ["🔌 회로", "부품 시험 · 틴커캐드", "회로 연결", "작품 최종 점검"],
        ["📝 자료", "기획서 쓰기 · 기록", "사진·영상, PPT 시작", "PPT 완성"],
        ["🎤 발표", "팀 약속 · 시간 지키기", "중간 공유 말하기", "발표 진행 · 대본"],
    ], "sm")))
    s.append(sl("🙋 역할은 이렇게 정해요", aim("<b>이야기로</b> 4가지 역할을 나눠요. 가위바위보는 쓰지 않아요.") + stepcards([
        ("하고 싶은 것 말하기", "각자 <b>하고 싶은 역할 2개</b>를 말해요"),
        ("겹치면 이유 말하기", "같은 역할을 원하면 <b>왜 하고 싶은지</b> 말해요"),
        ("그래도 겹치면", "“<b>2주차에 서로 바꿔요</b>”로 약속하고 정해요"),
        ("3명 팀이라면", "한 사람이 <b>두 역할</b>(예: 자료 + 발표)을 맡아요"),
    ]) + done("모든 팀원이 <b>자기 역할 하나 이상</b> 갖고 있어요. 못 정하면 선생님을 불러요!")))
    s.append(sl("🤝 역할 약속", """  <ul class="chk">
    <li><b>이야기로</b> 정했어요 <small>가위바위보 ✕, 하고 싶은 이유를 말해요</small></li>
    <li><b>담당 = 혼자 다 하는 사람이 아니라, 책임지고 챙기는 사람</b><small>코드 담당이 있어도 코드는 다 같이 봐요</small></li>
    <li><b>2주차에 역할을 바꿔서</b> 코드와 회로를 모두 만져 봐요</li>
    <li><b>못 온 친구의 일은 팀이 나눠요</b> <small>와서 설명해 주면 괜찮아요</small></li>
    <li><b>막히면 담당이 아니어도 도와줘요</b></li>
  </ul>"""))
    s.append(sl("📋 우리 팀 역할표 쓰기", aim("활동지 2쪽 <b>역할표</b>에 <b>이름</b>과 <b>내가 맡아서 할 일</b>을 써요.") + wtable(["역할", "이름", "내가 맡아서 할 일 (예시)"], [
        ["💻 코드 담당", "예) 민수", "예) 코드 쓰기 · 파일 저장하기"], ["🔌 회로 담당", "", ""], ["📝 자료 담당", "", ""], ["🎤 발표 담당", "", ""]], "sm") + done("4줄을 모두 채우고 선생님께 보여 줘요.")))
    # 부품 시험
    s.append(sl("🔬 부품 시험: 먼저 되는지 확인해요 (10분)", aim("<b>고장 난 부품</b>을 미리 찾아요. 2주차에 발견하면 시간이 아주 많이 날아가요!") + stepcards([
        ("부품 꺼내기", "우리가 쓸 부품을 <b>상자에서</b> 꺼내요"),
        ("코드 찾기", "사이트 맨 위 <b>“수업 목록”</b> → 아래 표의 수업 열기"),
        ("복사 → 업로드", "코드를 <b>복사해서</b> 아두이노에 올려요"),
        ("결과 기록", "되면 <b>⭕</b>, 안 되면 <b>❌</b> + 선생님께 말해요"),
    ]) + """
  <div class="ex" style="margin-top:22px;font-size:29px">🌗 조도센서 → <b>“조도센서로 자동 가로등 만들기”</b> · 💡 LED·버튼 → <b>“반응속도 게임”</b> · 🎛️ 가변저항 → <b>“가변저항으로 LED 밝기 조절하기”</b> · 🔔 부저 → <b>“조도센서로 빛 테레민 만들기”</b>(1단계) · 📟 LCD → <b>“LCD에 글자 띄우기”</b></div>"""))
    s.append(sl("📝 기획서: 칸마다 이렇게 써요 (15분)", aim("활동지 1쪽 <b>기획서</b>를 채워요. 칸마다 쓸 내용을 확인해요.") + wtable(["칸", "이렇게 써요"], [
        ["① 프로젝트 이름", "작품 이름 (예: 스마트 야간등)"],
        ["② 한 문장 설명", "<b>“○○하면 ○○하는 ○○”</b>"],
        ["③ 쓸 부품", "입력 1~2개 + 출력 1~3개"],
        ["④ ⭐ 기본 / ⭐⭐ 도전 / ⭐⭐⭐ 꾸미기", "꼭 할 것 / 되면 할 것 / 꾸밀 것"],
        ["⑤ 코드를 말로 써 보기", "“만약 ~라면 → ~한다” 3줄"],
    ], "sm") + done("활동지 1쪽이 모두 채워졌어요 → 선생님께 확인 도장!")))
    s.append(sl("✍️ 기획서 예시: 스마트 야간등", wtable(["칸", "예시 답"], [
        ["① 이름", "스마트 야간등 🌙"],
        ["② 한 문장", "방이 어두워지면 LED가 저절로 켜지는 야간등"],
        ["③ 부품", "입력: 조도센서 &nbsp; 출력: LED 2개"],
        ["④ 목표", "⭐ 어두우면 LED 켜기 &nbsp;⭐⭐ 밝기 3단계 &nbsp;⭐⭐⭐ 종이 상자 꾸미기"],
        ["⑤ 코드 말로", "만약 어둡다면 → LED 켠다 / 아니면 → LED 끈다"],
    ], "sm") + ex("이 예시처럼 <b>짧고 구체적으로</b> 써요. 길게 쓸 필요 없어요!")))
    s.append(sl("🧠 코드를 말로 먼저 써 봐요", aim("코드를 쓰기 전에 <b>우리말로</b> “만약 ~라면 → ~한다”를 <b>3줄</b> 써 봐요.") + """
  <div class="cmp">
    <div class="cmpbox good"><h4>1) 우리말로 쓰기 (오늘)</h4>만약 <b>조도센서 값이 100보다 작다면</b><br>→ <b>LED를 켠다</b><br>아니면<br>→ <b>LED를 끈다</b></div>
    <div class="cmpbox good"><h4>2) 코드로 바꾸기 (2주차)</h4><span style="font-family:ui-monospace,Menlo,monospace;font-size:28px">if (sensorValue &lt; 100) {<br>&nbsp;&nbsp;digitalWrite(ledPin, HIGH);<br>} else {<br>&nbsp;&nbsp;digitalWrite(ledPin, LOW);<br>}</span></div>
  </div>
  """ + done("활동지 1쪽 아래 <b>“코드를 말로 써 보기”</b>에 3줄을 썼어요. 이게 2주차 코드의 뼈대예요!")))
    s.append(sl("🖥️ 틴커캐드로 회로를 미리 그려요 (10분)", aim("<b>회로 담당</b>과 <b>자료 담당</b>이 컴퓨터로 회로를 그려요. 실제 부품은 아직 안 써도 돼요.") + stepcards([
        ("새 회로 만들기", "tinkercad.com → 회로 → <b>새 회로 만들기</b>"),
        ("부품 가져오기", "<b>Arduino UNO + 브레드보드</b> + 쓸 부품"),
        ("선 연결하기", "<b>빨강=5V, 검정=GND</b>, 나머지는 다른 색"),
        ("시뮬레이션", "코드를 넣고 <b>▶ 시뮬레이션 시작</b>"),
    ]) + done("회로 그림이 <b>일부라도</b> 그려졌어요. 못 끝내면 집에서 이어서 해도 돼요!")))
    s.append(sl("✅ 선생님 확인 체크리스트", checklist([
        "프로젝트 이름과 <b>한 문장 설명</b>이 있어요",
        "쓸 부품이 정해졌어요 <small>입력 1~2개 + 출력 1~3개 (서보모터·초음파 센서 ✕)</small>",
        "<b>⭐ 기본 목표</b>가 있어요",
        "<b>역할</b>을 모두 정했어요",
        "<b>부품 시험</b>을 했어요 <small>안 되는 부품은 선생님께 말했어요</small>",
        "<b>회로 스케치</b>를 시작했어요",
    ]) + done("모두 ☑ 하면 선생님께 <b>확인 도장</b>을 받아요!")))
    s.append(sl("🚀 빨리 끝났다면? (이 중에서 골라요)", aim("체크리스트를 먼저 끝낸 팀은 <b>아래 중 하나</b>를 해요.") + stepcards([
        ("틴커캐드 완성", "회로를 끝까지 그리고 <b>시뮬레이션</b>까지"),
        ("코드 뼈대 쓰기", "<b>setup() / loop()</b> 안에 쓸 줄을 미리 적기"),
        ("팀 로고·포스터", "팀 이름을 넣어 <b>로고</b> 그리기"),
        ("센서 값 재 보기", "시리얼 모니터로 <b>가장 큰 값·작은 값</b> 적기"),
    ])))
    s.append(sl("📣 오늘 정리 · 숙제", """  <div class="recap" style="gap:20px;margin-bottom:26px">
    <div class="recap-row"><span class="term plain" style="min-width:0">✔</span><span class="def">팀 이름과 <b>주제</b>를 정했어요</span></div>
    <div class="recap-row"><span class="term plain" style="min-width:0">✔</span><span class="def"><b>역할</b>을 나눴어요</span></div>
    <div class="recap-row"><span class="term plain" style="min-width:0">✔</span><span class="def"><b>부품</b>이 되는지 시험했어요</span></div>
    <div class="recap-row"><span class="term plain" style="min-width:0">✔</span><span class="def"><b>기획서</b>를 썼어요</span></div>
  </div>
  <div class="grid3"><div class="card"><span class="pill new">숙제 (선택)</span><div class="desc" style="font-size:28px">집에서 <b>틴커캐드로 회로</b>를 그려 봐요</div></div>
    <div class="card"><span class="pill new">챙겨 오기</span><div class="desc" style="font-size:28px"><b>기획서</b>(활동지)와 쓸 부품</div></div>
    <div class="card"><span class="pill new">다음 주</span><div class="desc" style="font-size:28px">회로를 연결하고 <b>코드를 만들어요!</b></div></div></div>"""))
    s.append(ending("오늘도 수고했어요! 👏", "다음 주에는 우리 작품을 제대로 만들어요"))
    s.append(teacher_list("강사용 메모 ① 1주차 지도 포인트", [
        "<b>팀은 미리 정해 두고 알려 주세요.</b> 실력이 한쪽에 몰리지 않게 짜 두었으니, 팀을 바꾸자고 하면 이유를 들어 주되 첫 주는 유지해 주세요.",
        "<b>역할은 아이들이 정하게 하되</b> 잘하는 아이가 코드를 독점하지 않게 해 주세요. “다 같이 코드를 본다”와 “2주차에 역할 교대”를 약속시키면 좋아요.",
        "<b>자주 못 나오는 팀원</b>이 있다면 팀이 안 막히도록 <b>집에서 할 수 있는 일</b>(틴커캐드 회로, 발표 대본)을 맡기는 쪽으로 이야기해 주세요.",
        "<b>주제는 줄이는 게 일이에요.</b> 아이들은 대개 너무 크게 잡아요. ⭐기본 목표만 3주 안에 확실히 되면 성공이에요. 서보모터·초음파 센서는 고장이라 쓰지 않아요.",
        "<b>부품 개수를 수업 전에 확인해 주세요.</b> 버튼·LED·LCD가 팀마다 몇 개인지 알아야 주제를 현실적으로 받아 줄 수 있어요.",
        "<b>부품 시험은 꼭 하세요.</b> 2주차에 고장 난 부품을 발견하면 시간이 많이 날아가요. 안 되는 부품은 바로 표시해서 바꿔 주세요.",
        "<b>활동지를 인쇄해 주세요.</b> 1쪽(기획서), 2쪽(역할표·확인)을 이번 주에 써요. 기획서는 사진을 찍어 두면 3주차 PPT의 뼈대가 돼요.",
        "<b>확인 도장</b>은 체크리스트를 눈으로 보고 찍어 주세요. 기본 목표가 너무 크면 이때 줄여 주세요.",
    ]))
    s.append(teacher_table("강사용 메모 ② 시간 운영 (계획 100분 + 보너스 → 90분 채우기)", [
        (7, "오프닝 · 로드맵", "프로젝트가 뭔지, 3주 흐름"),
        (8, "워밍업 퀴즈", "4문제, 정답은 바로 다음 장"),
        (7, "부품 · 명령어 · 공식", "입력→생각→출력 + 연습 2장"),
        (5, "팀 이름 · 약속", "구호 한 줄까지"),
        (15, "아이디어 회의", "혼자 3 → 돌려 읽기 4 → 2개로 줄이기 5 → 투표 3"),
        (8, "주제 정하기", "3가지 질문 검사 · 범위 줄이기"),
        (8, "역할 정하기", "아이들이 직접, 역할표 쓰기"),
        (10, "부품 시험", "사이트 코드로 하나씩"),
        (15, "기획서 · 코드 말로 쓰기", "활동지 1쪽 채우기"),
        (12, "틴커캐드 스케치", "집에서 이어서 해도 돼요"),
        (5, "확인 · 정리", "체크리스트 도장 → 오늘 정리"),
    ], [
        "<b>빨리 끝나면(보너스 약 10분):</b> ‘빨리 끝났다면?’ 슬라이드 — 틴커캐드 완성 · 코드 뼈대 · 팀 로고 · 센서 값 재 보기.",
        "<b>늦어지면:</b> 틴커캐드 스케치는 숙제로, 코드 문장은 2주차 시작 때로 넘겨요. 아이디어 회의는 줄이지 마세요(가장 중요).",
    ]))
    s += teacher_guide("강사용 메모 ③ 슬라이드별 의도 · 멘트", [
        ("이 프로젝트는 뭐예요?", "프로젝트가 <b>무엇인지·왜 하는지·끝에 뭘 하는지</b>를 3칸으로 설명", "“이번엔 선생님이 준 코드를 따라 하는 게 아니라, 여러분이 아이디어를 내서 팀으로 작품을 만들어요.”"),
        ("3주 로드맵", "<b>3주 동안 무슨 일이 일어나는지</b> 미리 보여 줌 → 불안 줄이기", "“오늘은 계획만 세워요. 만들기는 다음 주예요. 서두르지 않아도 돼요.”"),
        ("오늘의 순서", "오늘 <b>끝나면 손에 남는 것</b>(기획서·역할표)을 알려 줌", "“오늘 수업이 끝나면 팀 기획서 1장이 있어야 해요.”"),
        ("워밍업 퀴즈 ①~④", "배운 명령어를 <b>다시 떠올리게</b> 함 (4문제)", "“답을 먼저 손가락으로 골라 보세요. 맞히면 박수!”"),
        ("부품은 두 종류", "입력(눈·귀·손) / 출력(입·팔)을 <b>비유로</b> 이해시킴", "“아두이노가 사람이라면, 입력은 눈과 귀, 출력은 입과 팔이에요.”"),
        ("쓰지 않는 부품", "<b>고장난 부품</b>을 쓰는 주제를 미리 막음", "“서보모터와 초음파는 고장이라 안 써요. 그 대신 이렇게 바꿔 보세요.”"),
        ("명령어 정리 ①②", "<b>치트시트</b>. 프로젝트 내내 참고하게 함", "“기억 안 나면 외우지 말고 이 표를 보세요. 2주차에도 보여 줄게요.”"),
        ("입력→생각→출력 / 연습", "모든 작품을 <b>한 가지 공식</b>으로 보게 함 → 아이디어를 문장으로 만드는 연습", "“우리가 만든 작품이 모두 이 공식이었죠? ‘○○하면 ○○해요’로 말해 보세요.”"),
        ("팀 이름과 약속", "<b>팀 정체성</b>을 만들어 참여도 높이기", "“3분 안에 이름과 구호, 약속 하나를 정하세요.”"),
        ("아이디어 회의", "<b>혼자 쓰기→돌려 읽기→줄이기→투표</b>로 모두의 의견을 반영", "“먼저 혼자 3분 써요. 친구 의견을 듣기 전에 내 생각이 먼저예요.”"),
        ("아이디어 뱅크 ①②", "아이디어가 막힌 아이들을 위한 <b>보기 카드</b>", "“막히면 여기서 골라서 바꿔도 돼요. 베끼는 게 아니라 바꾸는 거예요.”"),
        ("3가지 질문 / 3단계 목표", "<b>너무 큰 주제를 줄이는</b> 기준과 방법", "“로봇청소기는 멋지지만 3주 안에 못 끝내요. 작게 시작해요.”"),
        ("주제를 정해요", "주제를 <b>하나로 확정</b>하는 절차", "“후보 2개를 3가지 질문으로 검사하고, 한 문장으로 말해 보세요.”"),
        ("역할 슬라이드 4장", "<b>역할의 목적·주차별 할 일·정하는 방법·약속</b>을 모두 설명", "“역할은 혼자 다 하라는 게 아니라 책임지고 챙기라는 뜻이에요. 2주차에 바꿀 거예요.”"),
        ("부품 시험", "<b>고장난 부품</b>을 2주차 전에 발견", "“안 되는 부품은 ❌ 표시하고 바로 알려 주세요.”"),
        ("기획서 / 예시 / 코드 말로 쓰기", "<b>계획을 종이로 남김</b>. 우리말→코드 연결을 보여 줌", "“길게 쓰지 마세요. 짧고 구체적으로. 이 예시처럼요.”"),
        ("틴커캐드", "<b>실제 부품 전에 연습</b>. 못 나오는 팀원도 집에서 참여", "“집에서 해 와도 돼요. 오늘은 시작만 해 보세요.”"),
    ], 5)
    return s


def deck2():
    s = []
    s.append(cover("CODE MODE PROJECT · 2주차", "제대로 만들어요!", "회로를 연결하고 코드를 써서 작품을 완성해요"))
    s.append(sl("🎯 오늘의 최종 목표", aim("오늘 수업이 끝날 때 <b>이 상태</b>가 되어야 해요.") + """
  <div class="grid3" style="margin-bottom:6px">
    <div class="card" style="border-color:#3B82F6"><span class="pill new">⭐ 꼭!</span><div class="role" style="font-size:40px">작동하는 작품</div><div class="desc" style="font-size:30px">회로를 연결하고 코드를 올리면 <b>기본 기능이 돼요.</b><br>예) 어두우면 LED가 켜져요</div></div>
    <div class="card"><span class="pill new">📸 꼭!</span><div class="role" style="font-size:40px">사진 · 영상</div><div class="desc" style="font-size:30px">작동하는 장면을 <b>영상 10~20초</b>로 찍어 둬요. (3주차 비상용)</div></div>
    <div class="card"><span class="pill new">🎞️ 되면</span><div class="role" style="font-size:40px">발표 PPT 시작</div><div class="desc" style="font-size:30px">⭐이 되면 <b>먼저 끝난 팀</b>은 PPT를 시작해요.</div></div>
  </div>"""))
    s.append(sl("🗺️ 지금 어디쯤이에요?", roadmap(1) + """
  <div class="callout" style="margin-top:30px">오늘은 <b>2주차</b>. 지난주에 정한 <b>기획서대로 직접 만드는 날</b>이에요.</div>"""))
    s.append(sl("오늘의 순서: 이렇게 진행해요", agenda([
        ("계획 확인 (10분)", "기획서를 다시 보고 오늘 목표를 정해요"),
        ("만들기 ① (25분)", "타이머 울릴 때까지 집중해서 만들어요"),
        ("중간 점검 · 역할 바꾸기 (8분)", "어디까지 했는지 말하고 역할을 바꿔요"),
        ("만들기 ② (25분)", "바꾼 역할로 이어서 만들어요"),
        ("공유 · 마무리 · 정리 (27분)", "되는 것을 보여 주고, 사진·영상을 찍고, PPT를 시작해요"),
    ])))
    s.append(sl("📋 우리 기획서를 다시 봐요", aim("지난주 <b>기획서(활동지)</b>를 꺼내서, <b>오늘 끝낼 것 1개</b>를 팀이 정해요. (5분)") + checklist([
        "기획서를 꺼내요 <small>지난주에 쓴 활동지 1쪽</small>",
        "<b>⭐ 기본 · ⭐⭐ 도전 · ⭐⭐⭐ 꾸미기</b>를 소리 내어 읽어요",
        "오늘 목표를 한 문장으로 정해요 <small>처음이라면 ⭐ 기본까지!</small>",
        "부품과 선, 노트북을 책상에 올려요",
    ]) + ex("오늘 목표 → <b>“어두우면 LED가 켜지는 것까지 만든다 (⭐)”</b>")))
    s.append(sl("🎯 “완성”은 3단계예요", aim("<b>⭐ 기본</b>부터 만들어요. ⭐이 되면 ⭐⭐, 그다음 ⭐⭐⭐로 가요. (스마트 야간등 예시)") + """
  <div class="cgrid">
    <div class="ccard"><span class="badge">⭐ 기본</span><div class="q">발표할 수 있는 선</div><div class="h"><b>어두우면 LED가 켜져요.</b><br>이것만 되면 작품이에요!</div></div>
    <div class="ccard"><span class="badge">⭐⭐ 도전</span><div class="q">기능 하나 더</div><div class="h"><b>어두운 정도에 따라</b> LED 밝기가 3단계로 변해요.</div></div>
    <div class="ccard"><span class="badge">⭐⭐⭐ 꾸미기</span><div class="q">작품답게</div><div class="h"><b>종이 상자</b>에 넣고 스티커를 붙여요.</div></div>
  </div>
  """ + done("⭐ 기본이 되면 → <b>발표 PPT</b>를 시작해도 좋아요!")))
    s.append(sl("📊 진행 보드가 뭐예요?", aim("<b>“우리가 뭘 했고 뭘 할지”를 적는 표</b>예요. 일이 끝날 때마다 ☑ 체크해요. (활동지 3쪽)") + wtable(["해야 할 일", "담당", "상태"], [
        ["회로 연결하기", "예) 민수", "☑ 끝"],
        ["부품 하나씩 시험하기", "예) 민수", "☑ 끝"],
        ["⭐ 기본 코드", "예) 지수", "☐ 하는 중"],
        ["⭐⭐ 도전 기능", "", "☐ 하는 중 &nbsp; ☐ 끝"],
        ["⭐⭐⭐ 꾸미기 · 사진/영상", "", "☐ 하는 중 &nbsp; ☐ 끝"],
    ], "sm") + done("한눈에 <b>어디까지 왔는지</b> 알 수 있어요. 막혔을 때 선생님께 보여 주면 도움을 받기 쉬워요.")))
    s.append(sl("🧱 “작게 만들고 자주 시험”해요", aim("한 번에 다 만들지 말고 <b>한 단계씩</b> 만들고 <b>바로 시험</b>해요. (스마트 야간등 예시)") + stepcards([
        ("① 회로 연결", "조도센서와 LED를 <b>한 부품씩</b> 연결해요"),
        ("② 부품 시험", "센서 값만 시리얼로 찍어 <b>숫자가 변하는지</b> 봐요"),
        ("③ 기능 하나씩", "<b>if 한 줄</b>을 쓰고 LED가 켜지는지 시험해요"),
        ("④ 합치기", "다 합친 뒤 <b>처음부터 끝까지</b> 시험해요"),
    ]) + ex("<b>왜?</b> 한 번에 다 만들면 안 될 때 <b>어디가 틀렸는지 몰라요.</b> 한 단계씩 시험하면 틀린 곳을 바로 알아요.", "💡 이유")))
    s.append(sl("⏱️ “스프린트”가 뭐예요?", aim("<b>정해진 시간 동안 집중해서 만들고, 타이머가 울리면 멈춰서 점검</b>하는 방법이에요.") + """
  <div class="flow" style="margin-bottom:24px;gap:14px">
    <div class="flow-box hl" style="font-size:32px">만들기 ①<small>25분</small></div><div class="flow-arrow">→</div>
    <div class="flow-box" style="font-size:32px">점검 · 역할 바꾸기<small>8분</small></div><div class="flow-arrow">→</div>
    <div class="flow-box hl" style="font-size:32px">만들기 ②<small>25분</small></div><div class="flow-arrow">→</div>
    <div class="flow-box" style="font-size:32px">공유 · 마무리<small>22분</small></div>
  </div>
  """ + done("<b>타이머가 울리면</b> 하던 걸 멈추고 점검해요. 그래야 “다 했다고 착각”하는 일이 없어요!")))
    s.append(sl("🙋 막히면 3단계로 물어봐요", aim("선생님께 오기 전에 <b>1단계 → 2단계</b>를 먼저 해요. 그래도 안 되면 3단계!") + """
  <div class="grid3" style="margin-bottom:22px">
    <div class="card"><span class="pill new">1단계</span><div class="role" style="font-size:36px">팀에게 물어요</div><div class="desc" style="font-size:28px">같이 <b>5분</b> 생각해요. 담당이 아니어도 도와줘요.</div></div>
    <div class="card"><span class="pill new">2단계</span><div class="role" style="font-size:36px">자료를 찾아요</div><div class="desc" style="font-size:28px">사이트 <b>“수업 목록”</b>의 지난 수업 코드, 명령어 정리, 체크리스트를 봐요.</div></div>
    <div class="card" style="border-color:#3B82F6"><span class="pill new">3단계</span><div class="role" style="font-size:36px">선생님께 물어요</div><div class="desc" style="font-size:28px"><b>손을 들고</b> 다음 장처럼 말해요.</div></div>
  </div>"""))
    s.append(sl("🗣️ 질문은 이렇게 해요", aim("선생님께 물을 때 <b>세 가지</b>를 말해요: ① 뭘 하려고 했는지 ② 어떻게 했는지 ③ 어떻게 됐는지") + cmp(
        "이렇게 말하면 도와주기 어려워요", "<b>“안 돼요!”</b><br><b>“고장난 것 같아요.”</b><br><span style='color:#6B7280'>(뭐가 안 되는지 몰라요)</span>",
        "이렇게 말해 주세요", "① LED를 <b>켜려고</b> 했어요<br>② 8번 핀에 연결하고 <b>HIGH</b>를 썼어요<br>③ 업로드는 됐는데 <b>LED가 안 켜져요</b>")))
    s.append(sl("🔍 안 될 때 ① 회로 체크리스트", aim("코드를 의심하기 전에 <b>회로부터</b> 차례로 확인해요. (제일 흔한 원인이에요)") + checklist([
        "선이 <b>끝까지</b> 꽂혀 있나요?",
        "핀 번호가 <b>코드와 같나요?</b> <small>회로는 8번, 코드는 9번이면 안 돼요</small>",
        "<b>GND(−)와 5V(+)</b>를 바르게 연결했나요?",
        "<b>같은 줄(세로)</b>에 꽂았나요? <small>가운데 홈을 건너면 연결이 끊겨요</small>",
        "LED는 <b>긴 다리(+)</b> 방향이 맞나요?",
        "부품을 <b>다른 것으로 바꿔</b> 봤나요? <small>고장일 수도 있어요</small>",
    ])))
    s.append(sl("🔍 안 될 때 ② 코드 체크리스트", aim("회로가 맞다면 <b>코드</b>를 차례로 확인해요.") + checklist([
        "<b>업로드</b>가 성공했나요? <small>보드와 포트를 확인해요</small>",
        "핀 번호가 <b>회로와 같나요?</b>",
        "줄 끝에 <b>세미콜론 ;</b> 을 썼나요?",
        "<b>{ }</b> 와 <b>( )</b> 의 짝이 맞나요?",
        "<b>대문자 · 소문자</b>가 맞나요? <small>HIGH, OUTPUT, analogRead</small>",
        "변수 이름의 <b>철자</b>가 같나요? <small>sensorValue ≠ sensorvalue</small>",
    ])))
    s.append(sl("🧯 빨간 오류 글자 읽는 법", aim("업로드할 때 <b>아래쪽에 빨간 글자</b>가 나오면 <b>맨 위 한 줄</b>만 읽어요.") + wtable(["이렇게 나오면", "이런 뜻이에요"], [
        ['<span class="m">was not declared in this scope</span>', "이름이 <b>없어요</b>. 철자가 틀렸어요"],
        ['<span class="m">expected \';\' before …</span>', "<b>세미콜론 ;</b> 이 빠졌어요 (윗줄을 봐요)"],
        ['<span class="m">expected \'}\' at end of input</span>', "<b>{ }</b> 짝이 안 맞아요"],
        ['<span class="m">not in sync (업로드 오류)</span>', "<b>USB · 보드 · 포트</b>를 확인해요"],
    ], "sm") + ex("<span class='m'>'ledpin' was not declared</span> → “<b>ledPin</b>”으로 대문자 P를 써야 했어요!", "💡 예")))
    s.append(sl("👀 시리얼 모니터로 숫자를 봐요", aim("센서가 <b>어떤 숫자</b>를 보내는지 눈으로 보면 문제를 쉽게 찾아요.") + """
  <div class="code-box sm" style="margin-bottom:22px"><span class="k">Serial</span>.begin(<span class="n">9600</span>);  <span class="c">// setup() 안에</span>
<span class="k">Serial</span>.println(sensorValue);  <span class="c">// loop() 안에</span></div>
  <div class="grid3" style="margin-bottom:6px">
    <div class="item"><span class="no">1</span><div><div class="name">업로드</div><div class="sub">코드를 올려요</div></div></div>
    <div class="item"><span class="no">2</span><div><div class="name">도구 → 시리얼 모니터</div><div class="sub">속도는 9600</div></div></div>
    <div class="item"><span class="no">3</span><div><div class="name">숫자 보기</div><div class="sub">센서를 움직여 봐요</div></div></div>
  </div>
  """ + ex("<b>숫자가 안 변하면 → 회로 문제.</b> 숫자는 변하는데 동작이 이상하면 → <b>코드(조건)</b> 문제!", "💡 기준")))
    s.append(sl("⏲️ 만들기 ① 시작! (25분)", """  <div style="margin:0 0 22px">""" + timer(25 * 60) + """</div>
  <div class="mini4">
    <div class="mini"><div class="h">💻 코드 담당</div><div class="d">기획서 “코드 말로” 3줄을 <b>코드로 바꿔요</b></div></div>
    <div class="mini"><div class="h">🔌 회로 담당</div><div class="d">회로를 <b>연결</b>하고 부품이 되는지 시험해요</div></div>
    <div class="mini"><div class="h">📝 자료 담당</div><div class="d"><b>진행 보드</b>를 쓰고 작동 장면 사진을 찍어요</div></div>
    <div class="mini"><div class="h">🎤 발표 담당</div><div class="d">시간을 챙기고 <b>중간 점검에서 말</b>할 세 줄을 정리해요</div></div>
  </div>"""))
    s.append(sl("✅ 중간 점검 (5분)", aim("팀마다 <b>세 줄</b>로 말해요. 선생님은 막힌 팀을 도와줘요.") + """
  <div class="recap" style="gap:18px;margin-bottom:18px">
    <div class="recap-row"><span class="term plain" style="min-width:0">1</span><span class="def"><b>어디까지</b> 했어요?</span></div>
    <div class="recap-row"><span class="term plain" style="min-width:0">2</span><span class="def">지금 <b>막힌 것</b>이 있어요?</span></div>
    <div class="recap-row"><span class="term plain" style="min-width:0">3</span><span class="def">다음 25분에 <b>뭘 할 거예요?</b></span></div>
  </div>
  """ + ex("“회로는 끝났고 LED도 켜져요. <b>센서 값이 안 변해요.</b> 다음엔 <b>if문</b>을 써 볼 거예요.”", "🗣️ 말하는 예")))
    s.append(sl("🔄 역할 바꾸기! (3분)", aim("<b>코드 담당 ↔ 회로 담당</b>이 서로 바꿔요. 모두가 코드와 회로를 한 번씩 만져 봐야 해요.") + """
  <div class="pair" style="margin-bottom:6px">
    <div class="tcol"><h3>이렇게 바꿔요</h3><ul>
      <li>코드 담당과 회로 담당이 <b>자리를 바꿔요</b></li>
      <li><b>새 담당</b>이 키보드·부품을 만져요</li>
      <li><b>이전 담당은 말로만</b> 알려 줘요 (손은 안 써요)</li></ul></div>
    <div class="tcol"><h3>자료 · 발표 담당은?</h3><ul>
      <li>한 명은 <b>회로를 직접</b> 연결해 봐요</li>
      <li>한 명은 <b>코드를 한 줄</b> 써 봐요</li>
      <li>모두가 <b>둘 다</b> 경험해요</li></ul></div>
  </div>
  """ + ex("잘하는 친구가 <b>직접 해 주지 않고 말로 알려 주는 것</b>이 진짜 실력이에요!", "💡 중요")))
    s.append(sl("⏲️ 만들기 ② 시작! (25분)", """  <div style="margin:0 0 22px">""" + timer(25 * 60) + """</div>
  <div class="mini4">
    <div class="mini"><div class="h">⭐ 기본이 안 됐다면</div><div class="d">기본 기능 <b>먼저</b> 끝까지 해결해요</div></div>
    <div class="mini"><div class="h">⭐ 기본이 됐다면</div><div class="d"><b>⭐⭐ 도전 기능</b>을 하나 붙여 봐요</div></div>
    <div class="mini"><div class="h">📸 지금 해 둘 것</div><div class="d">작동 장면을 <b>영상으로</b> 찍어 둬요</div></div>
    <div class="mini"><div class="h">🎞️ 먼저 끝난 팀</div><div class="d"><b>발표 PPT</b> 표지부터 시작해요</div></div>
  </div>"""))
    s.append(sl("🎬 중간 공유 (7분)", aim("팀마다 <b>1분</b>씩, 지금 <b>되는 것</b>을 다른 팀에게 보여 줘요.") + """
  <div class="recap" style="gap:18px;margin-bottom:18px">
    <div class="recap-row"><span class="term plain" style="min-width:0">1</span><span class="def">지금 <b>되는 장면</b>을 보여 줘요 <span class="mute">(안 되면 말로 설명)</span></span></div>
    <div class="recap-row"><span class="term plain" style="min-width:0">2</span><span class="def">도움이 필요한 것을 말해요</span></div>
    <div class="recap-row"><span class="term plain" style="min-width:0">3</span><span class="def">보는 팀은 <b>칭찬 한 가지</b>를 말해요</span></div>
  </div>
  """ + ex("“손으로 가리면 LED가 켜져요! (시연) 아직 <b>밝기 조절</b>은 못 했어요.” → 다른 팀: “<b>반응이 빨라서</b> 멋져요!”", "🗣️ 예")))
    s.append(sl("🏁 마무리 라운드 (15분)", """  <div style="margin:0 0 22px">""" + timer(15 * 60) + """</div>
  <div class="mini4" style="grid-template-columns:repeat(3,minmax(0,1fr))">
    <div class="mini"><div class="h">⭐ 기본 완성</div><div class="d">안 된 부분을 <b>끝까지</b> 해결해요</div></div>
    <div class="mini"><div class="h">⭐⭐ 도전 기능</div><div class="d">기본이 되면 <b>기능 1개</b> 추가</div></div>
    <div class="mini"><div class="h">📸 사진 · 영상</div><div class="d">작동 장면을 <b>꼭</b> 찍어 둬요</div></div>
  </div>"""))
    s.append(sl("📸 사진과 영상 찍기", aim("3주차에 작품이 안 켜져도 발표할 수 있게 <b>지금 찍어 둬요.</b>") + """
  <div class="pair">
    <div class="tcol"><h3>📷 <span>찍을 것</span></h3><ul>
      <li>완성된 작품 모습</li><li>작동하는 장면 <b>영상 10~20초</b></li><li>회로 사진 (선이 잘 보이게)</li><li>코드 화면</li></ul></div>
    <div class="tcol"><h3>💡 <span>찍는 요령</span></h3><ul>
      <li>휴대폰을 <b>가로로</b></li><li>손이 흔들리지 않게 <b>기대서</b></li><li>팀 이름이 보이게 한 장</li><li>파일 이름은 <b>팀이름_내용</b></li></ul></div>
  </div>"""))
    s.append(sl("🎞️ 먼저 끝난 팀: 발표 PPT를 시작해요", aim("발표 PPT는 <b>6~7장</b>이면 충분해요. 아래 순서대로 만들어요. (스마트 야간등 예시)") + wtable(["장", "내용", "예시 (야간등)"], [
        ["① 표지", "프로젝트 이름 · 팀 이름", "스마트 야간등 · 번쩍팀"],
        ["② 무엇을 만들었나요?", "한 문장 + 완성 사진", "어두워지면 켜지는 야간등"],
        ["③ 어떻게 작동해요?", "입력 → 생각 → 출력", "조도센서 → 어두우면 → LED"],
        ["④ 회로 · ⑤ 코드", "회로 사진 + 핵심 줄 3~5개", "if (sensorValue &lt; 100)"],
        ["⑥ 어려웠던 점", "문제 + 해결 방법", "센서 값이 안 변했어요 → 선 위치 수정"],
        ["⑦ 시연 · 배운 점", "영상 또는 직접 보여 주기", "손으로 가리면 켜져요!"],
    ], "sm")))
    s.append(sl("🎨 PPT는 이렇게 꾸며요", aim("PPT는 <b>사진이 주인공</b>이에요. 글자는 짧게, 사진은 크게!") + cmp(
        "이런 PPT는 읽기 힘들어요", "• 글자가 <b>빽빽</b>해요<br>• 사진이 <b>작아요</b><br>• 코드 <b>전체</b>를 붙였어요",
        "이렇게 만들어 봐요", "• 한 장에 <b>한 가지</b> 이야기<br>• 사진·영상이 <b>화면 가득</b><br>• 코드는 <b>핵심 3~5줄</b>만") + ex("색은 <b>2~3가지</b>만 쓰면 깔끔해요. 글자는 <b>멀리 앉은 친구도</b> 읽을 수 있게 크게!", "💡 요령")))
    s.append(sl("🆘 시간이 부족한 팀은?", aim("<b>⭐ 기본만 됐어도 괜찮아요.</b> 아래처럼 발표를 준비해요.") + checklist([
        "<b>⭐ 기본만이라도</b> 작동하게 해요 <small>그것만으로도 훌륭한 발표예요</small>",
        "못 한 것은 <b>“앞으로 하고 싶은 것”</b>으로 발표해요",
        "<b>막힌 부분과 풀려고 한 방법</b>을 PPT에 넣어요 <small>어려웠던 점도 좋은 발표 내용이에요</small>",
        "선생님께 <b>지금 도움</b>을 청해요",
    ])))
    s.append(sl("📦 정리하기 (5분)", aim("다음 주를 위해 <b>작품과 파일</b>을 정리해요.") + checklist([
        "<b>코드를 저장</b>해요 <small>파일 이름: 팀이름_프로젝트</small>",
        "작품은 <b>팀 상자</b>에 조심히 넣어요 <small>안 되는 부품은 따로 표시</small>",
        "진행 보드를 <b>업데이트</b>해요",
        "다음 주에 할 일을 <b>세 줄</b> 적어요",
        "사진과 영상을 <b>팀 폴더</b>에 모아요",
    ])))
    s.append(sl("📣 다음 주 예고: 발표하는 날!", """  <div class="recap" style="gap:22px;margin-bottom:26px">
    <div class="recap-row"><span class="term plain" style="min-width:0">🎤</span><span class="def">팀마다 <b>발표 7분</b> + 질문 4분</span></div>
    <div class="recap-row"><span class="term plain" style="min-width:0">📝</span><span class="def">PPT는 <b>다음 주 수업 시간에 마무리</b>해요</span></div>
    <div class="recap-row"><span class="term plain" style="min-width:0">🎒</span><span class="def">작품과 선, 노트북, 영상 파일을 챙겨 와요</span></div>
  </div>
  <div class="callout">2주차 수고했어요! 다음 주에 <b>멋진 발표</b>를 기대할게요 👏</div>"""))
    s.append(ending("오늘도 수고했어요! 👏", "다음 주는 PPT를 완성하고 발표하는 날이에요"))
    s.append(teacher_list("강사용 메모 ① 2주차 지도 포인트", [
        "<b>질문이 와도 답을 바로 주지 마세요.</b> “무엇을 하려고 했어? 뭐가 됐어?”를 되물으면 대부분 스스로 찾아요. 3단계 질문 규칙을 계속 상기시켜 주세요.",
        "<b>역할 교대는 꼭 하세요.</b> 새 담당이 손을 쓰고 이전 담당은 말로만 돕게 하면, 잘하는 아이는 설명하는 법을, 어려워하는 아이는 직접 하는 법을 배워요.",
        "<b>스프린트 타이머</b>(슬라이드 안 ▶ 시작)를 활용해 주세요. 울리면 하던 일을 멈추고 점검하게 하면 시간 관리가 쉬워요.",
        "<b>고장 난 부품</b>은 빨리 발견해서 바꿔 주세요. 회로·코드가 맞는데 안 되면 부품을 의심하게 가르쳐 주세요.",
        "<b>⭐ 기본이 안 된 팀</b>은 목표를 줄여 주세요(‘시간이 부족한 팀은?’). 발표는 완성도보다 <b>과정</b>이 중요하다고 말해 주세요.",
        "<b>먼저 끝난 팀</b>은 도전 기능 → 꾸미기 → PPT 순서로 보내 주세요. 일찍 끝났다고 ⭐⭐를 건너뛰게 하지 마세요.",
        "<b>사진·영상</b>은 지금 꼭 확보해 주세요. 3주차에 작품이 안 켜지는 사고를 막아 줘요.",
        "<b>활동지 3쪽(진행 보드)</b>을 팀마다 나눠 주세요. 막힌 일과 해결 방법 칸은 3주차 발표 내용이 돼요.",
    ]))
    s.append(teacher_table("강사용 메모 ② 시간 운영 (계획 95분 → 90분 채우기)", [
        (10, "오프닝 · 계획 확인", "최종 목표, 로드맵, 기획서 다시 보기, 완성 기준·진행 보드"),
        (25, "만들기 ① (스프린트)", "타이머 25분, 돌아다니며 질문 받기"),
        (5, "중간 점검", "팀마다 세 줄"),
        (3, "역할 바꾸기", "새 담당이 손, 이전 담당은 말로만"),
        (25, "만들기 ② (스프린트)", "기본 → 도전 순서"),
        (7, "중간 공유", "되는 장면 1분 + 칭찬"),
        (15, "마무리 라운드", "기본 완성 · 사진/영상 · 먼저 끝난 팀은 PPT"),
        (5, "정리 · 예고", "저장 · 팀 상자 · 다음 주 할 일"),
    ], [
        "<b>빨리 끝나면:</b> ⭐⭐ 도전 기능 → ⭐⭐⭐ 꾸미기 → 발표 PPT 순서로 보내요. 이미 PPT가 끝난 팀은 시연 영상을 더 찍거나 대본을 써 보게 해요.",
        "<b>늦어지면:</b> 중간 공유를 1분씩만 하고, 체크리스트 슬라이드는 필요한 팀에게만 보여 줘요. 마무리 라운드에서 PPT는 3주차로 넘겨요.",
    ]))
    s += teacher_guide("강사용 메모 ③ 슬라이드별 의도 · 멘트", [
        ("오늘의 최종 목표", "오늘 끝날 때 <b>어떤 상태</b>여야 하는지 보여 줌", "“오늘은 ⭐ 기본이 돌아가는 작품과 영상이 목표예요.”"),
        ("오늘의 순서", "<b>시간 구조</b>(스프린트 2번)를 미리 알림", "“25분 만들고 5분 점검, 두 번 해요. 타이머가 울리면 멈춰요.”"),
        ("우리 기획서를 다시 봐요", "<b>지난주 계획</b>으로 돌아가 오늘 목표를 정함", "“종이를 꺼내서 오늘 끝낼 것 한 줄만 정해 보세요.”"),
        ("완성은 3단계", "<b>⭐부터</b> 만들게 해서 완성 경험 보장", "“⭐ 기본만 되면 작품이에요. 욕심내지 말고 ⭐부터!”"),
        ("진행 보드가 뭐예요?", "<b>팀 진행 상황 기록</b> — 막혔을 때 선생님이 파악하기 쉬움", "“일이 끝날 때마다 ☑ 하세요. 한눈에 어디까지 왔는지 보여요.”"),
        ("작게 만들고 자주 시험", "<b>한 번에 다 만들다 망하는</b> 것 방지", "“한 단계씩 시험해요. 안 되면 어디가 틀렸는지 바로 알아요.”"),
        ("스프린트가 뭐예요?", "<b>집중 시간 + 점검</b>의 리듬 설명", "“타이머 울리면 하던 걸 멈추고 점검해요.”"),
        ("막히면 3단계 / 질문은 이렇게", "<b>바로 선생님께 오지 않고</b> 스스로 해결하는 습관", "“‘안 돼요’ 말고, 뭘 하려고 했고 어떻게 했고 어떻게 됐는지 말해 주세요.”"),
        ("체크리스트 ①② / 오류 / 시리얼", "<b>디버깅 도구</b>를 가르침 (회로→코드→숫자 확인)", "“코드를 의심하기 전에 회로부터 보세요. 시리얼로 숫자를 보면 힌트가 돼요.”"),
        ("만들기 ① / ② 타이머", "<b>역할별로 지금 할 일</b>을 보여 줘서 멍하니 있는 아이를 없앰", "“내 역할 칸을 보고 지금 할 일을 시작하세요.”"),
        ("중간 점검 / 중간 공유", "<b>진행 상황을 말로</b> 정리하고 서로 칭찬", "“세 줄로 말해요. 다른 팀은 칭찬 한 가지!”"),
        ("역할 바꾸기", "<b>모두가 코드·회로 경험</b>, 잘하는 아이가 말로 설명", "“새 담당이 손을 써요. 이전 담당은 말로만!”"),
        ("사진·영상 / PPT 시작·꾸미기", "<b>3주차 비상용 확보</b>, PPT 구조·나쁜 예·좋은 예", "“영상이 있으면 작품이 안 켜져도 걱정 없어요. PPT는 사진이 주인공!”"),
        ("시간이 부족한 팀은?", "<b>못 끝낸 팀의 부담</b>을 줄이고 발표로 연결", "“기본만 되어도 괜찮아요. 막힌 과정도 좋은 발표예요.”"),
    ], 5)
    return s


def deck3():
    s = []
    s.append(cover("CODE MODE PROJECT · 3주차", "발표하는 날! 🎤", "PPT를 완성하고, 연습하고, 멋지게 발표해요"))
    s.append(sl("🎯 오늘 뭘 해요?", aim("오늘은 <b>마지막 주</b>예요. 3주 동안 만든 작품을 친구들 앞에서 <b>보여 주고 설명</b>해요.") + """
  <div class="roadmap" style="margin-bottom:0">
    <div class="rm-step"><div class="wk">1부 · 준비</div><div class="tt">PPT 완성<br>+ 연습</div><div class="ds">작품 점검 → PPT 마무리 → 대본 → 리허설</div></div>
    <div class="rm-arrow">→</div>
    <div class="rm-step now"><div class="wk">2부 · 발표</div><div class="tt">팀 발표<br>+ 질문</div><div class="ds">팀마다 발표 7분 + 질문·칭찬 4분</div></div>
    <div class="rm-arrow">→</div>
    <div class="rm-step"><div class="wk">3부 · 마무리</div><div class="tt">체험 · 시상<br>+ 돌아보기</div><div class="ds">서로 작품 해 보기 → 칭찬 상 → 3주 돌아보기</div></div>
  </div>"""))
    s.append(sl("🗺️ 3주 중 마지막이에요", roadmap(2) + """
  <div class="callout" style="margin-top:30px">드디어 <b>3주차!</b> 우리가 3주 동안 만든 것을 <b>자랑하는 날</b>이에요.</div>"""))
    s.append(sl("오늘의 순서", agenda([
        ("작품 점검 · PPT 마무리", "작품이 잘 켜지는지 확인하고 PPT를 완성해요"),
        ("대본 · 리허설", "누가 어디를 말할지 정하고 2번 연습해요"),
        ("발표 · 질문", "팀마다 발표 7분, 질문·칭찬 4분"),
        ("작품 체험 · 시상 · 돌아보기", "서로 작품을 해 보고 3주를 돌아봐요"),
    ])))
    s.append(sl("✅ 오늘의 목표 4가지", aim("수업이 끝날 때 <b>이 네 가지</b>를 모두 ☑ 하면 성공이에요.") + checklist([
        "작품이 <b>켜자마자 바로 작동</b>해요",
        "발표 PPT를 <b>완성</b>했어요",
        "<b>모든 팀원</b>이 발표에서 한 번 이상 말해요",
        "발표를 <b>2번</b> 연습했어요",
    ])))
    s.append(sl("🔧 작품 최종 점검 (10분)", aim("<b>회로 담당</b>이 중심이 되어, 발표 중에 작품이 안 켜지는 사고를 <b>미리 막아요.</b>") + checklist([
        "전원을 <b>껐다 켜도</b> 작동하나요? <small>세 번 시험해요</small>",
        "선이 <b>흔들려도 빠지지 않나요?</b> <small>선을 정리하고 테이프로 고정해요</small>",
        "발표 중 <b>어떻게 보여 줄지</b> 정했나요? <small>예) 손으로 가리기, 버튼 누르기</small>",
        "<b>비상 준비:</b> 작동 영상과 코드 파일이 있나요?",
        "팀 이름이 보이게 <b>이름표</b>를 붙였나요?",
    ])))
    s.append(sl("📝 PPT 마무리 체크리스트 (20분)", aim("<b>자료 담당</b>이 중심이 되어, 아래 7장이 모두 있는지 확인해요. 빠진 장은 팀이 같이 만들어요.") + wtable(["장", "꼭 들어갈 것", "✔"], [
        ["① 표지", "프로젝트 이름 · 팀 이름 · 팀원", "☐"],
        ["② 무엇을 만들었나요?", "한 문장 설명 + 완성 사진", "☐"],
        ["③ 어떻게 작동해요?", "입력 → 생각 → 출력 그림", "☐"],
        ["④ 회로", "회로 사진 + 쓴 부품", "☐"],
        ["⑤ 코드", "핵심 줄 3~5개 (전체 코드 ✕)", "☐"],
        ["⑥ 어려웠던 점", "문제 + 해결 방법", "☐"],
        ["⑦ 시연 · 배운 점", "영상 또는 직접 보여 주기", "☐"],
    ], "sm")))
    s.append(sl("✨ 이렇게 하면 PPT가 멋져져요", aim("<b>같은 내용</b>이라도 이렇게 바꾸면 훨씬 잘 보여요. 우리 PPT를 이렇게 고쳐 봐요.") + cmp(
        "이런 슬라이드는 읽기 힘들어요", "• 글자가 <b>빽빽</b> (5줄 넘게)<br>• 사진이 <b>작아요</b><br>• 코드 <b>전체</b>를 붙였어요<br>• 색이 <b>너무 많아요</b>",
        "이렇게 고쳐요", "• 글자는 <b>짧은 말</b> 2~3줄<br>• 사진·영상이 <b>화면 가득</b><br>• 코드는 <b>핵심 3~5줄</b>만<br>• 색은 <b>2~3가지</b>만")))
    s.append(sl("🎤 발표 대본이 뭐예요?", aim("<b>“누가 어디를 말할지”와 “각자 한 문장”</b>을 미리 정해 두는 거예요. 아래는 스마트 야간등 팀의 예시예요.") + wtable(["장", "말할 사람", "이렇게 말해요 (예시)"], [
        ["① 표지 · ② 소개", "민수", "“저희는 번쩍팀이고, <b>스마트 야간등</b>을 만들었어요.”"],
        ["③ 어떻게 작동해요?", "지수", "“<b>조도센서</b>가 어두운 걸 알면 <b>LED가 켜져요</b>.”"],
        ["④ 회로 · ⑤ 코드", "철수", "“회로는 이렇게 연결했고, <b>if문</b>으로 어두우면 켜요.”"],
        ["⑥ 어려웠던 점", "영희", "“센서 값이 안 변했는데 <b>선 위치</b>를 고쳐서 해결했어요.”"],
        ["⑦ 시연 · 배운 점", "모두 함께", "“(손으로 가리며) 보세요! 배운 점은 <b>작게 시작하기</b>예요.”"],
    ], "sm")))
    s.append(sl("📋 우리 팀 발표 대본 쓰기 (5분)", aim("활동지 4쪽 <b>발표 대본표</b>에 <b>말할 사람</b>과 <b>한 문장</b>을 써요. 모두 한 번 이상 말해요!") + wtable(["장", "말할 사람", "한 문장으로"], [
        ["① 표지 · ② 소개", "", ""], ["③ 어떻게 작동해요?", "", ""], ["④ 회로 · ⑤ 코드", "", ""], ["⑥ 어려웠던 점", "", ""], ["⑦ 시연 · 배운 점", "", ""]], "sm")
        + done("5줄 모두 <b>사람과 문장</b>이 적혔어요. 말하기 어려워하는 친구는 <b>짧은 문장</b>으로 맡아요.")))
    s.append(sl("🗣️ 발표 잘하는 5가지 방법", aim("발표 전에 <b>이 5가지만</b> 기억해요.") + stepcards([
        ("큰 목소리", "맨 뒤 친구에게 <b>들리게</b> 말해요"),
        ("천천히", "숨을 쉬고 <b>천천히</b> 말해요"),
        ("친구들 보기", "화면만 읽지 말고 <b>친구들을 봐요</b>"),
        ("시연 전에 말하기", "“지금 <b>손으로 가려 볼게요!</b>”"),
        ("틀려도 괜찮아요", "당황하지 말고 <b>웃으면서</b> 이어 가요"),
    ], 5)))
    s.append(sl("🔁 리허설 (15분)", aim("발표를 <b>실제처럼 2번</b> 연습해요. 팀 자리에서 해요.") + stepcards([
        ("1번째 연습", "처음부터 끝까지 <b>천천히</b>"),
        ("시간 재기", "<b>7분 안</b>에 끝나는지 재요"),
        ("고치기", "막힌 곳·너무 긴 곳을 <b>줄여요</b>"),
        ("2번째 연습", "<b>고친 대로</b> 다시 해요"),
    ]) + ex("역할을 나눠 보세요 → <b>발표자</b>(말하기) · <b>시간 재는 사람</b>(타이머) · <b>들어주는 사람</b>(“좋았던 점 하나”를 말해 주기)", "💡 연습 요령")))
    s.append(sl("☕ 잠깐 쉬어요 (5분)", """  <div style="margin:10px 0 26px">""" + timer(5 * 60) + """</div>
  <div class="callout">물 마시고, 작품이 <b>켜지는지</b> 마지막으로 확인해요. 시작하면 바로 발표예요!</div>"""))
    s.append(sl("📜 발표와 듣는 규칙", aim("발표 전에 <b>규칙</b>을 약속해요. 발표 7분 + 질문·칭찬 4분이에요.") + """
  <div class="pair">
    <div class="tcol"><h3>🎤 <span>발표하는 팀</span></h3><ul>
      <li>팀 이름으로 <b>인사</b>하며 시작해요</li><li>발표는 <b>7분</b>이에요</li><li>시연은 <b>꼭 한 번</b> 보여 줘요</li><li>끝나면 “감사합니다!”</li></ul></div>
    <div class="tcol"><h3>👂 <span>듣는 팀</span></h3><ul>
      <li><b>조용히</b> 끝까지 들어요</li><li>질문은 <b>손을 들고</b> 해요</li><li>비웃거나 비교하지 않아요</li><li>끝나면 <b>박수!</b> 👏</li></ul></div>
  </div>"""))
    s.append(sl("🗒️ 피드백 카드 쓰는 법", aim("발표를 들으며 <b>카드 한 장</b>을 써서 그 팀에게 전해 줘요. (활동지 5쪽, 오려서 써요)") + """
  <div class="grid3" style="margin-bottom:20px">
    <div class="card"><div class="role" style="font-size:36px">👍 잘한 점 (1개)</div><div class="desc" style="font-size:28px">구체적으로 써요<br>예) “<b>영상이 멋졌어요</b>”</div></div>
    <div class="card"><div class="role" style="font-size:36px">❓ 궁금한 점 (1개)</div><div class="desc" style="font-size:28px">궁금한 것을 써요<br>예) “<b>다른 센서도</b> 쓸 수 있어요?”</div></div>
    <div class="card"><div class="role" style="font-size:36px">⭐ 별 주기</div><div class="desc" style="font-size:28px">가장 <b>인상 깊은 부분</b>을 적어요<br>예) “시연 장면”</div></div>
  </div>
  """ + done("카드에는 <b>좋은 말만</b> 써요. 팀끼리 <b>비교하지 않아요!</b>")))
    s.append(sl("🎤 첫 번째 팀 발표!", """  <div style="margin:0 0 22px">""" + timer(7 * 60) + """</div>
  <div class="flow" style="margin-bottom:24px;gap:14px">
    <div class="flow-box" style="font-size:30px;padding:22px 8px">인사</div><div class="flow-arrow" style="font-size:36px">→</div>
    <div class="flow-box" style="font-size:30px;padding:22px 8px">소개</div><div class="flow-arrow" style="font-size:36px">→</div>
    <div class="flow-box" style="font-size:30px;padding:22px 8px">작동 원리</div><div class="flow-arrow" style="font-size:36px">→</div>
    <div class="flow-box" style="font-size:30px;padding:22px 8px">회로 · 코드</div><div class="flow-arrow" style="font-size:36px">→</div>
    <div class="flow-box" style="font-size:30px;padding:22px 8px">어려웠던 점</div><div class="flow-arrow" style="font-size:36px">→</div>
    <div class="flow-box hl" style="font-size:30px;padding:22px 8px">시연!</div><div class="flow-arrow" style="font-size:36px">→</div>
    <div class="flow-box" style="font-size:30px;padding:22px 8px">배운 점</div>
  </div>
  <div class="callout">발표 시간 <b>7분</b>. 팀 이름으로 인사하면서 시작해요!</div>"""))
    s.append(sl("💬 질문 & 칭찬 시간", """  <div style="margin:10px 0 26px">""" + timer(4 * 60) + """</div>
  <div class="callout"><b>👍 잘한 점</b> 한 가지와 <b>❓ 궁금한 점</b> 한 가지를 말해요. 손을 들어요!<br>그리고 <b>피드백 카드</b>를 그 팀에게 전해 줘요.</div>"""))
    s.append(sl("🎤 두 번째 팀 발표!", """  <div style="margin:0 0 22px">""" + timer(7 * 60) + """</div>
  <div class="flow" style="margin-bottom:24px;gap:14px">
    <div class="flow-box" style="font-size:30px;padding:22px 8px">인사</div><div class="flow-arrow" style="font-size:36px">→</div>
    <div class="flow-box" style="font-size:30px;padding:22px 8px">소개</div><div class="flow-arrow" style="font-size:36px">→</div>
    <div class="flow-box" style="font-size:30px;padding:22px 8px">작동 원리</div><div class="flow-arrow" style="font-size:36px">→</div>
    <div class="flow-box" style="font-size:30px;padding:22px 8px">회로 · 코드</div><div class="flow-arrow" style="font-size:36px">→</div>
    <div class="flow-box" style="font-size:30px;padding:22px 8px">어려웠던 점</div><div class="flow-arrow" style="font-size:36px">→</div>
    <div class="flow-box hl" style="font-size:30px;padding:22px 8px">시연!</div><div class="flow-arrow" style="font-size:36px">→</div>
    <div class="flow-box" style="font-size:30px;padding:22px 8px">배운 점</div>
  </div>
  <div class="callout">발표 시간 <b>7분</b>. 팀 이름으로 인사하면서 시작해요!</div>"""))
    s.append(sl("💬 질문 & 칭찬 시간", """  <div style="margin:10px 0 26px">""" + timer(4 * 60) + """</div>
  <div class="callout"><b>👍 잘한 점</b> 한 가지와 <b>❓ 궁금한 점</b> 한 가지를 말해요. 손을 들어요!<br>그리고 <b>피드백 카드</b>를 그 팀에게 전해 줘요.</div>"""))
    s.append(sl("🖐️ 작품 체험 시간 (10분)", aim("발표에서 못 해 본 것을 <b>직접 눌러 보고 가려 보며</b> 다른 팀 작품을 체험해요.") + stepcards([
        ("다른 팀에 가기", "다른 팀 책상으로 <b>직접 가 봐요</b>"),
        ("직접 해 보기", "눌러 보고, 가려 보고, <b>체험</b>해요"),
        ("질문 1개", "<b>궁금한 것 하나</b>를 물어봐요"),
        ("칭찬 카드", "<b>칭찬 카드</b> 한 장을 써서 줘요"),
    ])))
    s.append(sl("🏆 칭찬 시상식", aim("<b>모든 사람이 한 가지 상</b>을 받아요. 서로의 좋은 점을 찾아서 말해 줘요.") + """
  <div class="grid3" style="margin-bottom:6px">
    <div class="card"><div class="role" style="font-size:38px">💡 아이디어상</div><div class="desc" style="font-size:26px">새롭고 재미있는 생각</div></div>
    <div class="card"><div class="role" style="font-size:38px">💪 끈기상</div><div class="desc" style="font-size:26px">막혀도 끝까지 해냈어요</div></div>
    <div class="card"><div class="role" style="font-size:38px">🤝 협동상</div><div class="desc" style="font-size:26px">서로 돕는 모습이 멋졌어요</div></div>
    <div class="card"><div class="role" style="font-size:38px">🎤 발표상</div><div class="desc" style="font-size:26px">큰 목소리, 또렷한 설명</div></div>
    <div class="card"><div class="role" style="font-size:38px">🎨 꾸미기상</div><div class="desc" style="font-size:26px">작품이 멋지게 완성됐어요</div></div>
    <div class="card"><div class="role" style="font-size:38px">🌱 성장상</div><div class="desc" style="font-size:26px">3주 동안 가장 많이 늘었어요</div></div>
  </div>"""))
    s.append(sl("🔍 3주를 돌아봐요", aim("활동지 6쪽에 <b>네 가지</b>를 한 줄씩 써요. (5분)") + """
  <div class="pair">
    <div class="tcol"><h3>👍 <span>잘한 점</span></h3><p style="font-size:28px;color:#6B7280">예) 팀이 끝까지 같이 했어요</p></div>
    <div class="tcol"><h3>😓 <span>어려웠던 점</span></h3><p style="font-size:28px;color:#6B7280">예) 센서 값이 안 변했어요</p></div>
    <div class="tcol"><h3>📚 <span>새로 배운 것</span></h3><p style="font-size:28px;color:#6B7280">예) 작게 시작하면 돼요</p></div>
    <div class="tcol"><h3>🚀 <span>다음에 해 보고 싶은 것</span></h3><p style="font-size:28px;color:#6B7280">예) LCD로 만들어 보고 싶어요</p></div>
  </div>"""))
    s.append(sl("🌱 나의 성장", aim("<b>3주 전의 나</b>와 <b>지금의 나</b>를 비교해서 한 문장씩 써요.") + """
  <div class="recap" style="gap:22px;margin-bottom:22px">
    <div class="recap-row"><span class="term plain" style="min-width:0">처음엔</span><span class="def">“__________________ 못 했는데”</span></div>
    <div class="recap-row"><span class="term plain" style="min-width:0">이제는</span><span class="def">“__________________ 할 수 있어요!”</span></div>
  </div>
  """ + ex("처음엔 “<b>코드를 혼자 못 썼는데</b>”, 이제는 “<b>if문으로 센서를 쓸 수 있어요!</b>”", "✍️ 예")))
    s.append(ending("3주 동안 수고했어요! 👏", "우리가 만든 작품이 정말 자랑스러워요"))
    s.append(teacher_list("강사용 메모 ① 3주차 지도 포인트", [
        "<b>발표 시간은 고정이에요.</b> 팀당 발표 7분 + 질문 4분이라 두 팀이면 약 22분이에요. 나머지 시간(PPT·대본·리허설)이 늘고 줄어드는 구간이에요.",
        "<b>PPT가 이미 끝난 팀</b>은 리허설과 시연 연습으로 보내 주세요. 작품이 안 켜지는 상황을 대비해 영상으로 발표하는 연습도 한 번 시켜 보세요.",
        "<b>모든 팀원이 말하게 해 주세요.</b> 어려워하는 아이는 한 문장짜리 분량(예: 시연 설명)으로 시작해도 괜찮아요. 대본표를 꼭 확인해 주세요.",
        "<b>자주 못 나온 팀원</b>이 있으면 그 아이가 맡을 수 있는 분량을 미리 정해 주세요. 못 나와도 팀 발표가 이어질 수 있게 대본을 짜 두면 좋아요.",
        "<b>피드백은 좋은 말만</b> 쓰게 해 주세요. “잘한 점 1 + 궁금한 점 1” 규칙으로 팀끼리 비교하지 않게 해 주세요.",
        "<b>시상은 모두 한 가지씩</b> 받게 해 주세요(성장상, 끈기상 등). 서로의 좋은 점을 찾는 게 목적이에요.",
        "<b>타이머</b>(슬라이드 안 ▶ 시작)로 7분·4분을 지키면 시간이 안 밀려요. 울리면 부드럽게 마무리하게 해 주세요.",
        "<b>시간이 남으면</b> 작품 체험을 늘리고, 소감을 한 줄씩 말하게 해 주세요. 사진·영상을 같이 보며 3주를 돌아보는 것도 좋아요.",
    ]))
    s.append(teacher_table("강사용 메모 ② 시간 운영 (계획 100분 → 90분 채우기)", [
        (5, "오프닝 · 목표", "오늘 뭘 해요? · 로드맵 · 오늘의 목표 체크"),
        (10, "작품 최종 점검", "전원 · 선 고정 · 비상 영상"),
        (20, "PPT 마무리", "체크리스트 · 늘어나고 줄어드는 구간"),
        (5, "대본 · 순서", "모두 한 번 이상 말하기"),
        (10, "리허설", "7분 재기 · 2번"),
        (5, "쉬는 시간", "작품 켜 보기"),
        (3, "발표 규칙 · 피드백 카드", "설명"),
        (22, "발표 2팀", "발표 7 + 질문 4, 두 번 (고정)"),
        (10, "작품 체험", "서로 해 보기 · 칭찬 카드"),
        (5, "시상식", "모두 한 가지 상"),
        (5, "돌아보기", "3주 소감"),
    ], [
        "<b>발표(22분)와 작품 체험·시상·돌아보기(20분)는 고정</b>이에요. PPT 마무리·대본·리허설(45분)이 늘고 줄어요. PPT가 일찍 끝나면 리허설을 늘리세요.",
        "<b>늦어지면:</b> 리허설을 1번만 하고 쉬는 시간을 줄여요. <b>빨리 끝나면:</b> 작품 체험을 늘리고 소감을 길게 나눠요.",
    ]))
    s += teacher_guide("강사용 메모 ③ 슬라이드별 의도 · 멘트", [
        ("오늘 뭘 해요? / 로드맵", "<b>오늘의 3부 구조</b>(준비·발표·마무리)를 한눈에", "“오늘은 준비하고, 발표하고, 서로 체험하고 돌아봐요.”"),
        ("오늘의 목표 4가지", "<b>성공 기준</b>을 구체적으로 제시", "“이 네 가지를 ☑ 하면 오늘 성공이에요.”"),
        ("작품 최종 점검", "<b>발표 중 작품이 안 켜지는 사고</b> 예방", "“껐다 켜도 되는지 세 번 해 보세요. 영상도 준비해 두세요.”"),
        ("PPT 마무리 체크리스트 / 멋져지는 법", "<b>PPT 7장 구조</b>와 읽기 쉬운 PPT 기준 (나쁜 예·좋은 예)", "“글자는 짧게, 사진은 크게, 코드는 핵심만!”"),
        ("발표 대본이 뭐예요? / 쓰기", "<b>대본 = 누가 어디를 말할지 + 한 문장</b>. 실제 예시 제공", "“이 예시처럼 한 문장씩만 정해요. 모두 한 번은 말해요.”"),
        ("발표 잘하는 5가지 / 리허설", "<b>발표 기술</b>과 <b>연습 방법</b>(발표자·시간 재기·들어주기)", "“팀 안에서 두 번 연습해요. 7분 안에 끝나는지 재 보세요.”"),
        ("발표와 듣는 규칙 / 피드백 카드", "<b>듣는 태도</b>와 <b>좋은 말만 쓰는 피드백</b>", "“비교하지 않아요. 잘한 점 하나, 궁금한 점 하나만 써요.”"),
        ("발표 · 질문 타이머", "<b>시간 지키기</b>(7분+4분)", "“▶ 누르면 시작해요. 알림이 울리면 마무리해요.”"),
        ("작품 체험 / 시상 / 돌아보기 / 성장", "<b>서로 인정하고 스스로 성장을 확인</b>하며 마무리", "“모두 한 가지 상을 받아요. 3주 전과 지금을 비교해 보세요.”"),
    ], 5)
    return s


def emit(slides, OUT, TITLE, ZIPNAME):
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

    JS = JS.replace("arduino-codemode4-presentation.zip", ZIPNAME)
    html = f"""<!DOCTYPE html>
    <html lang="ko">
    <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=1920">
    <title>{TITLE}</title>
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
<script>{TIMER_JS}</script>
    </body>
    </html>
    """

    with open(OUT, "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", OUT, len(html), "bytes,", TOTAL, "slides")



DECKS = [
    (deck1, "20261024 아두이노수업(프로젝트 1주차 주제와 계획).html", "코드모드 프로젝트 1주차 · 주제와 계획", "arduino-project-week1-presentation.zip"),
    (deck2, "20261031 아두이노수업(프로젝트 2주차 제작).html", "코드모드 프로젝트 2주차 · 제대로 만들기", "arduino-project-week2-presentation.zip"),
    (deck3, "20261107 아두이노수업(프로젝트 3주차 발표).html", "코드모드 프로젝트 3주차 · PPT 완성과 발표", "arduino-project-week3-presentation.zip"),
]
for _fn, _name, _title, _zip in DECKS:
    emit(_fn(), os.path.join(OUT_DIR, _name), _title, _zip)
