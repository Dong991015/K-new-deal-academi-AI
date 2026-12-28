import os
# 운영체제에서 파일 경로를 확인하기 위해 불러옵니다.

import cv2
# 사진 읽기, 빨간 선 그리기, 픽셀 변화 계산을 위해 OpenCV를 불러옵니다.

import gradio as gr
# 웹 브라우저 화면(버튼, 이미지, 팝업형 그룹, 표)을 만들기 위해 Gradio를 불러옵니다.

import numpy as np
# 이미지를 숫자 배열로 다루고 마스크(영역)를 만들기 위해 NumPy를 불러옵니다.

import pandas as pd
# 객체별 누적 횟수를 표 형태로 관리하기 위해 Pandas를 불러옵니다.

import plotly.graph_objects as go
# 누적 횟수를 그래프로 시각화하기 위해 Plotly를 불러옵니다.

from PIL import Image
# Gradio 이미지와 NumPy 배열 간 호환을 위해 불러옵니다.

IMAGE_FILES = [
    r"C:\CURSOR MAIN\work space2\1228\test\cctv_1.jpg",
    r"C:\CURSOR MAIN\work space2\1228\test\cctv_2.jpg",
]
# 지정된 C드라이브 폴더 안의 cctv_1.jpg, cctv_2.jpg를 순서대로 불러옵니다.

CATEGORIES = ["바람", "고라니", "멧돼지", "미상인원", "확인불가"]
# 알림 문구창에서 선택할 객체 목록을 미리 정의합니다.

PIXEL_DIFF_THRESHOLD = 28
# 두 사진의 픽셀 밝기 차이가 이 값보다 크면 변화가 있다고 판단합니다.

CHANGED_RATIO_THRESHOLD = 0.015
# 감지구역 전체 픽셀 중 1.5% 이상 변했을 때 '미상반응 식별'을 띄웁니다.

DARK_CSS = """
html, body, .gradio-container {
    background-color: #09090b !important;
    color: #f4f4f5 !important;
}
.gr-group, .gr-box, .gr-panel {
    background-color: #111114 !important;
    border-color: #27272a !important;
}
"""
# 전체 웹 화면과 카드 영역을 블랙 톤으로 고정하기 위한 CSS입니다.


def load_images():
    # CCTV 사진 목록을 읽어 RGB 배열 리스트로 반환하는 함수입니다.
    frames = []
    # 불러온 사진들을 저장할 빈 리스트를 만듭니다.

    for path in IMAGE_FILES:
        # 사진 파일 경로를 하나씩 꺼냅니다.
        if os.path.exists(path):
            # 실제 파일이 존재하는지 먼저 확인합니다.
            bgr = cv2.imread(path)
            # OpenCV로 이미지를 읽습니다(기본 색상이 BGR입니다).
            rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
            # 화면 표시와 일관성을 맞추기 위해 RGB로 변환합니다.
            frames.append(rgb)
            # 변환한 사진을 리스트에 추가합니다.
        else:
            # 파일이 없을 때를 대비해 안내용 회색 화면을 만듭니다.
            placeholder = np.full((720, 1280, 3), 60, dtype=np.uint8)
            # 1280x720 크기의 어두운 회색 배경을 생성합니다.
            cv2.putText(
                placeholder,
                f"Missing: {path}",
                (60, 360),
                cv2.FONT_HERSHEY_SIMPLEX,
                1.5,
                (255, 80, 80),
                3,
            )
            # 어떤 파일이 없는지 화면에 글씨로 적습니다.
            frames.append(placeholder)
            # 대체 화면을 리스트에 넣습니다.

    return frames
    # 완성된 사진 리스트를 돌려줍니다.


FRAMES = load_images()
# 앱 시작 시 CCTV 사진들을 한 번만 불러옵니다.


