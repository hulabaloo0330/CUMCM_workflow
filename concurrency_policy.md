# 并行 Agent 与文件隔离策略

## 问题

多个 agent 同时运行不同模型路线时，如果都写入同一个题目工作区的主线文件，会出现：

- `RUN_STATE.md` 被覆盖；
- `05_comparison/model_scoreboard.md` 被覆盖；
- `06_final_model/final_model.md` 被覆盖；
- 同名 `outputs/*.csv/json` 相互覆盖；
- 后续上下文无法判断哪个结果来自哪个 agent。

## 基本原则

并行探索阶段只允许写入 agent 私有目录；主线文件只能由合并阶段更新。

## 推荐目录

```text
problem_xxx/
  08_agent_runs/
    conservative_baseline/
      RUN_STATE.md
      outputs/
      code/
      final_model.md
      why_this_model.md
    modern_ml/
      RUN_STATE.md
      outputs/
      code/
      final_model.md
      why_this_model.md
    mechanistic_optimization/
      RUN_STATE.md
      outputs/
      code/
      final_model.md
      why_this_model.md
  09_merge/
    merge_report.md
```

## 并行期间禁止写入

```text
problem_xxx/RUN_STATE.md
problem_xxx/05_comparison/model_scoreboard.md
problem_xxx/06_final_model/final_model.md
problem_xxx/06_final_model/why_this_model.md
```

## 合并阶段

合并者读取所有：

```text
08_agent_runs/*/RUN_STATE.md
08_agent_runs/*/model_scoreboard.md
08_agent_runs/*/final_model.md
08_agent_runs/*/why_this_model.md
08_agent_runs/*/failure_cases.md
```

然后写入：

```text
09_merge/merge_report.md
```

只有 `merge_report.md` 完成后，才允许更新主线：

```text
RUN_STATE.md
05_comparison/model_scoreboard.md
06_final_model/final_model.md
06_final_model/why_this_model.md
```

## 文件命名建议

所有 agent 输出文件建议带前缀：

```text
<route>__metrics.csv
<route>__predictions.csv
<route>__summary.json
```

例如：

```text
modern_ml__metrics.csv
mechanistic_optimization__bundle_plan.csv
```

## 若必须共享代码

共享工具函数放在：

```text
problem_xxx/shared/
```

agent 只能读取 shared，不应在运行中修改 shared。需要修改 shared 时，先复制到自己的 `08_agent_runs/<route>/code/`。

## 最低交接要求

每个 agent 完成后必须写：

```text
08_agent_runs/<route>/RUN_STATE.md
```

否则该路线不得进入合并比较。