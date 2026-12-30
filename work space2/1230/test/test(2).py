# 시행일정계산①
# 시행일기준일 남은날날짜로계산해두면언제까지무엇을준비할지가숫자로나온다
# LAWCALENDAR.PY 앞부분
import os
import pandas as pd
import plotly.express as px
cal = pd.read_csv("data/law_calendar.csv", encoding="utf-8-sig", parse_dates=["시행일"])
TODAY = pd.Timestamp("2026-12-30")                         # 기준일 (수업 날짜로 바꿔 쓴다)
cal["남은 날"] = (cal["시행일"] - TODAY).dt.days           # 시행일- 기준일 = 남은 날 (음수면 이미 시행)
cal["상태"] = ["시행 중" if d <= 0 else "시행 예정" for d in cal["남은 날"]]
print(cal[["제도", "시행일", "남은 날", "상태"]].to_string(index=False))

# 시행일정계산②
# 이미시행된것은빼고남은제도만막대로그린다가장짧은막대가가장급하다
# LAWCALENDAR.PY 뒷부분
coming = cal[cal["상태"] == "시행 예정"]
print("다음 시행:", coming.iloc[0]["제도"], coming.iloc[0]["남은 날"], "일 남음")
fig = px.bar(coming, x="제도", y="남은 날", text="남은 날",
title=f"시행 예정 {len(coming)}건- 첫 번째는 {coming.iloc[0]['남은 날']}일 뒤 위험성평가 과태료")
fig.update_layout(xaxis_title="", yaxis_title="남은 날 (일)", width=900, height=450)
os.makedirs("out", exist_ok=True)
fig.write_html("out/law_calendar.html")
print("막대 높이:", [int(v) for v in fig.data[0].y])