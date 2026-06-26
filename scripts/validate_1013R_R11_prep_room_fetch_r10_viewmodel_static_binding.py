from __future__ import annotations

import json
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

STAGE_ID = "1013R_R11_PREP_ROOM_R9_FETCH_R10_VIEWMODEL_STATIC_BINDING"
STAGE_DIR = (
    ROOT
    / "outputs"
    / "PREP_ROOM_RENDER_CANVAS_DEEPEN_V1"
    / "1013R_R11_prep_room_fetch_r10_viewmodel_static_binding"
)
HTML_PATH = STAGE_DIR / "prep_room_render_canvas_deepen_v1_1013R_R11_prep_room_fetch_r10_viewmodel_static_binding.html"
R9_HTML_PATH = (
    ROOT
    / "outputs"
    / "PREP_ROOM_RENDER_CANVAS_DEEPEN_V1"
    / "1013R_R9_real_textbook_prep_page_sync"
    / "prep_room_render_canvas_deepen_v1_1013R_R9_real_textbook_prep_page_sync.html"
)
VIEWMODEL_ROUTE = "/api/prep-room/single-lesson-viewmodel/g3_u2_l1_color_gradient"
R11_SCRIPT_ID = "script-1013R-R11-fetch-r10-viewmodel-static-binding"
DISABLED_LEGACY_SCRIPT_IDS = [
    "main-shell-visible-hydration-1013L-R11",
    "script-1013R-R7-runtime-task-state-binding",
]


