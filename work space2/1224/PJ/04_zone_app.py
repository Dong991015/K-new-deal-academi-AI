# 슬라이드 23. 실습 - 관심 영역 표시 화면 만들기 (학생용)
#
# ■ 문제  좌표 네 개를 받아 사진에 구역을 그리고, 구역 안과 전체의 밝기를 비교해 보여 준다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - gr.Row, gr.Column, gr.Number(precision=0), gr.Markdown
#   - cv2.rectangle, 배열 자르기, copy
#   - if문, min, max, shape
#
# ■ 할 일
#   ① 좌표의 순서가 바뀌어 들어와도 작은 값이 x1, y1이 되게 정리
#   ② 사진 밖으로 나간 좌표는 사진 크기에 맞춰 자르기
#   ③ 구역의 넓이가 0이면 결과를 비우고 이유 반환
#   ④ 구역을 그린 사진, 잘라 낸 사진, 설명(크기와 밝기) 반환
#   ⑤ 왼쪽에 입력, 오른쪽에 결과를 놓고 버튼에 연결
#   ⑥ 정상, 순서 바뀜, 사진 밖, 넓이 0인 네 가지 좌표로 시험
#
# ■ 출력 예
#   정상: 구역 130x95, 구역 밝기 105 / 전체 137
#   순서 바뀜: 구역 130x95, 구역 밝기 105 / 전체 137
#   일부가 사진 밖: 구역 70x60, 구역 밝기 114 / 전체 137
#   모두 사진 밖: 구역이 사진(320x240) 안에 없습니다
#   * Running on local URL:  http://127.0.0.1:7860
#   * To create a public link, set `share=True` in `launch()`.
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

# import cv2
# import gradio as gr

# # 주어진 데이터 (작업장 사진과 시험할 좌표 x1, y1, x2, y2)
# def read_rgb(path):                                    # 사진을 화면과 같은 RGB로 읽기
#     return cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)

# tests = {"정상": (180, 130, 310, 225), "순서 바뀜": (310, 225, 180, 130),
#          "일부가 사진 밖": (250, 180, 400, 300), "모두 사진 밖": (400, 300, 500, 400)}

# # 여기에 코드를 작성하세요
# def fix_box(photo, x1, y1, x2, y2):                      # ①② 좌표 순서를 맞추고, 사진 밖으로 나간 값을 사진 크기에 맞게 자른다
#     height, width = photo.shape[:2]                     # ② shape로 사진의 세로·가로를 읽어, 자를 수 있는 끝 위치를 안다
#     x1, x2 = min(x1, x2), max(x1, x2)                   # ① min·max로 작은 x를 왼쪽, 큰 x를 오른쪽으로 바꿔 순서가 바뀌어도 같은 구역이 되게 한다
#     y1, y2 = min(y1, y2), max(y1, y2)                   # ① min·max로 작은 y를 위쪽, 큰 y를 아래쪽으로 바꿔 위아래가 뒤집혀도 같게 한다
#     x1 = max(0, min(int(x1), width))                    # ② 왼쪽 x가 0보다 작거나 가로보다 크면 사진 안으로 당겨, 없는 칸을 가리키지 않게 한다
#     x2 = max(0, min(int(x2), width))                    # ② 오른쪽 x도 같은 방법으로 0~가로 사이에 두어, 사진 밖 좌표를 자른다
#     y1 = max(0, min(int(y1), height))                   # ② 위쪽 y가 0보다 작거나 세로보다 크면 사진 안으로 당겨, 없는 줄을 가리키지 않게 한다
#     y2 = max(0, min(int(y2), height))                   # ② 아래쪽 y도 같은 방법으로 0~세로 사이에 두어, 사진 밖 좌표를 자른다
#     return x1, y1, x2, y2, width, height                # 정리된 좌표와 사진 크기를 함께 돌려, 다음 단계에서 넓이 검사와 설명에 쓰게 한다

