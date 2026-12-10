line = "2026-12-03 09:05:12 WARN A구역 헬멧미착용 0.91\n"
line = line.strip()                        # 줄 끝 \n 제거
parts = line.split()                       # 공백 기준으로 자르기
print(parts)
date, time, level = parts[0], parts[1], parts[2]
zone, kind, conf = parts[3], parts[4], float(parts[5])
print(level, zone, kind, conf)
print("W001,A구역,IN,Y,N".split(","))       # 쉼표 기준
print(line.startswith("2026-12-03"))       # 이걸로 시작하나?
print(line.endswith("0.91"))               # 이걸로 끝나나?
print("WARN" in line)                      # 들어 있나?