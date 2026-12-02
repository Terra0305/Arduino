#!/usr/bin/env python3
"""3주 프로젝트 인쇄용 활동지(A4, 6쪽) 생성기. 사용: python3 gen_worksheets_project.py <출력 파일 경로>"""
import sys

OUT = sys.argv[1]

CSS = """
@page{size:A4;margin:0}
*{box-sizing:border-box;margin:0;padding:0}
html,body{background:#d1d5db}
body{font-family:'Pretendard','Apple SD Gothic Neo','Malgun Gothic','NanumGothic',sans-serif;color:#111}
.page{width:210mm;height:297mm;margin:10mm auto;background:#fff;padding:14mm 15mm;position:relative;overflow:hidden;page-break-after:always;break-after:page}
@media print{html,body{background:#fff}.page{margin:0}}
.hd{display:flex;align-items:flex-end;justify-content:space-between;border-bottom:3px solid #3B82F6;padding-bottom:3mm;margin-bottom:6mm}
.hd h1{font-size:23pt;font-weight:800}
.hd .wk{font-size:12pt;font-weight:800;color:#3B82F6;letter-spacing:2px}
.team{display:flex;gap:8mm;font-size:11.5pt;margin-bottom:5mm}
.team span{flex:1;border-bottom:1.5px solid #9ca3af;padding-bottom:1mm;font-weight:700}
.team b{color:#6b7280;font-weight:700;margin-right:2mm}
table{width:100%;border-collapse:collapse;font-size:11.5pt}
th{background:#EFF6FF;color:#1D4ED8;font-weight:800;padding:2.6mm 3mm;border:1.5px solid #bfdbfe;text-align:left}
td{border:1.5px solid #d1d5db;padding:2.4mm 3mm;vertical-align:top}
td.k{font-weight:800;background:#f9fafb;white-space:nowrap;width:30mm}
td.h{height:12mm}
td.h2{height:22mm}
td.h3{height:30mm}
.sub{font-size:9.5pt;color:#6b7280;font-weight:500;display:block;margin-top:.8mm}
.box{border:1.5px solid #d1d5db;border-radius:3mm;padding:4mm 5mm;margin-bottom:5mm}
.box h3{font-size:12.5pt;font-weight:800;margin-bottom:2mm}
.box h3 span{color:#3B82F6}
.line{border-bottom:1.5px dashed #cbd5e1;height:9mm}
.chk{list-style:none;font-size:12pt;line-height:1.9}
.chk li::before{content:'☐  ';font-size:14pt;color:#3B82F6}
.stamp2{width:34mm;height:34mm;border:2px dashed #9ca3af;border-radius:50%;display:flex;align-items:center;justify-content:center;color:#9ca3af;font-size:10pt;text-align:center;font-weight:700;flex-shrink:0}
.stamp{position:absolute;right:15mm;bottom:14mm;width:34mm;height:34mm;border:2px dashed #9ca3af;border-radius:50%;display:flex;align-items:center;justify-content:center;color:#9ca3af;font-size:10pt;text-align:center;font-weight:700}
.ft{position:absolute;left:15mm;bottom:8mm;font-size:8.5pt;color:#9ca3af;letter-spacing:1px}
.cards{display:grid;grid-template-columns:1fr 1fr;gap:5mm}
.card{border:2px dashed #94a3b8;border-radius:4mm;padding:3.5mm 5mm;height:55mm}
.card h4{font-size:11pt;font-weight:800;margin-bottom:2mm}
.card p{font-size:10.5pt;color:#374151;margin-top:2mm}
.grid2{display:grid;grid-template-columns:1fr 1fr;gap:5mm}
.big{font-size:12pt;line-height:2.1}
"""

def page(wk, title, body, stamp=False):
    st = '<div class="stamp">선생님<br>확인 도장</div>' if stamp else ""
    return f'<div class="page"><div class="hd"><h1>{title}</h1><div class="wk">{wk}</div></div>{body}{st}<div class="ft">아두이노 코드모드 · 팀 프로젝트</div></div>'

def tr(k, cls="h", extra=""):
    return f'<tr><td class="k">{k}{extra}</td><td class="{cls}"></td></tr>'

