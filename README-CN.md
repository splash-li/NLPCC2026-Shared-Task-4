# CN-Buzz2Portfolio · NLPCC 2026 Shared Task 4

> **论文已被 NLPCC 2026 接收 · Shared Task 4 综述** — [大会官方日程](http://tcci.ccf.org.cn/conference/2026/program/workshops/#evaluation-i) · Evaluation Workshop I，Session 3。

![CN-Buzz2Portfolio: financial news to portfolio decisions](assets/visuals/hero.png)

[English](README.md)

[正式论文](https://arxiv.org/abs/2603.22305) · [项目主页](https://splash-li.github.io/NLPCC2026-Shared-Task-4/) · [最终成绩](RESULTS.md) · [数据与 Starter Kit](NLPCC_tasks/README-CN.md)

## 从新闻到投资组合

![论文主题图：CN-Buzz2Portfolio 任务流程](assets/visuals/benchmark-teaser.png)

每日财经热点与历史行情 → 参赛者构建的投资 Agent → 宏观配置 / 行业轮动 → 统一回测。图为正式论文中的任务总览。

> ⚠️ **重要声明**
>
> **本任务相关的数据、比赛材料与代码仅用于学术研究，不构成任何形式的投资建议。**

## 比赛结束与最终结果

NLPCC 2026 Shared Task 4 已结束，相关工作已在大会进行汇报。共 26 支队伍报名，14 支队伍提交有效系统，其中宏观配置赛道 10 支、行业轮动赛道 13 支，队伍可同时参加两个赛道。

- **宏观配置赛道冠军：AlphaAllocator**，B榜夏普比率 **1.11**。
- **行业轮动赛道冠军：FinArbi**，B榜夏普比率 **1.97**。
- [完整最终排名与指标](RESULTS.md) · [机器可读结果](results.csv) · [队伍与机构](PARTICIPANTS.md)

![两个赛道的完整 B 榜夏普比率](assets/visuals/final-results.png)

最终排名依据隐藏的 2026 年 B 榜（1月1日至6月1日）未四舍五入的夏普比率。结果对应比赛时冻结的评测设置。

## 论文与资料

- 比赛综述：*Benchmarking LLM-Based Investment Advisor Agents for Asset Allocation in the Chinese ETF Market: Overview of NLPCC 2026 Shared Task 4*。[正式论文](https://arxiv.org/abs/2603.22305) · [PDF 镜像](papers/NLPCC2026-Shared-Task-4-Overview.pdf)。
- [比赛官网](https://splash-li.github.io/NLPCC2026-Shared-Task-4/) · [大会官方页面](http://tcci.ccf.org.cn/conference/2026/shared-tasks/)

## 论文实验：CPA 基线

![统一 CPA 工作流下的模型与市场基线比较](assets/visuals/baseline-comparison.png)

在相同的 Compression–Perception–Allocation 工作流下，不同模型呈现不同的投资表现。图中包含全部 10 个 LLM 和 4 个量化 / 市场基线，数据来自正式论文的 2026 B 榜实验。**这是组织者基线实验，与上方参赛队伍排名分开展示。** 完整收益、回撤及跨年度结果见论文。

## 大会与组织工作

<table><tr><td width="55%"><a href="http://tcci.ccf.org.cn/conference/2026/shared-tasks/#task-4"><img src="assets/visuals/nlpcc-official-task.png" alt="NLPCC 2026 官方 Task 4 页面" width="100%"></a></td><td width="45%"><a href="papers/NLPCC2026-Organizer-Certificate.pdf"><img src="assets/visuals/organizer-certificate.png" alt="NLPCC 2026 组委会致谢证书" width="100%"></a></td></tr><tr><td>大会官方任务介绍</td><td>颁发给全体组织者的致谢证书</td></tr></table>

## 任务介绍

本任务评估基于大语言模型的投资顾问智能体在中国资本市场中的复杂推理与量化决策能力。比赛不再停留于传统文本分析，而是要求参赛者构建能够结合每日宏观信号、行业变化与历史行情信息，进行日频资产配置的智能体。

在标准化回测环境中，Agent 将获得每日“Top-20 财经热点新闻”与历史价格数据，并需要针对给定 ETF 池自主生成每日调仓指令。所有提交都将在统一的日频回测引擎中进行评估，交易摩擦成本为 `0.01%`。核心挑战在于如何过滤新闻噪声，并在严格避免未来数据泄露的前提下保持稳定一致的投资逻辑。

比赛包含两个赛道：

* Track 1: Macro-Asset Allocation：面向宏观配置能力，围绕约 11 只大类 ETF / 指数进行调仓，以适应不同经济周期。
* Track 2: Sector-Rotation Allocation：面向行业轮动能力，要求参赛系统对产业政策和行业趋势保持敏感，并在16 只行业主题 ETF 上进行战术配置。

比赛以夏普比率进行最终排名，同时结合累计收益和最大回撤来衡量回测环境中的风险收益特征。再次说明：本任务及相关数据集仅用于学术研究，不构成任何形式的投资建议。

## 评测设置与数据

比赛使用 2024 年数据进行开发，公开 2025 年 A 榜供参赛队伍评测，由组委会在隐藏的 2026 年 B 榜（1月1日至6月1日）上统一运行并生成最终排名。报名与提交现已结束，历史说明归档于文末。

最终成绩对应比赛时冻结的数据与评测设置。当前仓库的新闻文本在赛后经过更新，使用更新后的数据重跑可能得到不同结果。

## Materials
* 数据文件存放路径：`NLPCC_tasks/dataset`，建议参考 Starter Kit 上手使用。
  * 2024 年全年数据集：已发布，作为训练集，用于Agent的构建；
  * 2025 年全年数据集：已发布，作为**A 榜公开评测榜单**；
  * 2026 年数据：用于**不对外公开的 B 榜最终评测榜单**。
* 中文 starter kit 指引：[NLPCC_tasks/README-CN.md](NLPCC_tasks/README-CN.md)
* 英文 starter kit 指引：[NLPCC_tasks/README.md](NLPCC_tasks/README.md)

## 奖项与参会支持（赛事安排）

* NLPCC 与 CCF-NLP 认证：每个赛道排名第 1 的参赛队伍可获得 NLPCC 与 CCF-NLP 联合认证。
* Workshop 注册支持：每个赛道前 3 名队伍中，若有队员线下参会，每队可获得 1 个 workshop 注册费支持名额。

## 主办方

<table>
<tr>
<td align="center" width="33%"><img src="images/E_Fund_Management_Logo.png" alt="E Fund Management Co., Ltd." height="60"><br><sub>易方达基金管理有限公司</sub></td>
<td align="center" width="33%"><img src="images/tsinghua-university-logo.png" alt="Tsinghua University" height="60"><br><sub>清华大学</sub></td>
<td align="center" width="33%"><img src="images/peking-university-logo.png" alt="Peking University" height="60"><br><sub>北京大学</sub></td>
</tr>
<tr>
<td align="center" width="33%"><img src="images/WUHAN-UNIVERSITY-Logo.png" alt="Wuhan University" height="60"><br><sub>武汉大学</sub></td>
<td align="center" width="33%"><img src="images/hong-kong-university-of-science-and-technology-logo.png" alt="The Hong Kong University of Science and Technology (Guangzhou)" height="60"><br><sub>香港科技大学（广州）</sub></td>
<td align="center" width="33%"><img src="images/hong-kong-polytechnic-university-logo.png" alt="The Hong Kong Polytechnic University" height="60"><br><sub>香港理工大学</sub></td>
</tr>
</table>

联系方式：

* Shilong Li（lishilong@efunds.com.cn）
* Jiangpeng Yan（yanjiangpeng@efunds.com.cn）

**说明：本任务及相关数据集仅用于学术研究，不构成任何形式的投资建议。本数据集仅限非商用学术评测与科研实验使用，所有新闻内容版权归各原始平台所有。本项目不用于商业训练、二次转载及任何盈利性活动。若存在版权相关异议，可联系项目负责人即刻下架相关数据。**

<details>
<summary>赛中报名与提交说明（归档，现已截止）</summary>

## FAQ

### 1. Task 4 是否需要正式报名注册？

需要。Task 4 需要正式报名注册。注册表模板可在以下链接下载：

[http://tcci.ccf.org.cn/conference/2026/shared-tasks/RegistrationForm-Task4.doc](http://tcci.ccf.org.cn/conference/2026/shared-tasks/RegistrationForm-Task4.doc)

请填写完成后发送至任务联系邮箱。

### 2. 2026 年 5 月 25 日的注册截止日期是否适用于 Task 4？

适用。Task 4 遵循 NLPCC shared task 官方统一时间安排，注册截止日期为 2026 年 5 月 25 日。

### 3. 是否有官方参赛交流群？

有。赛事设有官方微信交流群。组委会收到完整报名表后，将邀请已注册队伍加入交流群。

### 4. A 榜是否有公开排行榜或线上提交平台？

目前暂不设置公开线上排行榜。A 榜测试数据已开放给参赛队伍进行本地评测，相关进度与问题交流可在官方微信群内沟通。

### 5. A/B 榜数据与最终评测规则是什么？

Shared task 的时间安排以 NLPCC 官方 dates 页面为准：

[http://tcci.ccf.org.cn/conference/2026/shared-tasks/#dates](http://tcci.ccf.org.cn/conference/2026/shared-tasks/#dates)

考虑到本任务包含 A/B 两个榜单，且 Agent 运行可能耗时较长，因此目前我们已经公开完整的 A 榜数据，时间范围为 20250101-20251231。B 榜测试数据不对外公开，组委会将统一运行各队提交的智能体代码，并在 B 榜保密数据集上生成最终官方排名。

参赛系统使用的模型、额外数据集及知识库等资源，均须限定为 2026 年之前已经可获得的资源。

### 6. A 榜与最终评测材料的提交时间是什么？

所有参赛队伍需在 2026 年 6 月 11 日至 6 月 20 日期间提交 A 榜结果与完整代码。最终 B 榜排名将由组委会基于各队提交代码，在不公开的 B 榜数据集上统一运行后生成。

### 7. 最终评测需要提交哪些材料？

最终评测需提交以下材料：

* 完整代码
* 可运行的智能体
* A 榜预测结果文件
* 中间日志

具体打包与提交要求将通过本仓库和官方参赛交流群进一步通知。

### 8. Conference 页面或 OpenReview 页面上 2026 年 5 月 26 日前后的 paper deadline 指什么？

Conference 页面或 OpenReview 页面上标注的 2026 年 5 月 26 日前后的 paper deadline 不是本 shared task 的截止日期。Task 4 的系统报告和 shared task 论文安排会在评测流程结束后另行通知，时间会更晚。参赛队伍无需按照该 paper deadline 提交 Task 4 的结果、代码、系统报告或 shared task 论文材料。

### 9. 最终评测后是否需要提交系统报告或 shared task 论文？

系统报告及 shared task 论文将按照大会最终出版要求统一安排。暂定采用 NLPCC 论文模板，每支队伍篇幅不超过 2 页。

我们目前预计最终 shared task 大文章将覆盖每个赛道前三名队伍的报告内容，并选择部分具有创造力或启发性的团队报告一并纳入。是否参与收录以团队自愿为准，最终安排以大会出版要求为准。

目前暂无单独设置的系统报告额外截止日期，后续将随会议官方出版流程同步通知。

</details>
