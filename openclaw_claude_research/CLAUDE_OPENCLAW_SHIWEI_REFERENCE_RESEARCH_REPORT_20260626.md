# Claude / OpenClaw / 师维机制对比研究报告

```text
REPORT_ID=CLAUDE_OPENCLAW_SHIWEI_REFERENCE_RESEARCH_20260626
DATE=2026-06-26
WORKSPACE=D:\Documents\SmartEdu\xiaobei-core
PURPOSE=为后续 OpenClaw 深入分析准备一份结构化研究报告
MODE=read_only_structure_and_mechanism_observation
FORMAL_APPLY=false
CODE_COPY=false
RUNTIME_ATTACH=false
MODEL_PROVIDER_CALL=false
DATABASE_MEMORY_VECTOR_FEISHU_WRITE=false
```

## 0. 结论摘要

本轮观察的核心判断是：

```text
Claude Code 更像一个高完成度的“代码工作代理产品”。
OpenClaw 更像一个多通道、多 provider、本地优先的“AI 网关和控制平面”。
师维不应 Claude 化，也不应 OpenClaw 化。
师维应吸收二者的机制，再翻译成教师工作场景自己的合同。
```

更具体地说：

1. Claude Code 的价值在于“单个工作任务如何被 AI 持续推进”：任务状态、工具执行、权限确认、上下文压缩、记忆、MCP、Skills、多 Agent、后台任务，都围绕人和 AI 在同一个工作流里协作。
2. OpenClaw 的价值在于“一个 AI 系统如何被平台化承载”：多通道入口、provider 抽象、session 路由、agent 隔离、gateway、plugin SDK、setup/doctor、安全边界、Canvas/A2UI 等。
3. 师维当前最应该吸收的是：
   - Claude 的任务推进感；
   - OpenClaw 的平台边界和 ViewModel/Canvas 思路；
   - 但必须重写为师维自己的教育场景合同。

建议下一步不要直接实现功能，而是先形成：

```text
SHIWEI_TASK_STATE_CONTRACT_R0
```

它应定义：

```text
space
current_object
task_state
known_materials
missing_materials
preview_candidates
teacher_confirm_actions
blocked_actions
evidence_summary
audit_receipt
```

这比直接抄 Claude 的工具系统或 OpenClaw 的网关系统更稳。

## 1. 本轮观察范围

### 1.1 Claude 源码分析区

用户确认的 Claude 源码观察区为：

```text
D:\claude-code-source-analysis
```

顶层结构：

```text
D:\claude-code-source-analysis
├── .github
├── docs
├── liuxingqitd-claude-code
├── nanmicoder-cc-haha
├── original-leaked
├── scripts
├── README.md
└── SECURITY-AUDIT.md
```

本轮确认到的源码版本：

| 目录 | 观察结果 | 本轮处理方式 |
| --- | --- | --- |
| `liuxingqitd-claude-code` | 有 `package.json` 和 `src`，约 2073 文件，标注为 source map 还原版本 | 可做结构观察和机制观察 |
| `nanmicoder-cc-haha` | 有 `package.json` 和 `src`，约 2061 文件，标注为本地可运行修复版 | 可做结构观察和机制观察 |
| `original-leaked` | 无 `package.json`，但有同构源码目录，约 1902 文件 | 只做目录级存在性记录，不读实现、不复制 |

本轮实际重点看的是：

```text
D:\claude-code-source-analysis\liuxingqitd-claude-code
D:\claude-code-source-analysis\nanmicoder-cc-haha
```

### 1.2 OpenClaw 源码仓库

本轮确认到真正的 OpenClaw 源码仓库为：

```text
D:\openclaw-git
```

它是完整源码 checkout，含：

```text
.git
src
extensions
packages
test
docs
ui
apps
```

本轮重点看：

```text
D:\openclaw-git\extensions\anthropic
D:\openclaw-git\src\agents
D:\openclaw-git\src\gateway
D:\openclaw-git\src\routing
D:\openclaw-git\src\plugin-sdk
D:\openclaw-git\src\canvas-host
D:\openclaw-git\src\auto-reply
```

### 1.3 师维现有参考线

本轮还参考了师维工程中已有的 OpenClaw 复用边界材料：

