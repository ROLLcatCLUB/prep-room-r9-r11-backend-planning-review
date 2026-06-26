# 1013R_R12 PREP ROOM BACKEND PLANNING GPT REVIEW PACKAGE

## Purpose

This package is for GPT planning review before continuing backend integration for the Shiwei prep-room page.

Current direction:

```text
real textbook object
  -> prep-room rendered page
  -> readonly ViewModel endpoint
  -> Xiaojiao task-state contract
  -> teacher confirmation gate
  -> later runtime / apply only after explicit gate
```

This package does not perform backend widening. It only gathers the current evidence, previous package index, OpenClaw/Claude mechanism research, and R5-R11 outputs so GPT can decide the next backend path.

## Product Boundary

```text
current_product=师维智教
current_agent_name=小教
current_space=备课室
current_object=三年级第二单元第1课《色彩的渐变》
current_route=/api/prep-room/single-lesson-viewmodel/g3_u2_l1_color_gradient
```

Do not confuse the current object with:

```text
《穿穿编编》
《色彩的感觉》
```

## What To Review

1. Whether R11 is enough as the first page-to-backend readonly binding.
2. Whether the next step should be a task-state contract, teacher action gate, normalized ViewModel, or source policy validator.
3. How to move from static fixture binding to backend-backed page behavior without:
   - modifying R36 directly,
   - returning to R22/O_R2/M_R5,
   - connecting model/provider,
   - formal apply,
   - database/memory/vector/Feishu writes.

## Found GitHub Upload Location

Historical review upload location for this prep-room line:

```text
repo=https://github.com/ROLLcatCLUB/prep-room-render-canvas-deepen-v1-preview
local_review_root=D:\Documents\SmartEdu\xiaobei-github-review\prep-room-render-canvas-deepen-v1-preview
```

R36-era local review package:

```text
local_review_root=D:\Documents\SmartEdu\xiaobei-github-review\prep-room-render-canvas-deepen-v1-preview-upload-r36
```

Preferred upload method remains:

```text
create a small independent review repo
upload only review artifacts and source anchors
do not push the dirty xiaobei-core main repo
return raw links, ZIP link, and exclusion confirmation
```

This package is mirrored locally to:

```text
D:\Documents\SmartEdu\xiaobei-github-review\prep-room-r9-r11-backend-planning-review
```

## Previous Package Observed

The previous local review package `prep-room-render-canvas-deepen-v1-preview-upload-r36` contains the R29-R36 static preview chain, including:

```text
1013L_R29 to 1013L_R36 output folders
source_delta_1013L_R29 to source_delta_1013L_R36
scripts/build_1013L_*.py
scripts/validate_1013L_*.py
README.md
REVIEW_PACKAGE_MANIFEST.md
GPT_REVIEW_PROMPT.md
LATEST_REVIEW_ENTRY.md
```

This package does not duplicate that whole old package. It includes only the previous package entry files and current continuation materials.

## Included Current Materials

```text
openclaw_claude_research/
handoff/
previous_package_index/
outputs/PREP_ROOM_RENDER_CANVAS_DEEPEN_V1/1013R_R5_xiaojiao_task_state_upgrade_embedded_static/
outputs/PREP_ROOM_RENDER_CANVAS_DEEPEN_V1/1013R_R6_prep_room_old_material_runtime_bridge/
outputs/PREP_ROOM_RENDER_CANVAS_DEEPEN_V1/1013R_R7_existing_page_runtime_task_state_binding/
outputs/PREP_ROOM_RENDER_CANVAS_DEEPEN_V1/1013R_R8_real_textbook_semester_plan_reorder/
outputs/PREP_ROOM_RENDER_CANVAS_DEEPEN_V1/1013R_R9_real_textbook_prep_page_sync/
outputs/PREP_ROOM_RENDER_CANVAS_DEEPEN_V1/1013R_R10_prep_room_single_lesson_viewmodel_readonly/
outputs/PREP_ROOM_RENDER_CANVAS_DEEPEN_V1/1013R_R11_prep_room_fetch_r10_viewmodel_static_binding/
backend/xiaobei_ai/prep_room_single_lesson_viewmodel_1013R_R10.py
backend/xiaobei_ai/prep_room_task_state_bridge_1013R_R6.py
backend/xiaobei_ai/routes.py
scripts/validate_1013R_R9_real_textbook_prep_page_sync.py
scripts/validate_1013R_R10_prep_room_single_lesson_viewmodel_readonly.py
scripts/validate_1013R_R11_prep_room_fetch_r10_viewmodel_static_binding.py
```

## Current Validation

These checks were run before packaging:

```text
PASS: 1013R_R9 real textbook prep page sync
PASS: 1013R_R10 prep room single lesson viewmodel readonly endpoint
PASS: 1013R_R11 prep room fetch R10 viewmodel static binding
```

## Recommended GPT Question

Ask GPT:

```text
Given the R9 rendered prep-room page, R10 readonly single-lesson ViewModel endpoint, and R11 static fetch binding, what should the next backend integration stage be?

Please choose among:
1. SHIWEI_TASK_STATE_CONTRACT_R0
2. TEACHER_ACTION_GATE_CONTRACT_R0
3. PREP_ROOM_VIEWMODEL_NORMALIZATION_R0
4. SOURCE_POLICY_AND_VALIDATOR_R0
5. a different smaller bridge stage

The answer must preserve:
R36_modified=false
provider_called=false
model_called=false
database_written=false
memory_written=false
vector_index_written=false
feishu_written=false
formal_apply_performed=false
```
