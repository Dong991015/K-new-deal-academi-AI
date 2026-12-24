# 슬라이드 20. 실습 - 밝기 보정 화면 만들기 (학생용)
#
# ■ 문제  사진과 밝기 값을 받아 결과 사진과 설명을 보여 주고, 너무 밝아져 하얗게 된 픽셀이 얼마나 되는지 알린다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - gr.Blocks, gr.Image, gr.Slider, gr.Button, gr.Textbox
#   - button.click, slider.release
#   - astype, np.clip, mean, None 확인
#
# ■ 할 일
#   ① 밝기를 더하는 함수 : 결과 사진과 설명 글을 함께 반환
#   ② 설명에 평균 밝기 변화와 하얗게 된 픽셀의 비율(%) 넣기
#   ③ 사진이 없으면 결과를 비우고 안내 문구 반환
#   ④ 사진, 슬라이더, 버튼, 결과 사진, 설명을 배치하고 버튼과 슬라이더에 함수 연결
#   ⑤ 화면을 켜기 전에 주간·야간 사진으로 함수부터 시험
#
# ■ 출력 예
#   data/cctv_night.png +60: 평균 밝기 45 → 105, 하얗게 된 픽셀 0.0%
#   data/cctv_day.png +60: 평균 밝기 137 → 194, 하얗게 된 픽셀 3.9%
#   data/cctv_day.png +100: 평균 밝기 137 → 229, 하얗게 된 픽셀 24.4%
#   사진 없음: (None, '사진을 먼저 올려 주세요')
#   * Running on local URL:  http://127.0.0.1:7860
#   * To create a public link, set `share=True` in `launch()`.
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import cv2
import numpy as np
import gradio as gr

# 주어진 데이터 (작업장 사진과 시험할 밝기 값)
def read_rgb(path):                                    # 사진을 화면과 같은 RGB로 읽기
    return cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)

tests = [("data/cctv_night.png", 60), ("data/cctv_day.png", 60), ("data/cctv_day.png", 100)]

# 여기에 코드를 작성하세요
def add_brightness(photo, amount):                      # ① 사진과 밝기 값을 받아, 결과 사진과 설명 글을 함께 돌려주는 함수
    if photo is None:                                   # ③ 올린 사진이 없으면 photo가 None이므로, 계산하기 전에 먼저 확인한다
        return None, "사진을 먼저 올려 주세요"           # ③ 결과 사진은 비우고, 출력 예와 같은 안내 문구를 돌려준다
    before = photo.mean()                               # ② mean으로 보정 전 사진의 평균 밝기를 구해, 나중에 얼마나 밝아졌는지 비교한다
    bright = np.clip(photo.astype(np.int16) + amount, 0, 255).astype(np.uint8)  # ① astype으로 계산용 정수로 바꾼 뒤 밝기를 더하고, np.clip으로 0~255 밖으로 나간 값을 자른다
    after = bright.mean()                               # ② 밝기를 더한 결과 사진의 평균 밝기를 구해, 보정 전과 나란히 보여 준다
    white = ((bright[:, :, 0] == 255) & (bright[:, :, 1] == 255) & (bright[:, :, 2] == 255)).mean() * 100  # ② 빨강·초록·파랑이 모두 255인 칸을 하얗게 된 픽셀로 보고, 전체에서 차지하는 비율(%)을 구한다
    text = f"평균 밝기 {before:.0f} → {after:.0f}, 하얗게 된 픽셀 {white:.1f}%"  # ② 평균 밝기 변화와 하얀 픽셀 비율을 출력 예와 같은 설명 글로 만든다
    return bright, text                                 # ① 화면과 시험에 쓰도록 결과 사진과 설명 글을 함께 반환한다

for path, value in tests:                               # ⑤ 화면을 켜기 전에, 주어진 주간·야간 사진과 밝기 값을 하나씩 꺼내 함수부터 시험한다
    photo = read_rgb(path)                              # ⑤ 시험 사진을 화면과 같은 RGB로 읽어, 함수에 넣을 사진 배열을 만든다
    result, text = add_brightness(photo, value)         # ⑤ 읽은 사진과 밝기 값을 함수에 넣어, 결과 사진과 설명이 맞게 나오는지 확인한다
    print(f"{path} +{value}: {text}")                    # ⑤ 파일 이름, 더한 밝기, 설명 글을 출력 예와 같은 한 줄로 보여 준다
print("사진 없음:", add_brightness(None, 60))            # ⑤ 사진을 올리지 않은 경우 None을 넣어, 안내 문구가 나오는지 확인한다

