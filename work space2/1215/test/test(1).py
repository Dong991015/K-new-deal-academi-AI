import numpy as np

before = np.array([3, 5, 2,8,4])
after = np.array([1,4,2,3,5])

print(after - before)
print(after / before)
print(after + before)
print(after * 10)

print(before + np.array([1, 2, 3]))    # 칸 수가 다르면 에러가 뜸.