worker = {"id": "W2026045", "name": "김안전", "score": 78, "temp_pass": "T-0412"}

# (1) 추가와 수정 : 같은 문법, 키가 있느냐 없느냐의 차이
worker["team"] = "안전팀"        # 추가
worker["score"] = 80              # 수정
print(worker)

# (2) 여러 항목을 한 번에
worker.update({"grade": "A", "zone": "B구역"})
print(worker)

# (3) 만료된 임시출입증 삭제 : 값도 돌려받기
expired = worker.pop("temp_pass")
print(f"만료 처리: {expired}")

# (4) 없을 수도 있는 키 안전 삭제
token = worker.pop("token", None)
print(f"token: {token}")
print(worker)