```text
D:\Documents\SmartEdu\xiaobei-core\docs\foundation\openclaw_capability_reuse_matrix_policy_0945A.md
D:\Documents\SmartEdu\xiaobei-core\samples\openclaw_capability_reuse_matrix_0945A\openclaw_capability_reuse_matrix_0945A.json
D:\Documents\SmartEdu\xiaobei-core\docs\foundation\xiaobei_openclaw_renderer_mechanism_mapping_0945P0.md
D:\Documents\SmartEdu\xiaobei-core\samples\xiaobei_openclaw_renderer_reference_recheck_0945P0\xiaobei_applicable_mechanism_mapping_0945P0.json
```

这些材料已经明确过：

```text
OpenClaw 机制可参考；
OpenClaw 源码不可复制；
OpenClaw runtime 不可接入；
OpenClaw 视觉语言不可复用；
OpenClaw credentials/session/logs/media/memory 不可读取或导入。
```

本轮结论与这条边界一致。

## 2. 边界声明

本报告不是实现方案，也不是迁移计划。

本报告不允许：

```text
copy_claude_code=false
copy_openclaw_code=false
copy_original_leaked_code=false
attach_openclaw_runtime=false
attach_claude_runtime=false
read_credentials=false
read_private_sessions=false
read_logs_media_memory=false
provider_call=false
model_call=false
formal_apply=false
write_database=false
write_memory=false
write_vector=false
write_feishu=false
```

本报告允许：

```text
observe_directory_structure=true
observe_mechanism_design=true
compare_architecture=true
extract_product_principles=true
propose_shiwei_contract=true
```

特别说明：

`D:\claude-code-source-analysis\original-leaked` 只作为目录级对照存在。后续除非有明确合法性、授权和边界审查，否则不应读取其具体实现，也不应将其实现作为师维工程来源。

## 3. Claude Code 源码观察

### 3.1 项目形态

`liuxingqitd-claude-code` 的 `package.json` 显示其定位为：

```text
@anthropic-ai/claude-code
version=999.0.0-restored
private=true
description=Restored Claude Code source tree reconstructed from source maps.
runtime=bun
node>=24
```

`nanmicoder-cc-haha` 的 `package.json` 显示其定位为：

```text
claude-code-local
version=999.0.0-local
private=true
bin=claude-haha
runtime=bun
```

这说明二者不是普通业务项目，而是 Claude Code 的本地还原/修复形态。

### 3.2 源码规模和目录形态

两个 fork 的 `src` 目录高度同构。

`liuxingqitd-claude-code\src` 中较大的目录：

| 目录 | 文件数 | 观察含义 |
| --- | ---: | --- |
| `utils` | 574 | 大量底层适配、工具函数、上下文辅助 |
| `components` | 406 | Ink/React TUI 呈现层很重 |
| `commands` | 213 | 命令系统成熟 |
| `tools` | 199 | 工具体系是核心 |
| `services` | 148 | MCP、记忆、压缩、工具执行等服务层 |
| `hooks` | 105 | 权限、状态、交互行为通过 hook 串联 |
| `ink` | 100 | 终端 UI 运行层 |

`nanmicoder-cc-haha\src` 中较大的目录：

| 目录 | 文件数 | 观察含义 |
| --- | ---: | --- |
| `utils` | 567 | 与 liuxingqitd 基本同构 |
| `components` | 389 | TUI 呈现层同样很重 |
| `commands` | 209 | 命令系统相近 |
| `tools` | 187 | 工具体系相近 |
| `services` | 130 | 服务层相近 |
| `hooks` | 104 | hook/权限体系相近 |
| `ink` | 96 | 终端 UI 结构相近 |

### 3.3 Claude 的核心模块

本轮识别出的 Claude 核心模块如下：

```text
src/main.tsx
src/query.ts
src/QueryEngine.ts
src/Tool.ts
src/tools.ts
src/context.ts
src/commands.ts
src/services/tools/toolExecution.ts
src/services/tools/toolOrchestration.ts
src/hooks/useCanUseTool.tsx
src/hooks/toolPermission
src/services/mcp
src/memdir
src/services/compact
src/tasks
src/skills
src/coordinator
src/bridge
src/components
```

这些模块共同形成一个“终端工作代理”系统。

### 3.4 Claude 的任务主循环

从 `QueryEngine.ts`、`query.ts`、`toolExecution.ts`、`toolOrchestration.ts` 的结构看，Claude 的主循环大致是：

