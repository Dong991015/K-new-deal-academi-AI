# 종합 실습 ⑤. 이벤트 자료 정제 도구  # 원본을 정리해 분석용·뺀 기록·처리 내역을 따로 저장하고 건수를 검산하는 파일이다
import os  # 폴더를 만들고 저장 경로를 이으려고 os를 불러온다
import pandas as pd  # 표를 읽고 정리하고 다시 저장하려고 pandas를 pd라는 짧은 이름으로 불러온다

PATH = "data/events_raw.csv"  # 원본 파일 경로를 적어, 원본은 읽기만 하고 덮어쓰지 않게 한다
FOLDER = os.path.join("safety_note", "day16")  # 결과 세 파일을 모아 둘 16일차 폴더 경로를 만든다
COLUMNS = ["이벤트ID", "시작", "구역", "유형", "작업자번호", "신뢰도", "사진"]  # 분석 파일에 남길 열 이름을 정해, 저장할 때마다 같은 열만 고른다


def add_log(logs, item, action, count, reason):  # 항목·처리·건수·근거 네 값을 받아 처리 내역 한 줄을 쌓는 함수를 만든다
    logs.append({"항목": item, "처리": action, "건수": int(count), "근거": reason})  # 딕셔너리로 한 줄 기록을 리스트 끝에 붙여, 나중에 표와 CSV로 바꾸게 한다


def unify_text(df, logs):  # 구역·유형 표기를 같은 모양으로 맞추고, 바뀐 건수를 내역에 남기는 함수를 만든다
    zone = df["구역"].str.replace(" ", "").str.upper()  # 구역의 빈칸을 지우고 소문자를 대문자로 바꿔, 'A구역 '과 'a구역'을 'A구역'과 같게 맞춘다
    add_log(logs, "구역 표기", "빈칸 제거·대문자", ((df["구역"] != zone) & df["구역"].notna()).sum(), "같은 구역이 다르게 보이지 않게")  # 빈칸이 아닌데 값이 바뀐 행만 세어, 구역 표기를 몇 건 고쳤는지 남긴다
    df["구역"] = zone  # 맞춘 구역 값을 표에 다시 넣어, 다음 중복 검사가 같은 글자끼리 비교하게 한다
    changed = df["유형"] == "안전모미착용"  # 띄어쓰기가 빠진 유형만 True로 표시해, 몇 건을 고칠지 먼저 센다
    add_log(logs, "유형 표기", "띄어쓰기 통일", changed.sum(), "같은 유형이 다르게 보이지 않게")  # 띄어쓰기를 고칠 유형 건수를 내역에 남긴다
    df.loc[changed, "유형"] = "안전모 미착용"  # loc로 해당 행만 올바른 띄어쓰기로 바꿔, 같은 사건이 다른 유형처럼 보이지 않게 한다
    return df  # 표기를 맞춘 표를 돌려주어, 다음 중복 제거가 이어서 쓰게 한다


def split_duplicates(df, logs):  # 표기를 맞춘 뒤 완전히 같은 행을 나누고, 뺀 행에 이유를 적는 함수를 만든다
    dups = df[df.duplicated()].copy()  # duplicated는 앞 행과 모든 값이 같으면 True라서, 처음이 아닌 중복 행만 따로 모은다
    dups["이유"] = "중복 행"  # 뺀 행에도 이유 열을 붙여, 나중에 왜 분석에서 빠졌는지 알 수 있게 한다
    add_log(logs, "중복 행", "처음 것만 남김", len(dups), "재전송처럼 같은 기록이 두 번 들어옴")  # 뺀 중복 행 수를 내역에 남긴다
    return df.drop_duplicates(), dups  # 처음 것만 남긴 표와, 따로 보관한 중복 행을 함께 돌려준다


