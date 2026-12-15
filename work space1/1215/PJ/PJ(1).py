# 주어진 데이터
import numpy as np
zones = ["A구역", "B구역", "C구역", "D구역", "E구역"]  # 구역 이름 리스트를 만든다
last = np.array([8, 5, 10, 4, 6])  # 지난 주 위반 건수를 NumPy 배열로 만든다
this = np.array([5, 7, 4, 4, 9])  # 이번 주 위반 건수를 NumPy 배열로 만든다

# 여기에 코드를 작성하세요
diff = this - last  # 구역별 증감(이번 주 - 지난 주)을 배열 뺄셈으로 구한다
total_2w = last + this  # 구역별 2주 합계를 배열 덧셈으로 구한다
rate = np.round(diff / last * 100, 1)  # 증감률(%)을 계산하고 소수 첫째 자리까지 반올림한다

max_inc_zone = zones[np.argmax(diff)]  # 증감이 가장 큰 위치의 인덱스로 최대 증가 구역을 찾는다
max_dec_zone = zones[np.argmin(diff)]  # 증감이 가장 작은 위치의 인덱스로 최대 감소 구역을 찾는다

penalty = this * 5  # 이번 주 위반 건수에 5를 곱해 구역별 벌점을 계산한다
total_penalty = np.sum(penalty)  # 이번 주 전체 벌점 합계를 구한다

print(f"증감: {diff} / 2주 합계: {total_2w}")  # 증감과 2주 합계 배열을 출력한다
print(f"증감률(%): {rate}")  # 반올림한 증감률 배열을 출력한다
print(f"최대 증가: {max_inc_zone} / 최대 감소: {max_dec_zone}")  # 최대 증가·감소 구역 이름을 출력한다
print(f"벌점: {penalty} 총 {total_penalty} 점")  # 구역별 벌점 배열과 총 벌점을 출력한다

for i in range(len(zones)):  # 구역 개수만큼 인덱스를 순회하는 반복문을 시작한다
    if diff[i] > 0:  # 해당 구역의 증감이 0보다 크면 증가로 판단한다
        status = "증가"  # 상태를 '증가'로 정한다
    elif diff[i] < 0:  # 해당 구역의 증감이 0보다 작으면 감소로 판단한다
        status = "감소"  # 상태를 '감소'로 정한다
    else:  # 증감이 0이면 변화가 없는 것으로 판단한다
        status = "같음"  # 상태를 '같음'으로 정한다
    print(f"{zones[i]}: {last[i]} → {this[i]} ({status})")  # 구역별 지난 주·이번 주 건수와 상태를 한 줄씩 출력한다