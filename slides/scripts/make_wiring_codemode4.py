"""조도센서 + 피에조 부저 회로를 틴커캐드 스타일로 그린다 (브레드보드 위, Arduino 아래).
연결: 5V -(빨강)- + 줄 ... CDS(5열~8열) ... A0(노랑, 8열) ... 저항 10k(8열~12열) ... - 줄(검정)
      부저 + 다리(22열) <- 8번 핀(초록), 부저 - 다리(25열) -> - 줄(검정)
"""
import sys
P = 34                       # 구멍 간격(px)
W, H = 1250, 1200
CX = lambda i: 130 + (i - 1) * P           # 브레드보드 열 i의 x
ROW = dict(j=158, i=192, h=226, g=260, f=294, e=362, d=396, c=430, b=464, a=498)
R_TOP_P, R_TOP_M = 80, 114                 # 위쪽 전원 줄(+, -)
R_BOT_M, R_BOT_P = 542, 576                # 아래쪽 전원 줄(-, +) : 아래 줄 중 위쪽(-)이 Arduino 쪽이 아님, a행에 가까운 쪽
BX, BY, BW, BH = 60, 40, 1126, 576         # 브레드보드 몸통

BOARD_X, BOARD_Y, BOARD_W, BOARD_H = 96, 726, 28 * P, 432
HDR_TOP, HDR_BOT = 748, 1086               # 위(전원·아날로그)·아래(디지털) 헤더 핀 y
bx = lambda k: BOARD_X + k * P            # 보드 기준 k번째 핀 x

o = []
a = o.append
a(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Pretendard, \'Apple SD Gothic Neo\', \'Malgun Gothic\', sans-serif">')
a('''<defs>
<linearGradient id="bb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f4f1e8"/><stop offset="1" stop-color="#e4dfd0"/></linearGradient>
<linearGradient id="pcb" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2a8fb8"/><stop offset="1" stop-color="#1b6f94"/></linearGradient>
<linearGradient id="metal" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e6e8ea"/><stop offset="1" stop-color="#a9aeb3"/></linearGradient>
<radialGradient id="piezo" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#4a4a4a"/><stop offset="1" stop-color="#0e0e0e"/></radialGradient>
<filter id="sh" x="-5%" y="-5%" width="110%" height="115%"><feDropShadow dx="0" dy="4" stdDeviation="5" flood-color="#000" flood-opacity=".25"/></filter>
<filter id="sh2"><feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000" flood-opacity=".35"/></filter>
</defs>''')
a(f'<rect width="{W}" height="{H}" fill="#ffffff"/>')

# ---------- 브레드보드 ----------
a(f'<rect x="{BX}" y="{BY}" width="{BW}" height="{BH}" rx="14" fill="url(#bb)" stroke="#bdb6a2" stroke-width="3" filter="url(#sh)"/>')
# 가운데 홈
gy = (ROW['f'] + ROW['e']) / 2
a(f'<rect x="{BX+50}" y="{gy-9}" width="{BW-100}" height="18" rx="4" fill="#cfc9b6"/>')
def hole(x, y, c="#4a4a4a"):
    a(f'<rect x="{x-5}" y="{y-5}" width="10" height="10" rx="2" fill="{c}"/>')
for i in range(1, 31):
    for r in 'jihgfedcba':
        hole(CX(i), ROW[r])
    for y in (R_TOP_P, R_TOP_M, R_BOT_M, R_BOT_P):
        hole(CX(i), y)
# 전원 줄 색 선과 기호
def rail_line(y, color, label, ysign):
    a(f'<line x1="{CX(1)-20}" y1="{y}" x2="{CX(30)+20}" y2="{y}" stroke="{color}" stroke-width="3" opacity=".0"/>')
