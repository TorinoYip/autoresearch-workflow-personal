# AutoResearch Workflow

面向个人科研选题验证的轻量级 AutoResearch 多智能体工作流。

这个工具把科研早期的文献调研、SOTA 判断、gap 分析、研究机会设计和审稿式质检拆成五个可复用阶段。它默认面向个人和课题组内部使用，强调低成本、结构化交付和可审查的研究判断过程。

## 1. 当前定位

- 产品类型：个人版 / 课题组内部版 AI workflow 工具
- 核心用户：本科生、科研初学者、课题组成员
- 核心场景：从初始 research idea 出发，快速判断选题是否值得推进
- 核心交付：文献背景、SOTA 综合、gap 分析、研究机会、审稿式反馈
- 运行形态：本地 API + 极简 Web 界面 + 可选 Gemini CLI 执行

## 2. 功能边界

当前版本包含：

- 本地 API wrapper
- 极简 Web 界面
- 五阶段 agent pipeline 展示
- 标准化 Markdown 交付物
- 样例输出读取与展示
- Gemini CLI 作为第一阶段文献调研的可选执行方式

当前版本不包含：

- 用户登录
- 数据库
- 多人协作
- 正式引用管理器
- 在线文献检索平台
- 完整项目管理系统
- 对学术 novelty 的自动证明

## 3. 快速打开界面

在 `agentic_workflow` 目录下运行：

```bash
python3 autoresearch_product/autoresearch_api.py --port 8765
```

打开：

```text
http://127.0.0.1:8765
```

页面中可以：

- 输入或粘贴 research idea
- 查看五阶段 agent pipeline
- 点击 `Run Sample` 创建本地样例运行记录
- 查看 Domain Context、SOTA、Gap、Opportunity、Final Review 五类输出

## 4. 使用 Gemini CLI 跑第一阶段文献调研

第一阶段 Scholar Scout 需要真实文献检索。如果你不想写 API 调用，可以直接用 Gemini CLI 作为执行器。

在项目目录中，让 Gemini CLI 读取这些文件：

```text
agents/scholar_scout/AGENT.md
agents/scholar_scout/SKILL.md
script_idea.md
```

推荐提示词：

```text
请你作为 Scholar Scout Agent 执行第一阶段文献调研。

严格读取并遵守：
- agents/scholar_scout/AGENT.md
- agents/scholar_scout/SKILL.md
- script_idea.md

任务：
基于 script_idea.md 中的研究想法，进行文献调研，生成结构化领域背景文件。

输出文件：
outputs/01_Domain_Context.md

要求：
- 主要检索 2021 年以来的高质量论文
- 记录 search strategy、screening criteria、inclusion/exclusion rationale
- 标注文献创新点、局限、open problems、code status
- 不编造论文、作者、期刊、代码仓库
- 证据不足处写 Needs more evidence
```

生成 `outputs/01_Domain_Context.md` 后，后续阶段就可以继续使用同一套 workflow。

## 5. 后续阶段运行方式

如果你设置了 `GEMINI_API_KEY`，可以用现有 runner 运行 SOTA、Gap、Opportunity、Review 四个下游阶段：

```bash
GEMINI_API_KEY=your_key python3 run_gemini_workflow.py --stage all
```

也可以继续用 Gemini CLI 按顺序执行各 agent：

```text
agents/sota_synthesizer/AGENT.md + SKILL.md -> outputs/02_SOTA_Synthesis.md
agents/gap_analyst/AGENT.md + SKILL.md -> outputs/03_Deep_Gap_Analysis.md
agents/research_opportunity_architect/AGENT.md + SKILL.md -> outputs/04_Research_Opportunity_and_Storyline.md
agents/final_reviewer/AGENT.md + SKILL.md -> outputs/05_Final_Review_and_Revision_Notes.md
```

## 6. 本地 API

Base URL:

```text
http://127.0.0.1:8765
```

常用接口：

```text
GET  /api/health
GET  /api/product
GET  /api/workflow/template
POST /api/workflow/run
GET  /api/workflow/artifacts
GET  /api/workflow/artifacts/{artifact_id}
GET  /api/workflow/runs/{run_id}
```

创建一次本地样例运行：

```bash
curl -X POST http://127.0.0.1:8765/api/workflow/run \
  -H "Content-Type: application/json" \
  -d '{"research_idea":"Use script_idea.md as the research idea.","mode":"sample"}'
```

可用 artifact id：

```text
01_domain_context
02_sota_synthesis
03_deep_gap_analysis
04_research_opportunity
05_final_review
```

## 7. 推荐工作流

给课题组同学使用时，推荐流程是：

1. 先写好 `script_idea.md`
2. 用 Gemini CLI 跑 Scholar Scout，生成 `outputs/01_Domain_Context.md`
3. 用 API runner 或 Gemini CLI 跑后续四个阶段
4. 打开本地 Web 界面查看五份结构化结果
5. 根据 Final Reviewer 的 Go / Revise / Stop 建议决定下一步
