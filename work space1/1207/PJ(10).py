REQUIRED = {"helmet", "vest", "shoes"}

workers = {
    "W01": {"name": "김철수", "team": "A팀", "ppe": {"helmet", "vest", "shoes"}},
    "W02": {"name": "이작업", "team": "A팀", "ppe": {"helmet"}},
    "W03": {"name": "박성실", "team": "B팀", "ppe": {"helmet", "shoes"}},
    "W04": {"name": "정안전", "team": "B팀", "ppe": set()},  # 아무것도 착용하지 않음
}

team_missing = {}
item_missing = {}
danger_workers = []

for wid, info in workers.items():
    name = info["name"]
    team = info["team"]
    
    missing = REQUIRED - info["ppe"]
    
    if missing:
        print(f"✗ {name}: {sorted(missing)} 미착용")
        
        team_missing[team] = team_missing.get(team, 0) + 1
        
        for item in missing:
            item_missing[item] = item_missing.get(item, 0) + 1
            
        if len(missing) >= 2:
            danger_workers.append(name)
    else:
        print(f"✓ {name}: 완전 착용")

print("-" * 35)
print(f"팀별 미착용: {team_missing}")
print(f"종류별 부족: {item_missing}")
print(f"위험 작업자: {danger_workers}")