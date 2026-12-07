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

inside = set()
paths = {}
visitors = {}

for time_str, name, action, zone in access_log:
    if action == "입장":
        inside.add(name)
    elif action == "퇴장":
        if name in inside:
            inside.remove(name)

    if name not in paths:
        paths[name] = []
    paths[name].append((time_str, zone))

    if zone not in visitors:
        visitors[zone] = set()
    visitors[zone].add(name)

danger_visitors = set()
for dz in danger_zones:
    danger_visitors |= visitors.get(dz, set())

to_check = sorted(inside & danger_visitors)

print("현재 안:", sorted(inside))
for name, route in paths.items():
    route_str = " → ".join([f"{z}({t})" for t, z in route]) if False else " → ".join([z for _, z in route])
    print(f"이름: {route_str}" if False else f"이름: {name} → {route_str}")
print("위험구역 방문자:", sorted(danger_visitors))
print("지금 확인할 사람:", to_check)