# 문자열 검색 - in / find / count

log = "[09:15:23] CAM01 위험감지 점수78 / CAM02 정상 / CAM01 위험감지"

# 1. in - 있는지 없는지 (True / False)

print("위험" in log)            # True

print("화재" in log)            # False

print("화재" not in log)       # True  ← '없는지' 확인

# 2. find - 어디에 있는지 (위치 번호)

print(log.find("CAM01"))          # 11

print(log.find("화재"))            # 결과를 예상해 보세요: -1

# find 결과로 슬라이싱

pos = log.find("CAM02")

print(log[pos:])                 # CAM02 정상 / CAM01 위험감지

print(log[pos:pos + 5])        # CAM02  (5글자)

# 3. count - 몇 번 나오는지

print(log.count("CAM01"))          # 2

print(log.count("정상"))           # 결과를 예상해 보세요: 1

print(log.count("화재"))           # 결과를 예상해 보세요: 0

print(log.count("위험"))           # 결과를 예상해 보세요: 2  (왜 그럴까?)

# 4. 대소문자 구분

status = "WARN: helmet off"

print("warn" in status)                 # 결과를 예상해 보세요: False

print("warn" in status.lower())          # True  ← 소문자로 맞춘 뒤 검색
