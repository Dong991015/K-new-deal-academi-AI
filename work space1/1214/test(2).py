import time
import numpy as np

values = list(range(1000000))

start = time.time()
doubled = [v * 2 for v in values] #이거는 리스트함수(하나씩 반복)
t_list = time.time() - start

arr = np.array(values)
start = time.time()
doubled_np = arr * 2
t_np = time.time() - start

print(f"리스트 {t_list:.4f}초 / Numpy {t_np:.4f}초 -> 약 {t_list/t_np:.0f}배")
print(doubled[:3], doubled_np[:3])
print([1,2]*2, np.array([1,2])*2)