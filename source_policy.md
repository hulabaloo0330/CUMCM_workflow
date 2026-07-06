# 资料查询与联网搜索规范

## 最高原则

`重点总结/网站列表.txt` 明确要求：

> 所有在线搜索内容均要交给用户人工审核。

因此，网络搜索结果只能作为候选依据，不能未经审核直接写入最终模型结论。

## 查询优先级

### A 级：官方/权威来源，优先使用

- 全国大学生数学建模竞赛官网：<http://www.mcm.edu.cn>
- 中国大学生在线数学建模频道：<http://dxs.moe.gov.cn/zx/hd/sxjm>
- 国家统计局：<http://www.stats.gov.cn>
- 国家数据：<http://data.stats.gov.cn>
- 中国统计年鉴：<http://www.stats.gov.cn/tjsj/ndsj>
- 美国政府公开数据：<https://www.data.gov>
- 中国气象数据网：<http://data.cma.cn/>
- 中国民用航空网：<https://www.ccaonline.cn/>
- COMAP/MCM 官网：<https://www.comap.com>

### B 级：专业数据与行业网站

- 英为财情：<https://cn.investing.com/>
- 东方财富：<https://www.eastmoney.com/>
- 中国天气网：<http://www.weatherdt.com/>
- mundomanz：<http://www.mundomanz.com/>
- 飞常准大数据：<https://data.variflight.com/>

### C 级：学术与论文检索

- CNKI：<https://www.cnki.net/>
- 万方：<https://www.wanfangdata.com.cn>
- 百度学术：<http://xueshu.baidu.com/>
- 谷歌学术镜像：<http://scholar.hedasudi.com/>

### D 级：系统 Web Search 与一般网页

用于补充：

- 最新算法介绍；
- 开源实现；
- 工程实践；
- benchmark；
- 非中文资料。

但必须记录来源和可信度。

## 每条资料必须记录

在 `02_research/web_research.md` 中记录：

```text
标题：
URL：
来源级别：A/B/C/D
检索日期：
核心信息：
可能用于：背景/数据/算法/评价指标/代码实现/反例
可信度判断：
是否已人工审核：否/是
采纳状态：候选/采纳/弃用
弃用原因：
```

## 使用规则

1. 官方数据优先于二手转述。
2. 论文方法优先看适用条件，而不是只看模型名称。
3. 开源代码只能作为实现参考，不能替代建模判断。
4. 相似题和优秀论文只提供经验提示，不决定最终方案。
5. 所有来源必须能回溯。
6. 对冲突资料，应保留冲突记录，而不是强行合并。

## 人工审核点

以下内容必须人工审核：

- 外部数据是否适合题目；
- 网络资料是否可靠；
- 方法适用条件是否满足；
- 文献结论是否被误读；
- 是否存在时效性问题；
- 是否需要引用或标注。
