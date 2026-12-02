# 실습. and·or 사용해 작업 가능 여부 판단하기

# ==========================================
# STEP 1. 작업자 상태 입력 (PPE 3종, 점수, 시각)
# ==========================================
helmet = True      # 안전모 착용 여부
vest = True        # 안전조끼 착용 여부
gloves = True      # 안전장갑 착용 여부
score = 85         # 안전 점수
hour = 14          # 현재 시각 (0~23시 기준, 작업 가능 시간 9~18시 가정)

print("=" * 30)
print("STEP 1. 작업자 상태")
print(f"안전모: {helmet}, 안전조끼: {vest}, 안전장갑: {gloves}")
print(f"점수: {score}점, 현재 시각: {hour}시")
print("=" * 30)

# ==========================================
# STEP 2. 단계별 조건 평가 (and, or, not 모두 사용)
# ==========================================
all_ppe = helmet and vest and gloves
any_off = (not helmet) or (not vest) or (not gloves)
is_work_time = (hour >= 9) and (hour <= 18)
can_work = all_ppe and (score >= 70) and is_work_time

print("=" * 30)
print("STEP 2. 단계별 조건 평가")
print(f"PPE 3종 모두 착용(all_ppe): {all_ppe}")
print(f"하나라도 미착용(any_off): {any_off}")
print(f"작업 가능 시간대: {is_work_time}")
print(f"최종 작업 가능 여부(can_work): {can_work}")
print("=" * 30)

# ==========================================
# STEP 3. 시나리오 3개 테스트 (모두OK / 일부미착용 / 시간외)
# ==========================================

# [시나리오 1] 모두 OK
s1_helmet = True
s1_vest = True
s1_gloves = True
s1_score = 90
s1_hour = 10

s1_all_ppe = s1_helmet and s1_vest and s1_gloves
s1_any_off = (not s1_helmet) or (not s1_vest) or (not s1_gloves)
s1_can_work = s1_all_ppe and (s1_score >= 70) and (9 <= s1_hour <= 18)

# [시나리오 2] 일부 미착용 (장갑 미착용)
s2_helmet = True
s2_vest = True
s2_gloves = False
s2_score = 85
s2_hour = 14

s2_all_ppe = s2_helmet and s2_vest and s2_gloves
s2_any_off = (not s2_helmet) or (not s2_vest) or (not s2_gloves)
s2_can_work = s2_all_ppe and (s2_score >= 70) and (9 <= s2_hour <= 18)

# [시나리오 3] 시간외 (밤 21시)
s3_helmet = True
s3_vest = True
s3_gloves = True
s3_score = 85
s3_hour = 21

s3_all_ppe = s3_helmet and s3_vest and s3_gloves
s3_any_off = (not s3_helmet) or (not s3_vest) or (not s3_gloves)
s3_can_work = s3_all_ppe and (s3_score >= 70) and (9 <= s3_hour <= 18)

print("=" * 30)
print("STEP 3. 시나리오 3개 테스트")
print(f"[1. 모두OK] all_ppe={s1_all_ppe}, any_off={s1_any_off}, 작업가능={s1_can_work}")
print(f"[2. 일부미착용] all_ppe={s2_all_ppe}, any_off={s2_any_off}, 작업가능={s2_can_work}")
print(f"[3. 시간외] all_ppe={s3_all_ppe}, any_off={s3_any_off}, 작업가능={s3_can_work}")
print("=" * 30)