```text
用户输入
-> QueryEngine 建立本轮上下文
-> 注入系统提示、历史、记忆、工具、MCP
-> 模型产生 assistant message / tool_use
-> toolOrchestration 分配工具调用
-> toolExecution 做权限检查、hook、执行、结果映射
-> 结果回填消息流
-> 继续模型轮次或结束
-> 可能触发 compact / session memory / task state 更新
```

这个链条的特点是：

1. 工具不是附属功能，而是主循环的一部分；
2. 权限不是执行前的简单弹窗，而是执行管线中的中心环节；
3. 任务状态、上下文、工具结果、消息流是联动的；
4. 长会话会考虑 compact、memory、GC、resume 等问题。

### 3.5 Claude 的工具系统

`src\tools` 下工具种类很多，包括：

```text
BashTool
FileReadTool
FileWriteTool
FileEditTool
GrepTool
GlobTool
TodoWriteTool
TaskCreateTool
TaskListTool
TaskOutputTool
TaskStopTool
MCPTool
ListMcpResourcesTool
ReadMcpResourceTool
SkillTool
ToolSearchTool
WebFetchTool
WebSearchTool
WebBrowserTool
EnterPlanModeTool
ExitPlanModeTool
AskUserQuestionTool
WorkflowTool
MonitorTool
TerminalCaptureTool
```

从 `Tool.ts` 可以看出，工具抽象包含：

```text
name
description
inputSchema
checkPermissions
call
render/result mapping
progress
permission matcher
auto classifier input
MCP metadata
compact display
```

这说明 Claude 的工具不是“函数调用清单”，而是完整的产品对象。

对师维的启发：

```text
师维不应该只定义按钮；
师维应该定义“动作对象”：
动作名称、适用空间、需要材料、风险等级、预览结果、确认条件、阻塞原因、审计回执。
```

### 3.6 Claude 的权限系统

本轮看到的关键入口：

```text
src/hooks/useCanUseTool.tsx
src/hooks/toolPermission
src/types/permissions.ts
src/utils/permissions
src/services/tools/toolExecution.ts
```

从结构看，Claude 的权限判断不是单一 `allow/deny`，而是多层：

```text
permission mode
always allow / always deny / always ask
interactive permission
coordinator permission
swarm worker permission
classifier check
hook permission result
bridge/channel callback
temporary allow
permanent allow
reject
```

对师维的启发：

教师工作里也需要多层权限，只是对象不同：

```text
静态预览：可直接生成
写入备课本：必须确认
导出课件：必须预览
评价学生作品：必须有作品证据
写飞书/数据库：必须 formal apply
引用资料：必须区分官方依据 / AI 参考 / 教师上传资料
```

### 3.7 Claude 的上下文与记忆

本轮看到相关目录：

```text
src/memdir
src/services/compact
src/services/SessionMemory
src/context
src/utils/analyzeContext.ts
src/components/ContextVisualization.tsx
```

Claude 对上下文处理的强点是：

1. 它把长会话视为常态；
2. 它有 compact boundary；
3. 它区分 session memory、memory dir、context visualization；
4. 它把上下文压缩当作产品内机制，而不是纯技术细节。

对师维的启发：

师维也需要“教师工作记忆”，但不能直接照搬 Claude 的工程记忆机制。师维应该建立：

```text
教师可见工作记忆
班级/学生隐私边界
资料来源标记
预览候选和正式采纳分离
可删除、可撤回、可审计的记忆记录
```

### 3.8 Claude 的多 Agent / 任务系统

本轮看到相关目录和文件：

```text
src/tasks
src/coordinator
src/tools/AgentTool
src/tools/TaskCreateTool
src/tools/TaskListTool
src/tools/TaskOutputTool
src/tools/TaskStopTool
src/components/tasks
src/services/tools/toolOrchestration.ts
```

Claude 的多 Agent 机制对师维有启发，但不能直接复制。

可参考的是：

```text
任务可拆分；
后台任务可见；
任务有状态；
任务输出可追踪；
主任务和子任务要有边界；
用户可以停止或检查任务。
```

不可直接参考的是：

```text
把教师任务变成工程 agent swarm；
把复杂 worker 体系前置到教师端；
让小教在后台自己做大量不可见工作；
让老师无法判断当前结果从哪里来。
```

## 4. OpenClaw 源码观察

### 4.1 项目形态

`D:\openclaw-git\package.json` 显示：

```text
name=openclaw
version=2026.3.14
description=Multi-channel AI gateway with extensible messaging integrations
runtime=node>=22
```

