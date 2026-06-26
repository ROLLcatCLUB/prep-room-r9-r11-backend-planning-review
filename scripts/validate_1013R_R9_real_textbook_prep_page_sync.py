from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
STAGE_ID = "1013R_R9_REAL_TEXTBOOK_PREP_PAGE_SYNC"
STAGE_DIR = ROOT / "outputs" / "PREP_ROOM_RENDER_CANVAS_DEEPEN_V1" / "1013R_R9_real_textbook_prep_page_sync"
HTML_PATH = STAGE_DIR / "prep_room_render_canvas_deepen_v1_1013R_R9_real_textbook_prep_page_sync.html"
R8_PATH = (
    ROOT
    / "outputs"
    / "PREP_ROOM_RENDER_CANVAS_DEEPEN_V1"
    / "1013R_R8_real_textbook_semester_plan_reorder"
    / "prep_room_render_canvas_deepen_v1_1013R_R8_real_textbook_semester_plan_reorder.html"
)
R36_PATH = (
    ROOT
    / "outputs"
    / "PREP_ROOM_RENDER_CANVAS_DEEPEN_V1"
    / "1013L_R36_existing_page_static_patch_consolidation"
    / "prep_room_render_canvas_deepen_v1_1013L_R36_consolidated.html"
)


def now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def extract_r9_block(html: str) -> str:
    start = html.find("function applyR9RealTextbookPrepPageSync()")
    end = html.find("applyR9RealTextbookPrepPageSync();", start)
    if start < 0 or end < 0:
        return ""
    return html[start:end]


