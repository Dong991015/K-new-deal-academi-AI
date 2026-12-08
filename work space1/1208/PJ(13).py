total_score = 0
event_count = 0


def add_event_old(score):
  global total_score, event_count
  total_score += score
  event_count += 1


scores = [45, 82, 67, 90]


# 여기에 코드를 작성하세요.
def add_event(score, total, count):
  return total + score, count + 1


def average(total, count):
  if count == 0:
    return 0
  return total / count


def show_status(total, count):
  avg = average(total, count)
  print(f"이벤트 {count}건, 합계 {total}, 평균 {avg}")

total = 0
count = 0

for s in scores:
  total, count = add_event(s, total, count)

show_status(total, count)
print(f"빈 기록 평균: {average(0, 0)}")