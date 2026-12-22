# 종합 실습 ③. 기간과 근무조로 조회하기  # 이번 실습 제목을 적어, 기간·구역·근무조로 기록을 찾는 파일임을 표시한다
# 목표: 기간, 구역, 근무조를 골라 기록을 조회하고, 조건에 맞는 기록이 없으면 사유를 보여 준다  # 문제의 목표를 적어, 조회 결과와 실패 사유를 모두 출력해야 함을 기억한다

import pandas as pd  # 표를 읽고 날짜·조건으로 행을 고르려고 pandas를 pd라는 짧은 이름으로 불러온다

df = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})  # 원본 이벤트 표를 읽고, 한글이 깨지지 않게 하며, 작업자번호 앞의 0이 사라지지 않게 글자로 읽는다
df["시각"] = pd.to_datetime(df["발생시각"], errors="coerce", format="mixed")  # 모양이 섞인 발생시각을 날짜·시간으로 바꾸고, 확인중·없는 날짜는 빈 시각으로 둔다
df["구역"] = df["구역"].str.replace(" ", "").str.upper()  # 구역의 빈칸을 지우고 소문자를 대문자로 바꿔, ' A구역'과 'a구역'을 'A구역'과 같게 맞춘다
df = df.dropna(subset=["시각"])  # 시각이 없는 행은 기간 조회를 할 수 없으므로, 조회용 표에서 뺀다
df = df.drop_duplicates(subset="이벤트ID", keep="first")  # 같은 이벤트ID가 다시 들어온 행은 처음 것만 남겨, 한 사건이 두 번 세지지 않게 한다
df["근무조"] = "야간조"  # 근무조 기본값을 야간조로 두어, 오전·오후가 아닌 나머지 시간이 자동으로 야간조가 되게 한다
hour = df["시각"].dt.hour  # dt.hour로 시각에서 시(0~23)만 꺼내, 몇 시인지 숫자로 비교할 수 있게 한다
df.loc[(hour >= 6) & (hour <= 13), "근무조"] = "오전조"  # loc로 6시부터 13시까지인 행만 오전조로 바꾼다
df.loc[(hour >= 14) & (hour <= 21), "근무조"] = "오후조"  # loc로 14시부터 21시까지인 행만 오후조로 바꾼다


def search(start, end, zone=None, shift=None):  # 시작일, 종료일, 구역, 근무조를 받아 조건에 맞는 기록을 돌려주는 함수를 만든다
    start_ts = pd.Timestamp(start)  # 글자로 받은 시작일을 날짜로 바꿔, 표의 시각과 비교할 수 있게 한다
    end_next = pd.Timestamp(end) + pd.Timedelta(days=1)  # 종료일 다음 날 0시를 만들어, 종료일 하루 전체(23:59까지)가 조회에 들어가게 한다
    cond = (df["시각"] >= start_ts) & (df["시각"] < end_next)  # 시작일 0시부터 종료일 다음 날 0시 전까지를 기간 조건으로 만든다
    if zone is not None:  # 구역을 주지 않으면 None이므로, 값이 있을 때만 구역 조건을 더한다
        cond = cond & (df["구역"] == zone)  # 기간 조건에 같은 구역만 남기는 조건을 &로 이어 붙인다
    if shift is not None:  # 근무조를 주지 않으면 None이므로, 값이 있을 때만 근무조 조건을 더한다
        cond = cond & (df["근무조"] == shift)  # 기간 조건에 같은 근무조만 남기는 조건을 &로 이어 붙인다
    found = df.loc[cond, ["이벤트ID", "시각", "구역", "유형"]]  # loc[조건, 열]로 조건에 맞는 행만 고르고, 보여 줄 네 열만 남긴다
    return found.sort_values("시각")  # 시각이 빠른 기록이 위로 오게 정렬한 뒤, 조회 결과를 돌려준다


queries = [("2026-11-05", "2026-11-05", "A구역", None),  # 하루·한 구역 조회를 시험하려고 첫 번째 조건을 넣는다
           ("2026-11-09", "2026-11-13", None, "야간조"),  # 여러 날·야간조 조회를 시험하려고 두 번째 조건을 넣는다
           ("2026-11-07", "2026-11-08", None, None),  # 기록이 없는 기간을 넣어, 0건일 때 사유가 나오는지 시험한다
           ("2026-11-10", "2026-11-09", "B구역", None)]  # 시작일이 종료일보다 늦은 경우를 넣어, 잘못된 기간 사유가 나오는지 시험한다

for start, end, zone, shift in queries:  # 주어진 조건 4가지를 하나씩 꺼내, 같은 조회를 반복해서 시험한다
    zone_text = "전체" if zone is None else zone  # 구역을 안 줬으면 화면에 '전체'라고 보여 주고, 줬으면 그 구역 이름을 보여 준다
    shift_text = "전체" if shift is None else shift  # 근무조를 안 줬으면 화면에 '전체'라고 보여 주고, 줬으면 그 근무조 이름을 보여 준다
    print(f"[{start} ~ {end}] 구역 {zone_text} / 근무조 {shift_text}")  # 이번 조회의 기간, 구역, 근무조를 출력 예와 같은 머리글로 보여 준다
    if pd.Timestamp(start) > pd.Timestamp(end):  # 시작일이 종료일보다 늦으면 기간 자체가 잘못된 것이므로, 조회하기 전에 걸러 낸다
        print("  사유: 시작일이 종료일보다 늦습니다")  # 잘못된 기간은 빈 결과 대신, 문제에서 정한 사유를 출력한다
        continue  # 잘못된 기간은 더 조회하지 않고, 다음 조건으로 넘어간다
    found = search(start, end, zone, shift)  # 올바른 기간이면 search 함수로 조건에 맞는 기록을 찾는다
    if len(found) == 0:  # 찾은 행이 0개이면 조건에 맞는 기록이 없다는 뜻이다
        print("  사유: 조건에 맞는 기록이 없습니다")  # 0건은 빈 표를 숨기지 않고, 문제에서 정한 사유를 출력한다
        continue  # 보여 줄 기록이 없으므로, 건수와 표를 출력하지 않고 다음 조건으로 넘어간다
    print("  건수:", len(found))  # 조건에 맞는 기록이 몇 건인지 출력 예처럼 보여 준다
    print(found.head(3).to_string(index=False))  # to_string(index=False)로 행 번호 없이 앞 3건만 가지런히 출력한다
