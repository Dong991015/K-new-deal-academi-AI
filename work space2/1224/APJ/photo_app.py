# 슬라이드 35. 종합 실습 - ⑤ 사진 분석 화면 (학생용)
#
# ■ 문제  사진을 올리고 밝기, 대비, 구역을 고르면 결과 사진과 설명이 나오는 화면을 설계안대로 완성한다
#
# ■ 사용할 것  (AI에게 요청할 때 이 범위 안에서만 쓰라고 조건을 주세요)
#   - from photo_tools import ... (종합 실습 ①)
#   - gr.Blocks, Row, Column, Examples, Dropdown, Slider, Button
#   - click, release, change, cv2.imwrite, os.path.join
#
# ■ 할 일
#   ① photo_tools의 함수만 불러 쓰고, 이 파일에는 화면과 연결만 두기
#   ② analyze : 밝기 보정 → 구역 표시 → 설명 세 줄 반환
#   ③ 왼쪽에 사진·슬라이더 2개·구역·버튼, 오른쪽에 결과 사진·구역 사진·설명 배치
#   ④ 예시 사진 두 장(주간, 야간)을 눌러 바로 쓸 수 있게 하기
#   ⑤ 사진이 바뀌거나 지워지면 이전 결과 비우기
#   ⑥ '결과 저장' 버튼 : 결과 사진을 result.png로 저장, 결과가 없으면 이유 표시
#   ⑦ 설계안의 부품이 화면에 모두 있는지 하나씩 비교
#
# ■ 출력 예
#   [data/cctv_day.png / 밝기 0 / 대비 1.0]
#   사진 320x240, 평균 밝기 137 → 137
#   위험구역 130x95, 구역 밝기 105
#   밝기가 충분합니다
#   [data/cctv_night.png / 밝기 0 / 대비 1.0]
#   사진 320x240, 평균 밝기 45 → 45
#   위험구역 130x95, 구역 밝기 34
#   보기 어려운 어두운 사진입니다
#   [data/cctv_night.png / 밝기 20 / 대비 2.5]
#   사진 320x240, 평균 밝기 45 → 132
#   위험구역 130x95, 구역 밝기 106
#   밝기가 충분합니다
#   사진 없음: 사진을 먼저 올려 주세요
#   저장할 결과가 없습니다. 먼저 분석해 주세요
#   * Running on local URL:  http://127.0.0.1:7860
#   * To create a public link, set `share=True` in `launch()`.
#
# ■ 힌트  (막히면 하나씩 보세요)
#   • 구역은 원본 좌표로 자르고, 밝기는 보정한 사진에서 잰다
#   • gr.Examples([[경로], [경로]], inputs=photo)
#   • 저장 전에 RGB를 BGR로 : cv2.cvtColor(image, cv2.COLOR_RGB2BGR)
#   • photo.change(비우는 함수, None, 출력 목록)
#
# ■ 제출  AI가 만든 코드는 줄마다 자기 말로 주석을 단다

import os
import cv2
import gradio as gr

# 주어진 데이터 (예시 사진, 구역 설정 파일, 저장 폴더)
SAMPLES = ["data/cctv_day.png", "data/cctv_night.png"]
CONFIG = "data/zone_config.json"
FOLDER = os.path.join("safety_note", "day18")
os.makedirs(FOLDER, exist_ok=True)

# 여기에 코드를 작성하세요
from photo_tools import adjust, draw_zone, fit_zone, load_zones, read_photo  # ① 사진 처리는 photo_tools 함수만 불러, 이 파일에는 화면과 연결만 둔다

zones, base_size = load_zones(CONFIG)                  # ① 설정 파일에서 구역 이름과 기준 크기를 읽어, 선택 목록과 좌표 맞춤에 쓴다
zone_names = list(zones.keys())                        # ① 딕셔너리 키만 모아, 화면에 고를 구역 이름 목록을 만든다


def judge_light(mean_value):                           # ② 보정한 사진의 평균 밝기를 보고, 보기 쉬운지 한 줄로 알려 주는 함수
    if mean_value < 80:                                # ② 평균이 80보다 작으면 야간처럼 어두워, 사람이 보기 어렵다고 판단한다
        return "보기 어려운 어두운 사진입니다"          # ② 출력 예의 어두운 사진 안내 글을 그대로 돌려준다
    return "밝기가 충분합니다"                          # ② 평균이 80 이상이면 출력 예처럼 밝기가 충분하다고 돌려준다


