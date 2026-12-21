# 슬라이드 10. 실습 - 이벤트 파일 첫 진단 (학생용)
#
# ■ 문제  처음 받은 이벤트 CSV의 크기, 열, 빈칸, 값의 종류를 확인하고 정리해야 할 점을 목록으로 만든다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - pd.read_csv(dtype) -> 자료를 읽어오는 역할, shape, columns
#   - isna -> 결측에 대한 정보를 판별, sum, nunique -> 중복을 제거, value_counts -> 전체적인 자료의 갯수
#   - pd.to_numeric(errors='coerce'), f-string, 리스트
#
# ■ 할 일
#   ① 작업자번호를 글자로 읽고 행 수와 열 수 출력
#   ② 열마다 빈칸 수와 값의 종류 수를 한 줄씩 출력
#   ③ 유형별 건수를 value_counts로 확인
#   ④ 신뢰도를 숫자로 바꿔 1보다 큰 값의 수와 숫자가 아닌 값의 수 출력
#   ⑤ 발견한 문제를 리스트에 모아 번호를 붙여 출력
#
# ■ 출력 예
#   128행 7열
#   이벤트ID: 빈칸 0, 종류 120
#   발생시각: 빈칸 1, 종류 119
#   구역: 빈칸 4, 종류 10
#   유형: 빈칸 2, 종류 4
#   작업자번호: 빈칸 52, 종류 43
#   신뢰도: 빈칸 3, 종류 37
#   사진: 빈칸 2, 종류 2
#   유형
#   위험구역 침범    60
#   안전모 미착용    52
#   출입 미승인      9
#   안전모미착용      5
#   Name: count, dtype: int64
#   1보다 큰 신뢰도: 2 / 숫자가 아닌 값: 1
#   1. 구역 표기가 여러 가지다
#   2. 같은 이벤트ID가 8행 더 있다
#   3. 신뢰도 단위가 섞여 있다
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import pandas as pd  # 표 데이터를 읽고 빈칸·종류를 세기 위해 pandas를 pd라는 짧은 이름으로 불러온다

# 주어진 데이터
PATH = "data/events_raw.csv"                           # 읽을 이벤트 CSV 파일 위치를 한곳에 적어 나중에 경로만 바꾸면 되게 한다
REAL_ZONES = 4                                         # 실제 구역 수 (A, B, C, 출입구)

df = pd.read_csv(PATH, encoding="utf-8-sig", dtype={"작업자번호": str})  # 작업자번호를 글자로 읽어 0055 앞의 0이 사라지지 않게 한다
print(f"{df.shape[0]}행 {df.shape[1]}열")  # shape의 첫 값은 행 수, 둘째 값은 열 수라서 파일 크기를 한 줄로 보여 준다

for col in df.columns:  # columns에 들어 있는 열 이름을 하나씩 꺼내 같은 점검을 반복한다
    blank_count = df[col].isna().sum()  # isna는 빈칸이면 True, sum은 True를 1로 더해 그 열의 빈칸 개수를 구한다
    kind_count = df[col].nunique()  # nunique는 서로 다른 값의 개수를 세어 표기가 몇 가지인지 알려 준다
    print(f"{col}: 빈칸 {blank_count}, 종류 {kind_count}")  # f-string으로 열 이름, 빈칸 수, 종류 수를 한 줄에 맞춰 출력한다

print(df["유형"].value_counts())  # value_counts는 유형마다 몇 건인지 세어, 같은 뜻인데 띄어쓰기가 다른 값도 따로 보여 준다

score = pd.to_numeric(df["신뢰도"], errors="coerce")  # 신뢰도를 숫자로 바꾸고, 미측정처럼 숫자가 아닌 값은 빈칸(NaN)으로 둔다
over_one = (score > 1).sum()  # 1보다 큰 신뢰도는 True가 되므로, sum으로 그런 값의 개수를 센다
not_number = score.isna().sum() - df["신뢰도"].isna().sum()  # 숫자로 바꾼 뒤 빈칸이 늘어난 만큼이, 원래 채워져 있던 숫자가 아닌 값의 수다
print(f"1보다 큰 신뢰도: {over_one} / 숫자가 아닌 값: {not_number}")  # 단위가 섞였는지, 글자가 섞였는지를 한 줄로 확인한다

problems = []  # 발견한 문제를 나중에 번호와 함께 출력하려고 빈 리스트를 먼저 만든다
if df["구역"].nunique() > REAL_ZONES:  # 구역 종류가 실제 4곳보다 많으면 같은 구역을 여러 방식으로 적은 것이다
    problems.append("구역 표기가 여러 가지다")  # 구역 표기가 흔들린다는 문제를 리스트에 추가한다
extra_id_rows = df.shape[0] - df["이벤트ID"].nunique()  # 전체 행 수에서 서로 다른 이벤트ID 수를 빼면 같은 ID가 반복된 추가 행 수가 된다
if extra_id_rows > 0:  # 추가 행이 있으면 같은 이벤트가 파일에 두 번 이상 들어 있는 것이다
    problems.append(f"같은 이벤트ID가 {extra_id_rows}행 더 있다")  # 중복으로 늘어난 행 수를 문장에 넣어 리스트에 추가한다
if over_one > 0:  # 1보다 큰 신뢰도가 있으면 0~1 비율과 0~100 점수가 섞여 있는 것이다
    problems.append("신뢰도 단위가 섞여 있다")  # 신뢰도 단위가 통일되지 않았다는 문제를 리스트에 추가한다

for i, problem in enumerate(problems, start=1):  # enumerate는 리스트 항목에 1부터 번호를 붙여, 사람이 읽기 쉬운 목록으로 만든다
    print(f"{i}. {problem}")  # 번호와 문제 문장을 한 줄씩 출력해 정리해야 할 점을 보여 준다
