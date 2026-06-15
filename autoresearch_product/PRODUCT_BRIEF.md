# AutoResearch Workflow Product Brief

## 1. 一句话定位

AutoResearch Workflow 是一个面向个人科研选题验证的轻量级多智能体工作流，帮助本科生和课题组成员从初始 research idea 出发，低成本完成文献背景梳理、SOTA 判断、gap 分析、研究机会设计与审稿式质检。

## 2. 目标用户

核心用户：

- 刚进入科研方向的本科生
- 需要快速判断选题价值的研究生或课题组成员
- 需要把模糊 idea 转换成论文故事线的科研用户

典型场景：

- 组会前快速验证一个研究方向
- 课程科研训练或本科生创新项目立项前的选题判断
- 论文 introduction / related work 前期构思
- 课题组内部 brainstorming 后的结构化沉淀

## 3. 用户痛点

早期科研选题经常卡在四个问题：

- 是否已经有研究覆盖这个方向？
- 当前 SOTA 到哪一步？
- gap 是真实存在，还是只是包装出来的？
- 这个方向能否形成一条可投稿的论文故事线？

传统流程依赖人工检索、阅读、归纳和导师讨论，耗时长、标准不稳定。直接使用通用 AI 问答又容易出现上下文混乱、幻觉、过度声称 novelty、gap 判断不保守等问题。

## 4. 解决方案

产品将科研选题验证拆解为五阶段顺序 workflow：

1. Scholar Scout：收集文献证据，记录搜索策略、筛选标准、创新点、局限和代码状态
2. SOTA Synthesizer：将论文级信息综合为问题 taxonomy、方法 taxonomy、SOTA 边界和 idea coverage check
3. Gap Analyst：识别 explicit / synthesized / speculative gap，评估 novelty、重要性、难度和已解决风险
4. Research Opportunity Architect：把高价值 gap 转换为研究问题、方法架构、贡献设计和验证计划
5. Final Reviewer：以审稿人视角检查 novelty risk、evidence risk、feasibility risk 和 experiment risk

Chief Orchestrator 负责阶段顺序、上下文隔离、质量门控和返工判断。

## 5. 产品形态

当前版本采用本地优先的 API-first 形态：

- 输入：research idea
- 输出：五份结构化 Markdown 交付物
- 展示：本地 Web 界面
- 调用方式：本地 HTTP API
- 执行方式：API runner 或 Gemini CLI
- 数据存储：本地文件系统

第一阶段 Scholar Scout 支持 Gemini CLI 执行。这样可以让用户直接利用 Gemini CLI 的交互式检索和文件读写能力完成文献调研，再把标准化 Markdown 输出交给后续阶段继续处理。

## 6. 核心产品亮点

上下文隔离：

每个 agent 只读取自己被允许的上游文件，避免不同阶段任务互相污染。用户反馈中，Scholar Scout 和 Gap Analyst 的体验最好，主要原因在于文献证据与 gap 推理被拆开处理。

质量门控：

每个阶段都有结构化输出标准和 rework 条件。系统明确禁止编造论文、作者、代码仓库和 unsupported novelty claim；证据不足时标记 `Needs more evidence`。

低成本：

当前 workflow 以结构化 Markdown 作为 agent 间交接物，避免反复把全部上下文塞回模型。内部试用反馈认为其输出质量接近 GitHub 开源同类 AutoResearch 项目，但 token 消耗更低，普通订阅即可使用。

科研工作流产品化：

产品不是单次 prompt，而是把导师式讨论和论文选题判断拆成可执行、可复用、可审计的任务链。

## 7. 成功指标

建议用以下指标持续观察：

- Time to first structured research brief：从 idea 到第一版结构化结果的时间
- Completion rate：用户是否能完成五阶段结果阅读
- Revision usefulness：Final Reviewer 的修改建议是否能直接指导下一步
- User-perceived clarity：用户是否认为 gap 和 novelty 风险更清晰
- Cost per run：单次 workflow 的 token 成本或订阅成本

## 8. 试用反馈

已在课题组成员与本校本科生中进行小范围试用。反馈集中在：

- 易上手：用户只需要提供初始 idea
- 低成本：不需要部署复杂开源系统
- 输出结构稳定：结果天然适合组会讨论和后续写作
- Scholar Scout 与 Gap Analyst 体验最佳：上下文隔离降低了文献证据和 gap 推理之间的混乱

## 9. 当前边界

当前版本定位为个人和课题组内部使用的学术工作流工具。

不承诺：

- 替代正式系统性文献综述
- 自动证明一个 idea 具有绝对创新性
- 完成引用真实性的最终审查
- 覆盖所有学科数据库
- 支持多人协作、权限管理和历史项目数据库

## 10. 后续路线

短期：

- 支持真实 run status 展示
- 接入 live runner 的异步执行
- 增加 token / cost estimation
- 增加一键导出 Markdown / PDF

中期：

- 多项目历史记录
- 文献源配置
- citation verification
- GUI 结果聚合页

长期：

- 课题组内部部署
- 研究方向知识库
- 与 Zotero / Google Scholar / arXiv API 集成

