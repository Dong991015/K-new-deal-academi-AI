# 종합 실습 ①. 이벤트 조회기
# 이벤트ID나 작업자번호를 넣으면 해당 기록을 보여 주고, 없으면 이유를 알려 주는 함수를 만든다

import pandas as pd  # 표를 읽고 조건으로 행을 고르려고 pandas를 pd라는 짧은 이름으로 불러온다

df = pd.read_csv("data/events_raw.csv", encoding="utf-8-sig", dtype={"작업자번호": str})  # 한글이 깨지지 않게 읽고, 작업자번호 앞의 0이 사라지지 않게 글자로 읽는다


def show_or_missing(value):  # 빈칸이면 '미입력', 값이 있으면 그 글자를 돌려주는 함수를 만들어 같은 확인을 반복하지 않는다
    if pd.isna(value):  # pd.isna는 엑셀 빈칸이 NaN으로 읽힌 경우를 True로 알려 주어, 화면에 nan이 찍히지 않게 한다
        return "미입력"  # 빈칸은 값이 없다는 뜻이므로, 문제에서 정한 '미입력'을 돌려준다
    text = str(value).strip()  # 숫자나 글자를 모두 글자로 바꾸고, 앞뒤 빈칸을 지워 'A구역 '처럼 보이는 차이를 없앤다
    if text == "":  # 빈칸만 남은 값도 내용이 없는 것이므로, NaN과 같이 미입력으로 본다
        return "미입력"  # 내용이 없는 칸은 '미입력'으로 보여 주어, 조회 결과가 비어 보이지 않게 한다
    return text  # 실제 값이 있으면 정리한 글자를 그대로 돌려주어, 시각·구역·유형을 한 줄에 넣게 한다


def find_event(event_id):  # 이벤트ID를 받아 해당 기록 한 줄 또는 '기록 없음'을 돌려주는 함수를 만든다
    cleaned_id = str(event_id).strip().upper()  # strip으로 ' e0009 '의 빈칸을 지우고, upper로 소문자를 대문자로 바꿔 표의 ID와 같게 맞춘다
    rows = df.loc[df["이벤트ID"] == cleaned_id, ["발생시각", "구역", "유형"]]  # loc[조건, 열]로 같은 ID의 행만 고르고, 보여 줄 세 열만 남긴다
    if len(rows) == 0:  # len은 고른 행 수라서, 0이면 표에 그 ID가 없다는 뜻이다
        return "기록 없음"  # 없는 ID는 빈 결과를 숨기지 않고, 문제에서 정한 '기록 없음'을 돌려준다
    first = rows.iloc[0]  # iloc[0]은 고른 표의 첫 행을 가져와, 중복이 있어도 대표 기록 하나를 보여 주게 한다
    time_text = show_or_missing(first["발생시각"])  # 첫 행의 발생시각이 비었으면 '미입력', 있으면 시각 글자를 받는다
    zone_text = show_or_missing(first["구역"])  # 첫 행의 구역이 비었으면 '미입력', 있으면 구역 이름을 받는다
    type_text = show_or_missing(first["유형"])  # 첫 행의 유형이 비었으면 '미입력', 있으면 유형 이름을 받는다
    result = f"{time_text} / {zone_text} / {type_text}"  # 시각, 구역, 유형을 슬래시로 이어, 출력 예와 같은 한 줄 문장을 만든다
    if len(rows) >= 2:  # 같은 ID가 2행 이상이면 재전송처럼 중복된 기록이 있다는 뜻이다
        result = result + f" (중복 {len(rows)}행)"  # 대표 줄 끝에 중복 행 수를 붙여, 같은 ID가 여러 번 들어왔음을 알려 준다
    return result  # 찾은 기록 한 줄을 돌려주어, 시험 출력에서 ID 옆에 바로 보여 주게 한다


def find_worker(number):  # 작업자번호를 받아 건수와 이벤트ID 목록, 또는 '기록 없음'을 돌려주는 함수를 만든다
    worker_id = str(number).strip().zfill(4)  # 3처럼 짧은 번호를 글자로 바꾼 뒤 zfill(4)로 앞을 0으로 채워 '0003'과 같게 맞춘다
    rows = df.loc[df["작업자번호"] == worker_id, ["이벤트ID"]]  # 앞자리 0을 맞춘 번호와 같은 행만 고르고, 목록에 쓸 이벤트ID만 남긴다
    ids = rows["이벤트ID"].drop_duplicates().tolist()  # 같은 ID가 두 번 있어도 한 번만 남겨, 출력 예의 5건·5개 ID와 맞춘다
    if len(ids) == 0:  # 고른 ID가 하나도 없으면 그 작업자의 기록이 표에 없다는 뜻이다
        return "기록 없음"  # 없는 번호는 0건이라고 쓰지 않고, 문제에서 정한 '기록 없음'을 돌려준다
    return f"{len(ids)}건 {ids}"  # 찾은 건수와 ID 목록을 한 문장으로 돌려주어, 누구의 기록이 몇 건인지 보여 주게 한다


# 주어진 입력으로 두 함수를 시험한다
event_inputs = ["E0001", " e0009 ", "E0019", "E0063", "E9999"]  # 정상 ID, 빈칸·소문자 ID, 빈 구역, 빈 유형, 없는 ID를 넣어 여러 경우를 시험한다
worker_inputs = [3, "0052", "0099"]  # 짧은 숫자 3, 이미 4자리인 번호, 없는 번호를 넣어 0 채우기와 없음 처리를 시험한다

for event_id in event_inputs:  # 이벤트 입력을 하나씩 꺼내, 같은 조회 함수를 여러 번 시험한다
    shown_id = str(event_id).strip().upper()  # 출력할 때도 입력을 정리해, ' e0009 '가 아니라 'E0009'로 보이게 한다
    print(f"{shown_id}: {find_event(event_id)}")  # 정리한 ID와 조회 결과를 한 줄로 출력해, 출력 예와 같은 모양으로 확인한다

for number in worker_inputs:  # 작업자 입력을 하나씩 꺼내, 0 채우기 함수가 숫자와 글자 모두에서 동작하는지 시험한다
    worker_id = str(number).strip().zfill(4)  # 출력용 번호도 4자리로 맞춰, 3이 '0003'으로 보이게 한다
    print(f"작업자 {worker_id}: {find_worker(number)}")  # 맞춘 번호와 조회 결과를 한 줄로 출력해, 출력 예와 같은 모양으로 확인한다
