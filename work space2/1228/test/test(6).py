import os
# 운영체제에서 파일 경로를 확인하기 위해 불러옵니다.

from datetime import datetime
# 객체를 선택한 시점의 날짜와 시간을 초단위까지 기록하기 위해 불러옵니다.

import cv2
# 사진 읽기, 빨간 선 그리기, 픽셀 변화 계산을 위해 OpenCV를 불러옵니다.

import gradio as gr
# 웹 브라우저 화면(버튼, 이미지, 팝업형 그룹, 표)을 만들기 위해 Gradio를 불러옵니다.

import numpy as np
# 이미지를 숫자 배열로 다루고 마스크(영역)를 만들기 위해 NumPy를 불러옵니다.

import pandas as pd
# 객체별 누적 횟수 표와 시간순 이력 표를 관리하기 위해 Pandas를 불러옵니다.

import plotly.graph_objects as go
# 누적 횟수를 그래프로 시각화하기 위해 Plotly를 불러옵니다.

from PIL import Image
# Gradio 이미지와 NumPy 배열 간 호환을 위해 불러옵니다.

IMAGE_FILES = [
    r"C:\CURSOR MAIN\work space2\1228\test\cctv_3.gif",
    r"C:\CURSOR MAIN\work space2\1228\test\cctv_2.jpg",
]
# cctv_1.jpg를 빼고 cctv_3.gif와 cctv_2.jpg를 순서대로 불러옵니다.

CATEGORIES = ["바람", "고라니", "멧돼지", "미상인원", "확인불가"]
# 알림 문구창에서 선택할 객체 목록을 미리 정의합니다.