它不是一个单一对话产品，而是：

```text
本地优先的 AI Gateway
多 channel 消息入口
多 provider 模型入口
agent runtime
plugin SDK
gateway control plane
Canvas / A2UI
setup / doctor / security
```

### 4.2 源码规模和目录形态

`D:\openclaw-git\src` 中较大的目录：

| 目录 | 文件数 | 观察含义 |
| --- | ---: | --- |
| `agents` | 900 | agent runtime、auth、model、usage、CLI/backend 是核心 |
| `infra` | 491 | 系统基础设施、事件、usage、secret、transport 等 |
| `commands` | 373 | CLI 管理能力很重 |
| `gateway` | 371 | control plane 是核心 |
| `auto-reply` | 298 | channel inbound 到 agent reply 的中间层 |
| `cli` | 293 | 命令行操作面 |
| `config` | 240 | 配置与治理面很大 |
| `channels` | 175 | 多通道抽象 |
| `browser` | 158 | 浏览器/控制面 |
| `plugins` | 150 | 插件系统 |
| `plugin-sdk` | 120 | 对外扩展合同 |
| `memory` | 103 | 记忆/检索能力 |

`extensions` 下有大量 provider/channel/plugin：

```text
anthropic
openai
openrouter
minimax
qwen-portal-auth
feishu
discord
slack
telegram
whatsapp
matrix
line
zalo
browser/firecrawl/brave 等
```

这说明 OpenClaw 的复杂度主要来自“平台扩展面”，不是某个单一 agent 的内部任务体验。

### 4.3 OpenClaw 的 provider 抽象

关键入口：

```text
D:\openclaw-git\extensions\anthropic\index.ts
D:\openclaw-git\extensions\anthropic\openclaw.plugin.json
D:\openclaw-git\src\plugins
D:\openclaw-git\src\plugin-sdk\core.ts
D:\openclaw-git\src\agents\model-selection.ts
D:\openclaw-git\src\agents\model-auth.ts
```

OpenClaw 的强点是把 provider 处理成平台对象：

```text
provider id
auth choice
env var
model catalog
runtime model
usage snapshot
stream wrapper
fallback
dynamic model resolution
```

对师维的启发：

师维应该避免把模型接入写死在页面或业务逻辑里。更稳的结构是：

```text
product UI
task_state_contract
generation_service
provider_adapter
runtime_boundary
```

但当前 R5/R36 线仍应保持：

```text
provider_called=false
model_called=false
runtime_connected=false
```

### 4.4 OpenClaw 的 channel / routing / session

关键入口：

```text
D:\openclaw-git\src\routing\resolve-route.ts
D:\openclaw-git\src\channels
D:\openclaw-git\src\auto-reply\reply\agent-runner.ts
D:\openclaw-git\src\config\sessions.ts
```

OpenClaw 的路由能力主要解决：

```text
哪个 channel 来的消息；
哪个 account；
哪个 peer；
该路由到哪个 agent；
该写入哪个 session；
该不该激活或排队；
该不该 reply back。
```

对师维的启发：

师维的“空间”可以借鉴这种 route/session 思路，但对象不是聊天 channel，而是教师工作空间：

```text
备课室
教室
评阅室
知识馆
档案室
教研室
```

每个空间应该有自己的：

```text
space_id
current_object_type
allowed_actions
confirmation_policy
preview_surface
formal_apply_gate
```

这比简单做六个页面更稳。

### 4.5 OpenClaw 的 Gateway / Control Plane

关键入口：

```text
D:\openclaw-git\src\gateway
D:\openclaw-git\src\daemon
D:\openclaw-git\src\wizard
D:\openclaw-git\src\browser
```

OpenClaw 的 Gateway 强在：

1. 统一控制面；
2. session、presence、config、cron、webhooks 统一管理；
3. 多端和多 channel 都能接到同一个本地控制面；
4. 通过 doctor/onboard 降低安装/配置错误。

对师维的启发：

未来师维如果进入真实 runtime，不应从页面直接调模型，而应该有一个清晰控制面：

```text
teacher_request
task_state_engine
preview_generator
confirmation_gate
formal_apply_executor
audit_receipt_store
```

### 4.6 OpenClaw 的 Canvas / A2UI

关键入口：

