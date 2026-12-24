# 종료일의기록이빠지지않게하기
# 날짜만적으면그날0시라는뜻이다-종료일에하루를더하고그보다작은것을고른다

import pandas as pd
import event_stats as es
events = es.load_events("data/events.csv")
start, end = pd.Timestamp("2026-11-02"), pd.Timestamp("2026-11-06")
print("종료일의 실제 값:", end)                  # 그날 0시
wrong = events[(events["시각"] >= start) & (events["시각"] <= end)]
right = events[(events["시각"] >= start) & (events["시각"] < end + pd.Timedelta(days=1))]
print("<= 종료일:", len(wrong), "건, 마지막", wrong["시각"].max())
print("< 종료일 + 하루:", len(right), "건, 마지막", right["시각"].max())
print("빠진 기록:", len(right) - len(wrong), "건")