# GPT Review Prompt

Please review this package and plan the next backend integration step for the Shiwei prep-room page.

Read first:

```text
README.md
handoff/SESSION_HANDOFF_20260627_PREP_ROOM_R9_R10_BACKEND_AND_MECHANISM_NEXT.md
openclaw_claude_research/CLAUDE_OPENCLAW_SHIWEI_REFERENCE_RESEARCH_REPORT_20260626.md
outputs/PREP_ROOM_RENDER_CANVAS_DEEPEN_V1/1013R_R11_prep_room_fetch_r10_viewmodel_static_binding/1013R_R11_report.md
outputs/PREP_ROOM_RENDER_CANVAS_DEEPEN_V1/1013R_R11_prep_room_fetch_r10_viewmodel_static_binding/1013R_R11_result.json
```

Current confirmed direction:

```text
real textbook object
  -> prep-room rendered page
  -> readonly ViewModel endpoint
  -> Xiaojiao task-state contract
  -> teacher confirmation gate
  -> later runtime / apply only after explicit gate
```

Current stage chain:

```text
R9 = real textbook prep page sync
R10 = readonly backend single-lesson ViewModel endpoint
R11 = R9 page copy fetches R10 ViewModel through static binding
```

Current real object:

```text
三年级美术
第二单元《多彩的世界》
2-1《色彩的渐变》
教材第6-7页
```

Do not use:

```text
《穿穿编编》
《色彩的感觉》
```

Please answer:

1. What should the next stage be?
2. Should it be:
   - SHIWEI_TASK_STATE_CONTRACT_R0,
   - TEACHER_ACTION_GATE_CONTRACT_R0,
   - PREP_ROOM_VIEWMODEL_NORMALIZATION_R0,
   - SOURCE_POLICY_AND_VALIDATOR_R0,
   - or a smaller backend bridge first?
3. What exact files should be created or modified?
4. What must stay read-only?
5. What should the validator check?
6. What is the smallest useful browser/runtime smoke test?

Hard boundaries:

```text
R36_modified=false
main_shell_modified=false
provider_called=false
model_called=false
database_written=false
memory_written=false
vector_index_written=false
feishu_written=false
formal_apply_performed=false
do_not_return_to=R22/O_R2/M_R5
do_not_connect=Claude/OpenClaw runtime
do_not_copy=Claude/OpenClaw source
```
