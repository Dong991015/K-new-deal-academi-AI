worker = {"id": "W2026045", "name": "김안전", "team": "안전팀", "score": 78}

# (2) 키로 꺼내기
print(f"ID: {worker["id"]}, 이름: {worker['name']}")
print(f"팀: {worker['team']}, 점수: {worker['score']}점")

# (3) 값으로 리스트도 넣을 수 있다
worker["ppe"] = ["helmet", "vest"]
print(f"보호구 {len("ppe")}개: {worker['ppe']}")

# (4) 튜플을 키로 : 좌표 → 위험도
risk_map = {(50, 100): "중간", (200, 300): "높음"}
print(risk_map[(50, 100)])