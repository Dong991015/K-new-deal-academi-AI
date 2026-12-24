# 슬라이드 29. 종합 실습 - ② 밝기·대비 비교 화면 (학생용)
#
# ■ 문제  밝기와 대비를 조절해 원본과 나란히 비교하고, 야간 사진에 알맞은 설정값을 숫자로 찾는다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - gr.Row, gr.Slider 2개, gr.Image 2개, gr.Textbox
#   - button.click, release, 값을 돌려주는 초기화 버튼
#   - np.clip, mean, std, for문
#
# ■ 할 일
#   ① 대비를 곱하고 밝기를 더하는 함수 만들기
#   ② 평균 밝기, 밝기 차이(표준편차), 잘린 픽셀 비율을 설명으로 반환
#   ③ 원본과 결과를 나란히 놓고 슬라이더 두 개와 버튼 연결
#   ④ '처음 값으로' 버튼 : 밝기 0, 대비 1.0으로 되돌리고 결과 비우기
#   ⑤ 야간 사진에 설정 네 가지를 적용해 표로 출력
#   ⑥ 밝기만 더한 것과 대비를 곱한 것의 차이를 한 줄로 설명
#
# ■ 출력 예
#   밝기   0 대비 1.0: 평균 45, 밝기 차이 14, 잘린 값 0.0%
#   밝기  90 대비 1.0: 평균 135, 밝기 차이 14, 잘린 값 0.0%
#   밝기   0 대비 3.0: 평균 135, 밝기 차이 41, 잘린 값 0.5%
#   밝기  60 대비 4.0: 평균 226, 밝기 차이 37, 잘린 값 33.2%
#   정리: 더하기는 모두 같은 만큼 밝아지고, 곱하기는 밝은 곳과 어두운 곳의 차이까지 커진다.
#   * Running on local URL:  http://127.0.0.1:7860
#   * To create a public link, set `share=True` in `launch()`.
#
# ■ 힌트  (막히면 하나씩 보세요)
#   • 초기화 함수는 값만 돌려주면 된다 : return 0, 1.0, None, ''
#   • 잘린 픽셀 : 0 또는 255가 된 값의 비율
#   • 표준편차가 클수록 밝은 곳과 어두운 곳의 차이가 크다
#   • 슬라이더 범위 : 밝기 -100~100, 대비 0.5~4.0
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

# import cv2
# import numpy as np
# import gradio as gr

# # 주어진 데이터 (야간 사진과 시험할 설정 : 밝기, 대비)
# def read_rgb(path):                                    # 사진을 화면과 같은 RGB로 읽기
#     return cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)

# settings = [(0, 1.0), (90, 1.0), (0, 3.0), (60, 4.0)]

# # 여기에 코드를 작성하세요
# night = read_rgb("data/cctv_night.png")                 # 출력 예의 평균 45가 나오는 야간 사진을 RGB로 읽어, 시험과 화면의 원본으로 둔다

# def adjust_photo(image, brightness, contrast):         # ① 대비를 곱하고 밝기를 더한 뒤, 사진이 담을 수 있는 0~255로 자른다
#     wider = image.astype(np.float32)                   # ① 계산 전에 넓은 실수로 바꿔, uint8이 255를 넘기면 0부터 다시 세는 일을 막는다
#     changed = wider * contrast + brightness            # ① 대비를 먼저 곱하고 밝기를 더해, 문제에서 말한 보정 순서를 지킨다
#     clipped = np.clip(changed, 0, 255)                 # ① np.clip으로 0보다 작거나 255보다 큰 값을 잘라, 너무 어둡거나 하얀 값을 범위 안에 둔다
#     return clipped.astype(np.uint8)                    # ① 화면에 보여 줄 수 있게 다시 0~255 정수 사진으로 바꿔 반환한다

# def describe_result(image):                            # ② 평균 밝기, 밝기 차이, 잘린 값 비율을 한 줄 설명으로 만드는 함수
#     average = image.mean()                             # ② mean으로 사진 전체의 평균 밝기를 구해, 얼마나 밝은지 숫자로 본다
#     spread = image.std()                               # ② std로 표준편차를 구해, 힌트처럼 밝은 곳과 어두운 곳의 차이를 숫자로 본다
#     clipped = ((image == 0) | (image == 255)).mean() * 100  # ② 힌트처럼 0 또는 255가 된 값의 비율(%)을 구해, 잘려 나간 양이 얼마나인지 본다
#     return f"평균 {average:.0f}, 밝기 차이 {spread:.0f}, 잘린 값 {clipped:.1f}%"  # ② 세 숫자를 출력 예와 같은 설명 글로 만들어 반환한다

# def show_compare(brightness, contrast):                # ③ 슬라이더 값을 받아, 결과 사진과 설명을 함께 돌려주는 함수
#     result = adjust_photo(night, brightness, contrast) # ③ 언제나 원본 야간 사진에서 보정해, 슬라이더를 움직여도 이전 결과에 겹치지 않게 한다
#     text = describe_result(result)                     # ③ 보정된 사진의 평균·차이·잘린 비율을 설명 글로 만든다
#     return result, text                                # ③ 화면의 결과 사진 칸과 설명 칸에 넣을 두 값을 함께 반환한다

# def reset_values():                                    # ④ 처음 값으로 되돌릴 때, 화면 칸에 넣을 값만 돌려주는 함수
#     return 0, 1.0, None, ''                            # ④ 힌트처럼 밝기 0, 대비 1.0, 빈 결과 사진, 빈 설명을 반환한다