def fill_blanks(df, logs):  # 열마다 빈칸을 채우거나 그대로 두고, 건수를 내역에 남기는 함수를 만든다
    add_log(logs, "구역 빈칸", "구역 미상", df["구역"].isna().sum(), "발생은 확실함")  # 채우기 전에 구역 빈칸을 세어, 몇 건을 미상으로 표시할지 남긴다
    add_log(logs, "유형 빈칸", "유형 미상", df["유형"].isna().sum(), "발생은 확실함")  # 채우기 전에 유형 빈칸을 세어, 몇 건을 미상으로 표시할지 남긴다
    df["구역"] = df["구역"].fillna("구역 미상")  # fillna는 빈칸만 바꾸므로, 장소만 모를 때 '구역 미상'을 넣고 행은 남긴다
    df["유형"] = df["유형"].fillna("유형 미상")  # 유형 빈칸도 같은 이유로 '유형 미상'을 넣어, 발생 기록 자체는 지우지 않는다
    add_log(logs, "번호 빈칸", "그대로 둠", df["작업자번호"].isna().sum(), "누구인지 확인 안 됨")  # 번호를 지어내면 다른 사람이 되므로, 빈칸 건수만 세고 값은 그대로 둔다
    add_log(logs, "사진 빈칸", "그대로 둠", df["사진"].isna().sum(), "사진이 없어도 사건은 있음")  # 사진이 없어도 이벤트는 있었으므로, 빈칸 건수만 세고 행은 남긴다
    return df  # 빈칸 처리를 마친 표를 돌려주어, 다음 신뢰도 정리가 이어서 쓰게 한다


def fix_score(df, logs):  # 신뢰도를 숫자로 바꾸고 퍼센트 값만 100으로 나누는 함수를 만든다
    df["신뢰도"] = pd.to_numeric(df["신뢰도"], errors="coerce")  # to_numeric은 숫자를 숫자로 바꾸고, 미측정처럼 숫자가 아닌 값은 빈칸으로 둔다
    percent = df["신뢰도"] > 1  # 1보다 큰 값은 81처럼 퍼센트로 적힌 값이라서, 그 행만 True로 표시한다
    add_log(logs, "신뢰도 단위", "100으로 나눔", percent.sum(), "퍼센트로 적힌 값")  # 100으로 나눌 값이 몇 건인지 내역에 남긴다
    df.loc[percent, "신뢰도"] = df.loc[percent, "신뢰도"] / 100  # loc로 퍼센트 값만 골라 100으로 나누어, 0~1 비율과 단위를 맞춘다
    add_log(logs, "신뢰도 빈칸", "그대로 둠", df["신뢰도"].isna().sum(), "측정값을 지어내지 않음")  # 빈칸을 0으로 채우면 없는 측정을 만든 것이 되므로, 건수만 세고 그대로 둔다
    return df  # 단위를 맞춘 표를 돌려주어, 다음 시각 분리가 이어서 쓰게 한다


def split_bad_time(df, logs):  # 시각을 날짜로 바꿀 수 없는 행을 따로 보관하고, 분석용 표에서 빼는 함수를 만든다
    df = df.copy()  # 원본을 바로 고치지 않도록 사본을 만들어, 시작 열을 새로 붙여도 이전 표를 망가뜨리지 않는다
    df["시작"] = pd.to_datetime(df["발생시각"], errors="coerce", format="mixed")  # 모양이 섞인 발생시각을 날짜·시간으로 바꾸고, 확인중·없는 날짜는 빈 시각으로 둔다
    bad = df["시작"].isna()  # isna는 바꾸지 못한 시각이면 True라서, 분석에서 뺄 행을 표시한다
    removed = df.loc[bad].copy()  # loc로 시각 문제 행만 따로 모아, 나중에 현장 기록과 대조할 수 있게 한다
    removed["이유"] = "시각 문제"  # 뺀 행에 이유 열을 붙여, 중복으로 뺀 행과 구분하게 한다
    add_log(logs, "시각 문제", "따로 보관", len(removed), "시간대 분석 불가")  # 시각이 없어 분석할 수 없는 행 수를 내역에 남긴다
    return df.loc[~bad, COLUMNS].copy(), removed  # 시각이 있는 행만 저장할 열로 골라 분석용 표를 만들고, 뺀 행과 함께 돌려준다


def save_tables(clean, removed, logs):  # 분석용·뺀 기록·처리 내역 세 표를 폴더에 저장하는 함수를 만든다
    os.makedirs(FOLDER, exist_ok=True)  # 폴더가 없어도 오류 없이 만들어, 세 파일을 같은 곳에 모은다
    clean.to_csv(os.path.join(FOLDER, "events_clean.csv"), index=False, encoding="utf-8-sig")  # 분석용 표를 저장하고, 행 번호는 빼며, 엑셀에서 한글이 깨지지 않게 한다
    removed.to_csv(os.path.join(FOLDER, "events_removed.csv"), index=False, encoding="utf-8-sig")  # 뺀 기록을 이유와 함께 따로 저장해, 원본에서 사라진 행을 다시 찾을 수 있게 한다
    pd.DataFrame(logs).to_csv(os.path.join(FOLDER, "clean_log.csv"), index=False, encoding="utf-8-sig")  # 처리 내역 리스트를 표로 바꿔 저장해, 무엇을 몇 건 고쳤는지 남긴다


