# RUN_STATE：模型发现运行状态

> 本文件用于跨上下文交接。每轮运行后必须更新，让新对话能精确判断当前进度、结果质量和下一步改进点。

## 基本信息

- 工作区：
- 题目：
- 当前日期：
- 当前阶段：题目拆解 / 数据探针 / 假设池 / 基线 / 多版本实验 / 评分 / 最终合成 / 红队审查
- 当前状态：进行中 / 暂停 / 已完成 / 需要修复

## 输入文件

| 文件 | 路径 | 状态 | 备注 |
|---|---|---|---|
| 题目 | | | |
| 附件 | | | |

## 已运行命令

```bash
# 按时间顺序记录
```

## 关键输出文件

| 产物 | 路径 | 是否最新 | 说明 |
|---|---|---|---|
| 数据探针 | 03_data_probe/data_probe.md | | |
| 指标表 | 05_comparison/model_scoreboard.md | | |
| 消融 | 05_comparison/ablation_report.md | | |
| 敏感性 | 05_comparison/sensitivity_report.md | | |
| 失败案例 | 05_comparison/failure_cases.md | | |
| 最终模型 | 06_final_model/final_model.md | | |
| 选择理由 | 06_final_model/why_this_model.md | | |

## 候选模型与版本

| 版本 | 模型/假设 | 状态 | 关键指标 | 决策 |
|---|---|---|---|---|
| v00 | | | | |
| v01 | | | | |
| v02 | | | | |

## 当前最好模型

- 名称：
- 证据：
- 相比基线提升：
- 仍然反对它的证据：

## 质量门槛状态

| Gate | 是否通过 | 证据 | 卡点 |
|---|---|---|---|
| Gate 0 候选资格 | | | |
| Gate 1 实验资格 | | | |
| Gate 2 最终候选资格 | | | |
| Gate 3 最终模型资格 | | | |

## 失败与风险

- 最大风险：
- 最可能错误的假设：
- 可能的数据泄漏：
- 尚未覆盖的题意：
- 人为写死且需敏感性的参数：

## 下一步优先级

1. 
2. 
3. 

## 复现命令

```bash
# 一键复现当前结果
```

## 后续上下文应优先读取

```text
RUN_STATE.md
05_comparison/model_scoreboard.md
06_final_model/why_this_model.md
05_comparison/failure_cases.md
```