import cv2  # 사진 읽기, 화면 확대, 마우스로 사각형 고르기를 위해 OpenCV를 불러온다

# 주어진 데이터
day = cv2.imread("data/cctv_day.png")  # 마우스로 보여줄 주간 사진을 색이 있는 상태로 읽어 온다
photos = {"day": "data/cctv_day.png", "night": "data/cctv_night.png"}  # 같은 구역을 비교할 주간·야간 파일 경로를 이름과 함께 묶어 둔다
SCALE = 2  # 테두리를 마우스로 잡기 쉽게 화면을 2배로 키우는 배율이다

big = cv2.resize(day, None, fx=SCALE, fy=SCALE)  # 가로·세로를 각각 2배로 늘린다. None은 픽셀 크기를 직접 적지 않고 배율만 쓰겠다는 뜻이다
x, y, bw, bh = cv2.selectROI("drag zone + Enter", big)  # 드래그 후 Enter를 누르면 확대 화면 기준 (왼쪽, 위, 가로, 세로)가 돌아온다
cv2.destroyAllWindows()  # 좌표를 받은 뒤 선택 창을 닫아 이후 출력이 창에 가리지 않게 한다

if bw == 0 or bh == 0:  # 가로 또는 세로가 0이면 드래그를 하지 않았거나 c 키로 취소한 경우이다
    print("선택을 취소했습니다. 위험구역을 드래그한 뒤 Enter를 누르세요.")  # 취소일 때는 통계를 계산하지 않고 다시 고르라는 안내만 출력한다
else:  # 사각형이 선택된 경우에만 원본 좌표로 바꾸고 밝기를 비교한다
    x1 = x // SCALE  # 화면이 2배이므로 왼쪽 좌표를 2로 나눠 원본 사진의 왼쪽(x1)으로 되돌린다. //는 소수 없이 정수로 나누는 연산이다
    y1 = y // SCALE  # 위쪽 좌표도 같은 이유로 2로 나눠 원본의 위(y1)를 구한다
    x2 = (x + bw) // SCALE  # 왼쪽에서 가로 길이를 더한 오른쪽 끝을 원본 좌표(x2)로 바꾼다. 자르기 끝은 가로 길이가 아니라 오른쪽 좌표가 필요하다
    y2 = (y + bh) // SCALE  # 위에서 세로 길이를 더한 아래쪽 끝을 원본 좌표(y2)로 바꾼다
    print(f"원본 좌표: [{x1}, {y1}, {x2}, {y2}]")  # 원본에서 잘라 쓸 왼쪽, 위, 오른쪽, 아래 좌표를 출력 형식에 맞춰 보여 준다

    for name, path in photos.items():  # 주간(day) 다음 야간(night) 순서로 이름과 파일 경로를 하나씩 꺼낸다
        gray = cv2.imread(path, cv2.IMREAD_GRAYSCALE)  # 밝기만 보면 되므로 색을 버리고 0(검음)~255(흰색) 흑백 한 장으로 읽는다
        zone = gray[y1:y2, x1:x2]  # 배열은 [세로, 가로] 순서라 같은 원본 좌표로 위험구역만 잘라 낸다
        bright = zone >= 200  # 밝기가 200 이상인 픽셀만 True로 표시한 비교 마스크를 만든다
        count = int(bright.sum())  # True는 1로 더해지므로 마스크 합이 밝은 픽셀 개수가 된다. 출력용으로 일반 정수로 바꾼다
        print(f"{name}: 평균 {zone.mean():.1f} 표준편차 {zone.std():.1f} 밝은 픽셀 {count}")  # 평균 밝기, 밝기가 들쭉날쭉한 정도(표준편차), 밝은 픽셀 수를 소수 한 자리로 출력한다
        cv2.imwrite(f"zone_{name}.png", zone)  # 자른 구역을 zone_day.png, zone_night.png로 저장해 눈으로 다시 볼 수 있게 한다
