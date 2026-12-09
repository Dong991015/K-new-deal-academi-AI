# import math
# print(math.sqrt(16))          # 4.0  제곱근
# print(math.pi)                # 원주율
# print(math.ceil(2.1))         # 3  올림
# print(math.floor(2.9))        # 2  내림
# print(round(2.5))          # 8.0  2.5를 반올림(파이썬은 0.5를 올리지 않고, 내림.)
# # 카메라 화면 속 두 점 사이 거리 (피타고라스)
# worker = (300, 400)
# machine = (0, 0)
# dx = worker[0] - machine[0]
# dy = worker[1] - machine[1]
# print(math.sqrt(dx ** 2 + dy ** 2))   # 500.0
# print("=================================")
# import random
# random.seed(10) # 10을 시드로 설정
# print(random.randint(1, 100)) # 1 ~ 100 사이의 랜덤 수
# print(random.random()) # 0.0 ~ 1.0 사이의 랜덤 수
# print(random.choice([1, 2, 3, 4, 5])) # 1, 2, 3, 4, 5 중 하나를 랜덤으로 선택
# print(random.choice("hello")) # h, e, l, l, o 중 하나를 랜덤으로 선택
# print(random.choice(["apple", "banana", "cherry"])) # apple, banana, cherry 중 하나를 랜덤으로 선택
# print(random.choice(range(10))) # 0 ~ 9 중 하나를 랜덤으로 선택
# print("=================================")
# from datetime import datetime, timedelta
# now = datetime.now()                          # 지금 (실행할 때마다 다름)
# print(now.year, now.month, now.day, now.hour, now.minute, now.second)
# start = datetime(2026, 12, 3, 9, 0)           # 날짜·시각 직접 만들기
# print(start.strftime("%Y-%m-%d %H:%M"))       # datetime → 문자열
# print(start + timedelta(minutes=95))          # 95분 뒤
# # t = datetime.strptime("2026-12-03 14:23", "%Y-%m-%d %H:%M")   # 문자열 → datetime
# # diff = t - start                              # 시간 차이
# # print(diff, diff.total_seconds() / 60, "분")
# print("=================================")
# import os
# print(os.getcwd())                            # 지금 작업 폴더 (PC마다 다름)
# path = os.path.join("events", "today.csv")    # 운영체제에 맞게 경로 잇기
# print(path)                                   # 윈도우는 events\\today.csv
# os.makedirs("events", exist_ok=True)          # 폴더 만들기 (있으면 통과)
# print(os.path.exists("events"))               # True
# print(os.path.exists("events/none.csv"))      # 없는 파일 → False
# print(os.path.basename(path))                 # today.csv
# print(os.path.splitext("snap_001.jpg"))       # ('snap_001', '.jpg')
print("=================================")
import os
os.makedirs("notes", exist_ok=True)
with open("notes/check.txt", "w", encoding="utf-8") as f:   # w : 새로 쓰기
    #파일에다가 글을 쓰는 방법
    # 주의사항
    # 1. 줄바꿈이 되지않으므로 \n을 직접 넣어야함.
    # 2. 문자열만 가능. 숫자 넣으면 오류.
    f.write("09:00 A구역 통로 확보\n")                     # \n(줄바꿈용) 은 직접!
    f.write("09:30 B구역 누유 발견\n")
with open("notes/check.txt", "a", encoding="utf-8") as f:   # a : 이어 쓰기
    f.write("10:00 C구역 이상 없음\n")
with open("notes/check.txt", "r", encoding="utf-8") as f:   # r : 읽기
    #read(): 모든 문자열이 한줄로 출력됨.
    #lines = f.readlines() : 모든 문자열이 줄바꿈 되어 출력됨.
    lines = f.readlines()                                   # 줄 리스트
print(len(lines), "줄")
for line in lines:
    print(line.strip())                                     # 줄 끝 \n 제거
