# axis
import numpy as np
week = np.array([[3, 1, 4, 2, 0],     # A구역 (열 : 월 화 수 목 금)
                 [2, 2, 1, 5, 3],     # B구역
                 [0, 1, 0, 1, 2]])    # C구역 → shape (3, 5)
print(week.sum())            # 24            
print(week.sum(axis=1))      # [10 13  4]    
print(week.sum(axis=0))      # [5 4 5 8 5]   
print(week.max(axis=1))      # [4 5 2]       
print(week.mean(axis=0).round(1))
# 전체
# 구역별 = 가로로 모으기 → (3,)
# 요일별 = 세로로 모으기 → (5,)
# 구역별 최댓값
frame = np.array([[10, 20, 30], [200, 210, 220]])
print(frame.mean(axis=1))    # [ 20. 210.]   행별 밝기 : 위는 어둡고 아래는 밝다