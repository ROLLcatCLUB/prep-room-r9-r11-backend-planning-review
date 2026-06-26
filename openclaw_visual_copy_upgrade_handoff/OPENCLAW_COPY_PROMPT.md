# 可直接复制给 OpenClaw 的任务说明

请基于以下基线做一个视觉升级副本，不要直接改源文件。

```text
PROJECT_ROOT=D:\Documents\SmartEdu\xiaobei-core
BASELINE_HTML=D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013L_R36_existing_page_static_patch_consolidation\prep_room_render_canvas_deepen_v1_1013L_R36_consolidated.html
BASELINE_STAGE=1013L_R36_existing_page_static_patch_consolidation
TARGET_STAGE=1013S_OPENCLAW_VISUAL_COPY_UPGRADE
TARGET_DIR=D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013S_OPENCLAW_VISUAL_COPY_UPGRADE
FINAL_HTML=D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013S_OPENCLAW_VISUAL_COPY_UPGRADE\final\prep_room_render_canvas_deepen_v1_1013S_openclaw_visual_copy_upgrade.html
```

当前视觉基线是 R36 consolidated。不要基于 R22 / O_R2 / M_R5。R37/R38/R39 只可参考，不可作为主基线。

本轮重点是视觉升级：

```text
focus:
- 首屏工作对象是否清楚
- 左侧空间导航是否清晰
- 中央备课正文阅读层级
- 右侧预览/资料/课件区视觉密度
- 编辑弹出框是否自然、轻、不遮挡主线
- 大屏/课件预览是否更像真实工作台而不是临时卡片
- 移动端/窄屏是否不重叠
```

必须保留并复用原生编辑弹出框样式：

```text
nb-edit-bubble
nb-edit-panel
nb-edit-surface
nb-before-after
nb-soft-button
r36-edit-bubble
```

教学锚点不要继续使用旧原型课题 `色彩的感觉`。当前真实锚点是：

```text
三年级
第二单元《多彩的世界》
第1课《色彩的渐变》
教材页码：/6
```

资料口径：

```text
教材目录来源=用户提供的三年级目录照片
本地知识库教材图片=只有索引，未完成 OCR
旧 AI 教案=参考资料，不是标准
旧字段设计=参考资料，不是标准
```

禁止：

```text
- 不直接修改 R36 源文件
- 不写数据库/记忆/向量/飞书
- 不接 provider/model/runtime
- 不 formal apply
- 不推主项目
- 不改 foundation contracts
- 不把“色彩的感觉”继续当当前教材课
```

请按以下目录标准输出：

```text
D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013S_OPENCLAW_VISUAL_COPY_UPGRADE\
  source\
  work\
  final\
  index\
  screenshots\
  diffs\
  validation\
```

最低交付：

```text
final\prep_room_render_canvas_deepen_v1_1013S_openclaw_visual_copy_upgrade.html
index\OPENCLAW_VISUAL_UPGRADE_INDEX.md
index\FILE_MANIFEST.json
screenshots\after_desktop.png
validation\OPENCLAW_VALIDATION.json
```