def create_empty_counts_df():
    # 초기 누적 횟수 표(DataFrame)를 만드는 함수입니다.
    return pd.DataFrame(
        {"구분": CATEGORIES, "누적횟수": [0 for _ in CATEGORIES]}
    )
    # 5개 항목의 누적횟수를 모두 0으로 초기화한 표를 반환합니다.


def make_chart(df):
    # 누적 횟수 표를 Plotly 막대그래프로 변환하는 함수입니다.
    fig = go.Figure(
        data=[go.Bar(x=df["구분"], y=df["누적횟수"], marker_color="#ef4444")]
    )
    # 객체 구분을 x축, 누적횟수를 y축으로 하는 빨간 계열 막대그래프를 만듭니다.
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#111114",
        plot_bgcolor="#18181b",
        font=dict(color="#f4f4f5"),
        title="객체별 누적 식별 횟수",
        xaxis_title="식별 객체",
        yaxis_title="누적 횟수",
        height=280,
        margin=dict(l=20, r=20, t=45, b=20),
    )
    # 블랙 테마에 어울리도록 그래프 배경과 글자색, 여백을 정리합니다.
    return fig
    # 완성된 그래프 객체를 반환합니다.


def draw_overlay(frame_idx, points, closed):
    # 원본 CCTV 사진 위에 현재 찍은 좌표와 빨간색 감지구역 테두리를 그립니다.
    canvas = FRAMES[frame_idx].copy()
    # 원본 사진이 훼손되지 않도록 복사본을 만듭니다.

    if len(points) > 0:
        # 찍어둔 좌표가 1개 이상 있을 때만 선과 점을 그립니다.
        pts = np.array(points, dtype=np.int32)
        # OpenCV 그리기 함수가 요구하는 정수 좌표 배열로 바꿉니다.

        for i in range(1, len(pts)):
            # 두 번째 좌표부터 직전 좌표와 빨간 선으로 잇습니다.
            cv2.line(canvas, tuple(pts[i - 1]), tuple(pts[i]), (255, 0, 0), 3)
            # 두께 3의 빨간색 선분을 그립니다.

        if closed and len(pts) >= 3:
            # 구역이 완성(닫힘)되었고 꼭짓점이 3개 이상이면 다각형을 닫습니다.
            cv2.polylines(canvas, [pts], isClosed=True, color=(255, 0, 0), thickness=3)
            # 첫 좌표와 마지막 좌표를 이어 빨간 테두리를 완성합니다.

            mask = np.zeros(canvas.shape[:2], dtype=np.uint8)
            # 감지구역 내부를 살짝 칠하기 위한 빈 마스크를 만듭니다.
            cv2.fillPoly(mask, [pts], 255)
            # 다각형 내부를 255로 채웁니다.
            red_tint = canvas.copy()
            # 반투명 효과를 줄 복사본을 만듭니다.
            red_tint[mask == 255] = (255, 90, 90)
            # 감지구역 내부에 연한 빨간색을 입힙니다.
            canvas = cv2.addWeighted(red_tint, 0.18, canvas, 0.82, 0)
            # 원본과 섞어 시야를 해치지 않는 반투명 영역으로 만듭니다.

        for idx, (x, y) in enumerate(pts):
            # 각 꼭짓점 위치에 점을 찍어 사용자가 위치를 확인하게 합니다.
            cv2.circle(canvas, (int(x), int(y)), 6, (255, 0, 0), -1)
            # 빨간색 원형 마커를 그립니다.
            cv2.putText(
                canvas,
                str(idx + 1),
                (int(x) + 8, int(y) - 8),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 0),
                2,
            )
            # 몇 번째로 찍은 좌표인지 번호를 표시합니다.

    return Image.fromarray(canvas)
    # Gradio 이미지 컴포넌트에 넘길 수 있도록 PIL 이미지로 변환합니다.


