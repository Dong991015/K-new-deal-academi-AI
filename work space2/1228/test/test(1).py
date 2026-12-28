# CCTV 감지구역 감시 화면
# 철책 사진에서 구역을 그리고, 구역 안 픽셀이 바뀌면 미상반응 문구창을 띄운다.

from pathlib import Path
# 이 파일 옆의 사진 경로를 만들려고 Path를 가져온다. 실행 폴더가 달라도 사진을 찾게 하려는 것이다.

import cv2
# 사진을 읽고 빨간 선을 그리며 픽셀 차이를 계산하려고 OpenCV를 가져온다.

import gradio as gr
# 버튼과 사진, 선택란이 있는 브라우저 화면을 만들려고 Gradio를 가져온다.

import numpy as np
# 구역 안쪽만 남기는 가림막을 만들려고 numpy를 가져온다. OpenCV 사진도 이 배열로 다룬다.

import pandas as pd
# 대상별 누적 횟수를 표로 보여 주려고 pandas를 가져온다.


BASE_DIR = Path(__file__).resolve().parent
# 이 코드가 있는 폴더를 저장한다. 다른 위치에서 실행해도 같은 사진을 읽게 하려는 것이다.

FRAME_PATHS = [BASE_DIR / "cctv_1.jpg", BASE_DIR / "cctv_2.jpg"]
# 함께 올린 CCTV 사진 두 장의 위치를 순서대로 둔다. 화살표가 이 순서로 사진을 바꾼다.

LABELS = ["바람", "고라니", "멧돼지", "미상인원", "확인불가"]
# 문구창에서 고를 이름을 한곳에 모은다. 아래 표의 줄 순서도 이 목록을 따른다.

PIXEL_GAP = 25
# 한 픽셀의 밝기 차이가 이 값보다 커야 변화로 본다. 아주 작은 흔들림은 무시하려는 것이다.

CHANGE_LIMIT = 80
# 구역 안에서 바뀐 픽셀이 이 개수보다 많아야 알림을 띄운다. 점 몇 개만 바뀐 경우는 넘기려는 것이다.

RED = (255, 0, 0)
# 화면 사진은 빨강, 초록, 파랑 순서라서 빨간색을 (255, 0, 0)으로 둔다.


RIGHT_CLICK_JS = """
() => {
  if (window.__cctvRightClickBound) {
    return;
  }
  window.__cctvRightClickBound = true;
  document.addEventListener("contextmenu", (event) => {
    const root = event.target.closest("#cctv-view");
    if (!root) {
      return;
    }
    const img = root.querySelector("img");
    if (!img || !img.naturalWidth) {
      return;
    }
    event.preventDefault();
    const box = img.getBoundingClientRect();
    const scale = Math.min(box.width / img.naturalWidth, box.height / img.naturalHeight, 1);
    const padX = (box.width - img.naturalWidth * scale) / 2;
    const padY = (box.height - img.naturalHeight * scale) / 2;
    const x = Math.round((event.clientX - box.left - padX) / scale);
    const y = Math.round((event.clientY - box.top - padY) / scale);
    if (x < 0 || y < 0 || x >= img.naturalWidth || y >= img.naturalHeight) {
      return;
    }
    const field = document.querySelector("#right-click-box textarea");
    if (!field) {
      return;
    }
    const setter = Object.getOwnPropertyDescriptor(window.HTMLTextAreaElement.prototype, "value").set;
    setter.call(field, x + "," + y + "," + Date.now());
    field.dispatchEvent(new Event("input", { bubbles: true }));
  }, true);
}
"""
# 사진 위에서 우클릭하면 브라우저 메뉴를 막고, 사진 속 좌표를 숨은 입력칸에 넣는다.


PAGE_CSS = """
.gradio-container { max-width: 1360px !important; margin-left: auto !important; margin-right: auto !important; }
#alert-box { border: 3px solid #c0392b; background: #fff5f5; padding: 12px; max-width: 1040px; margin: 12px auto; }
#cctv-row { display: flex; justify-content: center; align-items: center; gap: 16px; width: 100%; }
#cctv-view { width: min(1040px, 84vw) !important; max-width: 1040px !important; margin: 0 auto !important; }
#cctv-view img { cursor: crosshair; width: 100% !important; max-height: 72vh !important; height: auto !important; object-fit: contain; }
#controls-row { max-width: 1040px; margin: 8px auto 0 auto; }
"""
# CCTV 사진 행을 브라우저 정중앙에 두고, 화면 크기에 맞춰 크게 보이게 한다.


def read_frame(path):
    raw = cv2.imread(str(path))
    if raw is None:
        raise FileNotFoundError(f"CCTV 사진을 읽을 수 없습니다: {path}")
    # 파일이 없거나 깨졌을 때 빈 배열로 인한 후속 오류를 막기 위해 즉시 알린다.
    frame = cv2.cvtColor(raw, cv2.COLOR_BGR2RGB)
    # 브라우저와 같은 RGB 순서로 바꾼다.
    return frame


def load_frames():
    return [read_frame(path) for path in FRAME_PATHS]
    # 사진 경로 목록을 순서대로 읽어 반환한다.


def empty_counts():
    return {name: 0 for name in LABELS}
    # 대상별 누적 횟수를 0으로 초기화한다.


def make_table(counts):
    rows = {"객체": list(LABELS), "누적횟수": [counts[name] for name in LABELS]}
    return pd.DataFrame(rows)


def clamp_point(x, y, frame):
    height, width = frame.shape[:2]
    safe_x = min(max(int(x), 0), width - 1)
    safe_y = min(max(int(y), 0), height - 1)
    return [safe_x, safe_y]


