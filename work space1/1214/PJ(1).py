import numpy as np  # 안전 현장 데이터를 배열로 다루려고 NumPy를 불러온다

# 주어진 데이터
scores = [78, 92, 65, 85, 70]  # 작업자 5명의 점수를 1차원으로 담아 둔다
zone_week = [[3, 1, 4, 2, 0],  # 1구역의 월~금 위반 건수다
             [2, 2, 1, 5, 3],  # 2구역의 월~금 위반 건수다
             [0, 1, 0, 1, 2]]  # 3구역의 월~금 위반 건수다
mixed = [1, 2.5, 3]  # 정수와 소수가 섞여 있어 나중에 실수 배열이 된다


def describe(arr, name):  # 배열의 모양·차원·개수·자료형을 한 줄로 보여 준다
    # 이름 뒤에 shape, ndim, size, dtype을 출력 예와 같은 순서로 붙인다
    print(f"{name}: shape={arr.shape} ndim={arr.ndim} size={arr.size} dtype={arr.dtype}")


score_arr = np.array(scores, dtype=np.int64)  # 점수 리스트를 1차원 정수 배열로 만든다
zone_arr = np.array(zone_week, dtype=np.int64)  # 구역×요일 표를 3행 5열 정수 배열로 만든다
sign_data = [  # 5×5 흑백 '+' 표지를 리스트로 먼저 그린다
    [0, 0, 255, 0, 0],  # 가운데 열만 흰색(255)이다
    [0, 0, 255, 0, 0],  # 가운데 열만 흰색(255)이다
    [255, 255, 255, 255, 255],  # 가운데 행은 전부 흰색(255)이다
    [0, 0, 255, 0, 0],  # 가운데 열만 흰색(255)이다
    [0, 0, 255, 0, 0],  # 가운데 열만 흰색(255)이다
]
sign_arr = np.array(sign_data, dtype=np.uint8)  # 표지는 0~255 흑백이므로 uint8로 만든다
mixed_arr = np.array(mixed, dtype=np.float64)  # 소수 2.5 때문에 실수 배열로 만든다

describe(score_arr, "점수")  # 1차원 점수 배열의 정보를 출력한다
describe(zone_arr, "구역×요일")  # 3행 5열 위반 표의 정보를 출력한다
describe(sign_arr, "표지")  # 5×5 표지 배열의 정보를 출력한다
describe(mixed_arr, "섞인 값")  # 정수·소수가 섞인 배열의 정보를 출력한다
# 2차원 위반 표에서 행은 구역 수, 열은 요일 수다
print(f"행 수: {zone_arr.shape[0]} 열 수: {zone_arr.shape[1]}")