def analyze(image, brightness, contrast, zone_name):   # ② 밝기 보정 → 구역 표시 → 설명 세 줄을 돌려주는 함수
    if image is None:                                  # ② 올린 사진이 없으면 계산하지 않고, 먼저 사진을 올리라고 안내한다
        return None, None, "사진을 먼저 올려 주세요"    # ② 결과 사진 두 장은 비우고, 출력 예와 같은 안내 글을 반환한다
    before = image.mean()                              # ② 보정 전 평균 밝기를 구해, 설명 첫 줄의 앞 숫자로 쓴다
    fixed = adjust(image, brightness, contrast)        # ② photo_tools.adjust로 대비를 곱하고 밝기를 더해, 보정한 사진을 만든다
    after = fixed.mean()                               # ② 보정한 사진의 평균 밝기를 구해, 설명 첫 줄의 뒤 숫자로 쓴다
    box = fit_zone(zones[zone_name], base_size, image)  # ② 힌트처럼 원본 사진 크기에 맞춰 구역 좌표를 늘리거나 줄인다
    marked, cropped = draw_zone(fixed, box)            # ② 보정한 사진에 구역을 그리고, 같은 좌표로 구역만 잘라 낸다
    height, width = image.shape[:2]                    # ② 사진 크기는 (세로, 가로)라서, 설명에 넣을 가로·세로를 다시 읽는다
    zone_h, zone_w = cropped.shape[:2]                 # ② 잘라 낸 사진 크기로 구역의 가로·세로를 구한다
    zone_bright = cropped.mean()                       # ② 힌트처럼 밝기는 보정한 사진에서 자른 구역의 평균으로 잰다
    line1 = f"사진 {width}x{height}, 평균 밝기 {before:.0f} → {after:.0f}"  # ② 사진 크기와 보정 전후 평균을 출력 예와 같은 첫 줄로 만든다
    line2 = f"{zone_name} {zone_w}x{zone_h}, 구역 밝기 {zone_bright:.0f}"  # ② 고른 구역 이름, 크기, 구역 밝기를 출력 예와 같은 둘째 줄로 만든다
    line3 = judge_light(after)                         # ② 보정한 사진의 평균 밝기로 셋째 줄 안내 글을 고른다
    return marked, cropped, f"{line1}\n{line2}\n{line3}"  # ② 결과 사진, 구역 사진, 설명 세 줄을 함께 반환한다


def clear_outputs():                                   # ⑤ 사진이 바뀌거나 지워질 때, 이전 결과를 비우는 함수
    return None, None, "", ""                          # ⑤ 결과 사진, 구역 사진, 설명, 저장 안내를 모두 빈 값으로 돌려준다


def save_result(image):                                # ⑥ 결과 사진을 result.png로 저장하고, 없으면 이유를 돌려주는 함수
    if image is None:                                  # ⑥ 아직 분석하지 않아 결과 사진이 없으면 저장하지 않는다
        return "저장할 결과가 없습니다. 먼저 분석해 주세요"  # ⑥ 출력 예와 같은 이유로, 먼저 분석하라고 알려 준다
    save_path = os.path.join(FOLDER, "result.png")     # ⑥ os.path.join으로 저장 폴더와 result.png를 이어, 저장 위치를 만든다
    bgr = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)       # ⑥ 힌트처럼 저장 전에 RGB를 BGR로 바꿔, OpenCV가 색을 바로 저장하게 한다
    cv2.imwrite(save_path, bgr)                        # ⑥ cv2.imwrite로 결과 사진을 result.png 파일로 저장한다
    return f"저장했습니다: {save_path}"                 # ⑥ 어디에 저장했는지 화면 안내 글로 돌려준다


for path in SAMPLES:                                   # 출력 예처럼 주간·야간 예시 사진을 하나씩 꺼내 먼저 시험한다
    sample = read_photo(path)                          # ① photo_tools.read_photo로 예시 사진을 RGB로 읽는다
    marked, cropped, text = analyze(sample, 0, 1.0, zone_names[0])  # ② 밝기 0, 대비 1.0, 첫 구역으로 분석해 출력 예와 같은 조건을 만든다
    print(f"[{path} / 밝기 0 / 대비 1.0]")              # 출력 예와 같은 머리줄로 어떤 사진과 설정인지 보여 준다
    print(text)                                        # ② 설명 세 줄을 그대로 출력해, 출력 예와 같은지 확인한다

