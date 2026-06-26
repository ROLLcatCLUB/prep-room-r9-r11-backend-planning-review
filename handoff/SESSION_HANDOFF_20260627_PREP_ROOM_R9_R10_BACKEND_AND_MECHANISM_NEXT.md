# SESSION_HANDOFF_20260627_PREP_ROOM_R9_R10_BACKEND_AND_MECHANISM_NEXT

```text
HANDOFF_ID=SESSION_HANDOFF_20260627_PREP_ROOM_R9_R10_BACKEND_AND_MECHANISM_NEXT
DATE=2026-06-27
WORKSPACE=D:\Documents\SmartEdu\xiaobei-core
CURRENT_PRODUCT=师维智教
CURRENT_AGENT_NAME=小教
CURRENT_LINE=PREP_ROOM_RENDER_CANVAS_DEEPEN_V1
CURRENT_USER_INTENT=转新会话继续接手备课室后端、渲染页和机制合同化
```

## 0. 新会话直接口令

新会话可以直接贴下面这段：

```text
请先读取：

D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\SESSION_HANDOFF_20260627_PREP_ROOM_R9_R10_BACKEND_AND_MECHANISM_NEXT.md

然后按里面的当前 R9/R10 进度继续。不要改 R36，不要回到 R22/O_R2/M_R5，不要把 AI 生成资料当标准依据，不要接模型/provider，不要 formal apply。当前重点是：以 R9 渲染页和 R10 只读 ViewModel 为基础，继续把备课室接到底座，逐步形成小教任务状态合同、教师确认门和备课页 ViewModel。
```

## 1. 当前大方向

这条线已经从“继续静态页面堆内容”转向：

```text
真实教材内容 -> 备课室渲染页 -> 只读 ViewModel -> 小教任务状态 -> 教师确认门 -> 后续 runtime
```

但当前仍然不是正式 runtime，不是模型接入，不是数据库写入。

现在最重要的产品判断：

1. 师维不是 Claude，也不是 OpenClaw。
2. Claude Code 只提供“任务推进感”的机制参考。
3. OpenClaw 只提供“平台边界 / provider / routing / gateway / Canvas / ViewModel”的机制参考。
4. 师维要翻译成自己的教育工作台合同。
5. 小教不是聊天框，而是教师工作场景里的任务状态推进助手。

## 2. Claude / OpenClaw 研究报告位置

已有研究报告：

```text
D:\Documents\SmartEdu\xiaobei-core\outputs\CLAUDE_OPENCLAW_SHIWEI_RESEARCH_20260626\CLAUDE_OPENCLAW_SHIWEI_REFERENCE_RESEARCH_REPORT_20260626.md
```

报告结论摘要：

```text
Claude Code 更像一个高完成度的“代码工作代理产品”。
OpenClaw 更像一个多通道、多 provider、本地优先的“AI 网关和控制平面”。
师维不应 Claude 化，也不应 OpenClaw 化。
师维应吸收二者机制，再翻译成教师工作场景自己的合同。
```

报告建议的下一步合同：

```text
SHIWEI_TASK_STATE_CONTRACT_R0
SHIWEI_TEACHER_ACTION_GATE_CONTRACT_R0
SHIWEI_PREP_ROOM_VIEWMODEL_R0
SHIWEI_SOURCE_POLICY_R0
SHIWEI_STATIC_PREVIEW_VALIDATOR_R0
```

对新会话的要求：

1. 可以读这份报告。
2. 可以参考报告里的机制分析。
3. 不要复制 Claude / OpenClaw 源码。
4. 不要读取或复制 `D:\claude-code-source-analysis\original-leaked` 的实现正文。
5. 不要运行 Claude / OpenClaw。
6. 不要把 OpenClaw 或 Claude 运行时接进师维。

## 3. Claude 源码与 OpenClaw 源码观察边界

用户确认过的 Claude 源码分析区：

```text
D:\claude-code-source-analysis
```

其中：

```text
D:\claude-code-source-analysis\liuxingqitd-claude-code
D:\claude-code-source-analysis\nanmicoder-cc-haha
```

可做结构和机制观察。

```text
D:\claude-code-source-analysis\original-leaked
```

只做目录级存在性记录。除非用户重新给出明确合法性和边界授权，否则不要读实现正文、不要复制、不要作为工程来源。

OpenClaw 源码仓库在报告中记录为：

```text
D:\openclaw-git
```

可参考的方向是机制层：

```text
provider
channel
routing
gateway
plugin-sdk
canvas-host
auto-reply
task flow
```

不是直接把 OpenClaw 做进师维。

## 4. R36 / R9 / R10 当前关系

历史基线仍然必须记住：

```text
R36_BASELINE=1013L_R36_consolidated.html
DO_NOT_BASE_ON=R22/O_R2/M_R5
R36_MODIFIED=false
```

但当前正在编辑和验证的是 R9/R10：

