# 1013R_R5 小教任务状态化备课室升级版静态嵌入页

## 定位

本轮不是新开游离页面，而是在 `PREP_ROOM_RENDER_CANVAS_DEEPEN_V1` 原型输出脉络中新增一套升级版静态嵌入页。

当前对象固定为：

```text
第二单元《编织·纸艺》
四年级《穿穿编编》
```

## 本轮做了什么

1. 将 R5 产品基线中的“先有场景、先有状态、先有预览”转成可打开的静态页。
2. 将旧备课过程流中的块状推进方式迁移到页面上：老师需求、小教理解、任务规划、材料定位、预览入口。
3. 将《穿穿编编》放回第二单元《编织·纸艺》的单元结构里，而不是做成单课孤页。
4. 第一屏强化“备课室 / 当前对象 / 小教判断 / 已知材料 / 缺口 / 建议动作 / 预览区 / 确认动作”。

## 边界

```text
preview_only=true
fixture_only=true
static_page_only=true
ai_generated_source_reference_only=true
source_material_standard_alignment_allowed=false
field_schema_standard_alignment_allowed=false
formal_apply_performed=false
R36_modified=false
main_shell_modified=false
provider_called=false
model_called=false
runtime_connected=false
database_written=false
memory_written=false
vector_index_written=false
feishu_written=false
main_project_pushed=false
```

## 资料口径

资料库中的教学设计、以及前面已经形成过的字段设计，均按 AI 生成参考资料处理。

它们本轮只用于帮助页面形成真实的备课场景感，不能作为：

1. 教学设计标准；
2. 字段标准；
3. 官方依据；
4. 模型输出必须对齐的标准答案。

## 主要输出

```text
prep_room_render_canvas_deepen_v1_1013R_R5_xiaojiao_task_state_upgrade_embedded_static.html
fixture_1013R_R5_xiaojiao_task_state_upgrade_embedded_static.json
1013R_R5_result.json
validate_1013R_R5_xiaojiao_task_state_upgrade_embedded_static.py
```

## 验收口径

本页只验 R5 的 8 条静态体验标准：

1. 第一眼能看出当前空间是备课室。
2. 第一眼能看出当前对象是四年级《穿穿编编》。
3. 第一眼能看出小教判断老师正在备课。
4. 能看到已知材料、缺口、建议动作。
5. 能看到预览区，而不是只有聊天气泡。
6. 能看到确认动作：继续精修、生成课件、做评价表。
7. 输入框不是“请输入问题”，而是“告诉小教你要推进哪一步”。
8. 整体观感是教师工作推进系统。
