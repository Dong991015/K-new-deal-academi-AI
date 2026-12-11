# 요구사항 : 신뢰도 0.7 이상만 알림, fire·smoke = critical / 나머지 warning,
#           표준 라이브러리만, timestamp는 ISO 형식, 필수 키가 없으면 None
# 5단계 : 시그니처 → 의존성 → 핵심 로직(경계값 0.7, 0.699) → 적합성(도메인) → 예외(엣지)
# 찾은 문제를 아래 주석에 적고, 수정 요청 4원칙으로 AI에게 요청한 뒤 고친다
from datetime import datetime

def make_alert(d: dict):
    if "label" not in d or "confidence" not in d:
        return None
    if d["confidence"] < 0.7:
        return None
    levels = {"fire": "critical", "smoke": "critical"}
    return {"message": f"{d['label']} 감지 ({d['confidence'] * 100:.0f}%)",
            "level": levels.get(d["label"], "warning"),
            "timestamp": datetime.now().isoformat(timespec="seconds")}

# 찾은 문제 :
# 1) 의존성: import pandas as pd — pandas는 표준 라이브러리가 아니고, 함수에서 쓰이지도 않는다.
# 2) 의존성: datetime.now()를 쓰는데 datetime를 import하지 않아, 알림을 만들 때 NameError가 난다.
# 3) 핵심 로직: if d["confidence"] > 0.7: return None 이 반대다.
#    0.7 초과는 알림이 버려지고, 0.699는 알림이 나간다.
#    0.7 미만일 때만 None. 경계는 0.7 → critical, 0.699 → None.
# 4) 적합성: levels에 fire만 critical이다. smoke도 critical이어야 하는데 warning이 된다.
# 5) 예외: 필수 키(label, confidence)가 없으면 d["키"]가 KeyError다. 키가 없으면 None을 반환해야 한다.

# 테스트 : 고친 뒤 아래 결과가 요구사항과 맞는지 확인
tests = [{"label": "fire", "confidence": 0.7}, {"label": "fire", "confidence": 0.699},
         {"label": "smoke", "confidence": 0.9}, {"label": "person", "confidence": 0.95},
         {"confidence": 0.9}]