p1 = page("1주차", "우리 팀 기획서", """
<div class="team"><span><b>팀 이름</b></span><span><b>팀 구호</b></span></div>
<div class="team"><span><b>팀 약속</b></span></div>
<table>
""" + tr("① 프로젝트 이름") + tr("② 한 문장 설명", "h2", '<span class="sub">“○○하면 ○○하는 ○○”</span>')
+ tr("③ 쓸 부품", "h", '<span class="sub">입력 1~2개 + 출력 1~3개</span>')
+ tr("⭐ 기본 목표", "h2", '<span class="sub">꼭 완성해요</span>') + tr("⭐⭐ 도전 목표", "h2", '<span class="sub">되면 추가해요</span>')
+ tr("⭐⭐⭐ 꾸미기", "h2", '<span class="sub">상자·스티커 등</span>') + """
</table>
<div class="box" style="margin-top:5mm"><h3>🧠 코드를 말로 써 보기 <span>(만약 ~라면 → ~한다)</span></h3><div class="line"></div><div class="line"></div><div class="line"></div></div>
""", True)

p2 = page("1주차", "역할표 · 선생님 확인", """
<table>
<tr><th style="width:36mm">역할</th><th style="width:34mm">이름</th><th>내가 맡아서 할 일</th></tr>
<tr><td class="k">💻 코드 담당</td><td class="h2"></td><td class="h2"></td></tr>
<tr><td class="k">🔌 회로 담당</td><td class="h2"></td><td class="h2"></td></tr>
<tr><td class="k">📝 자료 담당</td><td class="h2"></td><td class="h2"></td></tr>
<tr><td class="k">🎤 발표 담당</td><td class="h2"></td><td class="h2"></td></tr>
</table>
<div class="box" style="margin-top:7mm"><h3>🤝 역할 약속</h3>
<ul class="chk" style="line-height:1.8;font-size:11pt"><li>역할은 이야기로 정했어요 (가위바위보 ✕)</li><li>한 사람이 혼자 다 하지 않아요</li><li>2주차에 역할을 바꿔요</li><li>못 온 친구의 일은 팀이 나눠요</li></ul></div>
<div class="box"><h3>✅ 선생님 확인 체크리스트</h3>
<div style="display:flex;justify-content:space-between;align-items:center;gap:6mm"><ul class="chk"><li>프로젝트 이름과 한 문장 설명이 있어요</li><li>쓸 부품이 정해졌어요 (서보모터·초음파 센서 ✕)</li><li>⭐ 기본 목표가 있어요</li><li>역할을 모두 정했어요</li><li>부품 시험을 했어요</li><li>회로 스케치를 시작했어요</li></ul><div class="stamp2">선생님<br>확인 도장</div></div></div>
""")

p3 = page("2주차", "진행 보드", """
<div class="team"><span><b>팀 이름</b></span><span><b>날짜</b></span></div>
<table>
<tr><th>해야 할 일</th><th style="width:30mm">담당</th><th style="width:42mm">상태</th></tr>
<tr><td class="h">회로 연결하기</td><td></td><td>☐ 하는 중 &nbsp; ☐ 끝</td></tr>
<tr><td class="h">부품 하나씩 시험하기</td><td></td><td>☐ 하는 중 &nbsp; ☐ 끝</td></tr>
<tr><td class="h">⭐ 기본 코드</td><td></td><td>☐ 하는 중 &nbsp; ☐ 끝</td></tr>
<tr><td class="h">⭐⭐ 도전 기능</td><td></td><td>☐ 하는 중 &nbsp; ☐ 끝</td></tr>
<tr><td class="h">⭐⭐⭐ 꾸미기 · 사진/영상</td><td></td><td>☐ 하는 중 &nbsp; ☐ 끝</td></tr>
</table>
<div class="grid2" style="margin-top:5mm">
<div class="box"><h3>✅ 중간 점검 ① <span>(5분)</span></h3><p style="font-size:10pt;color:#6b7280">어디까지? / 막힌 것? / 다음 25분은?</p><div class="line" style="height:8mm"></div><div class="line" style="height:8mm"></div></div>
<div class="box"><h3>✅ 중간 점검 ② <span>(5분)</span></h3><p style="font-size:10pt;color:#6b7280">어디까지? / 막힌 것? / 다음 25분은?</p><div class="line" style="height:8mm"></div><div class="line" style="height:8mm"></div></div>
</div>
<div class="box"><h3>🙋 막혔던 일과 해결 방법 <span>(발표 때 써요!)</span></h3>
<table style="font-size:10.5pt"><tr><th>막혔던 일</th><th>어떻게 해결했나요?</th></tr><tr><td class="h"></td><td></td></tr><tr><td class="h"></td><td></td></tr><tr><td class="h"></td><td></td></tr></table></div>
<div class="box"><h3>📌 다음 주에 할 일</h3><div class="line" style="height:8mm"></div><div class="line" style="height:8mm"></div></div>
""")