```text
R9=真实教材同步后的备课页渲染副本
R10=三年级第二单元第1课《色彩的渐变》的只读后端 ViewModel
```

不要直接改 R36。后续要继续复制副本或做新阶段。

## 5. 当前教材对象已经纠正

用户已经纠正过：`色彩的感觉` 不是教材里的课。

真实教材对象现在是：

```text
学段/年级=三年级美术
学期=2025学年第二学期
版本=苏少版美术
当前单元=第二单元《多彩的世界》
当前课=第1课《色彩的渐变》
教材页码=第6页
课时链=2-1 色彩的渐变 -> 2-2 渐变的节奏 -> 2-3 多彩的生活
```

资料原则：

```text
真实教材照片 / OCR / 教师真实资料 = 可作为当前备课对象依据
AI 生成的教学设计 / AI 自己想出来的字段 = 只能作为参考资料
不能作为标准对齐对象
不能误升格为教材标准或字段标准
```

## 6. R9 当前状态

R9 HTML：

```text
D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013R_R9_real_textbook_prep_page_sync\prep_room_render_canvas_deepen_v1_1013R_R9_real_textbook_prep_page_sync.html
```

R9 报告：

```text
D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013R_R9_real_textbook_prep_page_sync\1013R_R9_report.md
```

R9 验证：

```text
D:\Documents\SmartEdu\xiaobei-core\scripts\validate_1013R_R9_real_textbook_prep_page_sync.py
```

当前验证结果：

```text
PASS: 1013R_R9 real textbook prep page sync
```

R9 已同步内容：

1. 当前备课对象。
2. 本课依据。
3. 学情分析。
4. 教学目标。
5. 教学重难点。
6. 教学准备。
7. 学习单与评价。
8. 教学过程五环节。
9. 大屏草稿文案。
10. 右侧小教判断。

R9 当前视觉点：

1. 顶部小教步骤块已经改为“生成阶段 STEP”。
2. 当前阶段为 `STEP 2 教学判断`。
3. 四阶段为：

```text
STEP 1 生成前检查
STEP 2 教学判断
STEP 3 结构化生成
STEP 4 教师确认与回灌
```

4. 步骤块不是卡片，使用透明隐形块。
5. 左侧文字列是弹性 `max-content`。
6. 后面的状态圈以最长步骤文字为参照统一排齐。
7. 状态文字已经去掉，只保留图标：
   - 完成：绿色圆圈 + 对勾。
   - 进行中：旋转圆圈。
   - 待开始：浅色空心圆。
8. 步骤文字已改为深灰绿色：`#314f46`。

最新视觉截图：

```text
D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013R_R9_real_textbook_prep_page_sync\1013R_R9_step_flow_2k_axis_fixed_wider_status.png
```

注意：用户仍在用 2K 屏看视觉细节。新会话继续改 UI 时，必须用 2K 尺寸截图验证，例如：

```powershell
$html=(Resolve-Path 'outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013R_R9_real_textbook_prep_page_sync\prep_room_render_canvas_deepen_v1_1013R_R9_real_textbook_prep_page_sync.html').Path
$shot=(Resolve-Path 'outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013R_R9_real_textbook_prep_page_sync').Path + '\1013R_R9_next_visual_check.png'
& 'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe' --headless --disable-gpu --window-size=2048,1152 --screenshot=$shot "file:///$($html -replace '\\','/')"
```

## 7. R10 当前状态

R10 后端文件：

```text
D:\Documents\SmartEdu\xiaobei-core\backend\xiaobei_ai\prep_room_single_lesson_viewmodel_1013R_R10.py
```

R10 路由注册：

```text
D:\Documents\SmartEdu\xiaobei-core\backend\xiaobei_ai\routes.py
```

R10 报告：

```text
D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013R_R10_prep_room_single_lesson_viewmodel_readonly\1013R_R10_report.md
```

R10 验证：

```text
D:\Documents\SmartEdu\xiaobei-core\scripts\validate_1013R_R10_prep_room_single_lesson_viewmodel_readonly.py
```

当前验证结果：

```text
PASS: 1013R_R10 prep-room single lesson ViewModel readonly endpoint
```

R10 endpoint：

```text
GET /api/prep-room/single-lesson-viewmodel/g3_u2_l1_color_gradient
POST /api/prep-room/single-lesson-viewmodel/g3_u2_l1_color_gradient/action
```

