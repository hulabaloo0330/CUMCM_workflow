# 🧪 代码验证驱动的 CUMCM 最优模型发现工作流

> **Code-Validation-Driven Optimal Model Discovery Workflow for CUMCM (China Undergraduate Mathematical Contest in Modeling)**

一套面向中国大学生数学建模竞赛（CUMCM / MCM / ICM）的完整工作流系统：**输入题目 → 大胆假设 → 代码实验 → 多轮淘汰 → 输出当前证据支持下的相对最优模型**。

本工作流以**模型质量为中心**，不以论文写作为中心。论文、讲解、训练材料只作为后续接口。

---

## 📁 目录结构

```
工作流_模型发现/
├── README.md                          # 本文件，项目总览
├── workflow.md                        # 主工作流：8 阶段的完整流程定义
├── CONTEXT.md                         # 核心上下文与偏好设定（10 条核心偏好 + 默认工作循环）
├── AGENTS.md                          # AI Agent 行为规则（必须遵守 + 禁止事项）
├── SKILL.md                           # ZCode Skill 定义文件
├── NEW_CHAT_PROMPT.md                 # 新对话快速入口：复制给 AI 的启动提示词
├── source_policy.md                   # 资料查询与联网搜索规范（A/B/C/D 四级来源 + 人工审核）
├── model_iteration_protocol.md        # 模型版本迭代与工程规范
├── algorithm_exploration_guide.md     # 现代算法探索指南（按问题类型的算法候选 + 验证重点）
├── evaluation_rubric.md               # 模型质量评分与 Gate 0-3 闸门
├── concurrency_policy.md              # 并行 Agent 文件隔离策略
├── prompt_skeletons.md                # 9 种场景的提示词骨架
├── scripts/
│   └── create_problem_workspace.py    # 一键创建题目标准工作区
└── templates/                         # 27 个模板文件
    ├── problem_scaffold.md            # 题目工作区总览模板
    ├── task_breakdown.md              # 题目拆解模板
    ├── web_research.md                # 网络研究记录模板
    ├── domain_methods.md              # 领域方法模板
    ├── modern_methods.md              # 现代方法模板
    ├── past_problem_hints.md          # 历年题经验提示模板
    ├── data_probe.md                  # 数据探针模板
    ├── model_hypothesis_pool.md       # 模型假设池模板
    ├── model_version_README.md        # 版本 README 模板
    ├── model_spec.md                  # 模型规格模板
    ├── experiment_log.md              # 实验日志模板
    ├── results.md                     # 实验结果模板
    ├── model_scoreboard.md            # 模型评分表模板
    ├── ablation_report.md             # 消融实验报告模板
    ├── sensitivity_report.md          # 敏感性分析报告模板
    ├── failure_cases.md               # 失败案例记录模板
    ├── final_model.md                 # 最终模型定义模板
    ├── why_this_model.md              # 为什么选这个模型模板
    ├── reproducibility_check.md       # 复现检查模板
    ├── limitations.md                 # 模型局限说明模板
    ├── version_summary_for_teaching.md # 教学版本总结模板
    ├── key_decision_points.md         # 关键决策点记录模板
    ├── common_wrong_paths.md          # 常见错误路径模板
    ├── agent_runs_README.md           # Agent 并行运行说明模板
    ├── merge_report.md                # 合并报告模板
    └── run_state.md                   # 运行状态交接模板
```

---

## 🔄 核心思想

```text
独立建模猜测 → 可信资料/网络研究 → 数据探针 → 代码实验 → 版本迭代 → 消融/敏感性分析 → 最终模型
```

**不是**先找论文模板、不是先写论文、不是固定套用"回归→随机森林→Boosting→深度学习"的升级链。

---

## 🏗️ 工作流 8 阶段

| 阶段 | 产物目录 | 核心任务 |
|------|----------|----------|
| **1. 题目拆解** | `01_problem_understanding/` | 拆解每一问的输入/输出/约束/目标，定义"模型好"的判据 |
| **2. 资料研究** | `02_research/` | 四级来源研究（官方→专业→学术→一般），记录并等待人工审核 |
| **3. 数据探针** | `03_data_probe/` | 用代码快速检查数据质量、结构、泄漏风险，筛掉错误假设 |
| **4. 模型假设池** | `04_model_versions/` | 并行生成多族假设（基线+经典+现代+反常识），每项附带最低实验 |
| **5. 基线建立** | `04_model_versions/v00_naive_baseline/` | 必须先有基线，否则无法证明高级模型收益 |
| **6. 代码实验迭代** | `04_model_versions/vXX_*/` | 证据驱动的版本迭代，每个新版本必须由实验证据触发 |
| **7. 版本竞争分析** | `05_comparison/` | 统一评分、消融、敏感性、失败边界，淘汰不合格模型 |
| **8. 最终模型合成** | `06_final_model/` | 合成最优方案，回答"为什么选它、为什么不用其他、边界在哪里" |