def detect_motion_in_roi(prev_idx, curr_idx, points, closed):
    # 이전 사진과 현재 사진 사이 감지구역 내 픽셀 변화를 계산합니다.
    if not closed or len(points) < 3 or prev_idx == curr_idx:
        # 감지구역이 완성되지 않았거나 같은 사진이면 감지를 건너뜁니다.
        return False, "감지구역 미설정 또는 동일 화면"
        # 변화 없음과 안내 메시지를 반환합니다.

    prev_gray = cv2.cvtColor(FRAMES[prev_idx], cv2.COLOR_RGB2GRAY)
    # 이전 화면을 흑백으로 바꿔 밝기 비교를 단순화합니다.
    curr_gray = cv2.cvtColor(FRAMES[curr_idx], cv2.COLOR_RGB2GRAY)
    # 현재 화면도 흑백으로 변환합니다.

    mask = np.zeros(prev_gray.shape, dtype=np.uint8)
    # 감지구역 내부만 골라내기 위한 마스크를 만듭니다.
    pts = np.array(points, dtype=np.int32)
    # 감지구역 좌표를 정수 배열로 변환합니다.
    cv2.fillPoly(mask, [pts], 255)
    # 감지구역 내부만 255로 채웁니다.

    diff = cv2.absdiff(prev_gray, curr_gray)
    # 두 화면의 픽셀별 차이(절댓값)를 계산합니다.
    _, thresh = cv2.threshold(diff, PIXEL_DIFF_THRESHOLD, 255, cv2.THRESH_BINARY)
    # 임계값 이상 변한 픽셀만 255로 남깁니다.

    roi_changed = cv2.bitwise_and(thresh, thresh, mask=mask)
    # 감지구역 안쪽에서 변한 픽셀만 추출합니다.

    roi_area = cv2.countNonZero(mask)
    # 감지구역 전체 픽셀 수를 셉니다.
    changed_area = cv2.countNonZero(roi_changed)
    # 감지구역 내에서 변한 픽셀 수를 셉니다.

    if roi_area == 0:
        # 면적이 0인 예외 상황을 방어합니다.
        return False, "감지구역 면적이 0입니다."
        # 감지 안 됨을 반환합니다.

    ratio = changed_area / roi_area
    # 감지구역 대비 변화 픽셀 비율을 계산합니다.
    if ratio >= CHANGED_RATIO_THRESHOLD:
        # 기준 비율 이상이면 움직임이 식별된 것으로 봅니다.
        return True, f"픽셀 변화 감지 ({ratio * 100:.2f}%)"
        # 알림을 띄우라는 신호와 상세 비율을 반환합니다.

    return False, f"변화 미미 ({ratio * 100:.2f}%)"
    # 기준 미만이면 정상 상태로 반환합니다.


def start_zone_creation(is_creating, frame_idx, points, closed):
    # '감지구역 생성' 버튼을 눌렀을 때 생성 모드를 켜고 새 좌표를 시작합니다.
    new_creating = True
    # 감지구역 생성 기능을 활성화합니다.
    new_points = []
    # 이전에 찍던 좌표가 있다면 새로 시작하기 위해 비웁니다.
    new_closed = False
    # 아직 닫히지 않은 상태로 초기화합니다.
    img = draw_overlay(frame_idx, new_points, new_closed)
    # 초기화된 화면을 다시 그립니다.
    return (
        new_creating,
        new_points,
        new_closed,
        img,
        "감지구역 생성 ON: 사진 위를 좌클릭해 좌표를 찍고 '감지구역 완료(닫기)'를 누르세요.",
        gr.update(variant="primary"),
    )
    # 상태 값과 안내 문구, 버튼 강조 상태를 함께 갱신합니다.


