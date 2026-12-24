# 슬라이드 9. 실습 - 목록과 건수를 탭으로 나누기 (학생용)
#
# ■ 문제  이벤트 기록을 읽기 쉬운 표로 다듬고, 목록·구역별·유형별 세 탭이 있는 화면을 만든다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - gr.Blocks, gr.Tab, gr.Dataframe(interactive=False)
#   - sort_values, strftime, fillna, copy
#   - es.load_events, es.count_by
#
# ■ 할 일
#   ① 이벤트ID, 시각, 구역, 유형, 작업자번호만 골라 최근 순서로 정렬
#   ② 시각은 분까지만, 빈 작업자번호는 '확인 안 됨'으로 표시
#   ③ 구역별 건수와 유형별 건수 표에 비율(%) 열 추가
#   ④ 탭 세 개에 표를 하나씩 놓기
#   ⑤ 원본 표는 바뀌지 않았는지, 두 건수 표의 합계가 117인지 출력
#
# ■ 출력 예
#   맨 위: ['E0120', '2026-11-13 21:28', 'B구역', '위험구역 침범', '확인 안 됨']
#   확인 안 됨: 46 건 / 원본 빈칸: 46 건
#      구역  건수  비율(%)
#     A구역  52   44.4
#     B구역  31   26.5
#     C구역  18   15.4
#     출입구  12   10.3
#   구역 미상   4    3.4
#   합계: 117 117
#   * Running on local URL:  http://127.0.0.1:7860
#   * To create a public link, set `share=True` in `launch()`.
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

# import gradio as gr
# import pandas as pd
# import event_stats as es                               # 주어진 집계 함수 파일

# # 주어진 데이터 (작업장 이벤트 기록 117건)
# events = es.load_events("data/events.csv")

# # ① 보여 줄 열만 고르고, 최근 기록이 위로 오게 정렬한다
# view = events[["이벤트ID", "시각", "구역", "유형", "작업자번호"]].copy()  # copy로 원본과 다른 표를 만들어, 화면용으로 다듬어도 원본 events가 바뀌지 않게 한다
# view = view.sort_values("시각", ascending=False)  # sort_values로 시각이 늦은 기록이 먼저 오게 해서, 최근 이벤트부터 읽게 한다

# # ② 시각은 분까지만 보이고, 빈 작업자번호는 '확인 안 됨'으로 표시한다
# view["시각"] = view["시각"].dt.strftime("%Y-%m-%d %H:%M")  # strftime으로 초를 빼고 분까지만 남겨, 출력 예처럼 2026-11-13 21:28로 보이게 한다
# view["작업자번호"] = view["작업자번호"].fillna("확인 안 됨")  # fillna는 빈칸만 바꾸므로, 누구인지 모르는 기록에 '확인 안 됨'을 넣어 빈칸이 보이지 않게 한다

# # ③ 구역별·유형별 건수 표에 전체 대비 비율(%) 열을 붙인다
# zone_table = es.count_by(events, "구역")  # es.count_by로 구역마다 몇 건인지 세고, 많은 순서로 정렬된 표를 받는다
# zone_table["비율(%)"] = (zone_table["건수"] / zone_table["건수"].sum() * 100).round(1)  # 구역 건수를 전체 합으로 나누고 100을 곱한 뒤, 소수 첫째 자리까지 비율을 만든다
# kind_table = es.count_by(events, "유형")  # es.count_by로 유형마다 몇 건인지 세고, 많은 순서로 정렬된 표를 받는다
# kind_table["비율(%)"] = (kind_table["건수"] / kind_table["건수"].sum() * 100).round(1)  # 유형 건수도 같은 방법으로 전체에서 차지하는 비율(%)을 붙인다

