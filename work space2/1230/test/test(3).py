# 영상요청판정①
# 규칙을위에서부터차례로본다목적밖이용은다른조건보다먼저거절한다
# VIDEOREQUEST.PY 앞부분
import os
import pandas as pd
import plotly.graph_objects as go
def decide(r):                                             # 요청 한 건 → (판정, 조건)
    if "근태" in r["목적"]: return "거절", "설치 목적(안전) 밖 이용"
    if r["본인 영상"] == "Y": return "허용", "10일 이내, 다른 사람은 가림"     # 찍힌 본인의 열람
    if r["법적 근거"] == "Y": return "허용", "필요한 시간·카메라만, 제공 기록"  # 영장·조사 권한
    if r["동의"] == "Y" or r["비식별"] == "Y": return "조건부", "동의 범위 또는 가린 영상만"
    return "보류", "개인정보 보호책임자 검토"                 # 위 어디에도 해당하지 않으면

reqs = pd.read_csv("data/video_requests.csv", encoding="utf-8-sig")
results = [decide(reqs.loc[i]) for i in range(len(reqs))]  # 줄마다 decide 실행
reqs["판정"], reqs["조건"] = [x[0] for x in results], [x[1] for x in results]
print(reqs[["요청ID", "요청자", "목적", "판정", "조건"]].to_string(index=False))

# 영상요청판정②
# 판정마다색을정해줄전체를칠한다색만보고바로줄것과물어볼것을나눈다
# VIDEOREQUEST.PY 뒷부분
color = {"허용": "#E7F5EC", "조건부": "#FFF4E5", "보류": "#F1F3F5", "거절": "#FFD6D6"}
cols = ["요청ID", "요청자", "목적", "판정", "조건"]
fig = go.Figure(go.Table(columnwidth=[70, 150, 170, 70, 230], header=dict(values=cols, fill_color="#33395C",
    font=dict(color="white")), cells=dict(values=[reqs[c] for c in cols], align="left", height=30,
    fill_color=[[color[j] for j in reqs["판정"]]] * len(cols))))
fig.update_layout(title="영상 요청 검토- 누가, 무엇에 쓰려는지가 판정을 바꾼다", width=1000, height=470)
os.makedirs("out", exist_ok=True)
fig.write_html("out/video_request.html")