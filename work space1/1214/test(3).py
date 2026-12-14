import numpy as np

scores = [78, 92, 65, 85]
arr = np.array(scores)
print(scores)
print(arr)
print(type(arr))

zone_week = np.array([[3, 1, 4, 2, 6],
                      [2, 2, 1, 5, 3],
                      [0, 1, 0, 1, 2]])
                      
mixed = np.array([1, 2.5, 3])
print(mixed) #정수와 실수가 있으면 실수로 통일
print(np.array([1, "2"])) #숫자와 문자가 있으면 문자로 통일