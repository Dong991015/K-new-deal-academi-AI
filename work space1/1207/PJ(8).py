log = ["CAM01", "CAM03", "CAM01", "CAM02", "CAM03"]
cams = set(log)
print(f"카메라 {len(cams)}대: {sorted(cams)}")

# (2) 오전·오후 작업자
morning = {"김안전", "이작업", "박관리"}
afternoon = {"박관리", "정안전", "최작업"}
print("오늘 전원:", sorted(morning | afternoon))
print("종일 근무:", morning & afternoon)
print("오전만:", sorted(morning - afternoon))

# (3) 빠진 보호구
required = {"helmet", "vest", "shoes"}
worn = {"helmet"}
print("미착용:", sorted(required - worn))