def on_image_click(evt: gr.SelectData, is_creating, frame_idx, points, closed):
    # CCTV 사진에서 마우스 좌클릭이 발생했을 때 좌표를 추가합니다.
    if not is_creating or evt is None:
        # 감지구역 생성 버튼이 꺼져 있으면 좌표를 찍지 않습니다.
        return points, closed, draw_overlay(frame_idx, points, closed), gr.skip()
        # 기존 화면과 상태 그대로 유지합니다.

    x, y = evt.index
    # 사용자가 클릭한 (x, y) 픽셀 좌표를 가져옵니다.
    new_points = list(points) + [(int(x), int(y))]
    # 기존 좌표 목록 뒤에 새 좌표를 추가합니다.
    img = draw_overlay(frame_idx, new_points, False)
    # 직전 좌표와 빨간 선으로 이어진 화면을 다시 그립니다.
    msg = f"좌표 {len(new_points)}개 설정됨 ({int(x)}, {int(y)}). 마무리하려면 '감지구역 완료(닫기)'를 누르세요."
    # 현재 좌표 개수와 위치를 사용자에게 알려줍니다.
    return new_points, False, img, msg
    # 갱신된 좌표와 이미지를 반환합니다.


def finish_zone_creation(frame_idx, points):
    # 첫 좌표와 마지막 좌표를 이어 빨간 테두리를 완성하고 생성 모드를 자동으로 끕니다.
    if len(points) < 3:
        # 다각형을 만들려면 최소 3개 이상의 좌표가 필요합니다.
        return (
            True,
            points,
            False,
            draw_overlay(frame_idx, points, False),
            "최소 3개 이상의 좌표를 좌클릭해 주세요.",
            gr.update(variant="primary"),
        )
        # 생성 모드를 유지한 채 안내만 출력합니다.

    img = draw_overlay(frame_idx, points, True)
    # 첫 점과 마지막 점이 이어진 빨간 감지구역을 그립니다.
    return (
        False,
        points,
        True,
        img,
        "감지구역 생성 완료 (자동 OFF). 다시 만들려면 '감지구역 생성' 버튼을 누르세요.",
        gr.update(variant="secondary"),
    )
    # 생성 모드를 끄고(조건 5) 버튼 스타일도 기본으로 되돌립니다.


def switch_image(direction, frame_idx, points, closed):
    # 좌우 화살표 버튼으로 이전/다음 CCTV 사진으로 전환하고 픽셀 변화를 검사합니다.
    prev_idx = frame_idx
    # 변화 감지를 위해 전환 전 사진 번호를 기억합니다.
    next_idx = (frame_idx + direction) % len(FRAMES)
    # 0과 1 사이를 순환하도록 다음 사진 번호를 계산합니다.

    img = draw_overlay(next_idx, points, closed)
    # 새 사진 위에 기존 감지구역 테두리를 겹쳐 그립니다.
    detected, status_text = detect_motion_in_roi(prev_idx, next_idx, points, closed)
    # 감지구역 내 픽셀 변화 여부를 계산합니다.

    if detected:
        # 변화가 식별되면 '미상반응 식별' 문구창을 띄웁니다.
        return (
            next_idx,
            img,
            f"화면 {next_idx + 1}/{len(FRAMES)} | {status_text}",
            gr.update(visible=True),
        )
        # 새 화면, 상태, 팝업 표시 상태를 반환합니다.

    return (
        next_idx,
        img,
        f"화면 {next_idx + 1}/{len(FRAMES)} | {status_text}",
        gr.update(visible=False),
    )
    # 변화가 없으면 문구창을 숨긴 채 화면만 전환합니다.


def open_manual_modal():
    # 사용자가 수동으로 '미상반응 식별' 문구창을 띄울 때 호출됩니다.
    return gr.update(visible=True)
    # 문구창 그룹을 화면에 보이게 합니다.