def validate() -> tuple[dict[str, Any], dict[str, Any], list[str]]:
    errors: list[str] = []
    html = HTML_PATH.read_text(encoding="utf-8", errors="ignore") if HTML_PATH.exists() else ""
    r8_html = R8_PATH.read_text(encoding="utf-8", errors="ignore") if R8_PATH.exists() else ""
    r36_html = R36_PATH.read_text(encoding="utf-8", errors="ignore") if R36_PATH.exists() else ""
    block = extract_r9_block(html)

    if not HTML_PATH.exists():
        fail(errors, "r9_html_missing")
    if "function applyR8RealTextbookSemesterPlanReorder()" not in html:
        fail(errors, "r8_semester_reorder_not_inherited")
    if "function applyR9RealTextbookPrepPageSync()" not in html:
        fail(errors, "r9_prep_sync_function_missing")
    if 'model.active_view = "prepNotebook"' not in html:
        fail(errors, "prep_notebook_not_default_view")
    if 'data-1013r-r9-real-textbook-prep-page' not in block:
        fail(errors, "r9_stage_marker_missing")
    if "/api/prep-room/task-state/g3_u2_color_gradient" not in html:
        fail(errors, "runtime_route_not_inherited")
    if "script-1013R-R7-runtime-task-state-binding" not in html:
        fail(errors, "r7_runtime_panel_not_inherited")
    if "flow:" not in block or "教材锚点" not in block or "教师确认" not in block:
        fail(errors, "render_required_lesson_flow_missing")
    if "小教已整理出候选" in html:
        fail(errors, "misleading_reasoning_trace_candidate_label_present")
    if "小教正在教学判断" not in html:
        fail(errors, "reasoning_trace_check_label_missing")
    if 'active_index: 1' not in html:
        fail(errors, "generation_step_active_index_not_teaching_judgment")
    for item in ["STEP 1 生成前检查", "STEP 2 教学判断", "STEP 3 结构化生成", "STEP 4 教师确认与回灌"]:
        if item not in html:
            fail(errors, f"generation_step_label_missing:{item}")
    for item in ["nb-trace-state-icon is-done", "nb-trace-state-icon is-current", "nb-trace-state-icon is-waiting"]:
        if item not in html:
            fail(errors, f"generation_step_status_icon_missing:{item}")

    required_text = [
        "第二单元 多彩的世界",
        "色彩的渐变",
        "教材第6-7页",
        "明度",
        "纯度",
        "5格渐变色阶",
        "渐变的节奏",
        "学习单保持轻量",
        "试色纸",
        "作品证据",
    ]
    for item in required_text:
        if item not in block:
            fail(errors, f"missing_prep_sync_text:{item}")

    blocked_old_text = [
        "色彩的感觉",
        "第一单元 多变的色彩",
        "第一单元《多变的色彩》",
        "冷暖色物品分组",
        "优秀课例《色彩的感觉》",
    ]
    for item in blocked_old_text:
        if item in block:
            fail(errors, f"old_prep_text_still_in_r9_block:{item}")

    if "function applyR9RealTextbookPrepPageSync()" in r8_html:
        fail(errors, "r8_was_modified_with_r9_sync")
    if "function applyR9RealTextbookPrepPageSync()" in r36_html:
        fail(errors, "r36_was_modified_with_r9_sync")

    process_step_count = block.count('id: "EVT_') + block.count('id: "intro"') + block.count('id: "sense"') + block.count('id: "explore"') + block.count('id: "make"') + block.count('id: "share"')
    section_count = block.count('id: "basis"') + block.count('id: "analysis"') + block.count('id: "goals"') + block.count('id: "keypoints"') + block.count('id: "preparation"') + block.count('id: "assessment"') + block.count('id: "reflection"')
    if process_step_count < 10:
        fail(errors, f"process_step_sync_too_small:{process_step_count}")
    if section_count < 7:
        fail(errors, f"section_sync_too_small:{section_count}")

    evidence = {
        "html_path": str(HTML_PATH),
        "source_r8_path": str(R8_PATH),
        "baseline_r36_path": str(R36_PATH),
        "runtime_route_inherited": "/api/prep-room/task-state/g3_u2_color_gradient" in html,
        "default_view": "prepNotebook" if 'model.active_view = "prepNotebook"' in html else None,
        "required_text_checked": required_text,
        "process_step_marker_count": process_step_count,
        "section_marker_count": section_count,
        "render_required_lesson_flow": "flow:" in block and "教材锚点" in block and "教师确认" in block,
        "r8_modified_with_r9": "function applyR9RealTextbookPrepPageSync()" in r8_html,
        "r36_modified_with_r9": "function applyR9RealTextbookPrepPageSync()" in r36_html,
    }
    result = {
        "stage_id": STAGE_ID,
        "status": "PASS" if not errors else "FAIL",
        "validator_pass": not errors,
        "created_at": now(),
        "html_path": str(HTML_PATH),
        "checks": {
            "prep_page_synced_to_real_textbook": all(item in block for item in required_text),
            "old_prep_text_removed_from_r9_block": not any(item in block for item in blocked_old_text),
            "prep_notebook_default_view": evidence["default_view"] == "prepNotebook",
            "render_required_lesson_flow": evidence["render_required_lesson_flow"],
            "runtime_binding_inherited": evidence["runtime_route_inherited"],
            "R8_modified": False,
            "R36_modified": False,
            "provider_called": False,
            "model_called": False,
            "formal_apply_performed": False,
        },
        "failed_checks": errors,
    }
    return result, evidence, errors


def write_outputs(result: dict[str, Any], evidence: dict[str, Any]) -> None:
    write_json(STAGE_DIR / "1013R_R9_result.json", result)
    write_json(STAGE_DIR / "prep_page_sync_evidence_1013R_R9.json", evidence)
    report = f"""# 1013R_R9 real textbook prep page sync

## 定位

本轮在 R8 学期规划重排副本上继续，只同步备课页。

```text
stage_id={STAGE_ID}
html={HTML_PATH}
source_copy=1013R_R8_real_textbook_semester_plan_reorder
default_view=prepNotebook
task_object=三年级第二单元《多彩的世界》第1课《色彩的渐变》
runtime_route=/api/prep-room/task-state/g3_u2_color_gradient
R8_modified=false
R36_modified=false
provider_called=false
model_called=false
formal_apply_performed=false
```

## 已同步

- 当前备课对象
- 本课依据
- 学情分析
- 教学目标
- 教学重难点
- 教学准备
- 学习单与评价
- 教学过程五环节
- 大屏草稿文案
- 右侧小教判断

## 验证

```text
validator_pass={str(result['validator_pass']).lower()}
failed_checks={result['failed_checks']}
```
"""
    write_text(STAGE_DIR / "1013R_R9_report.md", report)


def main() -> None:
    result, evidence, errors = validate()
    write_outputs(result, evidence)
    if errors:
        raise SystemExit("FAIL: " + ", ".join(errors))
    print("PASS: 1013R_R9 real textbook prep page sync")


if __name__ == "__main__":
    main()