```text
D:\openclaw-git\src\canvas-host\a2ui.ts
D:\openclaw-git\src\canvas-host\server.ts
D:\openclaw-git\src\canvas-host\a2ui
```

OpenClaw 的 Canvas/A2UI 方向对师维有很强启发：

```text
语义状态可以驱动画面；
前端不应从纯文本里猜 UI；
需要一个中间 ViewModel；
安全状态和 action gate 应在 ViewModel / policy 层决定；
renderer 只显示状态，不发明状态。
```

对师维当前 R5 的直接映射：

```text
小教任务状态 -> ViewModel
已知材料/缺口/建议动作 -> 工作台状态块
教案结构/活动流程/评价建议 -> preview candidates
继续精修/生成课件/做评价表 -> teacher confirm actions
写入/导出/评价/归档 -> formal apply gate
```

## 5. Claude 与 OpenClaw 对比

| 维度 | Claude Code | OpenClaw | 对师维的判断 |
| --- | --- | --- | --- |
| 产品类型 | 代码工作代理 | AI 网关/多通道平台 | 师维应是教师工作社区/工作台 |
| 主要用户 | 开发者 | 个人 AI 助手用户/多通道用户 | 师维主要是一线教师和学校 |
| 交互中心 | 终端任务流 | 通道消息/Gateway/Agent | 师维中心应是具体工作空间 |
| 核心对象 | repo、文件、命令、工具 | channel、agent、provider、session | 师维核心对象是单元、课时、学生作品、评价证据 |
| 工具系统 | 极强，工具即产品对象 | 工具更偏平台能力和 runtime | 师维应把动作定义成可确认工作对象 |
| 权限系统 | 细粒度、交互式、hook/classifier | 强在通道安全、auth、pairing、secret | 师维要做教师确认门和正式写入门 |
| 记忆系统 | 长会话/compact/memdir/session memory | memory/embedding/agent memory 更平台化 | 师维要做教育隐私优先的工作记忆 |
| 多 Agent | 偏任务分解与 worker | 偏多 agent 路由和隔离 | 师维可以用“角色/空间职责”，不急着做 agent swarm |
| UI | Ink 终端 TUI | Web/Canvas/多端/频道 UI | 师维必须自有教育工作台 UI |
| 扩展性 | 代码代理内部扩展 | provider/channel/plugin 很强 | 师维可借 contract/registry，不借运行时 |
| 风险 | 来源复杂、授权风险、工程代理过重 | 平台过宽、身份混淆、secrets/runtime 风险 | 两者都只能机制参考 |

## 6. Claude 对师维的可参考价值

### 6.1 任务推进感

Claude 的最大启发是：AI 不应只是回答，而应推进任务。

师维可以吸收为：

```text
小教每次回应前先说明：
- 当前在哪个空间
- 当前处理哪个对象
- 小教判断现在在做什么
- 已经知道什么
- 还缺什么
- 可以先生成什么预览
- 哪些动作需要老师确认
```

这与 R5 产品基线完全一致。

### 6.2 工具对象化

Claude 的工具不是按钮，而是完整对象。师维应把“生成课件”“做评价表”“继续精修”“保存到备课本”也对象化。

建议师维动作对象字段：

```text
action_id
label
space
current_object_required
required_materials
risk_level
preview_required
teacher_confirmation_required
formal_apply_required
blocked_reason
audit_receipt_required
```

### 6.3 权限和确认门

Claude 的权限系统非常成熟。师维不需要照搬，但应吸收层级：

```text
safe_preview
needs_teacher_confirmation
blocked_missing_material
blocked_evidence_required
formal_apply_required
not_allowed_in_static_fixture
```

这可以用于：

```text
生成教案预览
生成课件结构
生成评价表
写入正式备课本
导出文档
批改学生作品
写入飞书/数据库
```

### 6.4 长任务状态

Claude 的任务、后台执行、compact、session 机制提醒我们：生成不是瞬时按钮，教师工作也常常是长任务。

师维可以设计：

```text
任务排队
任务暂停
任务恢复
任务预览
任务采纳
任务撤销
任务审计回执
```

但第一阶段只需要静态 fixture 和 ViewModel，不要立刻做 runtime。

## 7. OpenClaw 对师维的可参考价值

### 7.1 空间路由模型

OpenClaw 的 channel/account/peer/agent route 可以翻译为师维的空间路由：

