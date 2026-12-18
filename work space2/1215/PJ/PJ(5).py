import numpy as np  # 수치 계산과 배열 필터링을 빠르게 처리하려고 NumPy를 불러옵니다

# 주어진 데이터 : AI 탐지 결과 8건
labels = np.array(["사람", "사람", "지게차", "사람", "박스", "사람", "지게차", "사람"])  # 탐지된 객체 종류(문자열 배열)
scores = np.array([0.91, 0.42, 0.88, 0.67, 0.35, 0.55, 0.49, 0.97])  # 각 탐지 결과의 신뢰도 점수(실수 배열)

# ① 신뢰도 0.5 이상 = 믿을 탐지 : 개수와 비율(%)
reliable_mask = scores >= 0.5  # 신뢰도가 0.5 이상인 위치만 True인 불리언 마스크를 만듭니다
reliable_count = reliable_mask.sum()  # True는 1, False는 0으로 계산되므로 sum()으로 개수를 구합니다
reliable_ratio = reliable_mask.mean() * 100  # True 비율(0~1 사이 소수)을 구한 뒤 백분율(%)로 바꿉니다
print(f"믿을 탐지: {reliable_count} 건 ({reliable_ratio:.0f}%)")  # 출력 예시처럼 건수와 소수점 없는 비율을 출력합니다

# ② 믿을 탐지의 종류와 신뢰도
print(labels[reliable_mask], scores[reliable_mask])  # 마스크가 True인 위치의 종류와 신뢰도만 골라내어 함께 출력합니다

# ③ 신뢰도 0.5 이상인 '사람'의 수
person_reliable_mask = reliable_mask & (labels == "사람")  # 두 조건을 괄호로 묶고 &로 합쳐 '신뢰도 0.5 이상이면서 사람'인 위치를 찾습니다
person_reliable_count = person_reliable_mask.sum()  # 조건을 만족하는 True 개수를 세어 작업자 수를 구합니다
print(f"작업자: {person_reliable_count} 명")  # 작업자 수를 출력 형식에 맞춰 보여줍니다

# ④ 0.4 이상 0.6 미만 = 재확인 대상 → 몇 번째인지(번호)
recheck_mask = (scores >= 0.4) & (scores < 0.6)  # 하한(0.4 이상)과 상한(0.6 미만) 조건을 각각 괄호로 묶어 &로 결합합니다
indices = np.arange(len(scores))  # 0부터 7까지 순서 번호(인덱스) 배열을 만들어 위치 번호를 뽑을 준비를 합니다
print("재확인 대상 번호:", indices[recheck_mask])  # 재확인 마스크가 True인 위치의 번호만 뽑아 출력합니다

# ⑤ '사람'이 아니거나 0.5 미만인 것의 번호 (~ 또는 | 사용)
exclude_mask = (~(labels == "사람")) | (scores < 0.5)  # '사람이 아님'(~) 또는 '신뢰도 0.5 미만'인 위치를 |로 합칩니다
print("제외 번호:", indices[exclude_mask])  # 제외 조건에 해당하는 항목들의 번호를 배열 형태로 출력합니다

# ⑥ 0.5 미만은 '무시', 이상은 종류 그대로인 표시용 배열
display_labels = np.where(scores < 0.5, "무시", labels)  # 신뢰도가 0.5 미만이면 "무시", 아니면 원래 labels 값을 선택합니다
print(display_labels)  # 화면 표시용으로 가공된 전체 라벨 배열을 출력합니다