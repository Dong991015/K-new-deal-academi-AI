# 종합 실습 ④. 처리 순서가 결과를 바꾼다  # 같은 정리 작업을 순서만 바꿔 실행하고, 최종 행 수가 달라지는 이유를 확인하는 파일이다
import pandas as pd  # 표를 읽고 표기·중복·시각을 정리하려고 pandas를 pd라는 짧은 이름으로 불러온다

raw = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})  # 주어진 원본 표를 읽고, 한글이 깨지지 않게 하며, 작업자번호 앞의 0이 사라지지 않게 글자로 읽는다


def unify(df):  # 구역·유형 표기를 같은 모양으로 맞추는 함수를 만들어, 같은 값이 다르게 보이지 않게 한다
    out = df.copy()  # 원본을 바로 고치지 않도록 사본을 만들어, 순서 A와 순서 B가 서로 영향을 주지 않게 한다
    out["구역"] = out["구역"].str.replace(" ", "").str.upper()  # 빈칸을 지우고 소문자를 대문자로 바꿔, 'A구역 '과 'a구역'을 'A구역'과 같게 맞춘다
    out["유형"] = out["유형"].str.replace("안전모미착용", "안전모 미착용")  # 띄어쓰기가 빠진 유형을 올바른 표기로 바꿔, 같은 사건이 다른 유형처럼 보이지 않게 한다
    return out  # 표기만 맞춘 표를 돌려주어, 다음 정리 단계가 같은 값끼리 비교할 수 있게 한다


def dedup(df):  # 모든 칸이 완전히 같은 행만 지우는 함수를 만들어, 재전송처럼 똑같은 기록을 한 줄로 남긴다
    return df.drop_duplicates()  # drop_duplicates는 완전히 같은 행의 처음 것만 남기므로, 표기가 다르면 같은 ID여도 지우지 않는다


def drop_time(df):  # 시각을 날짜로 바꿀 수 없는 행을 빼는 함수를 만들어, 시간 분석에 쓸 수 없는 기록을 정리한다
    time = pd.to_datetime(df["발생시각"], errors="coerce", format="mixed")  # 모양이 섞인 발생시각을 날짜·시간으로 바꾸고, 확인중·없는 날짜는 빈 시각으로 둔다
    return df[time.notna()].copy()  # notna는 시각이 있는 행만 True라서, 시각이 없는 행을 빼고 사본을 돌려준다


def run_order(label, steps):  # 정리 함수 목록을 받아 순서대로 실행하고, 단계마다 남은 행 수를 출력하는 함수를 만든다
    df = raw.copy()  # 매번 원본에서 시작해, 앞 순서의 결과가 다음 순서에 섞이지 않게 한다
    text = str(len(df))  # 시작 행 수 128을 글자로 적어, 나중에 화살표로 단계 결과를 이어 붙이게 한다
    for step in steps:  # 함수도 리스트에 넣을 수 있으므로, 주어진 순서대로 정리 함수를 하나씩 꺼낸다
        df = step(df)  # 꺼낸 함수로 표를 정리해, unify·dedup·drop_time을 같은 방식으로 실행한다
        text = text + f" → {step.__name__} {len(df)}"  # 함수 이름과 남은 행 수를 이어, 출력 예처럼 'unify 128' 모양을 만든다
    print(f"순서 {label}: {text}")  # 순서 A 또는 B의 단계별 행 수를 한 줄로 보여 준다
    return df  # 마지막까지 정리한 표를 돌려주어, 남은 중복 ID를 확인할 수 있게 한다


def leftover_ids(df):  # 정리 뒤에도 같은 이벤트ID가 두 번 남았는지 찾는 함수를 만든다
    return sorted(set(df.loc[df["이벤트ID"].duplicated(), "이벤트ID"]))  # 두 번째부터 나온 ID만 모아 중복을 없애고 정렬해, 출력 예와 같은 목록을 만든다


order_a = run_order("A", [unify, dedup, drop_time])  # 순서 A는 표기를 먼저 통일한 뒤 중복을 지우고, 시각 없는 행을 뺀다
order_b = run_order("B", [dedup, unify, drop_time])  # 순서 B는 중복을 먼저 지운 뒤 표기를 통일하고, 시각 없는 행을 뺀다
print("순서 A에 남은 중복 ID:", leftover_ids(order_a))  # 표기를 먼저 맞춘 결과에 같은 ID가 남았는지 보여 준다
print("순서 B에 남은 중복 ID:", leftover_ids(order_b))  # 중복을 먼저 지운 결과에 표기만 다른 같은 ID가 남았는지 보여 준다
print("E0009의 원래 구역 값:", raw.loc[raw["이벤트ID"] == "E0009", "구역"].tolist())  # 원본에서 E0009의 구역을 꺼내, 'A구역'과 'A구역 '이 다르게 적혀 있음을 보여 준다
print("정리: 표기를 먼저 통일해야 'A구역'과 'A구역 '을 같은 값으로 보고 중복을 찾는다.")  # 행 수만 보면 이유를 모르므로, 표기를 먼저 맞춰야 하는 이유를 한 줄로 적는다