a(f'<line x1="{CX(1)-24}" y1="{R_TOP_P-20}" x2="{CX(30)+24}" y2="{R_TOP_P-20}" stroke="#d9232d" stroke-width="4" stroke-linecap="round"/>')
a(f'<line x1="{CX(1)-24}" y1="{R_TOP_M+14}" x2="{CX(30)+24}" y2="{R_TOP_M+14}" stroke="#2d63d8" stroke-width="4" stroke-linecap="round"/>')
a(f'<line x1="{CX(1)-24}" y1="{R_BOT_M-15}" x2="{CX(30)+24}" y2="{R_BOT_M-15}" stroke="#2d63d8" stroke-width="4" stroke-linecap="round"/>')
a(f'<line x1="{CX(1)-24}" y1="{R_BOT_P+20}" x2="{CX(30)+24}" y2="{R_BOT_P+20}" stroke="#d9232d" stroke-width="4" stroke-linecap="round"/>')
for y, s, c in ((R_TOP_P, '+', '#d9232d'), (R_TOP_M, '−', '#2d63d8'), (R_BOT_M, '−', '#2d63d8'), (R_BOT_P, '+', '#d9232d')):
    a(f'<text x="{BX+34}" y="{y+9}" font-size="26" font-weight="800" fill="{c}" text-anchor="middle">{s}</text>')
    a(f'<text x="{BX+BW-34}" y="{y+9}" font-size="26" font-weight="800" fill="{c}" text-anchor="middle">{s}</text>')
# 열 번호(위쪽·아래쪽) / 행 글자
for i in range(1, 31):
    a(f'<text x="{CX(i)}" y="{ROW["j"]-12}" font-size="14" fill="#8a8470" text-anchor="middle">{i}</text>')
for r in 'jihgfedcba':
    a(f'<text x="{BX+34}" y="{ROW[r]+6}" font-size="17" font-weight="700" fill="#8a8470" text-anchor="middle">{r}</text>')
    a(f'<text x="{BX+BW-34}" y="{ROW[r]+6}" font-size="17" font-weight="700" fill="#8a8470" text-anchor="middle">{r}</text>')

# ---------- Arduino UNO (180° 돌려서 전원·아날로그 헤더가 위, 디지털 헤더가 아래) ----------
a(f'<g filter="url(#sh)">')
a(f'<rect x="{BOARD_X}" y="{BOARD_Y}" width="{BOARD_W}" height="{BOARD_H}" rx="16" fill="url(#pcb)" stroke="#14546f" stroke-width="3"/>')
a('</g>')
# USB-B(오른쪽 아래), DC 잭(오른쪽 위)
ux = BOARD_X + BOARD_W
a(f'<rect x="{ux-70}" y="{BOARD_Y+215}" width="115" height="100" rx="6" fill="url(#metal)" stroke="#808589" stroke-width="3"/>')
a(f'<rect x="{ux-48}" y="{BOARD_Y+236}" width="75" height="58" rx="3" fill="#6f747a"/>')
a(f'<rect x="{ux-70}" y="{BOARD_Y+70}" width="95" height="90" rx="6" fill="#262626" stroke="#111" stroke-width="3"/>')
a(f'<circle cx="{ux-30}" cy="{BOARD_Y+115}" r="18" fill="#0e0e0e" stroke="#444" stroke-width="3"/>')
# ATmega 칩, 로고, 장식
a(f'<rect x="{BOARD_X+70}" y="{BOARD_Y+150}" width="210" height="64" rx="5" fill="#1b1b1b" stroke="#000"/>')
for k in range(14):
    a(f'<rect x="{BOARD_X+78+k*14}" y="{BOARD_Y+144}" width="8" height="8" fill="#b8bcc0"/><rect x="{BOARD_X+78+k*14}" y="{BOARD_Y+212}" width="8" height="8" fill="#b8bcc0"/>')
