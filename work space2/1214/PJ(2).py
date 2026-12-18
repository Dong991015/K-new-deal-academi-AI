# ■ 문제  AI 탐지 신뢰도와 픽셀값의 자료형을 바꿔 보고, uint8이 255를 넘으면 어떻게 되는지 확인한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - np.array(..., dtype=np.uint8)
#   - 배열.astype(np.int64 / np.float64)
#   - 배열 * 숫자, 배열 + 숫자
#   - for문, f-string
#
# ■ 할 일
#   ① 신뢰도 [0.92, 0.78, 0.65, 0.41] → 100을 곱해 정수 퍼센트 배열로 (dtype 출력)
#   ② 퍼센트 배열을 다시 실수로 바꿔 100으로 나눈 값 출력
#   ③ 픽셀 [0, 100, 200, 250] 을 uint8로 만들고 dtype 출력
#   ④ 픽셀에 10을 더한 결과와 int64로 바꾼 뒤 10을 더한 결과를 나란히 출력
#   ⑤ 결과가 달라진 칸 번호를 for문으로 찾아 출력
#
# ■ 출력 예
#   퍼센트: [92 78 65 41] int64
#   다시 실수: [0.92 0.78 0.65 0.41]
#   픽셀: [  0 100 200 250] uint8
#   uint8 + 10: [ 10 110 210   4]
#   int64 + 10: [ 10 110 210 260]
#   3번 칸 : 250 + 10 → uint8 4 / int64 260
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import numpy as np

conf = [0.92, 0.78, 0.65, 0.41]  # 주어진 탐지 신뢰도 네 개다
pixels = [0, 100, 200, 250]  # 주어진 픽셀 밝기 네 개다

percent = (np.array(conf) * 100).astype(np.int64)  # 100을 곱하고 소수점을 버려 정수 퍼센트로 바꾼다
print(f"퍼센트: {percent} {percent.dtype}")  # 퍼센트 배열 옆에 int64를 붙여 보여 준다

again = percent.astype(np.float64) / 100  # 실수로 되돌린 뒤 100으로 나눠 원래 크기로 만든다
print(f"다시 실수: {again}")  # 나눈 실수 배열을 출력 예 형식으로 보여 준다

pixel_arr = np.array(pixels, dtype=np.uint8)  # 밝기는 0~255라서 uint8 배열로 만든다
print(f"픽셀: {pixel_arr} {pixel_arr.dtype}")  # 픽셀 배열과 uint8을 한 줄에 출력한다

added_u8 = pixel_arr + 10  # uint8은 255를 넘으면 256으로 나눈 나머지로 잘린다
added_i64 = pixel_arr.astype(np.int64) + 10  # int64로 바꾼 뒤 더하면 260이 그대로 남는다
print(f"uint8 + 10: {added_u8}")  # 잘린 덧셈 결과를 먼저 보여 준다
print(f"int64 + 10: {added_i64}")  # 잘리지 않은 덧셈 결과를 바로 아래에 보여 준다

for index in range(len(pixels)):  # 주어진 픽셀 칸을 앞에서부터 하나씩 비교한다
    if added_u8[index] != added_i64[index]:  # 두 자료형의 합이 다른 칸만 고른다
        print(f"{index}번 칸 : {pixel_arr[index]} + 10 → uint8 {added_u8[index]} / int64 {added_i64[index]}")  # 칸 번호와 두 합을 출력 예 문장으로 만든다