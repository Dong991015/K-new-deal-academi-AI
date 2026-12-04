
events = ["09:05 CAM01 정상", "09:18 CAM03 위험",
          "09:25 CAM02 정상", "09:30 CAM01 PPE미착용",
          "09:45 CAM04 정상", "10:00 CAM02 위험구역"]

first_3 = events[0:3]        
recent_5 = events[-5:]      
reversed_e = events[::-1]  
alternate = events[::2]      

print("처음 3건:", first_3)
print("마지막 5건:")
for e in recent_5:
    print(" ", e)
print("최근 것:", reversed_e[0])
print("건너뛰기:", alternate)
print("원본 개수:", len(events))   
