# 并行 Agent 运行区

本目录用于避免多个 agent 同时写同一批结果文件导致冲突。

## 规则

1. 每个 agent 必须写入自己的子目录：

```text
08_agent_runs/<agent_id_or_model_name>/
```

2. agent 子目录内至少包含：

```text
RUN_STATE.md
model_hypothesis_pool.md
model_scoreboard.md
final_model.md
why_this_model.md
failure_cases.md
outputs/
code/
```

3. 并行探索期间，agent 不得直接覆盖主线文件：

```text
05_comparison/model_scoreboard.md
06_final_model/final_model.md
06_final_model/why_this_model.md
RUN_STATE.md
```

4. 并行完成后，由裁判/合并者读取各 agent 结果，写入：

```text
09_merge/merge_report.md
```

5. 只有合并阶段才能更新主线最终文件。

## 推荐命名

```text
08_agent_runs/conservative_baseline/
08_agent_runs/modern_ml/
08_agent_runs/mechanistic_optimization/
08_agent_runs/red_team/
```

## 每个 agent 必须说明

- 自己探索的路线；
- 使用的数据和代码；
- 最好模型；
- 关键指标；
- 失败点；
- 是否建议进入主线；
- 与其他路线可能冲突的地方。
