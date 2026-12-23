# 슬라이드 9. 실습 - 구역 안내 HTML 만들기 (학생용)
#
# ■ 문제  구역 설정 파일을 읽어 제목, 사진, 구역 표가 있는 HTML 파일을 만들고 브라우저로 확인한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - json.load, 딕셔너리 items, for문
#   - f-문자열, 문자열 더하기, 파일 쓰기
#   - h1, img, table, tr, th, td
#
# ■ 할 일
#   ① zone_config.json에서 구역 이름과 좌표(x1, y1, x2, y2) 읽기
#   ② 제목과 작업장 사진이 들어간 HTML 글자 만들기
#   ③ 구역마다 표 한 줄(이름, 왼쪽 위, 오른쪽 아래, 크기) 추가
#   ④ zone_page.html로 저장하고 여는 태그와 닫는 태그의 수 비교
#   ⑤ 파일을 브라우저로 열어 사진과 표가 보이는지 확인
#
# ■ 출력 예
#   위험구역 (180, 130) (310, 225) 130x95
#   통로 (0, 103) (170, 205) 170x102
#   h1 여는 태그 1 / 닫는 태그 1
#   tr 여는 태그 3 / 닫는 태그 3
#   td 여는 태그 8 / 닫는 태그 8
#   사진: 1 개 / 저장: zone_page.html
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import json

# 주어진 데이터 (구역 설정 파일)
with open("data/zone_config.json", encoding="utf-8") as f:
    config = json.load(f)

# 여기에 코드를 작성하세요
html = "<h1 style='color:#111;background:#fff'>구역 안내</h1><img src='data/cctv_day.png' alt='작업장 사진'><table border='1' style='color:#111;background:#fff'><tr><th>이름</th><th>왼쪽 위</th><th>오른쪽 아래</th><th>크기</th></tr>"  # ② h1 제목, img 사진, table 표와 제목 줄을 만들고, 흰 배경과 검은 글자로 제목과 표가 잘 보이게 한다
for name, box in config["zones"].items():  # ① items()로 구역 이름과 [x1, y1, x2, y2]를 한 쌍씩 꺼내, 구역이 끝날 때까지 같은 일을 반복한다
    x1, y1, x2, y2 = box  # ① 좌표 네 개를 왼쪽 위(x1, y1)와 오른쪽 아래(x2, y2)로 나눠, 표에 넣을 숫자를 바로 쓴다
    w, h = x2 - x1, y2 - y1  # ③ 가로는 오른쪽 x에서 왼쪽 x를, 세로는 아래 y에서 위 y를 빼서 구역 크기를 구한다
    print(f"{name} ({x1}, {y1}) ({x2}, {y2}) {w}x{h}")  # ③ f-문자열로 이름, 왼쪽 위, 오른쪽 아래, 크기를 출력 예와 같은 한 줄로 보여 준다
    html = html + f"<tr><td>{name}</td><td>({x1}, {y1})</td><td>({x2}, {y2})</td><td>{w}x{h}</td></tr>"  # ③ 문자열 더하기로 구역마다 tr 한 줄과 td 네 칸을 표에 이어 붙인다
html = html + "</table>"  # ③ 모든 구역 줄을 넣은 뒤 table을 닫아 표를 끝낸다
with open("zone_page.html", "w", encoding="utf-8-sig") as f:  # ④ 만든 HTML 글자를 zone_page.html로 저장한다. utf-8-sig는 파일 앞에 한글 표시를 남겨 브라우저가 한글을 바르게 읽게 한다
    f.write(html)  # ④ write로 이어 붙인 HTML 글자를 파일에 그대로 쓴다
with open("zone_page.html", encoding="utf-8") as f:  # ④ 저장한 파일을 다시 열어, 파일에 실제로 들어간 태그를 확인한다
    page = f.read()  # ④ read로 파일 전체를 글자로 읽어, 여는 태그와 닫는 태그를 셀 수 있게 한다
print("h1 여는 태그", page.count("<h1"), "/ 닫는 태그", page.count("</h1>"))  # ④ count로 h1 여는 태그와 닫는 태그 개수를 세어 출력 예처럼 비교한다
print("tr 여는 태그", page.count("<tr"), "/ 닫는 태그", page.count("</tr>"))  # ④ tr은 제목 줄 1개와 구역 2개라서 여는 태그와 닫는 태그가 각각 3개여야 한다
print("td 여는 태그", page.count("<td"), "/ 닫는 태그", page.count("</td>"))  # ④ td는 구역 2줄 × 4칸이라서 여는 태그와 닫는 태그가 각각 8개여야 한다
print("사진:", page.count("<img"), "개 / 저장: zone_page.html")  # ④ img 태그 개수로 사진이 1개인지 확인하고, 저장한 파일 이름을 출력 예처럼 보여 준다
# ⑤ 브라우저에서 zone_page.html을 열어 제목, 사진, 표가 보이는지 확인한다
