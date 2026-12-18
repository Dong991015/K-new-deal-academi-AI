import numpy as np

zone_week = np.array([[3, 1, 4, 2, 6],
                      [2, 2, 1, 5, 3],
                      [0, 1, 0, 1, 2]])
print(zone_week[1,3])
print(zone_week[1][3])
print(zone_week[-1,-1])
print(zone_week[0])
print(zone_week[:,4])
print(zone_week[1].sum())

zone_week[2,0] = 1
print(zone_week[2])