# # ⑤ 원본이 그대로인지, 두 건수 표의 합계가 117인지 확인한다
# print("맨 위:", view.iloc[0].tolist())  # 정렬한 목록의 첫 줄을 리스트로 보여, 출력 예의 맨 위 기록과 같은지 확인한다
# print("확인 안 됨:", (view["작업자번호"] == "확인 안 됨").sum(), "건 / 원본 빈칸:", events["작업자번호"].isna().sum(), "건")  # 화면용 표의 '확인 안 됨' 수와 원본 빈칸 수를 나란히 찍어, 원본은 그대로인지 본다
# print(zone_table.to_string(index=False))  # 구역별 건수와 비율(%) 표를 행 번호 없이 출력해, 출력 예와 같은 모양으로 확인한다
# print("합계:", zone_table["건수"].sum(), kind_table["건수"].sum())  # 구역별 합과 유형별 합을 함께 찍어, 둘 다 117인지 한 줄로 확인한다

# # ④ 목록·구역별·유형별 탭 세 개에 표를 하나씩 놓는다
# with gr.Blocks(title="이벤트 현황") as demo:  # gr.Blocks로 탭과 표를 한 화면에 담을 틀을 만든다
#     gr.Markdown("# 작업장 이벤트 현황")  # 화면 맨 위에 제목을 적어, 무엇을 보는 화면인지 바로 알게 한다
#     with gr.Tab("목록"):  # 첫 번째 탭을 만들어, 다듬은 이벤트 목록을 이 칸에 넣는다
#         gr.Dataframe(view, interactive=False)  # interactive=False로 목록 표를 보여 주기만 하고, 화면에서 값을 고치지 못하게 한다
#     with gr.Tab("구역별"):  # 두 번째 탭을 만들어, 구역별 건수 표를 이 칸에 넣는다
#         gr.Dataframe(zone_table, interactive=False)  # 구역별 건수와 비율(%) 표를 보여 주기만 하게 둔다
#     with gr.Tab("유형별"):  # 세 번째 탭을 만들어, 유형별 건수 표를 이 칸에 넣는다
#         gr.Dataframe(kind_table, interactive=False)  # 유형별 건수와 비율(%) 표를 보여 주기만 하게 둔다

# demo.launch()  # 확인 출력이 끝난 뒤 화면을 켜서, 세 탭의 표를 브라우저에서 볼 수 있게 한다

print("===========================================")
# 교수님 정답코드

import gradio as gr
import pandas as pd
import event_stats as es                               # 주어진 집계 함수 파일
# 주어진 데이터 (작업장 이벤트 기록 117건)
events = es.load_events("data/events.csv")
def make_view(df):                                     # 보여 줄 모양으로 다듬기
    view = df[["이벤트ID", "시각", "구역", "유형", "작업자번호"]].copy()
    view = view.sort_values("시각", ascending=False)   # 최근 것이 위로
    view["시각"] = view["시각"].dt.strftime("%Y-%m-%d %H:%M")
    view["작업자번호"] = view["작업자번호"].fillna("확인 안 됨")
    return view
def with_rate(df, column):                             # 건수와 비율
    table = es.count_by(df, column)
    table["비율(%)"] = (table["건수"] / len(df) * 100).round(1)
    return table
view, by_zone, by_kind = make_view(events), with_rate(events, "구역"), with_rate(events, "유형")
with gr.Blocks(title="이벤트 현황") as demo:
    gr.Markdown(f"# 작업장 이벤트 현황 ({len(events)}건)")
    with gr.Tab("목록"):
        gr.Dataframe(view, interactive=False, max_height=420)
    with gr.Tab("구역별"):
        gr.Dataframe(by_zone, interactive=False)
    with gr.Tab("유형별"):
        gr.Dataframe(by_kind, interactive=False)
print("맨 위:", view.iloc[0].tolist())
print("확인 안 됨:", (view["작업자번호"] == "확인 안 됨").sum(), "건 / 원본 빈칸:", events["작업자번호"].isna().sum(), "건")
print(by_zone.to_string(index=False))
print("합계:", by_zone["건수"].sum(), by_kind["건수"].sum())
demo.launch()