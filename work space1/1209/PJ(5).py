# (1) 모듈 전체를 가져와 점(.)으로 쓰기
import safety_utils

workers = [("김안전", 20, 1, 1.0), ("이작업", 40, 3, 1.5), ("박관리", 30, 2, 1.2)]
for name, base, v, factor in workers:
    score = safety_utils.calc_risk(base, v, factor)
    print(safety_utils.format_line(name, score))

# (2) 필요한 것만 골라 가져오기
from safety_utils import get_grade, THRESHOLD
print(f"기준 {THRESHOLD}점 / 72점은 {get_grade(72)}")