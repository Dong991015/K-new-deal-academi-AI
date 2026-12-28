# 슬라이드 13. 실습 - 기간·구역·유형으로 검색하기 (학생용)
#
# ■ 문제  조건 네 개를 모두 적용해 목록을 보여 주고, 날짜가 잘못되면 이유를 알려 준다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - gr.DateTime(type='string'), gr.Dropdown, gr.Button
#   - pd.to_datetime(errors='coerce'), pd.isna
#   - es.filter_events, if문, 함수
#
# ■ 할 일
#   ① 자료의 첫날과 마지막 날을 날짜 칸의 처음 값으로 쓰기
#   ② 날짜가 비었거나 잘못되면 표를 비우고 안내 문구 반환
#   ③ 시작일이 종료일보다 늦어도 안내 문구 반환
#   ④ '전체'는 조건 없음으로 바꿔 기간·구역·유형으로 거르기
#   ⑤ 조회 버튼에 연결하고, 조건 다섯 가지로 시험
#
# ■ 출력 예
#   2026-11-02 / 2026-11-13 / 전체 / 전체 → 117건
#   2026-11-02 / 2026-11-06 / A구역 / 전체 → 33건
#   2026-11-07 / 2026-11-08 / 전체 / 전체 → 0건
#   2026-11-13 / 2026-11-02 / 전체 / 전체 → 시작일이 종료일보다 늦습니다
#   11월 2일 / 2026-11-06 / 전체 / 전체 → 날짜를 2026-11-02처럼 적어 주세요
#   * Running on local URL:  http://127.0.0.1:7860
#   * To create a public link, set `share=True` in `launch()`.
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import gradio as gr
import pandas as pd
import event_stats as es                               # 주어진 집계 함수 파일

# 주어진 데이터 (작업장 이벤트 기록 117건)
events = es.load_events("data/events.csv")
zones = ["전체"] + sorted(events["구역"].unique())
kinds = ["전체"] + sorted(events["유형"].unique())
tests = [("2026-11-02", "2026-11-13", "전체", "전체"), ("2026-11-02", "2026-11-06", "A구역", "전체"),
         ("2026-11-07", "2026-11-08", "전체", "전체"), ("2026-11-13", "2026-11-02", "전체", "전체"),
         ("11월 2일", "2026-11-06", "전체", "전체")]

# 여기에 코드를 작성하세요
first_day = f"{events['시각'].min():%Y-%m-%d}"          # ① 자료에서 가장 이른 시각의 날짜만 뽑아, 시작일 칸의 처음 값으로 쓴다
last_day = f"{events['시각'].max():%Y-%m-%d}"           # ① 자료에서 가장 늦은 시각의 날짜만 뽑아, 종료일 칸의 처음 값으로 쓴다
show_cols = ["이벤트ID", "시각", "구역", "유형"]        # 목록 표에 보여 줄 열 이름을 미리 정해, 결과와 빈 표가 같은 모양을 쓰게 한다

def make_empty():                                      # ②③ 날짜가 잘못됐을 때 보여 줄, 줄이 없는 표를 만든다
    return events.iloc[0:0][show_cols]                  # 원본에서 0줄만 잘라 열 이름만 남긴 빈 표를 돌려, 이전 검색 결과가 화면에 남지 않게 한다

def search_events(start, end, zone, kind):             # ②③④ 날짜를 확인하고, 기간·구역·유형으로 거른 목록과 안내를 돌려준다
    start_day = pd.to_datetime(start, errors="coerce")  # ② 시작일을 날짜로 바꾸고, 비었거나 잘못된 글자는 NaT(빈 날짜)로 만든다
    end_day = pd.to_datetime(end, errors="coerce")      # ② 종료일도 같은 방법으로 날짜로 바꿔, 두 칸을 같은 기준으로 검사한다
    if pd.isna(start_day) or pd.isna(end_day):          # ② pd.isna로 둘 중 하나라도 빈 날짜인지 보고, 날짜가 아니면 거르기를 멈춘다
        return "날짜를 2026-11-02처럼 적어 주세요", make_empty()  # ② 표를 비우고, 출력 예와 같은 날짜 안내 문구를 돌려준다
    if start_day > end_day:                             # ③ 시작일이 종료일보다 늦으면 기간이 뒤집힌 것이므로, 거르기 전에 막는다
        return "시작일이 종료일보다 늦습니다", make_empty()  # ③ 표를 비우고, 출력 예와 같은 순서 안내 문구를 돌려준다
    zone = None if zone == "전체" else zone            # ④ 구역이 '전체'이면 None으로 바꿔, filter_events가 구역 조건을 쓰지 않게 한다
    kind = None if kind == "전체" else kind            # ④ 유형이 '전체'이면 None으로 바꿔, filter_events가 유형 조건을 쓰지 않게 한다
    found = es.filter_events(events, start=start_day, end=end_day, zone=zone, kind=kind)  # ④ 기간·구역·유형 조건을 모두 넘겨, 맞는 기록만 고른다
    return f"{len(found)}건", found[show_cols]          # 고른 기록의 건수 안내와 목록 표를 함께 돌려, 화면의 두 칸을 채운다