# for brightness, contrast in settings:                  # ⑤ 주어진 설정 네 가지를 하나씩 꺼내, 같은 야간 사진에 적용한다
#     result = adjust_photo(night, brightness, contrast) # ⑤ 그 밝기와 대비로 사진을 보정해, 표에 넣을 결과 사진을 만든다
#     text = describe_result(result)                     # ⑤ 결과 사진의 평균, 밝기 차이, 잘린 값 비율을 설명 글로 만든다
#     print(f"밝기 {brightness:3} 대비 {contrast}: {text}")  # ⑤ 밝기를 세 칸으로 맞춰, 출력 예와 같은 표 한 줄로 보여 준다
# print("정리: 더하기는 모두 같은 만큼 밝아지고, 곱하기는 밝은 곳과 어두운 곳의 차이까지 커진다.")  # ⑥ 밝기만 더한 것과 대비를 곱한 것의 차이를 출력 예와 같은 한 줄로 설명한다

# with gr.Blocks() as demo:                              # ③ 원본, 결과, 슬라이더, 버튼을 한 화면에 놓을 틀을 만든다
#     with gr.Row():                                     # ③ gr.Row로 원본 사진과 결과 사진을 가로로 나란히 둔다
#         gr.Image(value=night, label="원본 사진")        # ③ gr.Image로 보정 전 야간 사진을 왼쪽에 보여 준다
#         result_out = gr.Image(label="결과 사진")        # ③ gr.Image로 밝기·대비를 적용한 사진을 오른쪽에 보여 준다
#     brightness_in = gr.Slider(-100, 100, value=0, step=1, label="밝기")  # ③ 힌트 범위대로 밝기를 -100~100에서 고르게 하고, 처음 값은 0으로 둔다
#     contrast_in = gr.Slider(0.5, 4.0, value=1.0, step=0.1, label="대비")  # ③ 힌트 범위대로 대비를 0.5~4.0에서 고르게 하고, 처음 값은 1.0으로 둔다
#     apply_btn = gr.Button("적용")                       # ③ 슬라이더 값을 사진에 적용하는 버튼을 만든다
#     reset_btn = gr.Button("처음 값으로")                # ④ 밝기 0, 대비 1.0으로 되돌리는 초기화 버튼을 만든다
#     message = gr.Textbox(label="설명")                  # ③ gr.Textbox로 평균, 밝기 차이, 잘린 값 비율 설명을 보여 줄 칸을 만든다
#     apply_btn.click(show_compare, [brightness_in, contrast_in], [result_out, message])  # ③ 적용 버튼을 누르면 두 슬라이더 값으로 결과 사진과 설명을 채운다
#     brightness_in.release(show_compare, [brightness_in, contrast_in], [result_out, message])  # ③ 밝기 슬라이더를 놓아도 같은 함수를 실행해, 결과가 바로 바뀌게 한다
#     contrast_in.release(show_compare, [brightness_in, contrast_in], [result_out, message])  # ③ 대비 슬라이더를 놓아도 같은 함수를 실행해, 결과가 바로 바뀌게 한다
#     reset_btn.click(reset_values, None, [brightness_in, contrast_in, result_out, message])  # ④ 초기화 버튼을 누르면 돌려받은 값으로 슬라이더를 되돌리고 결과와 설명을 비운다

# demo.launch()                                           # ③ 표를 출력한 뒤 화면을 켜서, 슬라이더로 밝기·대비를 비교해 볼 수 있게 한다

print("===========================================")
# 교수님 정답코드
import cv2
import numpy as np
import gradio as gr
# 주어진 데이터 (야간 사진과 시험할 설정 : 밝기, 대비)
def read_rgb(path):                                    # 사진을 화면과 같은 RGB로 읽기
    return cv2.cvtColor(cv2.imread(path), cv2.COLOR_BGR2RGB)
settings = [(0, 1.0), (90, 1.0), (0, 3.0), (60, 4.0)]
def compare(image, brightness, contrast):
    if image is None:
        return None, "사진을 먼저 올려 주세요"
    result = np.clip(image.astype(float) * contrast + brightness, 0, 255).astype(np.uint8)
    cut = ((result == 0) | (result == 255)).mean() * 100       # 끝에 닿은 값의 비율
    return result, f"평균 {result.mean():.0f}, 밝기 차이 {result.std():.0f}, 잘린 값 {cut:.1f}%"

def reset():                                           # 슬라이더 두 개, 결과, 설명
    return 0, 1.0, None, ""
with gr.Blocks(title="밝기와 대비") as demo:
    gr.Markdown("# 밝기·대비 비교")
    with gr.Row():
        photo, output = gr.Image(label="원본"), gr.Image(label="결과")
    with gr.Row():
        bright = gr.Slider(-100, 100, value=0, step=5, label="밝기 (더하기)")
        contrast = gr.Slider(0.5, 4.0, value=1.0, step=0.1, label="대비 (곱하기)")
    with gr.Row():
        button, clear = gr.Button("적용", variant="primary"), gr.Button("처음 값으로")
    message = gr.Textbox(label="설명")
    inputs, outputs = [photo, bright, contrast], [output, message]
    button.click(compare, inputs, outputs)
    bright.release(compare, inputs, outputs)           # 슬라이더 두 개도 같은 함수
    contrast.release(compare, inputs, outputs)
    clear.click(reset, None, [bright, contrast, output, message])
night = read_rgb("data/cctv_night.png")
for b, c in settings:
    print(f"밝기 {b:3} 대비 {c}: {compare(night, b, c)[1]}")
print("정리: 더하기는 모두 같은 만큼 밝아지고, 곱하기는 밝은 곳과 어두운 곳의 차이까지 커진다.")
demo.launch()