with gr.Blocks() as demo:                               # ④ gr.Blocks로 사진, 슬라이더, 버튼, 결과를 한 화면에 배치할 틀을 만든다
    photo_in = gr.Image(label="사진")                    # ④ gr.Image로 밝기를 바꿀 사진을 올리는 칸을 만든다
    amount = gr.Slider(0, 100, value=60, step=1, label="밝기")  # ④ gr.Slider로 더할 밝기를 0~100에서 고르게 하고, 시험 값 60을 처음 값으로 둔다
    button = gr.Button("밝기 보정")                      # ④ gr.Button으로 밝기 보정을 실행하는 버튼을 만든다
    photo_out = gr.Image(label="결과 사진")              # ④ gr.Image로 밝기를 더한 결과 사진을 보여 줄 칸을 만든다
    message = gr.Textbox(label="설명")                   # ④ gr.Textbox로 평균 밝기 변화와 하얀 픽셀 비율 설명을 보여 줄 칸을 만든다
    button.click(add_brightness, [photo_in, amount], [photo_out, message])  # ④ 버튼을 누르면 사진과 슬라이더 값을 함수에 넣고, 결과 사진과 설명을 화면에 채운다
    amount.release(add_brightness, [photo_in, amount], [photo_out, message])  # ④ 슬라이더를 놓아도 같은 함수를 실행해, 버튼을 누르지 않아도 결과가 바로 바뀌게 한다

demo.launch()                                           # ④ 시험이 끝난 뒤 화면을 켜서, 브라우저에서 밝기 보정을 해 볼 수 있게 한다

print("================================================")
# 흥수코드
# import cv2
# import numpy as np
# import gradio as gr
# # 영상 처리(OpenCV), 배열 연산(NumPy), 웹 화면 구성(Gradio) 라이브러리 불러오기

# def read_rgb(path):                                    # 사진을 화면과 같은 RGB로 읽기
#     return cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)
# # OpenCV 기본 색상 순서(BGR)를 Gradio/일반 화면용(RGB)으로 변환해 반환

# tests = [("Day18/data/cctv_night.png", 60), ("Day18/data/cctv_day.png", 60), ("Day18/data/cctv_day.png", 100)]
# # 화면을 띄우기 전에 함수를 미리 검증할 (파일 경로, 밝기 변화량) 테스트 목록

# def adjust_brightness(image, delta):
# # 사진과 밝기 보정값을 받아 결과 이미지와 설명 문자열을 반환하는 함수 정의

#     if image is None:                                   # 사진이 없으면
#         return None, "사진을 먼저 올려 주세요"
#     # 입력 이미지가 비어 있을 때 결과도 None으로 두고 안내 문구 반환

#     before_mean = image.mean()                          # 보정 전 평균 밝기
#     # 원본 배열의 전체 평균 밝기 계산

#     adjusted = np.clip(image.astype(np.int16) + int(delta), 0, 255).astype(np.uint8)
#     # 오버플로우 방지를 위해 int16으로 밝기를 더한 뒤 0~255로 자르고 다시 uint8로 변환

#     after_mean = adjusted.mean()                        # 보정 후 평균 밝기
#     # 밝기 보정 후 결과 배열의 평균 밝기 계산

#     white_pixels = (adjusted == 255).mean() * 100       # 하얗게 된(255) 픽셀 비율(%)
#     # 최댓값(255)에 도달해 하얗게 뭉개진 요소의 비율을 백분율로 계산

#     text = f"평균 밝기 {before_mean:.0f} → {after_mean:.0f}, 하얗게 된 픽셀 {white_pixels:.1f}%"
#     # 출력 예 형식에 맞춰 평균 밝기 변화와 하얗게 된 픽셀 비율 문장 생성

#     return adjusted, text
#     # 보정된 결과 사진과 설명 문장을 함께 반환

# for path, delta in tests:
# # 미리 정해 둔 주간·야간 테스트 케이스를 하나씩 순회

#     img = read_rgb(path)
#     # 테스트용 이미지를 RGB 배열로 읽기

#     _, msg = adjust_brightness(img, delta)
#     # 결과 이미지는 버리고(_) 설명 문장(msg)만 받기

#     print(f"{path} {delta:+d}: {msg}")
#     # 부호(+/-)를 포함한 밝기 값과 함께 테스트 결과 출력

# print("사진 없음:", adjust_brightness(None, 60))
# # 이미지가 없을 때의 예외 처리 반환값 확인

# with gr.Blocks() as demo:
# # Gradio 화면 레이아웃 컨테이너 시작

#     input_img = gr.Image(label="사진", type="numpy")
#     # 원본 사진을 올리는 입력 컴포넌트(NumPy 배열로 받음)

#     brightness = gr.Slider(minimum=-100, maximum=150, value=0, step=1, label="밝기")
#     # -100부터 150까지 1 단위로 조절하는 밝기 슬라이더 생성

#     run_btn = gr.Button("적용")
#     # 수동으로 보정을 실행하는 버튼 생성

#     output_img = gr.Image(label="결과 사진", type="numpy")
#     # 보정된 사진을 보여 주는 출력 컴포넌트

#     desc = gr.Textbox(label="설명")
#     # 평균 밝기 변화와 하얗게 된 픽셀 비율을 표시하는 텍스트 상자

#     run_btn.click(
#         fn=adjust_brightness,
#         inputs=[input_img, brightness],
#         outputs=[output_img, desc],
#     )
#     # '적용' 버튼 클릭 시 adjust_brightness를 실행하고 결과 사진·설명을 갱신

#     brightness.release(
#         fn=adjust_brightness,
#         inputs=[input_img, brightness],
#         outputs=[output_img, desc],
#     )
#     # 슬라이더에서 마우스를 뗐을 때도 adjust_brightness를 실행해 결과 갱신

# demo.launch()
# # 로컬 웹 서버를 띄워 Gradio 화면 실행