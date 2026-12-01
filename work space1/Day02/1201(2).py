# 실습 위험 임계값 비교 실습
DANGER = 70
WARN = 50
SAFE = 30

print("=" * 30)
print("STEP 1. 임계값 설정")
print(f"DANGER: {DANGER}")
print(f"WARN: {WARN}")
print(f"SAFE: {SAFE}")
print("=" * 30)

score = 70

is_danger = score >= DANGER
is_warn = score >= WARN
is_safe = score <= SAFE
is_exact_warn = score == WARN
is_not_zero = score != 0
is_below_danger = score < DANGER

print("=" * 30)
print("STEP 2. 단일 점수 비교")
print(f"현재 점수: {score}")
print(f"위험 이상(>= {DANGER}): {is_danger}")
print(f"주의 이상(>= {WARN}): {is_warn}")
print(f"안전 이하(<= {SAFE}): {is_safe}")
print(f"주의 기준과 동일(== {WARN}): {is_exact_warn}")
print(f"0점과 다름(!= 0): {is_not_zero}")
print(f"위험 미만(< {DANGER}): {is_below_danger}")
print("=" * 30)

worker_a = 75
worker_b = 55
worker_c = 55

a_higher_than_b = worker_a > worker_b
b_lower_than_a = worker_b < worker_a
b_same_as_c = worker_b == worker_c
a_different_from_b = worker_a != worker_b
a_ge_c = worker_a >= worker_c
b_le_a = worker_b <= worker_a

print("=" * 30)
print("STEP 3. 작업자 3명 비교")
print(f"작업자 A > 작업자 B: {a_higher_than_b}")
print(f"작업자 B < 작업자 A: {b_lower_than_a}")
print(f"작업자 B == 작업자 C: {b_same_as_c}")
print(f"작업자 A != 작업자 B: {a_different_from_b}")
print(f"작업자 A >= 작업자 C: {a_ge_c}")
print(f"작업자 B <= 작업자 A: {b_le_a}")
print("=" * 30)

valid_score = 0 <= score <= 100
valid_worker_a = 0 <= worker_a <= 100
valid_worker_b = 0 <= worker_b <= 100
valid_worker_c = 0 <= worker_c <= 100

print("=" * 30)
print("STEP 4. 연쇄 비교")
print(f"score 범위(0 <= score <= 100): {valid_score}")
print(f"worker_a 범위(0 <= worker_a <= 100): {valid_worker_a}")
print(f"worker_b 범위(0 <= worker_b <= 100): {valid_worker_b}")
print(f"worker_c 범위(0 <= worker_c <= 100): {valid_worker_c}")
print("=" * 30)