count = 0
while count < 5:
    print(f"알림 #{count + 1}")
    count += 1

# (2) 조건을 만족할 때까지 : 누적 100 이상이 될 때까지 25씩
total = 0
while total < 100:
    total += 25
    print(f"누적 {total}")

# (3) 카운트다운
sec = 3
while sec > 0:
    print(f"대피 {sec}초 전")
    sec -= 1
print("대피 시작")