def check_saved(clean_count):  # 저장한 분석 파일을 다시 읽어, 행 수·앞자리 0·시작 시각이 유지되는지 확인하는 함수를 만든다
    again = pd.read_csv(os.path.join(FOLDER, "events_clean.csv"), encoding="utf-8-sig", dtype={"작업자번호": str})  # 다시 읽을 때도 작업자번호를 글자로 읽어, 0055의 앞자리 0이 숫자로 바뀌지 않게 한다
    worker = again.loc[0, "작업자번호"]  # 첫 행의 작업자번호를 꺼내, 앞자리 0이 남아 있는지 눈으로 확인하게 한다
    start = str(again.loc[0, "시작"])  # 첫 행의 시작 시각을 글자로 꺼내, 저장 전과 같은지 비교하게 한다
    ok = (len(again) == clean_count) and (worker == "0055") and (start == "2026-11-02 06:17:24")  # 행 수, 앞자리 0, 시작 시각이 모두 같으면 True로 둔다
    return ok, worker, start  # 검산 결과와 확인에 쓴 번호·시각을 돌려주어, 출력 예와 같은 한 줄을 만들게 한다


raw = pd.read_csv(PATH, encoding="utf-8-sig", dtype={"작업자번호": str})  # 원본 표를 읽고, 한글이 깨지지 않게 하며, 작업자번호 앞의 0이 사라지지 않게 글자로 읽는다
logs = []  # 단계마다 항목·처리·건수·근거를 쌓을 빈 리스트를 먼저 만든다
df = unify_text(raw.copy(), logs)  # 원본 사본의 구역·유형 표기를 맞춰, 숨은 중복이 드러나게 한다
df, dup_rows = split_duplicates(df, logs)  # 완전히 같은 행은 처음 것만 남기고, 뺀 중복 행은 따로 받는다
df = fill_blanks(df, logs)  # 구역·유형 빈칸은 미상으로 표시하고, 번호·사진 빈칸은 그대로 둔다
df = fix_score(df, logs)  # 신뢰도를 숫자로 바꾸고, 퍼센트 값만 100으로 나눈다
clean, time_rows = split_bad_time(df, logs)  # 시각이 있는 분석용 표와, 시각을 알 수 없는 행을 나눈다
removed = pd.concat([dup_rows, time_rows], ignore_index=True)  # 중복으로 뺀 행과 시각 문제로 뺀 행을 위아래로 이어, 뺀 기록 한 표로 만든다
save_tables(clean, removed, logs)  # 분석용·뺀 기록·처리 내역 세 파일을 원본과 다른 폴더에 저장한다
print(pd.DataFrame(logs)[["항목", "처리", "건수"]].to_string(index=False))  # 처리 내역에서 항목·처리·건수만 행 번호 없이 출력해, 출력 예와 같은 표를 보여 준다
print(f"검산 1: {len(raw)} = {len(clean)} + {len(removed)} {len(raw) == len(clean) + len(removed)}")  # 원본 행 수가 분석용과 뺀 기록의 합과 같은지 True/False로 확인한다
ok, worker, start = check_saved(len(clean))  # 저장한 파일을 다시 읽어, 행 수와 번호·시각이 유지됐는지 확인한다
print("검산 2:", ok, worker, start)  # 다시 읽은 결과와 첫 행의 작업자번호·시작 시각을 출력 예처럼 한 줄로 보여 준다
print(f"[보고] 원본 {len(raw)}건 중 중복 {len(dup_rows)}건, 시각을 알 수 없는 {len(time_rows)}건을 빼고 {len(clean)}건을 분석합니다.")  # 관리자에게 원본에서 무엇을 빼고 몇 건을 분석하는지 보고한다
print("[확인 요청]", ", ".join(time_rows["이벤트ID"].tolist()) + "의 발생 시각을 현장 기록과 대조해 주세요.")  # 시각을 알 수 없는 이벤트ID를 적어, 현장 기록과 맞춰 달라고 요청한다