```text
space=备课室 -> lesson/unit/courseware actions
space=教室 -> classroom observation/actions
space=评阅室 -> assessment/evidence actions
space=知识馆 -> material organization/actions
space=档案室 -> growth record/actions
space=教研室 -> reflection/research actions
```

师维不应把六个空间做成静态导航标签而已。每个空间都应有：

```text
allowed_object_types
allowed_actions
default_preview
confirmation_policy
blocked_policy
receipt_policy
```

### 7.2 Provider 和产品解耦

OpenClaw provider 层提醒我们：

```text
产品不要直接绑死模型；
模型接入应该被 adapter 化；
认证、usage、fallback、runtime 都不属于前端页面。
```

师维当前应保持静态：

```text
provider_called=false
model_called=false
runtime_connected=false
```

未来可以再定义：

```text
generation_provider_adapter
provider_policy
model_quality_gate
teacher_confirm_gate
```

### 7.3 Canvas/ViewModel

OpenClaw 的 Canvas/A2UI 最适合启发师维的备课室右侧工作区。

建议师维采用：

```text
TaskStateViewModel
PreviewCandidateViewModel
TeacherActionViewModel
EvidenceReceiptViewModel
BlockedStateViewModel
```

这样页面不用解析模型长文，而是显示结构化状态。

### 7.4 Setup / Doctor / Governance

OpenClaw 的 onboard/doctor 思路可以转成师维内部工程治理：

```text
字段是否齐全
资料来源是否标记
是否误把 AI 生成资料当标准
是否有正式写入动作
是否调用 provider
是否改了 R36
是否写入数据库/飞书
```

这类检查应该进入 validator。

## 8. 不建议师维吸收的部分

### 8.1 不吸收 Claude 的部分

```text
不要照搬 Claude Code 源码；
不要复刻终端 TUI；
不要把教师工作变成命令行工作流；
不要前置复杂 agent swarm；
不要把 Claude 的工程工具权限模型原样搬进教育产品；
不要使用 original-leaked 的实现作为工程来源。
```

### 8.2 不吸收 OpenClaw 的部分

```text
不要接入 OpenClaw runtime；
不要复制 OpenClaw dist/component code；
不要复用 OpenClaw 视觉语言；
不要读取 OpenClaw credentials/auth profiles；
不要读取 OpenClaw sessions/logs/media/raw memory；
不要把师维做成 OpenClaw 的 channel plugin；
不要为了多通道而牺牲教师第一屏体验。
```

## 9. 师维建议落地路径

建议后续按四步走。

### Step 1：定义师维任务状态合同

建议 stage：

```text
SHIWEI_TASK_STATE_CONTRACT_R0
```

目标不是写页面，而是定义任务状态对象。

建议字段：

```json
{
  "space": "备课室",
  "current_object": {
    "type": "lesson",
    "title": "四年级《穿穿编编》",
    "unit": "第二单元《编织·纸艺》"
  },
  "task_state": "preparing_lesson",
  "known_materials": [],
  "missing_materials": [],
  "preview_candidates": [],
  "teacher_confirm_actions": [],
  "blocked_actions": [],
  "evidence_summary": {},
  "audit_receipt": {}
}
```

### Step 2：定义教师动作合同

建议 stage：

```text
SHIWEI_TEACHER_ACTION_GATE_CONTRACT_R0
```

动作至少区分：

```text
preview_only
needs_confirmation
formal_apply_required
blocked_missing_material
blocked_missing_evidence
not_allowed_in_static_fixture
```

### Step 3：定义备课室 ViewModel

建议 stage：

```text
SHIWEI_PREP_ROOM_VIEWMODEL_R0
```

用于承接 R5 静态页：

```text
空间导航
当前对象
小教判断
已知材料
缺口
建议动作
预览区
确认动作
审计回执
```

### Step 4：静态页继续深化

当前已有 R5 升级版静态嵌入页：

```text
D:\Documents\SmartEdu\xiaobei-core\outputs\PREP_ROOM_RENDER_CANVAS_DEEPEN_V1\1013R_R5_xiaojiao_task_state_upgrade_embedded_static
```

后续应以这个页面为产品验证面，而不是直接接 runtime。

## 10. 给 OpenClaw 后续分析的任务包

下面这段可以直接交给 OpenClaw 或另一个会话继续。

