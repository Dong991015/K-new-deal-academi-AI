import json  # 요약을 한글 JSON으로 출력하려고 표준 라이브러리를 가져온다
import os  # 보고서 폴더가 없을 때 만들려고 표준 라이브러리를 가져온다

LOG = "data/control_log.txt"  # 관제 로그 경로. 워크스페이스 루트에서 실행하는 기준이다
OUT = "reports/log_summary_20261203.json"  # 고친 요약을 저장할 경로


def parse_line(line):  # 로그 한 줄을 이벤트 딕셔너리로 바꾼다
    parts = line.strip().split()  # 앞뒤 공백을 지우고 공백 기준으로 칸을 나눈다
    return {"발생시각": parts[0] + " " + parts[1], "수준": parts[2], "위치": parts[3],  # 날짜와 시각을 합치고 수준·위치를 담는다
            "유형": parts[4], "신뢰도": float(parts[5])}  # 유형은 문자열로, 신뢰도는 소수로 담는다


def parse_file(path):  # 정상 이벤트 목록과 깨진 줄 수를 돌려준다
    events, bad = [], 0  # 처리 건수와 깨진 줄 수를 담을 칸을 만든다
    with open(path, "r", encoding="utf-8") as f:  # 구역 이름 한글이 깨지지 않게 UTF-8로 연다
        for line in f:  # 파일을 한 줄씩 읽는다
            s = line.strip()  # 앞뒤 공백을 지워 빈 줄과 주석을 구분한다
            if not s or s.startswith("#"):  # 빈 줄과 # 주석은 이벤트 형식이 아니다
                continue  # 깨진 줄로 세지 않는다. 세면 빈 줄 2 + 주석 2 + 깨진 줄 3 = 7이 된다
            try:  # 칸이 6개이고 신뢰도가 수인 줄만 이벤트로 받는다
                events.append(parse_line(s))  # 정상 줄만 처리 건수에 넣는다
            except (IndexError, ValueError):  # N/A, 09:5, 14:36 WARN처럼 형식이 깨진 줄만
                bad += 1  # 깨진 줄 수를 1 올린다. 정답은 3이다
    return events, bad  # 이벤트 목록과 깨진 줄 수를 돌려준다


def count_by(events, key):  # 이벤트 목록을 key 값별로 개수를 센다
    counts = {}  # 값마다 개수를 담을 딕셔너리를 만든다
    for event in events:  # 이벤트를 한 건씩 본다
        if key in event:  # 요청한 키가 있는 이벤트만 집계한다
            val = event[key]  # 넘긴 키가 위치면 구역 이름, 유형이면 위반 이름이 나온다
            counts[val] = counts.get(val, 0) + 1  # 같은 값이면 개수를 1 더한다
    return counts  # 값별 개수를 돌려준다


def summarize(events, bad):  # 처리·깨진줄·WARN·구역·유형·평균·장비오류를 만든다
    warns = [e for e in events if e["수준"] == "WARN"]  # 유형과 평균은 WARN만 대상으로 한다
    confs = [e["신뢰도"] for e in warns]  # 평균의 분자와 나눗수는 이 WARN 신뢰도 목록이다
    errors = [e["발생시각"][11:16] + " " + e["위치"]  # 장비 오류는 시:분과 위치를 한 문자열로 붙인다
              for e in events if e["수준"] == "ERROR"]  # 수준이 ERROR인 줄만 고른다
    return {  # 정답과 같은 키로 요약을 돌려준다
        "처리": len(events),  # 파싱에 성공한 이벤트 수. 정답 26
        "깨진줄": bad,  # 빈 줄과 주석을 뺀 깨진 줄 수. 정답 3
        "WARN": len(warns),  # WARN 건수. 정답 15
        "구역별": count_by(warns, "위치"),  # 구역 집계는 위치 키를 넘긴다
        "유형별": count_by(warns, "유형"),  # 유형 집계는 유형 키를 넘긴다. 위치를 넘기면 구역 이름이 나온다
        "평균신뢰도": round(sum(confs) / len(confs), 2),  # WARN 합을 WARN 개수로 나눈다. 전체 26으로 나누면 0.49가 된다
        "장비오류": errors,  # ERROR의 시각과 위치 목록
    }


def main():  # 로그를 읽고 요약을 저장한 뒤 출력한다
    events, bad = parse_file(LOG)  # 빈 줄·주석을 뺀 이벤트와 깨진 줄 수를 얻는다
    summary = summarize(events, bad)  # 유형 키와 WARN 나눗수로 요약을 만든다
    os.makedirs("reports", exist_ok=True)  # 저장 폴더가 없어도 파일을 쓸 수 있게 한다
    with open(OUT, "w", encoding="utf-8") as f:  # 요약을 UTF-8 JSON 파일로 연다
        json.dump(summary, f, ensure_ascii=False, indent=2)  # 한글이 깨지지 않게 저장한다
    print(json.dumps(summary, ensure_ascii=False))  # 정답 숫자와 바로 비교하려고 출력한다


if __name__ == "__main__":  # 이 파일을 직접 실행할 때만 요약을 돌린다
    main()  # 고친 파이프라인을 실행한다
