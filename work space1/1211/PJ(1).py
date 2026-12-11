import csv  # CSV 파일을 딕셔너리 목록으로 읽기 위해 표준 라이브러리를 가져온다


def load_access(path):  # 출입 기록 CSV 경로를 받아 한 줄씩 딕셔너리로 돌려준다
    with open(path, "r", encoding="utf-8") as f:  # UTF-8로 파일을 열고 블록이 끝나면 닫는다
        return list(csv.DictReader(f))  # 첫 줄을 키로 삼아 나머지 행을 리스트로 만든다


def count_entries_by_zone(rows):  # 입장(IN)만 구역별로 세고, 가장 붐빈 구역 이름을 함께 돌려준다
    counts = {}  # 구역 이름을 키, 입장 건수를 값으로 담는다
    if not rows:  # 기록이 없거나 None이면 셀 대상이 없다
        return counts, None  # 빈 집계와 '가장 붐빈 구역 없음'을 돌려준다
    for row in rows:  # 출입 기록을 앞에서부터 한 건씩 본다
        if not isinstance(row, dict):  # 딕셔너리가 아닌 값은 집계에서 뺀다
            continue  # 다음 기록으로 넘어간다
        if row.get("방향") != "IN":  # 방향이 입장("IN")이 아니면 세지 않는다
            continue  # 퇴장(OUT)과 방향이 없는 기록은 건너뛴다
        zone = row.get("구역")  # 구역 이름을 꺼낸다. 키가 없으면 None이다
        if not zone:  # 구역 이름이 비어 있으면 어느 구역인지 알 수 없다
            continue  # 그 기록은 집계에서 뺀다
        counts[zone] = counts.get(zone, 0) + 1  # 처음 보는 구역은 0에서 시작해 1을 더한다
    if not counts:  # 입장 기록이 한 건도 없으면 순위를 정할 수 없다
        return counts, None  # 빈 집계와 None을 돌려준다
    busiest = max(counts, key=counts.get)  # 건수가 가장 큰 구역. 동점이면 먼저 나온 구역을 고른다
    return counts, busiest  # 구역별 입장 건수와 가장 붐빈 구역 이름을 돌려준다


rows = load_access("data/access_log.csv")  # 작업 폴더 기준 출입 기록을 불러온다
counts, top = count_entries_by_zone(rows)  # 구역별 건수와 가장 붐빈 구역을 계산한다
print("구역별 입장:", counts)  # 예: {'A구역': 4, 'B구역': 3, 'D구역': 3, 'C구역': 3}
print("가장 붐빈 구역:", top)  # 예: A구역