# def show_zone(photo, x1, y1, x2, y2):                   # ③④ 사진과 좌표를 받아, 구역을 그린 사진·잘라 낸 사진·설명을 돌려준다
#     if photo is None:                                   # 올린 사진이 없으면 photo가 None이므로, 좌표를 쓰기 전에 먼저 확인한다
#         return None, None, "사진을 먼저 올려 주세요"     # 결과 사진 두 장은 비우고, 무엇을 해야 하는지 이유를 돌려준다
#     x1, y1, x2, y2, width, height = fix_box(photo, x1, y1, x2, y2)  # ①② 순서를 맞추고 사진 안으로 자른 좌표를 받아, 이후 계산이 같은 값을 쓰게 한다
#     if (x2 - x1) * (y2 - y1) == 0:                      # ③ 가로 또는 세로가 0이면 넓이가 0이므로, 그릴 구역이 없다고 판단한다
#         return None, None, f"구역이 사진({width}x{height}) 안에 없습니다"  # ③ 결과를 비우고, 출력 예와 같은 이유로 사진 크기를 알려 준다
#     marked = photo.copy()                               # copy로 원본과 다른 사진을 만들어, 사각형을 그려도 원본이 바뀌지 않게 한다
#     cv2.rectangle(marked, (x1, y1), (x2, y2), (0, 255, 0), 2)  # cv2.rectangle로 정리된 두 모서리에 초록 테두리를 그려, 관심 구역을 눈에 보이게 한다
#     cropped = photo[y1:y2, x1:x2]                       # 배열 자르기로 위:아래, 왼쪽:오른쪽만 남겨, 구역 안 사진만 따로 보여 준다
#     zone_w, zone_h = x2 - x1, y2 - y1                   # 오른쪽-왼쪽, 아래-위로 구역의 가로·세로를 구해, 설명에 크기를 넣는다
#     text = f"구역 {zone_w}x{zone_h}, 구역 밝기 {cropped.mean():.0f} / 전체 {photo.mean():.0f}"  # ④ 구역 크기와 구역·전체 평균 밝기를 출력 예와 같은 설명 글로 만든다
#     return marked, cropped, text                        # ④ 구역을 그린 사진, 잘라 낸 사진, 설명을 함께 반환한다

# photo = read_rgb("data/cctv_day.png")                    # ⑥ 시험과 화면의 처음 사진으로 쓸 작업장 사진을 RGB로 읽는다
# for name, box in tests.items():                         # ⑥ 정상, 순서 바뀜, 사진 밖, 넓이 0이 되는 네 가지 좌표를 하나씩 꺼내 시험한다
#     marked, cropped, text = show_zone(photo, *box)      # ⑥ 읽은 사진과 그 좌표를 함수에 넣어, 결과 사진과 설명이 맞게 나오는지 확인한다
#     print(f"{name}: {text}")                            # ⑥ 시험 이름과 설명 글을 출력 예와 같은 한 줄로 보여 준다