```text
请读取：

D:\Documents\SmartEdu\xiaobei-core\outputs\CLAUDE_OPENCLAW_SHIWEI_RESEARCH_20260626\CLAUDE_OPENCLAW_SHIWEI_REFERENCE_RESEARCH_REPORT_20260626.md

然后进入下一阶段：

STAGE=OPENCLAW_CLAUDE_SHIWEI_MECHANISM_DEEP_ANALYSIS_R1

目标：
在不复制源码、不接 runtime、不调用模型、不读取 credentials/session/logs/media/raw memory 的前提下，继续分析 Claude Code fork 源码和 OpenClaw 源码中对师维有参考价值的机制。

允许观察：
1. D:\claude-code-source-analysis\liuxingqitd-claude-code\src 的结构和机制；
2. D:\claude-code-source-analysis\nanmicoder-cc-haha\src 的结构和机制；
3. D:\openclaw-git\src 与 D:\openclaw-git\extensions 的结构和机制；
4. 师维现有 R5 静态嵌入页和 R5 产品基线。

禁止：
1. 不读取或复制 D:\claude-code-source-analysis\original-leaked 的实现正文；
2. 不复制 Claude / OpenClaw 源码；
3. 不安装依赖；
4. 不运行 Claude / OpenClaw；
5. 不调用模型/provider；
6. 不接 runtime；
7. 不读 credentials、sessions、logs、media、raw memory；
8. 不 formal apply；
9. 不写数据库/记忆/向量/飞书；
10. 不修改 R36。

输出：
1. mechanism_inventory_claude_openclaw_shiwei_R1.md
2. shiwei_task_state_contract_candidate_R1.json
3. teacher_action_gate_candidate_R1.json
4. prep_room_viewmodel_candidate_R1.json
5. risk_and_denylist_R1.md

分析重点：
1. Claude 的 QueryEngine、Tool、toolExecution、toolPermission、MCP、memdir、tasks、skills 如何形成任务推进系统；
2. OpenClaw 的 provider、channel、routing、gateway、plugin-sdk、canvas-host 如何形成平台边界；
3. 哪些机制能翻译为师维自己的合同；
4. 哪些机制必须禁止复用；
5. 如何支撑小教任务状态化备课室升级版。
```

## 11. 建议的分析问题

下一轮具体分析可以围绕以下问题展开：

1. Claude 的工具系统里，哪些字段可以抽象成“教师动作合同”？
2. Claude 的权限系统里，哪些状态可以抽象成“教师确认门”？
3. Claude 的任务系统里，哪些可转成“小教后台任务状态”，哪些不适合教师端？
4. Claude 的 memdir/session memory 里，哪些可转成“教师工作记忆”，哪些触及隐私风险？
5. OpenClaw 的 routing/session 能否转成师维六空间的工作对象路由？
6. OpenClaw 的 provider abstraction 能否帮助师维未来隔离模型调用？
7. OpenClaw 的 Canvas/A2UI 思路如何转成师维 ViewModel？
8. 师维如何避免变成聊天框、命令行工具或通道网关？
9. R5 页面中哪些状态应上升为合同，哪些只是 UI 表达？
10. 怎样设计 validator，阻止 AI 生成资料被误升格为标准依据？

## 12. 推荐最终收口物

后续不建议只输出泛泛报告，而应收口成合同候选：

```text
SHIWEI_TASK_STATE_CONTRACT_R0
SHIWEI_TEACHER_ACTION_GATE_CONTRACT_R0
SHIWEI_PREP_ROOM_VIEWMODEL_R0
SHIWEI_SOURCE_POLICY_R0
SHIWEI_STATIC_PREVIEW_VALIDATOR_R0
```

这五个产物会比“继续讨论 Claude/OpenClaw 很强”更有工程价值。

## 13. 本轮最终判断

本轮研究不建议让师维继承 Claude 或 OpenClaw 的身份。

更好的路线是：

```text
Claude 提供任务推进机制参考；
OpenClaw 提供平台边界机制参考；
师维形成教育工作台自己的合同和 UI。
```

对当前产品线而言，最重要的不是马上接模型，而是把“小教如何推进教师工作”写成结构化合同，并用 R5 静态页继续验证。

```text
NEXT_RECOMMENDED=SHIWEI_TASK_STATE_CONTRACT_R0
R36_CHANGE_ALLOWED=false
MODEL_CALL_ALLOWED=false
FORMAL_APPLY_ALLOWED=false
STATIC_FIXTURE_ALLOWED=true
MECHANISM_ANALYSIS_ALLOWED=true
```