p4 = page("3주차", "발표 대본 · 준비 체크", """
<div class="team"><span><b>팀 이름</b></span><span><b>프로젝트 이름</b></span></div>
<table>
<tr><th style="width:44mm">슬라이드</th><th style="width:32mm">말할 사람</th><th>한 문장으로</th></tr>
<tr><td class="k">① 표지 · ② 소개</td><td class="h2"></td><td class="h2"></td></tr>
<tr><td class="k">③ 어떻게 작동해요?</td><td class="h2"></td><td class="h2"></td></tr>
<tr><td class="k">④ 회로 · ⑤ 코드</td><td class="h2"></td><td class="h2"></td></tr>
<tr><td class="k">⑥ 어려웠던 점</td><td class="h2"></td><td class="h2"></td></tr>
<tr><td class="k">⑦ 시연 · 배운 점</td><td class="h2"></td><td class="h2"></td></tr>
</table>
<div class="box" style="margin-top:6mm"><h3>🔧 발표 전 체크</h3>
<ul class="chk"><li>전원을 껐다 켜도 작품이 작동해요 (3번 시험)</li><li>선이 흔들려도 빠지지 않게 정리했어요</li><li>작동 영상과 코드 파일이 있어요 (비상용)</li><li>모든 팀원이 한 번 이상 말해요</li><li>7분 안에 끝나는지 재 봤어요 (연습 2번)</li></ul></div>
""")

card = """<div class="card"><h4>🎤 발표 팀: ______________________</h4><p>👍 잘한 점 (1개)</p><div class="line" style="height:8mm"></div><p>❓ 궁금한 점 (1개)</p><div class="line" style="height:8mm"></div><p>⭐ 별을 주고 싶은 부분: __________</p></div>"""
p5 = page("3주차", "피드백 카드 (오려서 전해 줘요)", '<div class="cards">' + card * 8 + "</div>")

p6 = page("3주차", "3주를 돌아봐요", """
<div class="team"><span><b>이름</b></span><span><b>팀 이름</b></span></div>
<div class="grid2">
<div class="box" style="height:48mm"><h3>👍 <span>잘한 점</span></h3><div class="line"></div><div class="line"></div></div>
<div class="box" style="height:48mm"><h3>😓 <span>어려웠던 점</span></h3><div class="line"></div><div class="line"></div></div>
<div class="box" style="height:48mm"><h3>📚 <span>새로 배운 것</span></h3><div class="line"></div><div class="line"></div></div>
<div class="box" style="height:48mm"><h3>🚀 <span>다음에 해 보고 싶은 것</span></h3><div class="line"></div><div class="line"></div></div>
</div>
<div class="box"><h3>🌱 나의 성장</h3><p class="big">처음엔 “_______________________________ ” 못 했는데,</p><p class="big">이제는 “_______________________________ ” 할 수 있어요!</p></div>
<div class="box"><h3>🏆 우리 팀에게 주고 싶은 상</h3><div class="line"></div></div>
""")

html = f"""<!DOCTYPE html><html lang="ko"><head><meta charset="utf-8"><title>코드모드 프로젝트 활동지 (인쇄용)</title><style>{CSS}</style></head><body>{p1}{p2}{p3}{p4}{p5}{p6}</body></html>"""
open(OUT, "w", encoding="utf-8").write(html)
print("wrote", OUT, len(html), "bytes, 6쪽")
