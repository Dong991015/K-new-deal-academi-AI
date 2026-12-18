import numpy as np

hourly = np.array([0,0,0,0,0,1,2,6,9,5,3,2,1,4,5,3,2,1,1,0,0,0,0,0,])
morning = hourly[8:12]
morning[0] = 99 #원본이 바뀜.
print(hourly[8])

hourly[8] = 9
print(hourly[8])

safe = hourly[8:12].copy()
safe[0] = 99
print(hourly[8], safe[0])