---

## 🚀 快速开始

```bash
# 1. 创建一道题的标准工作区
python 工作流_模型发现/scripts/create_problem_workspace.py --name 2022A

# 2. 把题目和附件放入
# problems/2022A/00_input/

# 3. 按阶段依次完成
# 01_problem_understanding → 02_research → 03_data_probe
# → 04_model_versions → 05_comparison → 06_final_model
```

---

## 📋 核心规则

### 10 大信条

1. **高质量模型优先**，论文表达次之
2. **大胆假设，但可验证、可淘汰**
3. **代码验证驱动**：数据探针、基线、对照、消融、敏感性、失败案例是模型选择依据
4. **早期并行探索**多个模型族，不要单线押注
5. **每个新版本必须由证据触发**，禁止固定算法升级链
6. **相似题/优秀论文只作跳板**，不作主线
7. **所有网络资料必须人工审核**，未审核只能作为候选
8. **失败版本必须记录**，失败路径是最终说服力的一部分
9. **最终模型可以组合**，每个模块必须有实验依据和复杂度代价说明
10. **最终输出必须说明**：为什么选它、为什么不用其他模型、边界在哪里、如何复现

### 4 级质量 Gate

| Gate | 阶段 | 要求 |
|------|------|------|
| **Gate 0** | 候选资格 | 世界观假设 + 最低验证实验 + 失败条件 + 与基线比较方式 |
| **Gate 1** | 实验资格 | 数据可获得 + 评价指标定义 + 训练/验证合理 + 泄漏声明 |
| **Gate 2** | 最终候选资格 | 优于基线 + 消融 + 敏感性 + 失败边界 + 复杂度收益 |
| **Gate 3** | 最终模型资格 | 全覆盖 + 约束可检查 + 红队审查通过 + 可复现 + 为什么不用其他 |

---

## 🤖 AI Agent 协议

本工作流也是给 AI（如 ZCode Agent）使用的思考协议：

- **并行 Agent 隔离**：多 agent 并行探索时，各自写入 `08_agent_runs/<route>/`，互不覆盖
- **合并阶段**：完成后由裁判读取所有 agent 结果，写入 `09_merge/merge_report.md`
- **交接要求**：每轮运行后必须更新 `RUN_STATE.md`，包含当前阶段、候选模型、关键指标、最好模型、风险、下一步
- **红队审查**：最终模型前必须从反方角度审查，找出最可能的错误来源
- **禁止事项**：禁止只给模型名不给验证、禁止跳过基线、禁止隐藏失败版本、禁止用不同切分不公平比较

---

## 🛠️ 技术覆盖

| 问题类型 | 算法候选 |
|----------|----------|
| **优化/调度/路径** | MILP、DP、遗传算法、NSGA-II/III、鲁棒优化、随机规划 |
| **预测/时间序列** | ARIMA、XGBoost/LightGBM、LSTM/GRU、Transformer 类、混合模型 |
| **评价/排序** | 熵权法、AHP、TOPSIS、灰色关联、DEA、贝叶斯评价 |
| **机理/物理/传播** | ODE/PDE、系统动力学、元胞自动机、Agent-based、Monte Carlo |
| **分类/识别/图像** | SVM/随机森林、CNN/ResNet、BERT 类、异常检测 |

**高算力模型使用门槛**：数据量足够 + 基线不足 + 有明确结构要捕捉 + 可复现 + 消融证明收益 → 否则只作为探索版本。

---

## 📦 最终产物

完成工作流后得到：

- `06_final_model/final_model.md` — 完整模型定义
- `06_final_model/why_this_model.md` — 选择依据和淘汰理由
- `05_comparison/model_scoreboard.md` — 所有版本统一对比
- `05_comparison/sensitivity_report.md` — 敏感性/鲁棒性结论
- `05_comparison/failure_cases.md` — 失败边界与反例
- `05_comparison/ablation_report.md` — 消融实验报告

---

## ⚡ 工作流信条

> 1. 相似题只作跳板，不作主线。
> 2. 数据主要用于验证和反推模型，不是让 AI 靠肉眼解题。
> 3. 高端模型必须证明收益；高算力可用，但不能炫技。
> 4. 每次探索必须留档，每个版本必须可复现。
> 5. 最优模型是"当前证据下相对最优"，不是绝对真理。

---

## 📄 License

本项目为个人数学建模训练工作流，仅供学习和竞赛训练使用。
