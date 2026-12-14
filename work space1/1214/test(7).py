import numpy as np

print(np.arange(5)) #0부터 1씩 증가해서 5개의 배열 생성
print(np.arange(0, 24, 6)) #0부터 24까지 6씩 증가
print(np.linspace(0, 1, 5)) # 0과 1사이를 5개로 균등하게 생성

hours= np.arange(12)
print(hours.reshape(3, 4)) #12개의 칸을 3*4 칸으로 재배치
print(hours.reshape(2, -1)) #12개의 칸을 2*6 칸으로 재배치(-1은 알아서 자동으로 생성)