def draw_marks(view, points):
    for point in points:
        cv2.circle(view, (int(point[0]), int(point[1])), 5, RED, -1)
    return view


def draw_edges(view, points, closed):
    if len(points) < 2:
        return view
    last = len(points) if closed else len(points) - 1
    for index in range(max(last, 0)):
        start = (int(points[index][0]), int(points[index][1]))
        nxt = points[(index + 1) % len(points)]
        end = (int(nxt[0]), int(nxt[1]))
        cv2.line(view, start, end, RED, 2)
    return view


def draw_zone(frame, points, closed):
    view = frame.copy()
    view = draw_marks(view, points)
    view = draw_edges(view, points, closed)
    return view


def zone_text(drawing, closed, index, total):
    if drawing:
        return f"사진 {index + 1}/{total} · 감지구역 생성 중: 좌클릭으로 점을 찍고, 끝나면 '감지구역 생성종료' 또는 우클릭을 누르세요."
    if closed:
        return f"사진 {index + 1}/{total} · 감지구역 저장됨(추가 입력 잠금). 이 사진에 저장된 구역만 표시합니다."
    return f"사진 {index + 1}/{total} · 감지구역 생성 꺼짐. '감지구역 생성'을 누른 뒤 구역을 그리세요."


def empty_zones(total):
    return [{"points": [], "closed": False} for _ in range(total)]
    # 사진 장수만큼 독립적인 구역 상태를 만든다.


def copy_zones(zones):
    return [
        {"points": [list(point) for point in zone["points"]], "closed": bool(zone["closed"])}
        for zone in zones
    ]
    # 상태 변이를 막기 위해 깊은 복사를 수행한다.


def save_zone(zones, index, points, closed):
    updated = copy_zones(zones)
    updated[index] = {"points": [list(point) for point in points], "closed": bool(closed)}
    return updated
    # 선택한 사진 번호의 구역만 갱신한다.


def start_zone(frames, index, zones):
    zones = save_zone(zones, index, [], False)
    # 현재 사진의 이전 구역만 초기화하고 다른 사진 구역은 유지한다.
    view = draw_zone(frames[index], [], False)
    status = zone_text(True, False, index, len(frames))
    return view, True, zones, status, gr.update(value="감지구역 생성 중")


def add_point(evt: gr.SelectData, drawing, zones, frames, index):
    current = zones[index]
    points = current["points"]
    closed = current["closed"]
    if not drawing:
        view = draw_zone(frames[index], points, closed)
        return view, zones, zone_text(False, closed, index, len(frames))
    point = clamp_point(evt.index[0], evt.index[1], frames[index])
    new_points = list(points) + [point]
    zones = save_zone(zones, index, new_points, False)
    view = draw_zone(frames[index], new_points, False)
    status = f"사진 {index + 1}/{len(frames)} · 점 {len(new_points)}개를 찍었습니다. 계속 찍거나 '감지구역 생성종료'를 누르세요."
    return view, zones, status


def read_click(text):
    if text is None or str(text).count(",") < 1:
        return None
    parts = str(text).split(",")
    return int(parts[0]), int(parts[1])


def finish_zone(drawing, zones, frames, index):
    points = [list(point) for point in zones[index]["points"]]
    closed = len(points) >= 3
    zones = save_zone(zones, index, points, closed)
    # 찍힌 좌표는 남기고, drawing=False로 돌려 추가 좌표를 찍지 못하게 한다.
    view = draw_zone(frames[index], points, closed)
    if closed:
        status = f"사진 {index + 1}/{len(frames)} · 감지구역 생성 종료(점 {len(points)}개 저장, 추가 입력 잠금)."
    else:
        status = f"사진 {index + 1}/{len(frames)} · 감지구역 생성 종료(점이 3개 미만이라 닫힌 구역 미생성, 추가 입력 잠금)."
    return view, False, zones, status, gr.update(value="감지구역 생성")


def close_zone(text, drawing, zones, frames, index):
    click = read_click(text)
    current = zones[index]
    if click is None or not drawing:
        view = draw_zone(frames[index], current["points"], current["closed"])
        return view, drawing, zones, zone_text(drawing, current["closed"], index, len(frames)), gr.update()
    return finish_zone(drawing, zones, frames, index)


def next_index(index, step, total):
    return (int(index) + int(step)) % int(total)


def count_changes(before, after, points):
    mask = np.zeros(before.shape[:2], dtype=np.uint8)
    polygon = np.array(points, dtype=np.int32)
    cv2.fillPoly(mask, [polygon], 255)
    diff = cv2.absdiff(before, after)
    gray = cv2.cvtColor(diff, cv2.COLOR_RGB2GRAY)
    changed = int(np.count_nonzero((gray > PIXEL_GAP) & (mask > 0)))
    return changed


def alert_parts(alert):
    if not alert:
        return gr.update(), gr.update()
    return (
        gr.update(visible=True),
        "감지영역 안에서 픽셀 변화가 확인되었습니다. 대상을 고른 뒤 확인을 누르세요.",
    )


def move_frame(step, index, frames, zones):
    new_index = next_index(index, step, len(frames))
    shown = zones[new_index]
    # 새 사진에는 그 사진에 저장된 구역만 그려서 이전 사진의 구역이 남지 않게 한다.
    view = draw_zone(frames[new_index], shown["points"], shown["closed"])
    status = zone_text(False, shown["closed"], new_index, len(frames))

    alert = False
    old = zones[index]
    if old["closed"] and len(old["points"]) >= 3:
        changed = count_changes(frames[index], frames[new_index], old["points"])