R10 边界：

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
```

R10 与 R9 的关系：

```text
R9 仍是静态渲染页。
R10 提供渲染页可消费的只读 ViewModel。
下一步页面副本应 fetch R10，而不是继续靠可见文字替换。
```

## 8. 当前用户对视觉的明确要求

这些是刚刚反复调过的要求，新会话不要倒退：

1. 小教步骤块要保留，但不要说明卡片。
2. 不要去掉整个步骤块。
3. 去掉灰色说明文字和背后卡片。
4. 步骤块要贴近正文的阅读轴，不要飘到页面左侧。
5. 在 2K 屏幕下也要对齐。
6. 状态圈不是固定死宽度，而是跟在最长步骤文字后面若干像素。
7. 状态圈要比上一版更往后，用户要求“往后两倍距离”。
8. 左侧 STEP 文字不要固定宽度，要弹性伸缩。
9. 字体颜色要深灰绿色。
10. 不要用一大段可见说明解释小教在做什么，界面要靠状态表达。

当前 R9 的相关 CSS 在：

```text
<style id="style-1013R-R9-reading-axis-polish">
```

当前 R9 的相关 JS 函数：

```text
function renderReasoningTrace(view)
```

## 9. 现在该往后做什么

建议的新阶段不是继续乱补静态文字，而是：

```text
1013R_R11_PREP_ROOM_R9_FETCH_R10_VIEWMODEL_STATIC_BINDING
```

目标：

```text
让 R9 的新副本从 R10 只读 ViewModel 读取当前课对象、步骤状态、备课正文、右侧任务状态。
```

R11 允许：

1. 复制 R9 成 R11 新副本。
2. 保留 R9 当前视觉。
3. 用静态 fetch / readonly route 绑定 R10。
4. 做失败降级：如果 fetch 失败，仍显示当前 fixture。
5. 加一个轻量 validator 检查 fetch hook、endpoint、边界 flags、视觉关键字。

R11 禁止：

1. 不改 R36。
2. 不改主壳正式入口。
3. 不接模型/provider。
4. 不 formal apply。
5. 不写数据库/记忆/向量/飞书。
6. 不把 AI 生成资料当标准。
7. 不做多案例。

R11 应输出：

```text
outputs/PREP_ROOM_RENDER_CANVAS_DEEPEN_V1/1013R_R11_prep_room_fetch_r10_viewmodel_static_binding/
  prep_room_render_canvas_deepen_v1_1013R_R11_prep_room_fetch_r10_viewmodel_static_binding.html
  1013R_R11_report.md
  1013R_R11_result.json
scripts/validate_1013R_R11_prep_room_fetch_r10_viewmodel_static_binding.py
```

## 10. R11 之后的路线

如果 R11 PASS，再考虑：

```text
R12=SHIWEI_TASK_STATE_CONTRACT_R0
R13=TEACHER_ACTION_GATE_CONTRACT_R0
R14=PREP_ROOM_VIEWMODEL_NORMALIZATION_R0
R15=SOURCE_POLICY_AND_VALIDATOR_R0
```

这四步要继承 Claude/OpenClaw 研究报告的判断：

1. Claude 的任务推进感翻译成小教任务状态。
2. Claude 的权限确认翻译成教师确认门。
3. OpenClaw 的 routing/provider/canvas 思路翻译成师维 ViewModel 和空间路由。
4. 不复制两者 runtime。
5. 所有正式写入都必须经过 formal apply gate。

## 11. 不要做的事

新会话必须避免：

1. 不要说当前对象是《穿穿编编》。
2. 不要说当前对象是《色彩的感觉》。
3. 不要基于 R22 / O_R2 / M_R5 继续。
4. 不要直接改 R36。
5. 不要把原来的教师资料库 AI 教学设计当标准。
6. 不要继续把备课页当纯静态页面堆文字。
7. 不要直接接 provider/model/runtime。
8. 不要把 OpenClaw 或 Claude 源码复制进主仓。
9. 不要上传或复制 886MB 教师原始资料。
10. 不要推主项目。

## 12. 启动检查命令

新会话接手后，建议先跑：

```powershell
cd D:\Documents\SmartEdu\xiaobei-core
python scripts\validate_1013R_R9_real_textbook_prep_page_sync.py
python scripts\validate_1013R_R10_prep_room_single_lesson_viewmodel_readonly.py
```

预期：

```text
PASS: 1013R_R9 real textbook prep page sync
PASS: 1013R_R10 prep-room single lesson ViewModel readonly endpoint
```

如需看页面：

```text
D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013R_R9_real_textbook_prep_page_sync\prep_room_render_canvas_deepen_v1_1013R_R9_real_textbook_prep_page_sync.html
```

## 13. 当前收口状态

```text
R9_STATUS=PASS
R10_STATUS=PASS
CURRENT_VISIBLE_PAGE=R9
CURRENT_BACKEND_VIEWMODEL=R10
NEXT_RECOMMENDED=1013R_R11_PREP_ROOM_R9_FETCH_R10_VIEWMODEL_STATIC_BINDING
R36_CHANGE_ALLOWED=false
MODEL_CALL_ALLOWED=false
PROVIDER_CALL_ALLOWED=false
FORMAL_APPLY_ALLOWED=false
DATABASE_MEMORY_VECTOR_FEISHU_WRITE_ALLOWED=false
STATIC_BINDING_ALLOWED=true
MECHANISM_CONTRACT_DERIVATION_ALLOWED=true
```