for start, end, zone, kind in tests:                    # ⑤ 주어진 조건 다섯 가지를 하나씩 꺼내, 조회 결과가 출력 예와 같은지 본다
    message, table = search_events(start, end, zone, kind)  # ⑤ 그 조건으로 검색 함수를 불러, 안내 문구와 표를 받는다
    print(start, "/", end, "/", zone, "/", kind, "→", message)  # ⑤ 조건과 안내를 출력 예와 같은 한 줄로 찍어, 건수와 오류 문구를 확인한다

with gr.Blocks(title="이벤트 검색") as demo:            # 날짜·구역·유형 입력과 결과 표를 한 화면에 담을 틀을 만든다
    gr.Markdown("# 작업장 이벤트 검색")                  # 화면 맨 위에 제목을 적어, 무엇을 찾는 화면인지 바로 알게 한다
    with gr.Row():                                      # 시작일과 종료일 칸을 가로로 나란히 두어, 기간을 한눈에 고르게 한다
        start_in = gr.DateTime(first_day, include_time=False, type="string", label="시작일")  # ① gr.DateTime(type='string')으로 시작일을 글자로 받고, 자료의 첫날을 처음 값으로 둔다
        end_in = gr.DateTime(last_day, include_time=False, type="string", label="종료일")  # ① 종료일도 글자로 받고, 자료의 마지막 날을 처음 값으로 둔다
    with gr.Row():                                      # 구역과 유형 목록을 가로로 나란히 두어, 두 조건을 함께 고르게 한다
        zone_in = gr.Dropdown(zones, value="전체", label="구역")  # gr.Dropdown으로 구역 목록을 보여 주고, 처음에는 '전체'를 고른 상태로 둔다
        kind_in = gr.Dropdown(kinds, value="전체", label="유형")  # gr.Dropdown으로 유형 목록을 보여 주고, 처음에는 '전체'를 고른 상태로 둔다
    button = gr.Button("조회", variant="primary")       # ⑤ gr.Button으로 조회 버튼을 만들어, 네 조건을 고른 뒤 검색을 시작하게 한다
    message = gr.Textbox(label="조회 결과")              # 건수나 날짜 안내 문구를 보여 줄 칸을 만든다
    table = gr.Dataframe(interactive=False)             # 걸러진 목록을 보여 주기만 하고, 화면에서 값을 고치지 못하게 한다
    button.click(search_events, [start_in, end_in, zone_in, kind_in], [message, table])  # ⑤ 조회 버튼을 누르면 네 조건을 함수에 넣고, 안내와 표를 화면에 채운다

demo.launch()                                           # ⑤ 시험 출력이 끝난 뒤 화면을 켜서, 브라우저에서 기간·구역·유형으로 검색해 볼 수 있게 한다

print("===========================================")
# 교수님 정답코드

import gradio as gr
import pandas as pd
import event_stats as es                               # 주어진 집계 함수 파일
# 주어진 데이터 (작업장 이벤트 기록 117건)
events = es.load_events("data/events.csv")
zones = ["전체"] + sorted(events["구역"].unique())
kinds = ["전체"] + sorted(events["유형"].unique())
tests = [("2026-11-02", "2026-11-13", "전체", "전체"), ("2026-11-02", "2026-11-06", "A구역", "전체"),
         ("2026-11-07", "2026-11-08", "전체", "전체"), ("2026-11-13", "2026-11-02", "전체", "전체"),
         ("11월 2일", "2026-11-06", "전체", "전체")]
COLUMNS = ["이벤트ID", "시각", "구역", "유형"]
EMPTY = events.head(0)[COLUMNS]

def search(start, end, zone, kind):
    a = pd.to_datetime(start, errors="coerce")         # 날짜가 아니면 NaT
    b = pd.to_datetime(end, errors="coerce")
    if pd.isna(a) or pd.isna(b):
        return "날짜를 2026-11-02처럼 적어 주세요", EMPTY
    if a > b:
        return "시작일이 종료일보다 늦습니다", EMPTY
    part = es.filter_events(events, a, b, None if zone == "전체" else zone,
                            None if kind == "전체" else kind)
    return f"{len(part)}건", part[COLUMNS]

first, last = f"{events['시각'].min():%Y-%m-%d}", f"{events['시각'].max():%Y-%m-%d}"
with gr.Blocks(title="이벤트 검색") as demo:
    gr.Markdown("# 이벤트 검색")
    with gr.Row():                                     # 조건 네 개를 한 줄에
        start = gr.DateTime(first, include_time=False, type="string", label="시작일")
        end = gr.DateTime(last, include_time=False, type="string", label="종료일")
        zone = gr.Dropdown(zones, value="전체", label="구역")
        kind = gr.Dropdown(kinds, value="전체", label="유형")
    button = gr.Button("조회", variant="primary")
    message = gr.Textbox(label="조회 결과")
    table = gr.Dataframe(interactive=False, max_height=400)
    button.click(search, [start, end, zone, kind], [message, table])
for t in tests:
    print(" / ".join(t), "→", search(*t)[0])
demo.launch()