a(f'<text x="{BOARD_X+175}" y="{BOARD_Y+188}" font-size="15" fill="#9aa0a6" text-anchor="middle" font-weight="700">ATMEGA328P</text>')
a(f'<text x="{BOARD_X+330}" y="{BOARD_Y+205}" font-size="46" font-weight="900" fill="#ffffff" opacity=".92" letter-spacing="3">ARDUINO</text>')
a(f'<text x="{BOARD_X+332}" y="{BOARD_Y+245}" font-size="26" font-weight="700" fill="#dff3fb" opacity=".9" letter-spacing="6">UNO</text>')
for (mx, my) in ((BOARD_X+26, BOARD_Y+26), (BOARD_X+26, BOARD_Y+BOARD_H-26), (BOARD_X+BOARD_W-60, BOARD_Y+BOARD_H-26)):
    a(f'<circle cx="{mx}" cy="{my}" r="12" fill="#ffffff" stroke="#14546f" stroke-width="4"/>')
a(f'<circle cx="{BOARD_X+120}" cy="{BOARD_Y+310}" r="9" fill="#7ff08a"/><text x="{BOARD_X+140}" y="{BOARD_Y+316}" font-size="15" font-weight="700" fill="#e6f6ff">ON</text>')

# --- 보드 부품 디테일 (전압 레귤레이터, 콘덴서, 리셋 버튼, 보조 칩, 수정 발진자, 표시 LED) ---
def smd(x, y, w, h, c="#1b1b1b"):
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="{c}" stroke="#000" stroke-width="1"/>')
rx0 = BOARD_X + BOARD_W
smd(rx0-190, BOARD_Y+110, 44, 30)
a(f'<circle cx="{rx0-210}" cy="{BOARD_Y+190}" r="16" fill="url(#metal)" stroke="#6b7075" stroke-width="2"/>')
a(f'<circle cx="{rx0-170}" cy="{BOARD_Y+190}" r="16" fill="url(#metal)" stroke="#6b7075" stroke-width="2"/>')
smd(rx0-125, BOARD_Y+250, 38, 38)
a(f'<rect x="{rx0-190}" y="{BOARD_Y+232}" width="46" height="46" rx="5" fill="#d8dadc" stroke="#7d8286" stroke-width="2"/><circle cx="{rx0-167}" cy="{BOARD_Y+255}" r="14" fill="#c0392b" stroke="#7b241c" stroke-width="2"/>')
a(f'<text x="{rx0-167}" y="{BOARD_Y+298}" font-size="13" font-weight="700" fill="#e6f6ff" text-anchor="middle">RESET</text>')
a(f'<rect x="{BOARD_X+330}" y="{BOARD_Y+112}" width="64" height="26" rx="13" fill="url(#metal)" stroke="#6b7075" stroke-width="2"/>')
for k, (lab, col) in enumerate((("L", "#ffb347"), ("TX", "#7ff08a"), ("RX", "#7ff08a"))):
    lx = BOARD_X + 250 + k * 62
    a(f'<rect x="{lx-9}" y="{BOARD_Y+262}" width="18" height="10" rx="2" fill="{col}"/><text x="{lx}" y="{BOARD_Y+292}" font-size="13" font-weight="700" fill="#e6f6ff" text-anchor="middle">{lab}</text>')

def header(y, items, above):
    """items: [(x, label, used)] ; 핀 검정 띠 + 핀 + 이름"""
    xs = [x for x, _, _ in items]
    a(f'<rect x="{min(xs)-17}" y="{y-14}" width="{max(xs)-min(xs)+34}" height="28" rx="3" fill="#1c1c1c"/>')
    for x, lab, used in items:
        a(f'<rect x="{x-6}" y="{y-6}" width="12" height="12" rx="2" fill="#d9c27a" stroke="#8a7a3a"/>')
        ly = y + (-26 if above else 38)
        fs, wt, col = (15, 800, '#ffe66d') if used else (13, 600, '#e6f6ff')
        a(f'<text x="{x}" y="{ly}" font-size="{fs}" font-weight="{wt}" fill="{col}" text-anchor="middle">{lab}</text>')

