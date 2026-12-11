def parse_line(line):  # 로그 한 줄을 이벤트 딕셔너리로 바꾼다
    parts = line.strip().split()  # 앞뒤 공백을 지우고 공백 기준으로 토막을 낸다
    return {"발생시각": parts[0] + " " + parts[1], "수준": parts[2], "위치": parts[3],  # 날짜와 시각을 합치고 수준·위치를 담는다
            "유형": parts[4], "신뢰도": float(parts[5])}  # 유형은 문자열, 신뢰도는 소수로 바꾼다


def filter_events(events, zone=None, min_conf=0.0, level="WARN"):  # 수준·구역·신뢰도 기준으로 이벤트를 고른다
    result = []  # Step 1) 골라 담을 결과 리스트를 만든다
    for event in events:  # 이벤트를 앞에서부터 한 건씩 본다
        if event["수준"] != level:  # Step 2) 수준이 level과 다르면
            continue  # 그 이벤트는 건너뛴다
        if zone is not None and event["위치"] != zone:  # Step 3) 구역을 지정했는데 위치가 다르면
            continue  # 그 이벤트는 건너뛴다. zone이 None이면 이 조건은 적용하지 않는다
        if event["신뢰도"] < min_conf:  # Step 4) 신뢰도가 min_conf보다 작으면
            continue  # 그 이벤트는 건너뛴다. 같으면 남긴다
        result.append(event)  # Step 5) 남은 이벤트를 결과에 담는다
    return result  # 골라 담은 리스트를 돌려준다


events = []  # 파싱에 성공한 이벤트만 모을 리스트
with open("data/control_log.txt", "r", encoding="utf-8") as f:  # 관제 로그를 UTF-8로 연다
    for line in f:  # 파일을 한 줄씩 읽는다
        try:  # 형식이 깨진 줄은 파싱 중 예외가 난다
            events.append(parse_line(line))  # 정상 줄만 이벤트 리스트에 넣는다
        except (IndexError, ValueError):  # 칸이 부족하거나 신뢰도가 수가 아니면
            continue  # 그 줄은 버리고 다음 줄로 간다
print("WARN 전체:", len(filter_events(events)))  # 기본값: 수준 WARN, 구역 제한 없음, 신뢰도 0 이상
print("A구역 WARN:", len(filter_events(events, zone="A구역")))  # WARN이면서 위치가 A구역인 건수
print("신뢰도 0.9 이상:", [e["발생시각"][11:16] for e in filter_events(events, min_conf=0.9)])  # WARN이고 신뢰도 0.9 이상인 시각(시:분)
print("ERROR:", len(filter_events(events, level="ERROR")))  # 수준이 ERROR인 건수
