# OpenClaw 视觉副本升级交接

生成时间：2026-06-26

## 一句话口径

请基于 R36 consolidated HTML 新建副本做视觉升级，不要直接改 R36 源文件，不要基于 R22 / O_R2 / M_R5。

## 当前已打开的视觉基线

```text
BASELINE_STAGE=1013L_R36_existing_page_static_patch_consolidation
BASELINE_HTML=D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013L_R36_existing_page_static_patch_consolidation\prep_room_render_canvas_deepen_v1_1013L_R36_consolidated.html
BASELINE_ROLE=visual_baseline_only
DIRECT_SOURCE_EDIT_ALLOWED=false
```

## 当前教学锚点纠偏

R36 视觉基线内仍包含旧原型课题 `色彩的感觉`，但它不是本轮三年级教材目录中的课。

当前真实任务对象应按最新纠偏使用：

```text
GRADE=三年级
UNIT=第二单元《多彩的世界》
LESSON=第1课《色彩的渐变》
TEXTBOOK_PAGE=/6
RUNTIME_ROUTE=/api/prep-room/task-state/g3_u2_color_gradient
```

目录校正文件：

```text
D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013R_R6_prep_room_old_material_runtime_bridge\g3_textbook_catalog_rearranged_1013R_R6.md
D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013R_R6_prep_room_old_material_runtime_bridge\g3_textbook_catalog_rearranged_1013R_R6.json
```

## OpenClaw 允许做什么

```text
allowed:
- 复制 R36 HTML 到独立副本目录
- 只做视觉结构、版式、层级、交互可见状态、视觉引导、响应式适配升级
- 保留原生弹出框样式体系
- 标记所有变更点和对应文件索引
- 输出可打开 HTML
- 输出截图、变更清单、回滚说明
```

## OpenClaw 禁止做什么

```text
forbidden:
- 不直接修改 R36 源文件
- 不基于 R22 / O_R2 / M_R5
- 不把旧课题“色彩的感觉”继续当教材锚点
- 不接 provider/model/runtime
- 不 formal apply
- 不写数据库/记忆/向量/飞书
- 不推主项目
- 不改 foundation contracts
```

## 弹出框样式要求

必须复用 R36 原生样式，不要新造一套弹窗组件：

```text
nb-edit-bubble
nb-edit-panel
nb-edit-surface
nb-before-after
nb-soft-button
r36-edit-bubble
```

## 推荐输出目录

OpenClaw 请把所有副本升级内容放到：

```text
D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013S_OPENCLAW_VISUAL_COPY_UPGRADE\
```

目录标准见：

```text
D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\OPENCLAW_VISUAL_COPY_UPGRADE_HANDOFF_20260626\OPENCLAW_OUTPUT_FOLDER_STANDARD.md
```
