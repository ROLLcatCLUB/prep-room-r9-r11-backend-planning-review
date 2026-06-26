# R36 视觉基线版本信息

## 基线文件

```text
absolute_path=D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013L_R36_existing_page_static_patch_consolidation\prep_room_render_canvas_deepen_v1_1013L_R36_consolidated.html
stage=1013L_R36_existing_page_static_patch_consolidation
filename=prep_room_render_canvas_deepen_v1_1013L_R36_consolidated.html
last_write_time=2026-06-22 02:14:02
size_bytes=878939
role=visual_baseline
```

## 同目录证据文件

```text
D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013L_R36_existing_page_static_patch_consolidation\1013L_R36_result.json
D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013L_R36_existing_page_static_patch_consolidation\1013L_R36_report.md
D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013L_R36_existing_page_static_patch_consolidation\static_patch_consolidation_smoke_1013L_R36.json
```

## 参考但不可当基线的后续实验线

这些可以作为视觉参考，但 OpenClaw 不应从它们作为主副本起点：

```text
R37=D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013L_R37_art_demo_body_written_preview\prep_room_render_canvas_deepen_v1_1013L_R37_art_demo_body_written_preview.html
R38=D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013L_R38_other_process_sections_body_written_preview\prep_room_render_canvas_deepen_v1_1013L_R38_other_process_sections_body_written_preview.html
R39=D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013L_R39_art_demo_structured_visible_preview\prep_room_render_canvas_deepen_v1_1013L_R39_art_demo_structured_visible_preview.html
R5_TASK_STATE=D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013R_R5_xiaojiao_task_state_upgrade_embedded_static\prep_room_render_canvas_deepen_v1_1013R_R5_xiaojiao_task_state_upgrade_embedded_static.html
```

## 关键警告

```text
R36 中的“色彩的感觉”是旧原型课题，不是当前教材锚点。
视觉升级可以复用 R36 的页面结构和样式，但文案锚点应改向：
三年级 第二单元《多彩的世界》第1课《色彩的渐变》。
```

## 建议复制命令

PowerShell 示例：

```powershell
$root = "D:\Documents\SmartEdu\xiaobei-core"
$source = "$root\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013L_R36_existing_page_static_patch_consolidation\prep_room_render_canvas_deepen_v1_1013L_R36_consolidated.html"
$targetDir = "$root\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013S_OPENCLAW_VISUAL_COPY_UPGRADE\source"
New-Item -ItemType Directory -Force -Path $targetDir | Out-Null
Copy-Item -LiteralPath $source -Destination "$targetDir\prep_room_render_canvas_deepen_v1_1013S_openclaw_visual_copy_upgrade.source_from_R36.html"
```