night = read_photo(SAMPLES[1])                         # 출력 예의 세 번째 시험을 위해 야간 사진을 다시 읽는다
marked, cropped, text = analyze(night, 20, 2.5, zone_names[0])  # ② 밝기 20, 대비 2.5로 야간 사진을 보정해, 어두움이 풀리는지 본다
print(f"[{SAMPLES[1]} / 밝기 20 / 대비 2.5]")           # 출력 예와 같은 머리줄로 바꾼 밝기·대비를 보여 준다
print(text)                                            # ② 보정 뒤 설명 세 줄을 출력 예와 같게 보여 준다
print("사진 없음:", analyze(None, 0, 1.0, zone_names[0])[2])  # 사진을 올리지 않은 경우를 넣어, 출력 예와 같은 안내가 나오는지 확인한다
print(save_result(None))                               # ⑥ 결과 없이 저장을 시켜, 출력 예와 같은 이유가 나오는지 확인한다

with gr.Blocks() as demo:                              # ③ gr.Blocks로 입력과 결과를 한 화면에 나누어 놓을 틀을 만든다
    with gr.Row():                                     # ③ gr.Row로 왼쪽 입력과 오른쪽 결과를 가로로 나란히 둔다
        with gr.Column():                              # ③ gr.Column으로 사진, 슬라이더, 구역, 버튼을 왼쪽 세로 칸에 모은다
            photo = gr.Image(label="사진")              # ③ 분석할 사진을 올리는 칸을 왼쪽에 둔다
            brightness = gr.Slider(-100, 100, value=0, step=1, label="밝기")  # ③ 밝기 슬라이더를 -100~100에서 고르게 하고, 처음 값은 0으로 둔다
            contrast = gr.Slider(0.5, 4.0, value=1.0, step=0.1, label="대비")  # ③ 대비 슬라이더를 0.5~4.0에서 고르게 하고, 처음 값은 1.0으로 둔다
            zone = gr.Dropdown(choices=zone_names, value=zone_names[0], label="구역")  # ③ gr.Dropdown으로 설정 파일의 구역 이름을 고르게 한다
            analyze_btn = gr.Button("분석하기")         # ③ 사진, 밝기, 대비, 구역을 적용해 결과를 만드는 버튼을 둔다
            save_btn = gr.Button("결과 저장")           # ⑥ 결과 사진을 result.png로 저장하는 버튼을 둔다
            gr.Examples([[SAMPLES[0]], [SAMPLES[1]]], inputs=photo)  # ④ 힌트처럼 주간·야간 예시 사진을 눌러 바로 넣을 수 있게 한다
        with gr.Column():                              # ③ gr.Column으로 결과 사진, 구역 사진, 설명을 오른쪽 세로 칸에 모은다
            result = gr.Image(label="결과 사진")        # ③ 밝기를 보정하고 구역을 그린 사진을 보여 줄 칸을 만든다
            crop = gr.Image(label="구역 사진")          # ③ 고른 구역만 잘라 낸 사진을 보여 줄 칸을 만든다
            message = gr.Textbox(label="설명")          # ③ 설명 세 줄을 보여 줄 글자 칸을 만든다
            save_msg = gr.Textbox(label="저장 안내")    # ⑥ 저장했는지, 왜 저장하지 못했는지 보여 줄 글자 칸을 만든다
    inputs = [photo, brightness, contrast, zone]       # ③ 분석에 필요한 사진, 밝기, 대비, 구역을 한 목록으로 묶는다
    outputs = [result, crop, message]                  # ③ 분석 결과인 결과 사진, 구역 사진, 설명을 한 목록으로 묶는다
    analyze_btn.click(analyze, inputs, outputs)        # ③ 분석하기 버튼을 누르면 analyze를 실행해 오른쪽 결과를 채운다
    brightness.release(analyze, inputs, outputs)       # ③ 밝기 슬라이더를 놓아도 같은 분석을 다시 해, 결과가 바로 바뀌게 한다
    contrast.release(analyze, inputs, outputs)         # ③ 대비 슬라이더를 놓아도 같은 분석을 다시 해, 결과가 바로 바뀌게 한다
    zone.change(analyze, inputs, outputs)              # ③ 구역을 바꾸면 버튼 없이 바로 다시 분석해, 고른 구역이 결과에 반영되게 한다
    photo.change(clear_outputs, None, [result, crop, message, save_msg])  # ⑤ 힌트처럼 사진이 바뀌거나 지워지면 이전 결과를 비운다
    save_btn.click(save_result, result, save_msg)      # ⑥ 결과 저장 버튼을 누르면 결과 사진을 저장하거나, 없으면 이유를 보여 준다

