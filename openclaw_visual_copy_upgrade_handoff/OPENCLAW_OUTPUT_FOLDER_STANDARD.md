# OpenClaw 副本升级输出目录标准

OpenClaw 请统一使用以下目录：

```text
D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013S_OPENCLAW_VISUAL_COPY_UPGRADE\
```

## 目录结构

```text
1013S_OPENCLAW_VISUAL_COPY_UPGRADE\
  README.md
  source\
    prep_room_render_canvas_deepen_v1_1013S_openclaw_visual_copy_upgrade.source_from_R36.html
    BASELINE_SOURCE.txt
  work\
    prep_room_render_canvas_deepen_v1_1013S_openclaw_visual_copy_upgrade.work.html
  final\
    prep_room_render_canvas_deepen_v1_1013S_openclaw_visual_copy_upgrade.html
  index\
    OPENCLAW_VISUAL_UPGRADE_INDEX.md
    CHANGELOG.md
    FILE_MANIFEST.json
    VISUAL_DECISIONS.md
    KNOWN_LIMITS.md
  screenshots\
    before_desktop.png
    after_desktop.png
    before_mobile.png
    after_mobile.png
  diffs\
    r36_to_1013S_visual_upgrade.diff
    changed_selectors.md
  validation\
    OPENCLAW_VALIDATION.json
    smoke_notes.md
```

## 文件命名要求

```text
final_html=prep_room_render_canvas_deepen_v1_1013S_openclaw_visual_copy_upgrade.html
source_html=prep_room_render_canvas_deepen_v1_1013S_openclaw_visual_copy_upgrade.source_from_R36.html
work_html=prep_room_render_canvas_deepen_v1_1013S_openclaw_visual_copy_upgrade.work.html
```

## README 必须写清楚

```text
source_baseline_path=
source_baseline_stage=1013L_R36_existing_page_static_patch_consolidation
visual_upgrade_scope=
content_anchor_policy=
changed_files=
open_command=
validation_status=
known_limits=
```

## FILE_MANIFEST.json 建议字段

```json
{
  "stage": "1013S_OPENCLAW_VISUAL_COPY_UPGRADE",
  "created_by": "OpenClaw",
  "baseline_stage": "1013L_R36_existing_page_static_patch_consolidation",
  "baseline_html": "D:/Documents/SmartEdu/xiaobei-core/outputs/PREP_ROOM_RENDER_CANVAS_DEEPEN_V1/1013L_R36_existing_page_static_patch_consolidation/prep_room_render_canvas_deepen_v1_1013L_R36_consolidated.html",
  "final_html": "D:/Documents/SmartEdu/xiaobei-core/outputs/PREP_ROOM_RENDER_CANVAS_DEEPEN_V1/1013S_OPENCLAW_VISUAL_COPY_UPGRADE/final/prep_room_render_canvas_deepen_v1_1013S_openclaw_visual_copy_upgrade.html",
  "direct_source_edit_performed": false,
  "R36_modified": false,
  "provider_called": false,
  "model_called": false,
  "database_written": false,
  "formal_apply_performed": false,
  "changed_files": [],
  "screenshots": [],
  "validation": {}
}
```

## 方便 Codex 后续接手的最低交付

OpenClaw 至少要给出：

```text
1. final/prep_room_render_canvas_deepen_v1_1013S_openclaw_visual_copy_upgrade.html
2. index/OPENCLAW_VISUAL_UPGRADE_INDEX.md
3. index/FILE_MANIFEST.json
4. screenshots/after_desktop.png
5. validation/OPENCLAW_VALIDATION.json
```
