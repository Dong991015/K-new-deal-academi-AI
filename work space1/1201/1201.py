#실습 안전 점수 계산기
ppe_score = 30
training_score = 25
accident_score = 20
compliance_score = 15
bonus_score = 10

print("=" * 30)
print("STEP 1. 항목별 점수")
print(f"PPE 점수: {ppe_score}")
print(f"Training 점수: {training_score}")
print(f"Accident 점수: {accident_score}")
print(f"Compliance 점수: {compliance_score}")
print(f"Bonus 점수: {bonus_score}")
print("=" * 30)

total = ppe_score + training_score + accident_score + compliance_score + bonus_score
average = total / 5
max_score = 100
percent = (total / max_score) * 100

print("=" * 30)
print("STEP 2. 점수 계산")
print(f"총점: {total}")
print(f"평균: {average}")
print(f"퍼센트: {percent}%")
print("=" * 30)

ppe_weight = 1.5
training_weight = 1.2

weight_ppe = ppe_score * ppe_weight
weight_training = training_score * training_weight

weight_total = weight_ppe + weight_training + accident_score + compliance_score + bonus_score
print("=" * 30)
print("STEP 3. 가중치 적용")
print(f"PPE 가중치 점수: {weight_ppe}")
print(f"Training 가중치 점수: {weight_training}")
print(f"가중치 적용 총점: {weight_total}")
print("=" * 30)

violation_count = 2
penalty = 5

deduction = violation_count * penalty
final_score = weight_total - deduction
remainder = final_score % 10

print("=" * 30)
print("STEP 4. 위반 감점")
print(f"위반 횟수: {violation_count}회")
print(f"감점 점수: {deduction}점")
print(f"최종 안전 점수: {final_score}점")
print(f"10점 단위 나머지: {remainder}")
print("=" * 30)