# 위쪽 헤더: A5..A0 | VIN GND GND 5V 3V3 RESET IOREF (NC)
top = [(bx(3), 'A5', 0), (bx(4), 'A4', 0), (bx(5), 'A3', 0), (bx(6), 'A2', 0), (bx(7), 'A1', 0), (bx(8), 'A0', 1)]
header(HDR_TOP, top, False)
pw = [(bx(11), 'VIN', 0), (bx(12), 'GND', 0), (bx(13), 'GND', 1), (bx(14), '5V', 1), (bx(15), '3.3V', 0), (bx(16), 'RST', 0), (bx(17), 'IOREF', 0)]
header(HDR_TOP, pw, False)
a(f'<text x="{bx(5.5)}" y="{HDR_TOP+66}" font-size="16" font-weight="800" fill="#bfe7f7" text-anchor="middle" letter-spacing="2">ANALOG IN</text>')
a(f'<text x="{bx(14)}" y="{HDR_TOP+66}" font-size="16" font-weight="800" fill="#bfe7f7" text-anchor="middle" letter-spacing="2">POWER</text>')
# 아래쪽 헤더: 0..7 | 8..13 GND AREF
dg = [(bx(8 + n), ('~' if n in (3, 5, 6) else '') + str(n), 0) for n in range(8)]
dg += [(bx(17 + k), ('~' if n in (9, 10, 11) else '') + str(n), 1 if n == 8 else 0) for k, n in enumerate(range(8, 14))]
dg += [(bx(23), 'GND', 0), (bx(24), 'AREF', 0)]
header(HDR_BOT, dg, False)
a(f'<text x="{bx(12)}" y="{HDR_BOT-30}" font-size="16" font-weight="800" fill="#bfe7f7" text-anchor="middle" letter-spacing="2">DIGITAL (PWM~)</text>')

