# CN-Buzz2Portfolio · NLPCC 2026 Shared Task 4

> **Accepted at NLPCC 2026 · Shared Task 4 Overview** — [Official conference program](http://tcci.ccf.org.cn/conference/2026/program/workshops/#evaluation-i) · Evaluation Workshop I, Session 3.

![CN-Buzz2Portfolio: financial news to portfolio decisions](assets/visuals/hero.png)

[中文](README-CN.md)

[Paper](https://arxiv.org/abs/2603.22305) · [Project page](https://splash-li.github.io/NLPCC2026-Shared-Task-4/) · [Final results](RESULTS.md) · [Data & starter kit](NLPCC_tasks/README.md)

## From news to portfolio decisions

![CN-Buzz2Portfolio benchmark pipeline from the overview paper](assets/visuals/benchmark-teaser.png)

Daily financial news and historical market data → participant-designed investment agents → macro allocation / sector rotation → standardized backtesting. Task overview reproduced from the final paper.

> ⚠️ **IMPORTANT DISCLAIMER**
> 
> **All data, competition materials, and code related to this task are intended for academic research purposes only and do not constitute any form of investment advice.**
## Competition Completed — Final Results

NLPCC 2026 Shared Task 4 has concluded, and the work was presented at the conference. Of 26 registered teams, 14 submitted valid systems: 10 entered macro-asset allocation and 13 entered sector rotation. Teams could enter both tracks.

- **Track 1 winner: AlphaAllocator**, B-board Sharpe ratio **1.11**.
- **Track 2 winner: FinArbi**, B-board Sharpe ratio **1.97**.
- [Full final rankings and scores](RESULTS.md) · [Machine-readable results](results.csv) · [Teams and affiliations](PARTICIPANTS.md)

![Complete B-board Sharpe ratios for both competition tracks](assets/visuals/final-results.png)

Final rankings use unrounded Sharpe ratios on the hidden 2026 B-board (January 1–June 1). Scores refer to the frozen competition evaluation.

## Papers and Resources

- Competition overview: *Benchmarking LLM-Based Investment Advisor Agents for Asset Allocation in the Chinese ETF Market: Overview of NLPCC 2026 Shared Task 4*. [Official paper](https://arxiv.org/abs/2603.22305) · [PDF mirror](papers/NLPCC2026-Shared-Task-4-Overview.pdf).
- [Task website](https://splash-li.github.io/NLPCC2026-Shared-Task-4/) · [Official conference page](http://tcci.ccf.org.cn/conference/2026/shared-tasks/)

## Paper experiments: the CPA baseline

![Organizer CPA baselines compared with quantitative and market references](assets/visuals/baseline-comparison.png)

With the same Compression–Perception–Allocation workflow, different LLMs exhibit different investment profiles. The figure includes all 10 LLMs and 4 quantitative / market references from the paper's 2026 B-board experiments. **These organizer baseline experiments are separate from the participant rankings above.** See the paper for returns, drawdown, and results across all three periods.

## At NLPCC 2026

<table><tr><td width="55%"><a href="http://tcci.ccf.org.cn/conference/2026/shared-tasks/#task-4"><img src="assets/visuals/nlpcc-official-task.png" alt="Official NLPCC 2026 Task 4 page" width="100%"></a></td><td width="45%"><a href="papers/NLPCC2026-Organizer-Certificate.pdf"><img src="assets/visuals/organizer-certificate.png" alt="NLPCC 2026 certificate of appreciation to the organizing team" width="100%"></a></td></tr><tr><td>Official conference task page</td><td>Certificate of appreciation to all organizers</td></tr></table>

## Task Overview
This task evaluates the ability of LLM-based Investment Advisor Agents to perform complex reasoning and quantitative decision-making in the Chinese capital market. Moving beyond traditional text analysis, the competition challenges participants to develop agents that interpret daily macroeconomic signals and sectoral shifts to execute daily asset allocation strategies.
Operating in a backtesting environment, agents are provided with a "Top-20 Financial Hot News" feed and historical price data. Agents must autonomously generate daily rebalancing instructions (target weights) for specific ETF pools. Submissions were evaluated via a standardized daily-frequency backtesting engine with a 0.01% transaction friction cost. The core challenge lies in filtering news noise and maintaining consistent investment logic without "future-data bias."
The competition consists of two tracks:
* Track 1: Macro-Asset Allocation: Evaluates macro-inference capabilities by rebalancing approximately 11 macro-category ETFs (e.g., broad indices, treasury bonds, and gold) to navigate economic cycles.
* Track 2: Sector-Rotation Allocation: Focuses on sensitivity to industrial policies and trends, requiring tactical adjustments across 16 sector ETFs (e.g., New Energy, Semiconductors, and Healthcare).


Final performance is ranked by Sharpe Ratio, alongside cumulative returns and maximum drawdown, to measure risk-adjusted performance in the backtesting scenario. Note: This task and related datasets are intended for academic research only and do not constitute any form of investment advice.

## Evaluation and Data

The competition used 2024 for development, the public 2025 A-board for participant-side evaluation, and a hidden 2026 B-board (January 1–June 1) for the organizer-run final ranking. Registration and submissions are closed; historical instructions are archived below.

The final scores refer to the frozen competition data and protocol. News text in the current repository has subsequently been revised; reruns on revised data may differ from the official results.

## Materials
* **Dataset and DataLoader**: The Dataset, corresponding DataLoader, and Starter Kit are now **officially released**. The datasets are located under the path `NLPCC_tasks/dataset`. We recommend referring to the starter kit for usage guidance.
  *   The full-year data of 2024 is provided as the training set for Agent development.
  *   The 2025 dataset has been released and serves as the Phase A leaderboard.
  *   The 2026 data was used to construct the non-public Phase B leaderboard subsequently.
* Starter kit guide in Chinese: [NLPCC_tasks/README-CN.md](NLPCC_tasks/README-CN.md)
* Starter kit guide in English: [NLPCC_tasks/README.md](NLPCC_tasks/README.md)



## Awards & Conference Support (Competition Policy)
* NLPCC & CCF-NLP Certification: The top 1 participating team of each track were eligible for certification by NLPCC and CCF-NLP.
* Workshop Registration Support: One member from each of the top 3 teams of each track who attends the conference in person was eligible for support for the workshop registration fee.

## Organizers

<table>
<tr>
<td align="center" width="33%"><img src="images/E_Fund_Management_Logo.png" alt="E Fund Management Co., Ltd." height="60"><br><sub>E Fund Management Co., Ltd.</sub></td>
<td align="center" width="33%"><img src="images/tsinghua-university-logo.png" alt="Tsinghua University" height="60"><br><sub>Tsinghua University</sub></td>
<td align="center" width="33%"><img src="images/peking-university-logo.png" alt="Peking University" height="60"><br><sub>Peking University</sub></td>
</tr>
<tr>
<td align="center" width="33%"><img src="images/WUHAN-UNIVERSITY-Logo.png" alt="Wuhan University" height="60"><br><sub>Wuhan University</sub></td>
<td align="center" width="33%"><img src="images/hong-kong-university-of-science-and-technology-logo.png" alt="The Hong Kong University of Science and Technology (Guangzhou)" height="60"><br><sub>The Hong Kong University of Science and Technology (Guangzhou)</sub></td>
<td align="center" width="33%"><img src="images/hong-kong-polytechnic-university-logo.png" alt="The Hong Kong Polytechnic University" height="60"><br><sub>The Hong Kong Polytechnic University</sub></td>
</tr>
</table>

Contact: 
* Shilong Li (lishilong@efunds.com.cn), Jiangpeng Yan (yanjiangpeng@efunds.com.cn)

**Note: This task and related datasets are intended for academic research only and do not constitute any form of investment advice. This dataset is limited to non-commercial academic evaluation and research experiments only. The copyright of all news content is reserved by each original platform. This project shall not be utilized for commercial training, secondary reproduction, or any profit-making activities. Should any copyright objections exist, please contact the project principal for immediate data removal.**

<details>
<summary>Archived registration and submission FAQ — competition closed</summary>

## FAQ

### 1. Is formal registration required for Task 4?

Yes. Formal registration is required for Task 4. Please download the registration form template from:

[http://tcci.ccf.org.cn/conference/2026/shared-tasks/RegistrationForm-Task4.doc](http://tcci.ccf.org.cn/conference/2026/shared-tasks/RegistrationForm-Task4.doc)

After completing the form, please send it to the task contact email.

### 2. Does the May 25, 2026 registration deadline apply to Task 4?

Yes. The registration deadline is May 25, 2026, and it also applies to Task 4. This task follows the official NLPCC shared task schedule.

### 3. Is there an official participant group?

Yes. We maintain an official WeChat group for registered teams. After the organizing committee receives your completed registration form, we will invite your team to join the group.

### 4. Is there a public leaderboard or online submission platform for the A-list evaluation?

There is no public online leaderboard at the moment. The A-list test data has been released for participant-side evaluation, and teams may discuss progress and questions in the official WeChat group.

### 5. What are the A-list and B-list evaluation rules?

The shared task schedule follows the official NLPCC dates page:

[http://tcci.ccf.org.cn/conference/2026/shared-tasks/#dates](http://tcci.ccf.org.cn/conference/2026/shared-tasks/#dates)

Because Task 4 uses both A-list and B-list evaluations, and agent execution may take a long time, we have released the complete A-list data for 20250101-20251231. The B-list test data is not public. The organizing committee will run each team's submitted agent code on the secret B-list dataset to produce the final official ranking.

Models, extra datasets, and knowledge bases used by participating systems must be limited to resources available before 2026.

### 6. What are the submission deadlines?

All participating teams should submit A-list results and full code between June 11 and June 20, 2026. The final B-list ranking will be produced by the organizing committee using the submitted code on the non-public B-list dataset.

### 7. What should participants submit for the final evaluation?

The required final evaluation materials include:

* Full code
* A runnable agent
* A-list prediction files
* Intermediate logs

Detailed packaging and submission instructions will be announced through this repository and the official participant group.

### 8. What does the paper deadline around May 26, 2026 on the conference page or OpenReview refer to?

The paper deadline shown around May 26, 2026 on the conference page or OpenReview is not the deadline for this shared task. The system report and shared task paper schedule for Task 4 will be arranged later, after the evaluation process. Participants do not need to submit Task 4 results, code, system reports, or shared task paper materials by this paper deadline.

### 9. Will there be a system report or shared task paper after the evaluation?

System reports and shared task papers will follow the final publication requirements of the conference. The tentative format is the NLPCC paper template, with no more than two pages per team.

We currently expect the final shared task paper to cover the top three teams in each track, together with selected reports that are creative or especially informative. Inclusion is voluntary for each team and subject to the final conference publication arrangement.

No separate system report deadline has been set yet. Further details will be announced together with the official conference publication process.

</details>