def confirm_selection(selected_category, counts_df):
    # 문구창에서 선택한 객체의 누적 횟수를 1 증가시키고 문구창을 닫습니다.
    updated_df = counts_df.copy()
    # 기존 표를 직접 수정하지 않기 위해 복사합니다.

    if selected_category in CATEGORIES:
        # 유효한 선택지인지 확인합니다.
        mask = updated_df["구분"] == selected_category
        # 선택한 객체가 있는 행을 찾습니다.
        updated_df.loc[mask, "누적횟수"] = updated_df.loc[mask, "누적횟수"] + 1
        # 해당 객체의 누적 횟수를 1 올립니다.

    chart = make_chart(updated_df)
    # 갱신된 표를 바탕으로 Plotly 그래프를 다시 그립니다.
    return updated_df, chart, gr.update(visible=False), f"'{selected_category}' 식별 횟수가 누적되었습니다."
    # 누적 표, 그래프, 문구창 닫기, 완료 메시지를 반환합니다.


def build_app():
    # Gradio 화면 레이아웃과 이벤트를 조립하는 함수입니다.
    initial_df = create_empty_counts_df()
    # 초기 누적 횟수 표를 생성합니다.

    dark_theme = gr.themes.Base(primary_hue="red", neutral_hue="zinc")
    # 어두운 회색/블랙 계열(zinc)과 빨간 강조색으로 테마를 구성합니다.

    with gr.Blocks(title="CCTV 감지구역 모니터링", theme=dark_theme, css=DARK_CSS) as demo:
        # 브라우저에 표시될 전체 앱 컨테이너를 블랙 테마로 만듭니다.
        is_creating_state = gr.State(False)
        # 감지구역 생성 버튼 활성 여부를 저장하는 상태 변수입니다.
        points_state = gr.State([])
        # 사용자가 찍은 감지구역 좌표 목록을 저장합니다.
        closed_state = gr.State(False)
        # 감지구역 테두리가 완성되었는지 저장합니다.
        frame_idx_state = gr.State(0)
        # 현재 보고 있는 CCTV 사진 번호(0 또는 1)를 저장합니다.
        counts_state = gr.State(initial_df)
        # 객체별 누적 횟수 표를 세션 상태로 보관합니다.

        gr.Markdown("## 철책 감시 CCTV 감지구역 설정 및 미상반응 식별")
        # 상단 제목을 표시합니다.

        with gr.Row():
            # 상단 제어 버튼들을 가로로 배치합니다.
            create_btn = gr.Button("감지구역 생성", variant="secondary")
            # 조건 3, 5: 감지구역 생성을 시작하는 버튼입니다.
            finish_btn = gr.Button("감지구역 완료(닫기)")
            # 조건 4: 첫 점과 끝 점을 이어 빨간 테두리를 완성하는 버튼입니다.
            manual_btn = gr.Button("수동 식별창 열기", variant="primary")
            # 조건 9: 사용자가 직접 문구창을 띄우는 버튼입니다.

        status_box = gr.Textbox(
            label="상태 메시지",
            value="화면 1/2 | '감지구역 생성'을 누른 뒤 사진을 좌클릭하세요.",
            interactive=False,
        )
        # 현재 모드와 픽셀 변화 감지 결과를 보여주는 상태창입니다.

        with gr.Row():
            # CCTV 화면 양측에 좌우 화살표 버튼을 배치합니다.
            prev_btn = gr.Button("◀", scale=0, min_width=60)
            # 이전 CCTV 사진으로 전환하는 버튼입니다.
            cctv_image = gr.Image(
                value=draw_overlay(0, [], False),
                label="CCTV 화면",
                type="pil",
                interactive=True,
                scale=10,
            )
            # 좌클릭 좌표를 받을 수 있는 CCTV 이미지 컴포넌트입니다.
            next_btn = gr.Button("▶", scale=0, min_width=60)
            # 다음 CCTV 사진으로 전환하는 버튼입니다.

        with gr.Group(visible=False) as alert_modal:
            # 조건 2, 6, 7: 변화 감지 또는 수동 호출 시 나타나는 문구창입니다.
            gr.Markdown("### 미상반응 식별")
            # 문구창 제목을 표시합니다.
            category_radio = gr.Radio(
                choices=CATEGORIES,
                value=CATEGORIES[0],
                label="식별 대상 선택",
            )
            # '바람', '고라니', '멧돼지', '미상인원', '확인불가' 선택란입니다.
            confirm_btn = gr.Button("확인", variant="primary")
            # 선택을 확정하고 문구창을 닫는 버튼입니다.

        gr.Markdown("### 최종 누적 횟수")
        # 누적 결과 영역 제목입니다.
        counts_table = gr.Dataframe(value=initial_df, interactive=False)
        # 조건 8: 객체별 최종 누적 횟수를 보여주는 표입니다.
        counts_chart = gr.Plot(value=make_chart(initial_df))
        # Plotly로 그린 누적 횟수 막대그래프입니다.

        create_btn.click(
            fn=start_zone_creation,
            inputs=[is_creating_state, frame_idx_state, points_state, closed_state],
            outputs=[is_creating_state, points_state, closed_state, cctv_image, status_box, create_btn],
        )
        # '감지구역 생성' 클릭 시 생성 모드를 켭니다.

        cctv_image.select(
            fn=on_image_click,
            inputs=[is_creating_state, frame_idx_state, points_state, closed_state],
            outputs=[points_state, closed_state, cctv_image, status_box],
        )
        # 사진 위 좌클릭 시 좌표를 찍고 빨간 선을 이어 그립니다.

        finish_btn.click(
            fn=finish_zone_creation,
            inputs=[frame_idx_state, points_state],
            outputs=[is_creating_state, points_state, closed_state, cctv_image, status_box, create_btn],
        )
        # 구역 테두리를 완성하고 생성 버튼을 자동으로 비활성화(OFF)합니다.

        prev_btn.click(
            fn=lambda idx, pts, cld: switch_image(-1, idx, pts, cld),
            inputs=[frame_idx_state, points_state, closed_state],
            outputs=[frame_idx_state, cctv_image, status_box, alert_modal],
        )
        # '◀' 버튼으로 이전 사진으로 넘어가며 픽셀 변화를 검사합니다.

        next_btn.click(
            fn=lambda idx, pts, cld: switch_image(1, idx, pts, cld),
            inputs=[frame_idx_state, points_state, closed_state],
            outputs=[frame_idx_state, cctv_image, status_box, alert_modal],
        )
        # '▶' 버튼으로 다음 사진으로 넘어가며 픽셀 변화를 검사합니다.

        manual_btn.click(
            fn=open_manual_modal,
            inputs=None,
            outputs=[alert_modal],
        )
        # '수동 식별창 열기' 클릭 시 '미상반응 식별' 문구창을 띄웁니다.

        confirm_btn.click(
            fn=confirm_selection,
            inputs=[category_radio, counts_state],
            outputs=[counts_table, counts_chart, alert_modal, status_box],
        )
        # '확인' 클릭 시 선택된 항목 횟수를 누적하고 문구창을 닫습니다.

        confirm_btn.click(
            fn=lambda df: df,
            inputs=[counts_table],
            outputs=[counts_state],
        )
        # 표에 반영된 최신 누적 데이터를 세션 상태(counts_state)에도 동기화합니다.

    return demo
    # 완성된 Gradio 앱을 반환합니다.


if __name__ == "__main__":
    # 이 파일을 직접 실행했을 때만 아래 코드가 동작합니다.
    host = "127.0.0.1"
    # 로컬 브라우저에서 접속할 호스트 주소입니다.
    port = 7860
    # Gradio 기본 접속 포트 번호입니다.
    print(f"브라우저 접속 주소: http://{host}:{port}")
    # Cursor 터미널에서 바로 클릭하거나 복사할 수 있게 접속 주소를 출력합니다.
    app = build_app()
    # 앱을 생성합니다.
    app.launch(server_name=host, server_port=port, inbrowser=True)
    # 지정한 주소로 서버를 띄우고 기본 브라우저를 자동으로 엽니다.