# with gr.Blocks() as demo:                               # ⑤ 입력과 결과를 한 화면에 나누어 놓을 틀을 만든다
#     gr.Markdown("# 관심 영역 표시")                      # ⑤ gr.Markdown으로 화면 제목을 적어, 무엇을 하는 화면인지 바로 보이게 한다
#     with gr.Row():                                      # ⑤ gr.Row로 왼쪽 입력과 오른쪽 결과를 가로로 나란히 둔다
#         with gr.Column():                               # ⑤ gr.Column으로 사진과 좌표 입력을 왼쪽 세로 칸에 모은다
#             photo_in = gr.Image(value=photo, label="사진")  # ⑤ 관심 구역을 그릴 사진을 올리는 칸을 만들고, 시험 사진을 처음 값으로 둔다
#             x1_in = gr.Number(value=180, precision=0, label="x1")  # ⑤ gr.Number(precision=0)으로 왼쪽 x를 정수로 받게 한다
#             y1_in = gr.Number(value=130, precision=0, label="y1")  # ⑤ 위쪽 y도 정수 입력 칸으로 두어, 소수 좌표가 들어오지 않게 한다
#             x2_in = gr.Number(value=310, precision=0, label="x2")  # ⑤ 오른쪽 x를 정수로 받아, 정상 시험 좌표를 처음 값으로 둔다
#             y2_in = gr.Number(value=225, precision=0, label="y2")  # ⑤ 아래쪽 y를 정수로 받아, 네 좌표만으로 사각형을 정하게 한다
#             button = gr.Button("구역 표시")              # ⑤ 좌표를 다 적은 뒤 결과를 만들 버튼을 둔다
#         with gr.Column():                               # ⑤ gr.Column으로 결과 사진과 설명을 오른쪽 세로 칸에 모은다
#             marked_out = gr.Image(label="구역을 그린 사진")  # ④ 초록 테두리가 그려진 사진을 보여 줄 칸을 만든다
#             crop_out = gr.Image(label="잘라 낸 사진")    # ④ 구역 안만 잘라 낸 사진을 보여 줄 칸을 만든다
#             message = gr.Markdown()                     # ⑤ gr.Markdown으로 구역 크기와 밝기 설명을 보여 줄 칸을 만든다
#     button.click(show_zone, [photo_in, x1_in, y1_in, x2_in, y2_in], [marked_out, crop_out, message])  # ⑤ 버튼을 누르면 사진과 좌표 네 개를 함수에 넣고, 결과 세 가지를 오른쪽에 채운다

# demo.launch()                                           # ⑤ 시험이 끝난 뒤 화면을 켜서, 브라우저에서 관심 구역을 표시해 볼 수 있게 한다

print("===========================================")
# 교수님 정답코드
import cv2
import gradio as gr
# 주어진 데이터 (작업장 사진과 시험할 좌표 x1, y1, x2, y2)
def read_rgb(path):                                    # 사진을 화면과 같은 RGB로 읽기
    return cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)
tests = {"정상": (180, 130, 310, 225), "순서 바뀜": (310, 225, 180, 130),
         "일부가 사진 밖": (250, 180, 400, 300), "모두 사진 밖": (400, 300, 500, 400)}
def show_zone(image, x1, y1, x2, y2):
    if image is None:
        return None, None, "사진을 먼저 올려 주세요"
    if None in (x1, y1, x2, y2):                       # 숫자 칸을 비운 경우
        return None, None, "좌표 네 개를 모두 적어 주세요"
    h, w = image.shape[:2]
    left, right = max(0, min(x1, x2)), min(w, max(x1, x2))     # 작은 값이 왼쪽
    top, bottom = max(0, min(y1, y2)), min(h, max(y1, y2))
    if left >= right or top >= bottom:
        return None, None, f"구역이 사진({w}x{h}) 안에 없습니다"
    view = image.copy()                                # 원본에는 그리지 않는다
    cv2.rectangle(view, (left, top), (right, bottom), (255, 0, 0), 2)
    part = image[top:bottom, left:right]
    text = f"구역 {right - left}x{bottom - top}, 구역 밝기 {part.mean():.0f} / 전체 {image.mean():.0f}"
    return view, part, text
with gr.Blocks(title="관심 영역") as demo:
    gr.Markdown("# 관심 영역 표시")
    with gr.Row():
        with gr.Column(scale=1):                       # 왼쪽 : 입력
            photo = gr.Image(label="사진")
            boxes = [gr.Number(value, label=name, precision=0)
                     for name, value in [("x1", 180), ("y1", 130), ("x2", 310), ("y2", 225)]]
            button = gr.Button("구역 표시", variant="primary")
        with gr.Column(scale=2):                       # 오른쪽 : 결과
            view, part = gr.Image(label="구역 표시"), gr.Image(label="구역만")
            message = gr.Textbox(label="설명")
    button.click(show_zone, [photo] + boxes, [view, part, message])
day = read_rgb("data/cctv_day.png")
for name, box in tests.items():
    print(f"{name}: {show_zone(day, *box)[2]}")
demo.launch()
