# 1013R_R7 existing page runtime task state binding

## 定位

本轮只在 R36 的副本中接入后端只读任务状态，不修改 R36，不正式回灌。

```text
stage_id=1013R_R7_EXISTING_PAGE_RUNTIME_TASK_STATE_BINDING
baseline=1013L_R36_consolidated
html=D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013R_R7_existing_page_runtime_task_state_binding\prep_room_render_canvas_deepen_v1_1013R_R7_runtime_task_state_binding.html
route=/api/prep-room/task-state/g3_u2_color_gradient
task_object=三年级《色彩的渐变》
runtime_fetch_bound=true
R36_modified=false
provider_called=false
model_called=false
formal_apply_performed=false
```

## 页面行为

1. 打开 R7 HTML 后，页面会请求 `/api/prep-room/task-state/g3_u2_color_gradient`。
2. 请求成功后，页面右下角显示后端任务状态。
3. 副本页面会把旧的 `色彩的感觉` 可见文本临时纠偏为 `色彩的渐变`。
4. 原生编辑弹出框样式继续保留：`r36-edit-bubble`、`nb-edit-panel`、`nb-edit-surface`。

## 验证

```text
validator_pass=true
failed_checks=[]
```
