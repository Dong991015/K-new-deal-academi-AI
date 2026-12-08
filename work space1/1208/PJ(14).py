def check_ppe(helmet, vest, mask):
  missing = []
  if not helmet:
    missing.append("헬멧")
  if not vest:
    missing.append("조끼")
  if not mask:
    missing.append("마스크")
  return len(missing), missing



def calc_risk(base, missing_count, factor=1.0):
  return (base + missing_count * 15) * factor



def get_grade(score):
  if score >= 90:
    return "매우위험"
  elif score >= 70:
    return "위험"
  elif score >= 50:
    return "주의"
  else:
    return "정상"



def make_alert(name, camera, score, grade, missing):
  missing_text = ", ".join(missing) if missing else "없음"
  return f"[{grade}] {name} @ {camera} | {score:.0f}점 | 미착용: {missing_text}"



workers = [
    ("김안전", "CAM01", True, True, True, 20, 1.0),
    ("이작업", "CAM03", False, True, False, 40, 1.5),
    ("박관리", "CAM02", True, False, True, 30, 1.2),
]


for name, cam, h, v, m, base, factor in workers:
  missing_count, missing_list = check_ppe(h, v, m)
  risk_score = calc_risk(base, missing_count, factor)
  grade = get_grade(risk_score)
  alert_msg = make_alert(name, cam, risk_score, grade, missing_list)
  print(alert_msg)