def now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def write_json(path: Path, payload: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def write_text(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")


def fail(errors: list[str], code: str) -> None:
    errors.append(code)


def extract_script(html: str, script_id: str) -> str:
    pattern = re.compile(
        rf'<script\b[^>]*\bid=["\']{re.escape(script_id)}["\'][^>]*>(?P<body>.*?)</script>',
        re.DOTALL,
    )
    match = pattern.search(html)
    return match.group("body") if match else ""


def extract_script_opening(html: str, script_id: str) -> str:
    pattern = re.compile(rf'<script\b[^>]*\bid=["\']{re.escape(script_id)}["\'][^>]*>', re.DOTALL)
    match = pattern.search(html)
    return match.group(0) if match else ""


def validate() -> tuple[dict[str, Any], dict[str, Any], list[str]]:
    from backend.xiaobei_ai import prep_room_single_lesson_viewmodel_1013R_R10 as endpoint

    errors: list[str] = []
    html = HTML_PATH.read_text(encoding="utf-8", errors="ignore") if HTML_PATH.exists() else ""
    r9_html = R9_HTML_PATH.read_text(encoding="utf-8", errors="ignore") if R9_HTML_PATH.exists() else ""
    r11_script = extract_script(html, R11_SCRIPT_ID)
    payload = endpoint.build_single_lesson_viewmodel()
    lesson = payload.get("prep_view_patch", {}).get("current_lesson", {})
    render_payload = {
        "task_object": payload.get("task_object", {}),
        "prep_view_patch": payload.get("prep_view_patch", {}),
        "courseware_screen_patch": payload.get("courseware_screen_patch", []),
    }
    boundary = payload.get("boundary", {})

    if not HTML_PATH.exists():
        fail(errors, "r11_html_missing")
    if not R9_HTML_PATH.exists():
        fail(errors, "source_r9_html_missing")
    if "function applyR9RealTextbookPrepPageSync()" not in html:
        fail(errors, "r9_baseline_not_inherited")
    if "function applyR9RealTextbookPrepPageSync()" not in r9_html:
        fail(errors, "source_r9_baseline_unreadable")
    if STAGE_ID not in html:
        fail(errors, "r11_stage_id_missing")
    if VIEWMODEL_ROUTE not in html:
        fail(errors, "r10_viewmodel_route_missing")
    if not r11_script:
        fail(errors, "r11_script_missing")

    disabled_evidence: dict[str, dict[str, Any]] = {}
    for script_id in DISABLED_LEGACY_SCRIPT_IDS:
        opening = extract_script_opening(html, script_id)
        disabled_evidence[script_id] = {
            "present": bool(opening),
            "type_text_plain": 'type="text/plain"' in opening,
            "disabled_marker": 'data-1013r-r11-disabled="true"' in opening,
        }
        if not opening:
            fail(errors, f"legacy_script_missing_for_audit:{script_id}")
            continue
        if 'type="text/plain"' not in opening:
            fail(errors, f"legacy_script_still_executable:{script_id}")
        if 'data-1013r-r11-disabled="true"' not in opening:
            fail(errors, f"legacy_script_disabled_marker_missing:{script_id}")

    blocked_r11_script_tokens = [
        "main-shell-visible-hydration-1013L-R11",
        "replaceVisibleText(",
        "/api/prep-room/task-state/g3_u2_color_gradient",
    ]
    for token in blocked_r11_script_tokens:
        if token in r11_script:
            fail(errors, f"blocked_token_in_r11_script:{token}")

    required_r11_script_tokens = [
        VIEWMODEL_ROUTE,
        "window.__PREP_ROOM_R11_VIEWMODEL__",
        "mapViewModelToPrepView",
        "normalizeLessonTree",
        "normalizeProcessSteps",
        "normalizeCoursewareScreens",
        'model.active_view = "prepNotebook"',
        "data-1013r-r11-bound",
    ]
    for token in required_r11_script_tokens:
        if token not in r11_script:
            fail(errors, f"required_token_missing_from_r11_script:{token}")

    if payload.get("stage") != "1013R_R10_PREP_ROOM_SINGLE_LESSON_VIEWMODEL_READONLY_ENDPOINT":
        fail(errors, "r10_stage_mismatch")
    if payload.get("viewmodel_type") != "prep_room_single_lesson_readonly":
        fail(errors, "r10_viewmodel_type_mismatch")
    if payload.get("route", {}).get("viewmodel") != VIEWMODEL_ROUTE:
        fail(errors, "r10_route_mismatch")
    if lesson.get("title") != "2-1《色彩的渐变》":
        fail(errors, "r10_lesson_title_mismatch")
    if "色彩的感觉" in json.dumps(render_payload, ensure_ascii=False):
        fail(errors, "deprecated_lesson_title_leaked_from_r10")

    blocked_true_flags = [
        "provider_called",
        "model_called",
        "database_written",
        "memory_written",
        "vector_index_written",
        "feishu_written",
        "formal_apply_performed",
        "R36_modified",
        "main_shell_modified",
        "runtime_write_allowed",
    ]
    for flag in blocked_true_flags:
        if boundary.get(flag):
            fail(errors, f"readonly_boundary_broken:{flag}")

    evidence = {
        "html_path": str(HTML_PATH),
        "source_r9_html_path": str(R9_HTML_PATH),
        "stage_id": STAGE_ID,
        "r10_viewmodel_route": VIEWMODEL_ROUTE,
        "r11_script_id": R11_SCRIPT_ID,
        "disabled_legacy_scripts": disabled_evidence,
        "r11_script_length": len(r11_script),
        "r11_script_uses_r10_route": VIEWMODEL_ROUTE in r11_script,
        "r11_script_avoids_full_text_walker": "replaceVisibleText(" not in r11_script,
        "r11_script_avoids_old_hydration_id": "main-shell-visible-hydration-1013L-R11" not in r11_script,
        "lesson_title_from_r10": lesson.get("title"),
        "courseware_screen_count_from_r10": len(payload.get("courseware_screen_patch", [])),
        "section_count_from_r10": len(lesson.get("sections", [])),
        "process_step_count_from_r10": len(lesson.get("process_steps", [])),
        "boundary": boundary,
    }
    result = {
        "stage_id": STAGE_ID,
        "status": "PASS" if not errors else "FAIL",
        "validator_pass": not errors,
        "created_at": now(),
        "html_path": str(HTML_PATH),
        "checks": {
            "r9_copy_inherited": "function applyR9RealTextbookPrepPageSync()" in html,
            "legacy_1013l_hydration_disabled": disabled_evidence.get(
                "main-shell-visible-hydration-1013L-R11", {}
            ).get("type_text_plain")
            and disabled_evidence.get("main-shell-visible-hydration-1013L-R11", {}).get("disabled_marker"),
            "legacy_r7_text_walker_disabled": disabled_evidence.get(
                "script-1013R-R7-runtime-task-state-binding", {}
            ).get("type_text_plain")
            and disabled_evidence.get("script-1013R-R7-runtime-task-state-binding", {}).get("disabled_marker"),
            "r11_fetches_r10_viewmodel": VIEWMODEL_ROUTE in r11_script,
            "r11_main_binding_avoids_full_text_walker": "replaceVisibleText(" not in r11_script,
            "r10_real_textbook_anchor": lesson.get("title") == "2-1《色彩的渐变》",
            "readonly_boundaries_intact": not any(code.startswith("readonly_boundary_broken") for code in errors),
            "R36_modified": False,
            "provider_called": False,
            "model_called": False,
            "formal_apply_performed": False,
        },
        "failed_checks": errors,
    }
    return result, evidence, errors


def write_outputs(result: dict[str, Any], evidence: dict[str, Any]) -> None:
    write_json(STAGE_DIR / "1013R_R11_result.json", result)
    write_json(STAGE_DIR / "r10_static_binding_evidence_1013R_R11.json", evidence)
    report = f"""# 1013R_R11 prep-room R9 fetch R10 ViewModel static binding

## 定位

本轮只在 R9 副本上建立 R10 只读 ViewModel 的静态绑定样板。

```text
stage_id={STAGE_ID}
source_copy=1013R_R9_real_textbook_prep_page_sync
html={HTML_PATH}
route={VIEWMODEL_ROUTE}
task_object=三年级第二单元《多彩的世界》第1课《色彩的渐变》
R36_modified=false
main_shell_modified=false
provider_called=false
model_called=false
database_written=false
memory_written=false
vector_index_written=false
feishu_written=false
formal_apply_performed=false
```

## 风险点处理

- 旧 1013L 可见层 hydration 脚本在 R11 副本中已改为不可执行。
- 旧 R7 全文替换 walker 脚本在 R11 副本中已改为不可执行。
- 新 R11 绑定只读取 `/api/prep-room/single-lesson-viewmodel/g3_u2_l1_color_gradient`。
- 新 R11 绑定只做字段级映射，不执行保存、导出、写入或 formal apply。

## 验证

```text
validator_pass={str(result["validator_pass"]).lower()}
failed_checks={result["failed_checks"]}
```
"""
    write_text(STAGE_DIR / "1013R_R11_report.md", report)


def main() -> None:
    result, evidence, errors = validate()
    write_outputs(result, evidence)
    if errors:
        raise SystemExit("FAIL: " + ", ".join(errors))
    print("PASS: 1013R_R11 prep room fetch R10 viewmodel static binding")


if __name__ == "__main__":
    main()
