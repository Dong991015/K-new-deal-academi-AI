import json  # 구역 좌표를 글자 파일로 저장하고 다시 읽으려고 JSON 도구를 불러온다
import cv2  # 사진을 읽고 화면 크기를 바꾸며 구역 밝기를 재려고 OpenCV를 불러온다

# 주어진 데이터
img = cv2.imread("data/cctv_day.png")  # 좌표를 처음 잰 주간 CCTV 사진을 색이 있는 상태로 읽어 온다
zones = {"위험구역": [180, 130, 310, 225], "통로": [0, 103, 170, 205]}  # 구역 이름과 기준 화면의 [왼쪽, 위, 오른쪽, 아래] 좌표를 묶는다
sizes = [(320, 240), (640, 480), (480, 360)]  # 같은 장소를 다시 찾을 화면 3개의 (가로, 세로) 크기이다

# ① 카메라, 기준 해상도, 구역 좌표를 한 딕셔너리에 모아 zone_config.json으로 저장한다
config = {  # 화면 크기가 바뀌어도 같은 장소를 찾도록, 좌표와 그 좌표를 잰 화면 크기를 함께 적어 둔다
    "camera": "data/cctv_day.png",  # 어느 카메라 사진의 설정인지 경로로 남겨, 파일만 봐도 출처를 알 수 있게 한다
    "base_size": [int(img.shape[1]), int(img.shape[0])],  # 기준 화면의 가로·세로이다. 사진은 (세로, 가로)라 가로를 먼저 꺼내고, JSON에 넣으려고 일반 정수로 바꾼다
    "zones": zones,  # 위험구역과 통로의 기준 좌표를 그대로 넣는다. 다른 화면에서는 이 좌표에 배율만 곱한다
}
with open("zone_config.json", "w", encoding="utf-8") as file:  # 설정을 zone_config.json에 쓴다. utf-8은 한글 구역 이름이 깨지지 않게 한다
    json.dump(config, file, ensure_ascii=False, indent=2)  # 딕셔너리를 JSON 글자로 저장한다. ensure_ascii=False는 한글을 코드 대신 그대로 남긴다

# ② 저장한 파일을 다시 읽어 저장 전 딕셔너리와 같은지 확인한다
with open("zone_config.json", "r", encoding="utf-8") as file:  # 방금 쓴 파일을 읽기 모드로 다시 연다. 저장과 같은 utf-8로 읽어야 한글이 맞다
    loaded = json.load(file)  # JSON 글자를 딕셔너리로 되돌린다. 숫자와 리스트는 저장 전과 같은 값으로 돌아온다
print(f"설정 파일 확인: {loaded == config}")  # 다시 읽은 내용이 저장 전과 완전히 같으면 True, 다르면 False를 출력한다

# ③ 기준 좌표를 지금 화면 좌표로 바꾸는 함수
def scale_box(box, base_size, image):  # 기준 화면에서 잡은 사각형을, 크기가 다른 화면의 같은 위치로 옮긴다
    base_w, base_h = base_size  # 좌표를 처음 잰 화면의 가로와 세로를 꺼낸다
    height, width = image.shape[:2]  # 지금 화면의 세로와 가로를 읽는다. 색 개수는 배율 계산에 쓰지 않는다
    scale_x = width / base_w  # 가로가 기준보다 몇 배인지 구한다. 640÷320이면 2배이다
    scale_y = height / base_h  # 세로 배율도 따로 구한다. 가로와 세로를 나눠야 비율이 달라도 위치가 맞다
    x1, y1, x2, y2 = box  # 사각형의 왼쪽, 위, 오른쪽, 아래를 순서대로 꺼낸다
    return [  # 지금 화면의 픽셀 좌표 네 개를, 저장했던 좌표와 같은 순서로 돌려준다
        round(x1 * scale_x),  # 왼쪽에 가로 배율을 곱하고 반올림한다. 픽셀 위치는 소수로 찍을 수 없어 정수로 맞춘다
        round(y1 * scale_y),  # 위쪽도 세로 배율을 곱해 같은 방식으로 정수 좌표로 만든다
        round(x2 * scale_x),  # 오른쪽 끝에도 가로 배율을 적용한다. 왼쪽만 옮기면 사각형 너비가 달라진다
        round(y2 * scale_y),  # 아래쪽 끝에도 세로 배율을 적용해 기준 화면과 같은 비율의 높이를 유지한다
    ]

# ④⑤에서 원본과 비교하려고, 늘리기 전 사진에서 각 구역의 평균 밝기를 먼저 재 둔다
origin_mean = {}  # 구역 이름마다 원본 평균 밝기를 담을 빈 딕셔너리이다
for zone_name, box in zones.items():  # 위험구역 다음 통로 순서로 이름과 기준 좌표를 꺼낸다
    x1, y1, x2, y2 = box  # 원본에서 잘라 낼 왼쪽, 위, 오른쪽, 아래를 나눈다
    origin_mean[zone_name] = img[y1:y2, x1:x2].mean()  # 사진은 [세로, 가로] 순서라 위:아래, 왼쪽:오른쪽으로 구역만 잘라 평균을 구한다

# ④ 화면 3개에서 두 구역의 좌표와 평균 밝기를 출력한다
# ⑤ 같은 구역의 평균이 원본과 2 이상 차이 나면 '확인 필요', 아니면 '일치'
for width, height in sizes:  # 작은 화면부터 (가로, 세로)를 하나씩 꺼내 확인한다
    print(f"({width}, {height})")  # 지금 보는 화면 크기를 먼저 한 줄로 보여 준다
    view = cv2.resize(img, (width, height))  # 원본을 이 크기로 맞춘다. resize는 사진 배열과 달리 (가로, 세로) 순서를 받는다
    for zone_name, box in zones.items():  # 그 화면 안에서 위험구역과 통로를 같은 순서로 확인한다
        scaled = scale_box(box, config["base_size"], view)  # 기준 좌표에 이 화면의 가로·세로 배율을 적용해 지금 좌표를 구한다
        x1, y1, x2, y2 = scaled  # 옮겨진 네 좌표로 구역을 자를 수 있게 다시 나눈다
        average = view[y1:y2, x1:x2].mean()  # 지금 화면에서 그 사각형만 잘라 픽셀 값의 평균을 구한다. 같은 장소면 원본과 거의 같다
        gap = abs(average - origin_mean[zone_name])  # 원본 평균과의 차이를 절댓값으로 구한다. 더 밝아도 더 어두워도 차이만 본다
        status = "확인 필요" if gap >= 2 else "일치"  # 차이가 2 이상이면 다른 곳을 잘랐을 수 있어 확인이 필요하고, 그보다 작으면 같은 구역이다
        print(f"  {zone_name} {scaled} 평균 {average:.1f} {status}")  # 이름, 지금 좌표, 소수 한 자리 평균, 판정을 한 줄로 출력한다
