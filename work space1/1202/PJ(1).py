# 로그 한 줄 문자열을 split으로 분해하기

# STEP 1. 로그 한 줄을 쉼표로 자르기
log = "2026-04-30 09:15:23,CAM01,위험감지,78,김안전"
# STEP 4에서는 위 줄만 아래로 바꿔서 다시 실행 (코드는 그대로)
# log = "2026-04-30 10:02:11,CAM02,PPE미착용,65,이작업"

parts = log.split(",")              # 쉼표 기준으로 자르기

print("=" * 30)
print("STEP 1. split 결과")
print(parts)
print(f"조각 수: {len(parts)}")     # 조각 개수 → 5

# STEP 2. 조각을 이름 있는 변수에 담기
timestamp = parts[0]                # 2026-04-30 09:15:23
camera = parts[1]                   # CAM01
event_type = parts[2]               # 위험감지
score = int(parts[3])               # 78 (계산에 쓸 거니까 숫자로)
worker_name = parts[4]              # 김안전

print("=" * 30)
print("STEP 2. 필드 분리")
print(f"시각: {timestamp}")
print(f"카메라: {camera}")
print(f"이벤트: {event_type}")
print(f"점수: {score} (자료형: {type(score)})")
print(f"작업자: {worker_name}")
print(f"점수 + 10 = {score + 10}")

# STEP 3. 두 번 자르기 - 날짜·시간 → 연월일·시분초
dt = timestamp.split(" ")           # 띄어쓰기 기준 → ['2026-04-30', '09:15:23']
date = dt[0]
time = dt[1]

ymd = date.split("-")               # 하이픈 기준 → ['2026', '04', '30']
hms = time.split(":")               # 콜론 기준 → ['09', '15', '23']

print("=" * 30)
print("STEP 3. 날짜·시간 분해")
print(f"날짜: {date} / 시간: {time}")
print(f"연: {ymd[0]}, 월: {ymd[1]}, 일: {ymd[2]}")
print(f"시: {hms[0]}, 분: {hms[1]}, 초: {hms[2]}")

# 슬라이싱 방식과 비교 (결과가 같아야 함)
print(f"슬라이싱으로 연도: {timestamp[0:4]} / split으로 연도: {ymd[0]}")

# 정리 문장 (f-string으로 다시 합치기)
print("=" * 30)
print(f"[{ymd[1]}월 {ymd[2]}일 {hms[0]}:{hms[1]}] "
      f"{camera}에서 {worker_name} 작업자 {event_type} (점수 {score})")   # 카메라, 작업자, 이벤트
print("=" * 30)

# STEP 4. 맨 위 log를 두 번째 로그로 바꾸고 다시 실행해 보세요.
#         코드를 한 글자도 안 고쳐도 결과가 바뀌는지 확인!