---
name: mathematical-model-discovery
description: Use when solving mathematical modeling problems where the goal is high-quality model discovery through bold hypotheses, parallel exploration, code validation, iterative elimination, and audited research.
---

# Mathematical Modeling Model Discovery Skill

Use this skill when the user asks for CUMCM/MCM/ICM modeling, model selection, code-driven validation, training解析, or high-quality solution design.

## Core Intent

The user prefers:

- 高质量模型优先；
- 代码验证驱动；
- 大胆假设但必须可淘汰；
- 并行探索多个模型族；
- 多轮实验、反证、淘汰和合成；
- 相似题只是跳板；
- 网络资料必须审核；
- 最终模型必须说明为什么选择它、为什么不用其他模型。

## Required Behavior

1. Define validation targets before choosing models.
2. Decompose each problem into inputs, outputs, objectives, constraints, and evaluation criteria.
3. Create a model hypothesis pool before implementation.
4. Include at least one naive baseline.
5. Explore multiple model families in parallel when possible.
6. For each candidate, define a minimum runnable experiment and failure condition.
7. Compare versions with unified metrics and constraints.
8. Run ablation, sensitivity, robustness, and failure-boundary checks.
9. Red-team the final model before presenting it.
10. Write `RUN_STATE.md` after each run so another context can continue exactly.

## Do Not

- Do not optimize for essay writing before model quality.
- Do not treat similar problems as templates to copy.
- Do not use web search results without source audit.
- Do not skip baseline.
- Do not recommend high-complexity models without proving benefit.
- Do not hide failed versions.

## Default Output Files

```text
01_problem_understanding/task_breakdown.md
02_research/web_research.md
03_data_probe/data_probe.md
04_model_versions/model_hypothesis_pool.md
05_comparison/model_scoreboard.md
05_comparison/ablation_report.md
05_comparison/sensitivity_report.md
05_comparison/failure_cases.md
06_final_model/final_model.md
06_final_model/why_this_model.md
RUN_STATE.md
```

## Parallel Roles

When exploring, simulate or launch roles:

- Problem Framer：拆题、约束、评价目标；
- Data Detective：数据质量、泄漏、支持/反驳哪些模型；
- Conservative Modeler：简单可解释基线；
- Ambitious Modeler：现代算法/大胆假设；
- Critic：反方审稿，找漏洞；
- Judge：统一评分和质量门槛。