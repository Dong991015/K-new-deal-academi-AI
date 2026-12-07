# worker={"name": "김안전", "score": 78, "grade": "B", "name":"최안전"}


# print(worker["name"])
# print(worker["score"])

# d={(0,0):"원점"}
# print(d[(0,0)])
# events = [
# {"time": "09:05", "zone": "A구역", "type": "정상"},
# {"time": "09:15", "zone": "B구역", "type": "위험구역침범"},
# {"time": "09:30", "zone": "A구역", "type": "PPE미착용"}]

# print(events[1]["type"])        # 위험구역침범 : [번호][키]
# for e in events:
#     print(e["time"], e["zone"], e["type"])
# events.append({"time": "09:45", "zone": "C구역", "type": "정상"})
# print(len(events))              # 4
morning = {"김안전", "이작업", "박관리"}
afternoon = {"박관리", "정안전", "최작업"}
# 집합 연산
all_workers = morning | afternoon      # 합집합
print(all_workers)
both = morning & afternoon             # 교집합
print(both)
only_m = morning - afternoon           # 차집합
print(only_m)
# PPE 검사 (차집합)
missing = morning - afternoon