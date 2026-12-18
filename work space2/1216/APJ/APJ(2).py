import cv2  # 사진을 읽고, 좌우 반전과 180도 회전에 OpenCV를 쓴다

# 주어진 데이터 : 카메라 → (사진, 설치 상태, 그 화면에서 찾은 작업자 박스)
base = cv2.imread("data/cctv_day.png")               # 바르게 설치된 기준 화면
worker = base[106:200, 60:82]                         # 기준 화면의 작업자
cameras = {"CAM01": ("data/cctv_day.png", "normal", (60, 106, 82, 200)),
           "CAM02": ("data/cam_mirror.png", "mirror", (238, 106, 260, 200)),
           "CAM05": ("data/cam_upside.png", "upside", (238, 40, 260, 134))}

# ① 설치 방향에 맞게 화면을 바로잡는 함수. mirror는 좌우 반전, upside는 180도, normal은 그대로이다
def fix_view(img, mode):  # img는 카메라 사진이고, mode는 그 카메라가 어떻게 설치됐는지 알려 준다
    if mode == "mirror":  # 좌우가 뒤집혀 있으면 가로 방향만 되돌려야 기준 화면과 같아진다
        return cv2.flip(img, 1)  # flip의 1은 좌우 반전이다. 위아래는 그대로 두고 왼쪽과 오른쪽만 바꾼다
    elif mode == "upside":  # 180도로 돌아가 있으면 위아래와 좌우가 모두 반대라 둘 다 되돌려야 한다
        return cv2.rotate(img, cv2.ROTATE_180)  # 180도 돌리면 한 번에 제자리가 된다. 같은 회전을 한 번 더 하면 원래 방향이다
    else:  # normal은 이미 바르게 설치됐으므로 화면을 바꾸지 않는다
        return img  # 읽은 사진을 그대로 돌려준다

# ② 화면을 되돌린 것과 같은 계산으로, 뒤집힌 화면의 작업자 좌표를 기준 화면 좌표로 옮기는 함수
def fix_box(box, mode, w, h):  # box는 (왼쪽, 위, 오른쪽, 아래)이고, w는 가로 칸 수, h는 세로 칸 수이다
    x1, y1, x2, y2 = box  # 네 숫자를 나눠 담아, 어느 좌표가 가로이고 어느 좌표가 세로인지 계산할 때 보이게 한다
    if mode == "mirror":  # 좌우 반전은 가로만 반대가 되고, 위와 아래는 같은 자리에 남는다
        return (w - x2, y1, w - x1, y2)  # 오른쪽 끝이 새 왼쪽이 된다. 끝 칸은 포함되지 않아 w에서 빼면 작은 수가 앞으로 온다
    elif mode == "upside":  # 180도는 가로뿐 아니라 세로도 뒤집힌다. 세로는 h에서 아래·위를 빼 순서를 맞춘다
        return (w - x2, h - y2, w - x1, h - y1)  # 좌우 공식을 세로에도 한 번 더 적용한 것이다. 같은 계산을 다시 하면 원래 좌표로 돌아온다
    else:  # normal은 이미 기준 화면에서 찾은 좌표라 옮길 필요가 없다
        return box  # 받은 좌표 네 개를 그대로 돌려준다

# ⑤ CAM05만 다시 보려고, 방향을 맞춘 화면과 고치기 전 좌표를 적어 둘 자리이다
upside_view = None  # 180도로 바로잡은 CAM05 화면을 담을 변수이다. 카메라 목록을 돌기 전에는 아직 없다
upside_box = None  # CAM05가 뒤집힌 화면에서 찾은, 아직 되돌리지 않은 작업자 좌표이다

# ③ 카메라 3대의 화면과 좌표를 보정하고, ④ 기준 화면·기준 작업자와 같은지 확인한다
for name, (path, mode, box) in cameras.items():  # 카메라 이름과 (사진 경로, 설치 상태, 작업자 박스)를 한 대씩 꺼낸다
    img = cv2.imread(path)  # 그 카메라 사진을 읽는다. mirror와 upside 파일은 픽셀이 뒤집힌 채로 저장돼 있다
    height, width = img.shape[:2]  # 좌표를 되돌리려면 이 사진의 세로와 가로가 필요하다. 색 개수는 계산에 쓰지 않는다
    fixed = fix_view(img, mode)  # 설치 상태에 맞춰 화면 방향을 기준 화면과 같게 되돌린다
    fixed_box = fix_box(box, mode, width, height)  # 화면을 돌린 것과 같은 방식으로 작업자 박스도 기준 좌표로 옮긴다
    print(f"{name} {mode}: {box} → {fixed_box}")  # 카메라, 설치 상태, 고치기 전 좌표, 되돌린 좌표를 한 줄로 보여 준다
    screen_ok = bool((fixed == base).all())  # 칸마다 비교해 전부 기준 화면과 같으면 True이다. all()은 하나라도 다르면 False이다
    x1, y1, x2, y2 = fixed_box  # 되돌린 박스에서 왼쪽, 위, 오른쪽, 아래를 꺼내 작업자만 자를 준비를 한다
    person = fixed[y1:y2, x1:x2]  # 사진은 [세로, 가로] 순서라 위:아래, 왼쪽:오른쪽으로 작업자 사각형만 꺼낸다
    worker_ok = bool((person == worker).all())  # 자른 조각의 모든 칸이 기준 작업자와 같으면 True이다
    print(f"화면 일치 {screen_ok} / 작업자 일치 {worker_ok}")  # 화면 전체와 작업자 조각이 각각 기준과 같은지 출력한다
    if name == "CAM05":  # 좌표를 일부러 안 고치는 비교는 뒤집힌 CAM05 한 대만 하면 된다
        upside_view = fixed  # 방향은 바로잡은 화면을 남겨 둔다. 아래에서 옛 좌표로 다른 곳을 잘라 본다
        upside_box = box  # 고치기 전 좌표를 남긴다. 이 좌표는 뒤집힌 화면 기준이라 바로잡은 화면에서는 다른 위치이다

# ⑤ 화면만 고치고 좌표는 그대로 두면, CAM05에서 잘린 곳이 작업자가 맞는지 평균 밝기로 비교한다
x1, y1, x2, y2 = upside_box  # 되돌리지 않은 CAM05 좌표이다. 바로잡은 화면에 그대로 쓰면 작업자가 있던 칸이 아니다
wrong_crop = upside_view[y1:y2, x1:x2]  # 방향은 맞춘 화면에서 옛 좌표로 자른다. 작업자가 아닌 다른 위치의 조각이 나온다
print(f"좌표를 안 고치면 평균 {wrong_crop.mean():.1f} (작업자 {worker.mean():.1f})")  # 두 조각의 평균 밝기를 소수 한 자리로 보여 준다. 숫자가 다르면 같은 곳이 아니다