demo.launch()                                           # 시험을 마친 뒤 화면을 켜서, 예시 사진으로 분석을 해 볼 수 있게 한다

print("===========================================")
# 교수님 정답코드

import os
import cv2
import gradio as gr
# 주어진 데이터 (예시 사진, 구역 설정 파일, 저장 폴더)
SAMPLES = ["data/cctv_day.png", "data/cctv_night.png"]
CONFIG = "data/zone_config.json"
FOLDER = os.path.join("safety_note", "day18")
os.makedirs(FOLDER, exist_ok=True)
from photo_tools import read_photo, adjust, load_zones, fit_zone, draw_zone
zones, base = load_zones(CONFIG)
def analyze(image, brightness, contrast, name):
    if image is None:
        return None, None, "사진을 먼저 올려 주세요"
    bright = adjust(image, brightness, contrast)       # 언제나 원본에서 시작
    view, part = draw_zone(bright, fit_zone(zones[name], base, image))
    lines = [f"사진 {image.shape[1]}x{image.shape[0]}, 평균 밝기 {image.mean():.0f} → {bright.mean():.0f}",
             f"{name} {part.shape[1]}x{part.shape[0]}, 구역 밝기 {part.mean():.0f}",
             "보기 어려운 어두운 사진입니다" if bright.mean() < 80 else "밝기가 충분합니다"]
    return view, part, "\n".join(lines)
def clear():                                           # 이전 결과 비우기
    return None, None, ""
def save(view):
    if view is None:
        return "저장할 결과가 없습니다. 먼저 분석해 주세요"
    path = os.path.join(FOLDER, "result.png")
    done = cv2.imwrite(path, cv2.cvtColor(view, cv2.COLOR_RGB2BGR))          # 저장은 BGR로
    return "저장: result.png" if done else "저장하지 못했습니다"

with gr.Blocks(title="사진 분석") as demo:
    gr.Markdown("# 작업장 사진 분석")
    with gr.Row():
        with gr.Column(scale=1):                       # 왼쪽 : 입력
            photo = gr.Image(label="사진")
            gr.Examples([[p] for p in SAMPLES], inputs=photo, label="예시 사진")
            level = gr.Slider(-100, 100, value=0, step=5, label="밝기")
            contrast = gr.Slider(0.5, 4.0, value=1.0, step=0.1, label="대비")
            zone = gr.Dropdown(list(zones), value="위험구역", label="구역")
            button = gr.Button("분석하기", variant="primary")
        with gr.Column(scale=2):                       # 오른쪽 : 결과
            view = gr.Image(label="결과 사진", interactive=False)     # 보여 주기만 하는 칸
            part = gr.Image(label="구역 사진")
            message = gr.Textbox(label="설명", lines=3)
            keep = gr.Button("결과 저장")
    inputs, outputs = [photo, level, contrast, zone], [view, part, message]
    button.click(analyze, inputs, outputs)
    level.release(analyze, inputs, outputs)
    contrast.release(analyze, inputs, outputs)
    zone.change(analyze, inputs, outputs)
    photo.change(clear, None, outputs)                 # 새 사진이면 비운다
    keep.click(save, view, message)
if __name__ == "__main__":
    for path, b, c in [(SAMPLES[0], 0, 1.0), (SAMPLES[1], 0, 1.0), (SAMPLES[1], 20, 2.5)]:
        print(f"[{path} / 밝기 {b} / 대비 {c}]")
        print(analyze(read_photo(path), b, c, "위험구역")[2])
    print("사진 없음:", analyze(None, 0, 1.0, "위험구역")[2])
    print(save(None))
    demo.launch()