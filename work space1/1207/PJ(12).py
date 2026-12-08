access_log = [
    ("09:00", "김안전", "입장", "정문"),
    ("09:10", "이보호", "입장", "정문"),
    ("09:15", "김안전", "이동", "고압설비실"),
    ("09:20", "이보호", "이동", "조립라인"),
    ("09:25", "박점검", "입장", "고압설비실"),
    ("09:30", "박점검", "퇴장", "고압설비실"),
    ("09:35", "최현장", "입장", "정문"),
]

danger_zones = {"고압설비실"}

inside = set()        # ① 현재 안에 있는 사람 (집합)
paths = {}          # ② 사람별 이동 경로: {이름: [(시각, 구역), ...]}
visitors = {}       # ③ 구역별 방문자: {구역: {이름, ...}}

for time_str, name, action, zone in access_log:
    # ① 현재 출입자 갱신
    if action == "입장":
        inside.add(name)
    elif action == "퇴장":
        if name in inside:
            inside.remove(name)

    # ② 사람별 이동 경로 기록
    if name not in paths:
        paths[name] = []
    paths[name].append((time_str, zone))

    # ③ 구역별 방문자 기록
    if zone not in visitors:
        visitors[zone] = set()
    visitors[zone].add(name)

# 위험구역 방문자 집계 (중복 제거를 위해 집합 사용)
danger_visitors = set()
for dz in danger_zones:
    danger_visitors |= visitors.get(dz, set())

# 지금 확인할 사람 = 현재 안 & 위험구역 방문자
to_check = sorted(inside & danger_visitors)

print("현재 안:", sorted(inside))
for name, route in paths.items():
    route_str = " → ".join([f"{z}({t})" for t, z in route]) if False else " → ".join([z for _, z in route])
    print(f"이름: {route_str}" if False else f"이름: {name} → {route_str}")
print("위험구역 방문자:", sorted(danger_visitors))
print("지금 확인할 사람:", to_check)