# ---------- 부품 ----------
def leg(x1, y1, x2, y2):
    a(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#9aa0a6" stroke-width="5" stroke-linecap="round"/>')
# 저항 10kΩ: 8열 ~ 12열, d행
ry = ROW['d']; x1, x2 = CX(8), CX(12); mid = (x1 + x2) / 2
leg(x1, ry, x2, ry)
a(f'<rect x="{mid-46}" y="{ry-15}" width="92" height="30" rx="14" fill="#e3c48f" stroke="#a98a55" stroke-width="2" filter="url(#sh2)"/>')
for dx, col in ((-26, '#6b3a12'), (-10, '#111'), (6, '#ee7d1a'), (28, '#d4af37')):
    a(f'<rect x="{mid+dx-4}" y="{ry-15}" width="8" height="30" fill="{col}"/>')
# 조도센서(CDS): 5열, 8열 / c행
cy = ROW['c']; cxl, cxr = CX(5), CX(8); ccx = (cxl + cxr) / 2; ccy = cy - 62
leg(cxl, cy, cxl, ccy + 30); leg(cxr, cy, cxr, ccy + 30)
a(f'<circle cx="{ccx}" cy="{ccy}" r="50" fill="#e7d9a0" stroke="#a8955a" stroke-width="3" filter="url(#sh2)"/>')
a(f'<circle cx="{ccx}" cy="{ccy}" r="42" fill="#f2e7b8"/>')
zz = f'M{ccx-26},{ccy-24} H{ccx+26} V{ccy-12} H{ccx-26} V{ccy} H{ccx+26} V{ccy+12} H{ccx-26} V{ccy+24} H{ccx+26}'
a(f'<path d="{zz}" fill="none" stroke="#8a3b2a" stroke-width="5" stroke-linejoin="round"/>')
# 피에조 부저: + 22열, - 25열 / c행
bxl, bxr = CX(22), CX(25); bcx = (bxl + bxr) / 2; bcy = ROW['c'] - 70
leg(bxl, ROW['c'], bxl, bcy + 40); leg(bxr, ROW['c'], bxr, bcy + 40)
a(f'<circle cx="{bcx}" cy="{bcy}" r="60" fill="url(#piezo)" stroke="#000" stroke-width="3" filter="url(#sh2)"/>')
a(f'<circle cx="{bcx}" cy="{bcy}" r="44" fill="none" stroke="#5a5a5a" stroke-width="2"/>')
a(f'<circle cx="{bcx}" cy="{bcy}" r="8" fill="#1a1a1a" stroke="#6a6a6a" stroke-width="2"/>')
a(f'<text x="{bcx-36}" y="{bcy-20}" font-size="26" font-weight="900" fill="#e6e6e6" text-anchor="middle">+</text>')

# 부품 이름표
def tag(x, y, text):
    w = 18 * len(text) * 0.95 + 36
    a(f'<rect x="{x-w/2}" y="{y-20}" width="{w}" height="38" rx="19" fill="#ffffff" stroke="#9a9484" stroke-width="2"/>')
    a(f'<text x="{x}" y="{y+7}" font-size="21" font-weight="800" fill="#33302a" text-anchor="middle">{text}</text>')
tag(ccx - 30, ROW['g'] - 8, '조도센서')
tag(mid + 50, ROW['g'] - 8, '저항 10kΩ')
tag(bcx, ROW['g'] - 8, '피에조 부저')

# ---------- 선 ----------
def plug(x, y, c):
    a(f'<circle cx="{x}" cy="{y}" r="8" fill="{c}" stroke="#00000055" stroke-width="2"/>')
def wire(d, c, ends):
    a(f'<path d="{d}" fill="none" stroke="#00000040" stroke-width="12" stroke-linecap="round" stroke-linejoin="round"/>')
    a(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>')
    for (x, y) in ends: plug(x, y, c)
RED, BLK, YEL, GRN = '#e02b2b', '#222222', '#f2c230', '#2fae5c'
# 브레드보드 안 점퍼: 5열 a -> + 줄(아래), 12열 a -> - 줄, 25열 a -> - 줄
wire(f'M{CX(5)},{ROW["a"]} V{R_BOT_P}', RED, [(CX(5), ROW['a']), (CX(5), R_BOT_P)])
wire(f'M{CX(12)},{ROW["a"]} V{R_BOT_M}', BLK, [(CX(12), ROW['a']), (CX(12), R_BOT_M)])
wire(f'M{CX(25)},{ROW["a"]} V{R_BOT_M}', BLK, [(CX(25), ROW['a']), (CX(25), R_BOT_M)])
# Arduino -> 브레드보드
wire(f'M{bx(8)},{HDR_TOP} C{bx(8)-34},{HDR_TOP-90} {bx(8)-34},{ROW["a"]+90} {bx(8)},{ROW["a"]}', YEL, [(bx(8), HDR_TOP), (CX(8), ROW['a'])])           # A0 -> 8열
wire(f'M{bx(14)},{HDR_TOP} C{bx(14)+30},{HDR_TOP-70} {bx(14)+30},{R_BOT_P+70} {bx(14)},{R_BOT_P}', RED, [(bx(14), HDR_TOP), (CX(14), R_BOT_P)])           # 5V -> + 줄
wire(f'M{bx(13)},{HDR_TOP} C{bx(13)-30},{HDR_TOP-70} {bx(13)-30},{R_BOT_M+70} {bx(13)},{R_BOT_M}', BLK, [(bx(13), HDR_TOP), (CX(13), R_BOT_M)])           # GND -> - 줄
p8x = bx(17 + 0)
wire(f'M{p8x},{HDR_BOT} C{p8x},{HDR_BOT-260} {CX(22)},{ROW["a"]+360} {CX(22)},{ROW["a"]}', GRN, [(p8x, HDR_BOT), (CX(22), ROW['a'])])  # 8번 -> 22열
a('</svg>')
open(sys.argv[1], 'w', encoding='utf-8').write('\n'.join(o))
