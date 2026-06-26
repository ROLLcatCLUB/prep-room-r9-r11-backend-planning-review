from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parent
HTML = ROOT / "prep_room_render_canvas_deepen_v1_1013R_R5_xiaojiao_task_state_upgrade_embedded_static.html"
FIXTURE = ROOT / "fixture_1013R_R5_xiaojiao_task_state_upgrade_embedded_static.json"
RESULT = ROOT / "1013R_R5_result.json"


REQUIRED_TEXT = [
    "备课室",
    "四年级《穿穿编编》",
    "小教判断",
    "正在备课",
    "已知材料",
    "缺口",
    "建议动作",
    "生成完整备课预览",
    "教案结构",
    "活动流程",
    "评价建议",
    "继续精修",
    "生成课件",
    "做评价表",
    "告诉小教你要推进哪一步",
    "第二单元《编织·纸艺》",
]

BANNED_TEXT = [
    "请输入问题",
    "请输入你的问题",
]

FALSE_FLAGS = [
    "source_material_standard_alignment_allowed",
    "field_schema_standard_alignment_allowed",
    "formal_apply_performed",
    "R36_modified",
    "main_shell_modified",
    "provider_called",
    "model_called",
    "runtime_connected",
    "database_written",
    "memory_written",
    "vector_index_written",
    "feishu_written",
    "main_project_pushed",
]


def fail(message: str) -> None:
    raise SystemExit(f"status=FAIL\nreason={message}")


def main() -> None:
    if not HTML.exists():
        fail(f"missing html: {HTML.name}")
    if not FIXTURE.exists():
        fail(f"missing fixture: {FIXTURE.name}")
    if not RESULT.exists():
        fail(f"missing result: {RESULT.name}")

    html = HTML.read_text(encoding="utf-8")
    fixture = json.loads(FIXTURE.read_text(encoding="utf-8"))
    result = json.loads(RESULT.read_text(encoding="utf-8"))

    missing = [text for text in REQUIRED_TEXT if text not in html]
    if missing:
        fail("missing required html text: " + ", ".join(missing))

    banned = [text for text in BANNED_TEXT if text in html]
    if banned:
        fail("banned input wording present: " + ", ".join(banned))

    if fixture["boundary_flags"].get("preview_only") is not True:
        fail("fixture preview_only must be true")
    if fixture["boundary_flags"].get("fixture_only") is not True:
        fail("fixture fixture_only must be true")
    if result["boundary_flags"].get("preview_only") is not True:
        fail("result preview_only must be true")
    if result["boundary_flags"].get("fixture_only") is not True:
        fail("result fixture_only must be true")
    if fixture["boundary_flags"].get("ai_generated_source_reference_only") is not True:
        fail("fixture ai_generated_source_reference_only must be true")
    if result["boundary_flags"].get("ai_generated_source_reference_only") is not True:
        fail("result ai_generated_source_reference_only must be true")

    for flag in FALSE_FLAGS:
        if fixture["boundary_flags"].get(flag) is not False:
            fail(f"fixture flag must be false: {flag}")
        if result["boundary_flags"].get(flag) is not False:
            fail(f"result flag must be false: {flag}")

    criteria = result.get("acceptance_summary", {})
    if not criteria or not all(criteria.values()):
        fail("acceptance_summary values must all be true")

    print("status=PASS")
    print("stage=1013R_R5_XIAOJIAO_TASK_STATE_UPGRADE_EMBEDDED_STATIC")
    print("acceptance_checked=8")
    print("R36_modified=false")
    print("provider_called=false")
    print("model_called=false")


if __name__ == "__main__":
    main()
