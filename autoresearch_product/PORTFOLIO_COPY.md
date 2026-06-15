# Portfolio Copy

## 项目标题

AutoResearch Workflow：面向科研选题验证的轻量级多智能体工作流

## 项目标签

AI 产品设计 / Agent Workflow / API-first 工具 / Prompt 模板沉淀

## 时间

2026.06 - 至今

## 简历版

- 设计并实现面向科研选题验证与文献综述的轻量级 AutoResearch Workflow，服务本科生与课题组成员从初始 research idea 出发，完成文献背景梳理、SOTA 判断、gap 分析、研究机会设计与审稿式质检。
- 针对早期科研中“是否已有研究覆盖该方向”“当前 SOTA 到哪一步”“gap 是否真实成立”“能否形成可投稿的论文故事线”等高频问题，将人工检索、归纳、讨论和审稿反馈流程拆解为可执行的五阶段 AI 协作任务。
- 采用 API-first 形态封装多智能体顺序工作流，由 Chief Orchestrator 调度 Scholar Scout、SOTA Synthesizer、Gap Analyst、Research Opportunity Architect 和 Final Reviewer 等专门 agent，并通过结构化 Markdown 输出、上下文隔离和质量门控机制降低幻觉、控制 token 成本并提升结果稳定性。
- 支持 Gemini CLI 作为第一阶段 Scholar Scout 的文献调研执行器，并可通过本地 API / runner 继续完成后续 SOTA、gap、opportunity 和 review 阶段。工具已在课题组成员与本校本科生中试用，反馈集中在易上手、低成本和输出结构稳定；其中上下文隔离的 Scholar Scout 与 Gap Analyst 在文献证据追踪和 gap 识别环节体验最佳。

## 作品集摘要

AutoResearch Workflow 是一个面向个人科研选题验证的学术工作流工具。用户提交初始 research idea 后，系统通过五个专业 agent 顺序完成文献证据收集、SOTA 综合、gap 分析、研究机会设计和审稿式反馈。产品重点解决早期科研中 idea validation 成本高、AI 输出不可控、gap 判断不稳定的问题。

当前版本采用本地优先的 API-first 形态，不做登录、数据库和多人协作，优先保证个人科研场景下的轻量使用、低成本运行和结构化交付。相比一次性 prompt，该产品通过上下文隔离和质量门控降低幻觉风险，并用结构化 Markdown 交付物支持组会讨论、选题迭代和后续论文写作。

## 面试讲述重点

1. 我不是从技术炫技出发，而是从科研早期选题的高频痛点出发。
2. 我把导师讨论和人工文献归纳拆成了可执行、可复用的五阶段 workflow。
3. 我用上下文隔离和质量门控解决 AI 产品里常见的幻觉、过度声称和 token 成本问题。
4. 我把当前版本明确定位为个人/课题组内部工具，而不是强行包装成完整商业 SaaS。
5. 我已经有课题组成员和本科生的早期试用反馈，下一步可以围绕 GUI、历史项目、文献源和引用校验继续产品化。