CATEGORY_COLORS = {
    "바람": "#22c55e",
    "고라니": "#92400e",
    "멧돼지": "#3b82f6",
    "미상인원": "#ef4444",
    "확인불가": "#71717a",
}
# 요청한 대로 객체별 막대그래프 색상을 다르게 지정합니다.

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
#dashboard-title, #dashboard-title h2, #dashboard-title p {
    color: #ffffff !important;
}
"""
# 전체 웹 화면과 카드 영역을 블랙 톤으로 고정하고 제목을 흰색으로 지정하는 CSS입니다.


def load_images():
    # CCTV 사진/GIF 목록을 읽어 RGB 배열 리스트로 반환하는 함수입니다.
    frames = []
    # 불러온 화면들을 저장할 빈 리스트를 만듭니다.

    for path in IMAGE_FILES:
        # 파일 경로를 하나씩 꺼냅니다.
        if os.path.exists(path):
            # 실제 파일이 존재하는지 먼저 확인합니다.
            if path.lower().endswith(".gif"):
                # GIF 파일이면 프레임을 순회하며 RGB 배열로 추가합니다.
                cap = cv2.VideoCapture(path)
                # OpenCV로 GIF를 엽니다.
                gif_frames = []
                # GIF 프레임 임시 리스트입니다.
                while True:
                    # 마지막 프레임까지 읽습니다.
                    ret, bgr = cap.read()
                    # 한 프레임을 읽습니다.
                    if not ret:
                        # 더 이상 프레임이 없으면 중단합니다.
                        break
                        # 루프 종료.
                    rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
                    # RGB로 변환합니다.
                    gif_frames.append(rgb)
                    # 프레임 추가.
                cap.release()
                # 캡처 리소스를 해제합니다.
                if gif_frames:
                    # 프레임이 있으면 목록에 합칩니다.
                    frames.extend(gif_frames)
                    # 프레임 확장.
                else:
                    # 읽기 실패 시 PIL로 첫 프레임을 읽습니다.
                    pil_img = Image.open(path).convert("RGB")
                    # RGB 변환.
                    frames.append(np.array(pil_img))
                    # 배열 추가.
            else:
                # 일반 이미지 파일 처리입니다.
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
    # 완성된 화면 리스트를 돌려줍니다.


FRAMES = load_images()
# 앱 시작 시 CCTV 화면들을 한 번만 불러옵니다.


def create_empty_counts_df():
    # 초기 누적 횟수 표(DataFrame)를 만드는 함수입니다.
    return pd.DataFrame(
        {"구분": CATEGORIES, "누적횟수": [0 for _ in CATEGORIES]}
    )
    # 5개 항목의 누적횟수를 모두 0으로 초기화한 표를 반환합니다.


def create_empty_history_df():
    # 객체 선택 시점(날짜·시간 초단위)을 기록할 빈 이력 표를 만듭니다.
    return pd.DataFrame(columns=["식별시각", "구분", "사진번호"])
    # 시간순 정렬이 가능한 빈 DataFrame을 반환합니다.


def make_chart(df):
    # 누적 횟수 표를 객체별 색상으로 구분된 Plotly 막대그래프로 변환합니다.
    colors = [CATEGORY_COLORS.get(cat, "#ef4444") for cat in df["구분"]]
    # 각 객체 구분에 대응하는 색상 목록을 만듭니다.
    fig = go.Figure(
        data=[go.Bar(x=df["구분"], y=df["누적횟수"], marker_color=colors)]
    )
    # 객체 구분을 x축, 누적횟수를 y축으로 하는 색상별 막대그래프를 만듭니다.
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


def _orientation(p, q, r):
    # 세 점 p, q, r의 회전 방향(외적 부호)을 계산합니다.
    val = (q[1] - p[1]) * (r[0] - q[0]) - (q[0] - p[0]) * (r[1] - q[1])
    # 외적 값 계산.
    if abs(val) < 1e-9:
        # 일직선상에 놓인 경우입니다.
        return 0
        # 0 반환.
    return 1 if val > 0 else 2
    # 시계방향(1) 또는 반시계방향(2)을 반환합니다.


def _on_segment(p, q, r):
    # 점 q가 선분 pr 위에 있는지 확인합니다.
    return (
        min(p[0], r[0]) <= q[0] <= max(p[0], r[0])
        and min(p[1], r[1]) <= q[1] <= max(p[1], r[1])
    )
    # 경계 포함 여부 반환.


def segments_intersect(p1, q1, p2, q2):
    # 두 선분 (p1, q1)과 (p2, q2)가 교차하는지 판별합니다.
    o1 = _orientation(p1, q1, p2)
    # 첫 선분 기준 p2의 방향.
    o2 = _orientation(p1, q1, q2)
    # 첫 선분 기준 q2의 방향.
    o3 = _orientation(p2, q2, p1)
    # 둘째 선분 기준 p1의 방향.
    o4 = _orientation(p2, q2, q1)
    # 둘째 선분 기준 q1의 방향.

    if o1 != o2 and o3 != o4:
        # 서로를 가로지르는 일반 교차 경우입니다.
        return True
        # 교차함.
    if o1 == 0 and _on_segment(p1, p2, q1):
        # 공선 겹침 확인.
        return True
        # 교차함.
    if o2 == 0 and _on_segment(p1, q2, q1):
        # 공선 겹침 확인.
        return True
        # 교차함.
    if o3 == 0 and _on_segment(p2, p1, q2):
        # 공선 겹침 확인.
        return True
        # 교차함.
    if o4 == 0 and _on_segment(p2, q1, q2):
        # 공선 겹침 확인.
        return True
        # 교차함.
    return False
    # 교차하지 않음.


def polygon_has_self_intersection(points):
    # 닫힌 다각형 테두리 선분들 중 하나라도 교차하는지 검사합니다.
    n = len(points)
    # 꼭짓점 개수.
    if n < 3:
        # 다각형이 아니면 교차 없음으로 둡니다.
        return False
        # 반환.

    edges = [(points[i], points[(i + 1) % n]) for i in range(n)]
    # 마지막 꼭짓점과 첫 꼭짓점을 잇는 닫는 선분을 포함한 전체 테두리 선분 목록입니다.

    for i in range(n):
        # 첫 번째 선분 선택.
        a1, a2 = edges[i]
        # 선분 i의 양 끝점.
        for j in range(i + 1, n):
            # 두 번째 선분 선택.
            if abs(i - j) <= 1 or (i == 0 and j == n - 1):
                # 인접한 선분은 꼭짓점을 공유하므로 교차 검사에서 제외합니다.
                continue
                # 다음 선분으로 진행.
            b1, b2 = edges[j]
            # 선분 j의 양 끝점.
            if segments_intersect(a1, a2, b1, b2):
                # 떨어져 있는 두 선분이 교차하면 자기교차로 판정합니다.
                return True
                # 교차 발견.

    return False
    # 교차하는 선분이 없음.


def draw_overlay(frame_idx, zones_by_frame, draft_points, closed):
    # 현재 사진에 저장된 감지구역들만 빨간색으로 그리고, 작성 중인 좌표가 있으면 이어줍니다.
    canvas = FRAMES[frame_idx].copy()
    # 원본 사진이 훼손되지 않도록 복사본을 만듭니다.

    frame_zones = zones_by_frame.get(frame_idx, [])
    # 다른 사진의 구역이 섞이지 않도록 현재 사진 번호의 감지구역만 가져옵니다.

    for zone_idx, zone_pts in enumerate(frame_zones):
        # 현재 사진에 누적된 감지구역들을 하나씩 그립니다.
        if len(zone_pts) >= 3:
            # 다각형을 이루는 꼭짓점이 3개 이상인지 확인합니다.
            pts = np.array(zone_pts, dtype=np.int32)
            # OpenCV 그리기 함수가 요구하는 정수 좌표 배열로 바꿉니다.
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

            cx = int(np.mean(pts[:, 0]))
            # 구역 번호를 표시할 x 중심 좌표를 계산합니다.
            cy = int(np.mean(pts[:, 1]))
            # 구역 번호를 표시할 y 중심 좌표를 계산합니다.
            cv2.putText(
                canvas,
                f"Z{zone_idx + 1}",
                (cx - 12, cy),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                (255, 255, 0),
                2,
            )
            # 삭제 대상 구별을 위해 구역 번호를 표시합니다.

    if len(draft_points) > 0:
        # 현재 새로 그리고 있는 좌표가 있으면 빨간 선으로 잇습니다.
        pts = np.array(draft_points, dtype=np.int32)
        # OpenCV 그리기 함수가 요구하는 정수 좌표 배열로 바꿉니다.

        for i in range(1, len(pts)):
            # 두 번째 좌표부터 직전 좌표와 빨간 선으로 잇습니다.
            cv2.line(canvas, tuple(pts[i - 1]), tuple(pts[i]), (255, 0, 0), 3)
            # 두께 3의 빨간색 선분을 그립니다.

        if closed and len(pts) >= 3:
            # 닫힘 상태면 마지막 선도 이어줍니다.
            cv2.polylines(canvas, [pts], isClosed=True, color=(255, 0, 0), thickness=3)
            # 빨간 테두리를 완성합니다.

        for idx, (x, y) in enumerate(pts):
            # 각 꼭짓점 위치에 점을 찍습니다.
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
            # 좌표 순서를 번호로 표시합니다.

    return Image.fromarray(canvas)
    # Gradio 이미지 컴포넌트에 넘길 수 있도록 PIL 이미지로 변환합니다.


def point_in_polygon(x, y, polygon):
    # 클릭한 좌표 (x, y)가 특정 감지구역 폴리곤 내부에 있는지 판별합니다.
    if len(polygon) < 3:
        # 다각형이 아니면 False를 반환합니다.
        return False
        # 판별 종료.
    contour = np.array(polygon, dtype=np.int32)
    # OpenCV 판별 함수용 정수 배열로 변환합니다.
    return cv2.pointPolygonTest(contour, (float(x), float(y)), False) >= 0
    # 경계선 포함 내부에 있으면 True를 반환합니다.


def detect_motion_in_roi(prev_idx, curr_idx, zones_by_frame):
    # 이전 화면과 현재 화면 사이 현재 화면의 감지구역들 내 픽셀 변화를 계산합니다.
    curr_zones = zones_by_frame.get(curr_idx, [])
    # 현재 화면에 설정된 감지구역 목록을 가져옵니다.
    if not curr_zones or prev_idx == curr_idx:
        # 감지구역이 없거나 같은 화면이면 감지를 건너뜁니다.
        return False, "감지구역 미설정 또는 동일 화면"
        # 변화 없음과 안내 메시지를 반환합니다.

    prev_gray = cv2.cvtColor(FRAMES[prev_idx], cv2.COLOR_RGB2GRAY)
    # 이전 화면을 흑백으로 바꿔 밝기 비교를 단순화합니다.
    curr_gray = cv2.cvtColor(FRAMES[curr_idx], cv2.COLOR_RGB2GRAY)
    # 현재 화면도 흑백으로 변환합니다.

    mask = np.zeros(prev_gray.shape, dtype=np.uint8)
    # 현재 사진의 모든 감지구역을 합친 마스크를 만듭니다.
    for zone_pts in curr_zones:
        # 화면에 누적된 각 감지구역을 마스크에 추가합니다.
        if len(zone_pts) >= 3:
            # 유효한 다각형인지 확인합니다.
            pts = np.array(zone_pts, dtype=np.int32)
            # 좌표를 정수 배열로 변환합니다.
            cv2.fillPoly(mask, [pts], 255)
            # 해당 구역 내부를 255로 채웁니다.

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


def start_zone_creation(frame_idx, zones_by_frame):
    # '감지구역 생성' 버튼을 눌렀을 때 생성 모드를 켜고 삭제 모드는 끕니다.
    new_creating = True
    # 감지구역 생성 기능을 활성화합니다.
    new_deleting = False
    # 생성과 삭제가 충돌하지 않도록 삭제 모드는 끕니다.
    new_points = []
    # 새 감지구역 좌표를 담을 리스트를 비웁니다.
    img = draw_overlay(frame_idx, zones_by_frame, new_points, False)
    # 현재 화면의 기존 구역만 유지한 채 화면을 다시 그립니다.
    return (
        new_creating,
        new_deleting,
        new_points,
        False,
        img,
        "감지구역 생성 ON: 사진 위를 좌클릭해 좌표를 찍고 '감지구역 완료(닫기)'를 누르세요.",
        gr.update(variant="primary"),
        gr.update(variant="secondary"),
    )
    # 상태 값과 안내 문구, 버튼 강조 상태를 함께 갱신합니다.


def start_zone_deletion(frame_idx, zones_by_frame, draft_points):
    # '감지구역 삭제' 버튼을 눌러 삭제 모드를 켜고 생성 모드는 끕니다.
    img = draw_overlay(frame_idx, zones_by_frame, draft_points, False)
    # 현재 화면을 갱신합니다.
    return (
        False,
        True,
        img,
        "감지구역 삭제 ON: 삭제할 감지구역 내부를 클릭하세요. 끝나면 '삭제 버튼 종료'를 누르세요.",
        gr.update(variant="secondary"),
        gr.update(variant="primary"),
    )
    # 삭제 모드 활성화 및 버튼 강조 상태를 반환합니다.


def stop_zone_deletion(frame_idx, zones_by_frame, draft_points):
    # '삭제 버튼 종료'를 눌러 삭제 모드를 끕니다.
    img = draw_overlay(frame_idx, zones_by_frame, draft_points, False)
    # 현재 화면을 갱신합니다.
    return (
        False,
        img,
        "감지구역 삭제 모드가 종료되었습니다.",
        gr.update(variant="secondary"),
    )
    # 삭제 모드를 비활성화합니다.


def on_image_click(evt: gr.SelectData, is_creating, is_deleting, frame_idx, zones_by_frame, draft_points, closed):
    # 화면 클릭 시 삭제 모드면 해당 구역을 삭제하고, 생성 모드면 좌표를 추가합니다.
    if evt is None:
        # 클릭 이벤트가 없으면 기존 상태를 유지합니다.
        return zones_by_frame, draft_points, closed, draw_overlay(frame_idx, zones_by_frame, draft_points, closed), gr.skip()
        # 기존 값 반환.

    x, y = evt.index
    # 사용자가 클릭한 (x, y) 픽셀 좌표를 가져옵니다.

    if is_deleting:
        # 삭제 모드가 켜져 있을 때는 클릭한 감지구역만 삭제합니다.
        updated_zones = {k: [list(z) for z in v] for k, v in zones_by_frame.items()}
        # 기존 딕셔너리를 복사합니다.
        frame_zones = updated_zones.get(frame_idx, [])
        # 현재 화면의 감지구역 목록을 가져옵니다.
        target_idx = -1
        # 삭제할 구역의 인덱스를 저장할 변수입니다.
        for i in range(len(frame_zones) - 1, -1, -1):
            # 나중에 그린 구역부터 역순으로 검사해 겹친 구역을 정확히 선택합니다.
            if point_in_polygon(x, y, frame_zones[i]):
                # 클릭 좌표가 해당 구역 안에 있으면 대상을 찾습니다.
                target_idx = i
                # 인덱스 기록.
                break
                # 하나만 삭제하기 위해 반복을 멈춥니다.

        if target_idx != -1:
            # 클릭한 감지구역을 찾았을 때만 해당 구역만 제거합니다.
            removed = frame_zones.pop(target_idx)
            # 선택된 구역 삭제.
            updated_zones[frame_idx] = frame_zones
            # 갱신된 목록 저장.
            img = draw_overlay(frame_idx, updated_zones, draft_points, closed)
            # 삭제가 반영된 화면을 다시 그립니다.
            return updated_zones, draft_points, closed, img, f"감지구역 Z{target_idx + 1}이(가) 삭제되었습니다. (좌표 {len(removed)}개)"
            # 결과 반환.

        img = draw_overlay(frame_idx, updated_zones, draft_points, closed)
        # 구역 밖을 클릭한 경우 화면을 유지합니다.
        return updated_zones, draft_points, closed, img, "클릭한 위치에 감지구역이 없습니다. 삭제할 구역 안을 클릭하세요."
        # 안내 메시지 반환.

    if not is_creating:
        # 생성 모드도 삭제 모드도 아니면 좌표를 찍지 않습니다.
        return zones_by_frame, draft_points, closed, draw_overlay(frame_idx, zones_by_frame, draft_points, closed), gr.skip()
        # 기존 화면과 상태 그대로 유지합니다.

    new_points = list(draft_points) + [(int(x), int(y))]
    # 기존 좌표 목록 뒤에 새 좌표를 추가합니다.
    img = draw_overlay(frame_idx, zones_by_frame, new_points, False)
    # 직전 좌표와 빨간 선으로 이어진 화면을 다시 그립니다.
    msg = f"좌표 {len(new_points)}개 설정됨 ({int(x)}, {int(y)}). 마무리하려면 '감지구역 완료(닫기)'를 누르세요."
    # 현재 좌표 개수와 위치를 사용자에게 알려줍니다.
    return zones_by_frame, new_points, False, img, msg
    # 갱신된 좌표와 이미지를 반환합니다.


def finish_zone_creation(frame_idx, zones_by_frame, draft_points):
    # 첫 좌표와 마지막 좌표를 이어 빨간 테두리를 완성하되, 테두리 선이 교차하면 생성하지 않고 문구창을 띄웁니다.
    if len(draft_points) < 3:
        # 다각형을 만들려면 최소 3개 이상의 좌표가 필요합니다.
        return (
            True,
            zones_by_frame,
            draft_points,
            False,
            draw_overlay(frame_idx, zones_by_frame, draft_points, False),
            "최소 3개 이상의 좌표를 좌클릭해 주세요.",
            gr.update(variant="primary"),
            gr.update(visible=False),
        )
        # 생성 모드를 유지한 채 안내만 출력합니다.

    if polygon_has_self_intersection(draft_points):
        # 테두리 선이 하나라도 교차하면 해당 구역을 생성하지 않습니다.
        return (
            False,
            zones_by_frame,
            [],
            False,
            draw_overlay(frame_idx, zones_by_frame, [], False),
            "테두리 선 교차로 인해 감지구역이 생성되지 않았습니다.",
            gr.update(variant="secondary"),
            gr.update(visible=True),
        )
        # 구역을 누적하지 않고 '해당 구역은 생성할 수 없습니다.' 문구창을 띄웁니다.

    updated_zones = {k: [list(z) for z in v] for k, v in zones_by_frame.items()}
    # 기존 사진별 구역 딕셔너리를 복사합니다.
    frame_zones = updated_zones.get(frame_idx, [])
    # 현재 화면의 구역 목록을 가져옵니다.
    frame_zones.append([(int(x), int(y)) for x, y in draft_points])
    # 완성된 감지구역을 현재 화면 목록에 누적 저장합니다.
    updated_zones[frame_idx] = frame_zones
    # 딕셔너리에 반영합니다.

    img = draw_overlay(frame_idx, updated_zones, [], False)
    # 누적된 감지구역 테두리를 화면에 표시합니다.
    return (
        False,
        updated_zones,
        [],
        False,
        img,
        f"감지구역 Z{len(frame_zones)} 생성 완료 (자동 OFF). 다시 만들려면 '감지구역 생성' 버튼을 누르세요.",
        gr.update(variant="secondary"),
        gr.update(visible=False),
    )
    # 생성 모드를 끄고 버튼 스타일도 기본으로 되돌립니다.


def close_zone_error_modal():
    # 교차 안내 문구창의 '확인' 버튼을 누르면 문구창을 닫습니다.
    return gr.update(visible=False)
    # 문구창을 숨깁니다.


def switch_image(direction, frame_idx, zones_by_frame):
    # 좌우 화살표 버튼으로 이전/다음 CCTV 화면으로 전환하며, 해당 화면에 설정된 구역만 표시합니다.
    prev_idx = frame_idx
    # 변화 감지를 위해 전환 전 화면 번호를 기억합니다.
    next_idx = (frame_idx + direction) % len(FRAMES)
    # 0과 len(FRAMES)-1 사이를 순환하도록 다음 화면 번호를 계산합니다.

    img = draw_overlay(next_idx, zones_by_frame, [], False)
    # 전환된 화면에 설정된 감지구역만 그려서 보여줍니다.
    detected, status_text = detect_motion_in_roi(prev_idx, next_idx, zones_by_frame)
    # 전환된 화면의 감지구역 내 픽셀 변화 여부를 계산합니다.

    zone_count = len(zones_by_frame.get(next_idx, []))
    # 현재 화면에 설정된 감지구역 개수를 확인합니다.

    if detected:
        # 변화가 식별되면 '미상반응이 식별되었습니다.' 문구창을 띄웁니다.
        return (
            next_idx,
            False,
            False,
            [],
            img,
            f"화면 {next_idx + 1}/{len(FRAMES)} (구역 {zone_count}개) | {status_text}",
            gr.update(visible=True),
            gr.update(variant="secondary"),
            gr.update(variant="secondary"),
        )
        # 새 화면, 상태, 팝업 표시 상태를 반환합니다.

    return (
        next_idx,
        False,
        False,
        [],
        img,
        f"화면 {next_idx + 1}/{len(FRAMES)} (구역 {zone_count}개) | {status_text}",
        gr.update(visible=False),
        gr.update(variant="secondary"),
        gr.update(variant="secondary"),
    )
    # 변화가 없으면 문구창을 숨긴 채 화면만 전환합니다.


def open_manual_modal():
    # 사용자가 수동으로 '미상반응이 식별되었습니다.' 문구창을 띄울 때 호출됩니다.
    return gr.update(visible=True)
    # 문구창 그룹을 화면에 보이게 합니다.


def confirm_selection(selected_category, counts_df, history_df, frame_idx):
    # 문구창에서 선택한 객체의 누적 횟수를 1 증가시키고, 초단위 시각과 함께 시간순 이력표에 추가한 뒤 문구를 닫습니다.
    updated_df = counts_df.copy()
    # 기존 누적 표를 직접 수정하지 않기 위해 복사합니다.

    if selected_category in CATEGORIES:
        # 유효한 선택지인지 확인합니다.
        mask = updated_df["구분"] == selected_category
        # 선택한 객체가 있는 행을 찾습니다.
        updated_df.loc[mask, "누적횟수"] = updated_df.loc[mask, "누적횟수"] + 1
        # 해당 객체의 누적 횟수를 1 올립니다.

    now_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    # 객체를 선택한 시점의 날짜와 시간을 초단위까지 문자열로 만듭니다.
    source_name = "cctv_3.gif" if frame_idx < len(FRAMES) - 1 else "cctv_2.jpg"
    # 현재 화면이 GIF 프레임인지 cctv_2.jpg인지 기록합니다.
    new_row = pd.DataFrame(
        [{"식별시각": now_str, "구분": selected_category, "사진번호": source_name}]
    )
    # 새로 추가할 이력 행을 만듭니다.
    updated_history = pd.concat([history_df, new_row], ignore_index=True)
    # 기존 이력표에 새 행을 합칩니다.
    updated_history = updated_history.sort_values(by="식별시각", ascending=True).reset_index(drop=True)
    # 시간순으로 정렬해 인덱스를 재정렬합니다.

    chart = make_chart(updated_df)
    # 갱신된 표를 바탕으로 객체별 색상 막대그래프를 다시 그립니다.
    return (
        updated_df,
        updated_history,
        chart,
        gr.update(visible=False),
        f"'{selected_category}' 식별 횟수가 누적되었습니다. ({now_str})",
    )
    # 누적 표, 시간순 이력표, 그래프, 문구창 닫기, 완료 메시지를 반환합니다.


def switch_dashboard(target):
    # 최상단 버튼으로 기존 CCTV 대시보드와 식별 이력 누적표 대시보드를 전환합니다.
    if target == "cctv":
        # 기존 감시 대시보드를 표시합니다.
        return (
            gr.update(visible=True),
            gr.update(visible=False),
            gr.update(variant="primary"),
            gr.update(variant="secondary"),
        )
        # 가시성과 버튼 강조 상태를 반환합니다.

    return (
        gr.update(visible=False),
        gr.update(visible=True),
        gr.update(variant="secondary"),
        gr.update(variant="primary"),
    )
    # 추가 대시보드를 표시합니다.


def build_app():
    # Gradio 화면 레이아웃과 이벤트를 조립하는 함수입니다.
    initial_df = create_empty_counts_df()
    # 초기 누적 횟수 표를 생성합니다.
    initial_history_df = create_empty_history_df()
    # 초기 시간순 이력 표를 생성합니다.
    initial_zones = {i: [] for i in range(len(FRAMES))}
    # 화면별 감지구역 저장소(각 화면마다 독립적으로 관리)를 초기화합니다.

    dark_theme = gr.themes.Base(primary_hue="red", neutral_hue="zinc")
    # 어두운 회색/블랙 계열(zinc)과 빨간 강조색으로 테마를 구성합니다.

    with gr.Blocks(title="CCTV 감지구역 모니터링", theme=dark_theme, css=DARK_CSS) as demo:
        # 브라우저에 표시될 전체 앱 컨테이너를 블랙 테마로 만듭니다.
        is_creating_state = gr.State(False)
        # 감지구역 생성 버튼 활성 여부를 저장하는 상태 변수입니다.
        is_deleting_state = gr.State(False)
        # 감지구역 삭제 버튼 활성 여부를 저장하는 상태 변수입니다.
        zones_state = gr.State(initial_zones)
        # 화면별 감지구역 목록을 저장합니다.
        draft_points_state = gr.State([])
        # 현재 새로 그리고 있는 감지구역 좌표 목록을 저장합니다.
        closed_state = gr.State(False)
        # 현재 작성 중인 구역이 닫혔는지 저장합니다.
        frame_idx_state = gr.State(0)
        # 현재 보고 있는 CCTV 화면 번호를 저장합니다.
        counts_state = gr.State(initial_df)
        # 객체별 누적 횟수 표를 세션 상태로 보관합니다.
        history_state = gr.State(initial_history_df)
        # 객체 선택 시각이 포함된 시간순 이력 표를 세션 상태로 보관합니다.

        with gr.Row():
            # 최상단에 대시보드 선택 버튼을 배치합니다.
            dash_cctv_btn = gr.Button("CCTV 감시 대시보드", variant="primary")
            # 기존 CCTV 대시보드로 전환하는 버튼입니다.
            dash_history_btn = gr.Button("객체 선택 이력 누적표 대시보드", variant="secondary")
            # 추가된 시간순 누적표 대시보드로 전환하는 버튼입니다.

        gr.Markdown("## 철책 감시 CCTV 감지구역 설정 및 미상반응 식별", elem_id="dashboard-title")
        # 상단 제목을 흰색으로 표시합니다.

        with gr.Group(visible=True) as cctv_dashboard:
            # 기존 CCTV 감시 대시보드 영역입니다.
            with gr.Row():
                # 상단 제어 버튼들을 가로로 배치합니다.
                create_btn = gr.Button("감지구역 생성", variant="secondary")
                # 감지구역 생성을 시작하는 버튼입니다.
                finish_btn = gr.Button("감지구역 완료(닫기)")
                # 첫 점과 끝 점을 이어 빨간 테두리를 완성하고 구역을 누적하는 버튼입니다.
                delete_btn = gr.Button("감지구역 삭제", variant="secondary")
                # 클릭한 감지구역만 삭제하는 모드를 켜는 버튼입니다.
                stop_delete_btn = gr.Button("삭제 버튼 종료", variant="secondary")
                # 감지구역 삭제 모드를 종료하는 버튼입니다.
                manual_btn = gr.Button("수동 식별창 열기", variant="primary")
                # 사용자가 직접 문구창을 띄우는 버튼입니다.

            status_box = gr.Textbox(
                label="상태 메시지",
                value=f"화면 1/{len(FRAMES)} (구역 0개) | '감지구역 생성'을 누른 뒤 화면을 좌클릭하세요.",
                interactive=False,
            )
            # 현재 모드와 픽셀 변화 감지 결과를 보여주는 상태창입니다.

            with gr.Row():
                # CCTV 화면 양측에 좌우 화살표 버튼을 배치합니다.
                prev_btn = gr.Button("◀", scale=0, min_width=60)
                # 이전 CCTV 화면으로 전환하는 버튼입니다.
                cctv_image = gr.Image(
                    value=draw_overlay(0, initial_zones, [], False),
                    label="CCTV 화면",
                    type="pil",
                    interactive=True,
                    scale=10,
                )
                # 좌클릭 좌표를 받을 수 있는 CCTV 이미지 컴포넌트입니다.
                next_btn = gr.Button("▶", scale=0, min_width=60)
                # 다음 CCTV 화면으로 전환하는 버튼입니다.

            with gr.Group(visible=False) as zone_error_modal:
                # 테두리 선 교차 시 나타나는 문구창입니다.
                gr.Markdown("### 해당 구역은 생성할 수 없습니다.")
                # 요청한 안내 문구를 표시합니다.
                zone_error_confirm_btn = gr.Button("확인", variant="primary")
                # 확인을 누르면 문구창이 꺼지는 버튼입니다.

            with gr.Group(visible=False) as alert_modal:
                # 변화 감지 또는 수동 호출 시 나타나는 문구창입니다.
                gr.Markdown("### 미상반응이 식별되었습니다.")
                # 요청한 알림 문구를 표시합니다.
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
            # 객체별 최종 누적 횟수를 보여주는 표입니다.
            counts_chart = gr.Plot(value=make_chart(initial_df))
            # 객체별 색상이 다른 Plotly 막대그래프입니다.

        with gr.Group(visible=False) as history_dashboard:
            # 추가 대시보드: 객체를 선택한 날짜와 시간(초단위)을 시간순으로 보여주는 누적표입니다.
            gr.Markdown("### 객체 선택 누적표 (시간순 정렬)")
            # 추가 대시보드 제목입니다.
            history_table = gr.Dataframe(value=initial_history_df, interactive=False)
            # 식별시각(YYYY-MM-DD HH:MM:SS), 구분, 사진번호를 시간순으로 표시하는 표입니다.

        dash_cctv_btn.click(
            fn=lambda: switch_dashboard("cctv"),
            inputs=None,
            outputs=[cctv_dashboard, history_dashboard, dash_cctv_btn, dash_history_btn],
        )
        # 기존 CCTV 대시보드로 전환합니다.

        dash_history_btn.click(
            fn=lambda: switch_dashboard("history"),
            inputs=None,
            outputs=[cctv_dashboard, history_dashboard, dash_cctv_btn, dash_history_btn],
        )
        # 시간순 이력 누적표 대시보드로 전환합니다.

        create_btn.click(
            fn=start_zone_creation,
            inputs=[frame_idx_state, zones_state],
            outputs=[
                is_creating_state,
                is_deleting_state,
                draft_points_state,
                closed_state,
                cctv_image,
                status_box,
                create_btn,
                delete_btn,
            ],
        )
        # '감지구역 생성' 클릭 시 생성 모드를 켭니다.

        delete_btn.click(
            fn=start_zone_deletion,
            inputs=[frame_idx_state, zones_state, draft_points_state],
            outputs=[
                is_creating_state,
                is_deleting_state,
                cctv_image,
                status_box,
                create_btn,
                delete_btn,
            ],
        )
        # '감지구역 삭제' 클릭 시 삭제 모드를 켭니다.

        stop_delete_btn.click(
            fn=stop_zone_deletion,
            inputs=[frame_idx_state, zones_by_frame := zones_state, draft_points_state],
            outputs=[
                is_deleting_state,
                cctv_image,
                status_box,
                delete_btn,
            ],
        )
        # '삭제 버튼 종료' 클릭 시 삭제 모드를 끕니다.

        cctv_image.select(
            fn=on_image_click,
            inputs=[
                is_creating_state,
                is_deleting_state,
                frame_idx_state,
                zones_state,
                draft_points_state,
                closed_state,
            ],
            outputs=[zones_state, draft_points_state, closed_state, cctv_image, status_box],
        )
        # 화면 클릭 시 삭제 모드면 해당 구역을 삭제하고, 생성 모드면 좌표를 찍습니다.

        finish_btn.click(
            fn=finish_zone_creation,
            inputs=[frame_idx_state, zones_state, draft_points_state],
            outputs=[
                is_creating_state,
                zones_state,
                draft_points_state,
                closed_state,
                cctv_image,
                status_box,
                create_btn,
                zone_error_modal,
            ],
        )
        # 교차 여부를 검사해 정상일 때만 구역을 누적하고, 교차 시 안내 문구창을 띄웁니다.

        zone_error_confirm_btn.click(
            fn=close_zone_error_modal,
            inputs=None,
            outputs=[zone_error_modal],
        )
        # 교차 안내 문구창에서 '확인'을 누르면 문구창을 닫습니다.

        prev_btn.click(
            fn=lambda idx, zones: switch_image(-1, idx, zones),
            inputs=[frame_idx_state, zones_state],
            outputs=[
                frame_idx_state,
                is_creating_state,
                is_deleting_state,
                draft_points_state,
                cctv_image,
                status_box,
                alert_modal,
                create_btn,
                delete_btn,
            ],
        )
        # '◀' 버튼으로 이전 화면으로 전환하며 해당 화면의 감지구역만 표시합니다.

        next_btn.click(
            fn=lambda idx, zones: switch_image(1, idx, zones),
            inputs=[frame_idx_state, zones_state],
            outputs=[
                frame_idx_state,
                is_creating_state,
                is_deleting_state,
                draft_points_state,
                cctv_image,
                status_box,
                alert_modal,
                create_btn,
                delete_btn,
            ],
        )
        # '▶' 버튼으로 다음 화면으로 전환하며 해당 화면의 감지구역만 표시합니다.

        manual_btn.click(
            fn=open_manual_modal,
            inputs=None,
            outputs=[alert_modal],
        )
        # '수동 식별창 열기' 클릭 시 '미상반응이 식별되었습니다.' 문구창을 띄웁니다.

        confirm_btn.click(
            fn=confirm_selection,
            inputs=[category_radio, counts_state, history_state, frame_idx_state],
            outputs=[counts_table, history_table, counts_chart, alert_modal, status_box],
        )
        # '확인' 클릭 시 누적 횟수와 시간순 이력표를 갱신하고 문구창을 닫습니다.

        confirm_btn.click(
            fn=lambda df, hist: (df, hist),
            inputs=[counts_table, history_table],
            outputs=[counts_state, history_state],
        )
        # 갱신된 누적 표와 시간순 이력표를 세션 상태에도 동기화합니다.

    return demo
    # 완성된 Gradio 앱을 반환합니다.


if __name__ == "__main__":
    # 이 파일을 직접 실행했을 때만 아래 코드가 동작합니다.
    host = "127.0.0.1"
    # 로컬 브라우저에서 접속할 호스트 주소입니다.
    port = 7860
    # Gradio 기본 접속 포트 번호입니다.
    print(f"브라우저 접속 주소: http://{host}:{port}")
    # Cursor 터미널에서 바로 접속 주소를 확인할 수 있게 출력합니다.
    demo = build_app()
    # Gradio Blocks 인스턴스를 생성합니다.
    demo.launch(server_name=host, server_port=port, share=True)
    # 외부 공유용 링크(share=True)와 함께 Gradio 웹 서버를 실행합니다.