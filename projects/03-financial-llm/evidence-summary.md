# 实验与评测证据

[18页作品集](portfolio.pdf) · [完整研究案例](case-study.md) · [汇总核算](verification/README.md)

我按样本单位和实验协议报告结果。下表中的历史运行是原研究Notebook保存的执行输出；离线复核是基于这些记录或原解析函数的检查；设计项是下一步方案。Notebook单元编号为零基。

## 1. 数据与训练

| 证据 | 结果 | 记录位置 / PDF |
|---|---|---|
| E02 领域样本 | 论文1,002条，2019–2021年、10个行业 | 论文3.2；D17 cell6 / p4 |
| E03 实际训练 | 951条，val_size=.05，3轮357步 | D5–D6 cells18–19 / p4、7 |
| E04–06 配置与调试 | r8、alpha16、FP16；A10 OOM后cutoff 10,240→2,048；20,185,088/7,635,801,600参数 | D5–D6 cells15–19 / p6–7 |
| E29 训练曲线 | 35个日志点；首末loss 1.6766/1.2627；全程平均1.2834；6490.6秒 | D5–D6 cell19 / p7 |

![Historical training trace](assets/v2-training.png)

[训练日志摘录](assets/training-record.png)是保存输出的选行转录；[训练日志CSV](training-log-series.csv)可核算曲线。论文800/202与D5实际951条属于不同记录；不把1,002条全部写成实际训练样本。训练loss不等于验证损失或事实准确率。

## 2. 结构化生成与实验设计

| 证据 | 结果 | 记录位置 / PDF |
|---|---|---|
| E07–08 D7同基座 | 50份真实截取文本、0代理、2200字符；3/50→39/50 | D7 cells3–8 / p11 |
| E09 D13其他种子 | 37/50、36/50；三次算术均值74.7%、样本SD3.1pp | D13 cell8 / p11 |
| E10 学习曲线 | 名义n100/300/600/1002：0/1/15/39通过（各n50） | D13 cell8、D7 / p12 |
| E11 ROUGE-L | D7全量A1/B1 .0363/.0270；合法子集 .0782/.0547 | D7 cells9、11 / p10–12 |
| E12 D8消融 | 同次基准、noStructure、noAnchor均20/50 | D8 cells9、11 / p12 |
| E30 解析器离线测试 | 7个人工构造输入，6个通过，3个通过但0非空字段 | D7 cell6；离线测试CSV / p8 |
| E31 统计复核 | Wilson区间；4点3参数拟合不足以确认648阈值 | D7/D13；NB1 cells3–6 / p11–12 |

![Parser pass rates with Wilson intervals](assets/v2-wilson.png)

D7是同批样本的adapter开关对照；历史解析器不是严格Schema。B1异常分支可能返回没有_parse_error的全null对象，逐样本预测缺失，不能判断实际误计数。D13的3000字符上限、解析及ROUGE口径与D7不同；其代码还允许原文缺失时回退参考摘要，实际触发情况未知。故74.7%只作为历史记录描述，不作为严格重复实验或无泄漏测试结论。D8同次基准不能用D7的39/50替代。

## 3. 数字保真、风险标签与评委

| 证据 | 结果 | 记录位置 / PDF |
|---|---|---|
| E13 D9 Lock1 | A1合法子集n39：NAR .3061、copy .6531、scale .3417、halluc代理 .0052；B1 n3 NAR .3655 | D9 cell5 / p13 |
| E14–15 D11 | A1/B3/B3-Pipeline NAR .2860/.8828/.8751；20条中137/442数字宽松匹配 | D11 cell16 / p13 |
| E16 单位复核 | 749797.61万元 = 74.979761亿元，舍入74.98亿元 | D15 cell14 / p13 |
| E17–19 风险标签 | LLM 515条、规则508条、277一致、κ=.403；BERTopic 2主题41噪声 | D16 cell15；D11 cell10 / p14 |
| E20、E27 一致性与相关性 | 人工/长度代理κ=.356、加权.435；NAR-GEval ρ=.300 n16 | NB3 cell3；D9 cell9 / p15 |
| E32 评委配对复核 | 同15对：两评委8/15一致，κ=.146；McNemar双侧p=.125 | NB2 cells1–5 / p15 |
| E33 评委失败 | 30次调用全部解析失败 | D14 cell14 / p15 |

![Historical NAR comparison](assets/v2-nar.png)

NAR是数字匹配代理，论文的比例定义与历史子指标组合、聚合口径需要分别说明。D9缺原始实现和逐样本结果，不能用三个汇总均值直接相乘还原综合NAR；D11是另一协议。D15仅确认数值单位等价，不能确认完整财务事实。风险一致性不是准确率；模型评委身份与原始响应需核查，不能用偏好胜率证明全面优于大模型。

## 4. 完整年报与执行可靠性

| 证据 | 结果 | 记录位置 / PDF |
|---|---|---|
| E22 D18/D19 | 同5份306块，37/306→174/306；组合修复 | D18 cells8、12；D19 cells3、5、10 / p16 |
| E23 M3 | 24个候选事实，平均4.8/份，含近似/冲突 | D19 cell4 / p9、16 |
| E24 M6/M7 | 5份五维齐全；每份抽取0数字，Lock2返回1.0 | D19 cells6–7 / p9、16 |
| E34 M4耗时 | 173.0分钟合计，约33.9秒/块，单份24.5–42.7分钟 | D19 cell5 / p16 |
| E25、E35 架构与后续设计 | M1–M7历史执行（M1/M2缓存）；M8及恢复/验收机制为设计 | 论文图3-1；D19 cells3–7 / p9、17 |

![Five reports: pass rate and M4 time](assets/v2-pipeline.png)

D18到D19同时改变输入预算与锚点注入，不能归因于单一组件。56.9%是分块解析率，不是文档级通过率。Lock2空分母应为N/A；不同协议的ROUGE-L不可直接比较。M4耗时不是端到端延迟或生产SLA。

## 5. 可阅读与可核算的材料

| 文件 | 内容 |
|---|---|
| [results.csv](results.csv) | 历史核心结果、分子分母及协议 |
| [training-log-series.csv](training-log-series.csv) | 35个训练日志点 |
| [pipeline-run-series.csv](pipeline-run-series.csv) | 五份匿名报告的分块与M4耗时 |
| [parser-fixture-results.csv](parser-fixture-results.csv) | 原解析器7组人工构造离线测试结果 |
| [训练摘录](assets/training-record.png)、[D7摘录](assets/eval-record.png)、[D19摘录](assets/pipeline-record.png) | 历史保存输出选行转录，不是实时运行截图 |
| [样本复盘](sample-review.md) | 解析、单位、评委及聚合错误的解释 |
| [实验记录讲解](evidence-walkthrough.md) | 无GPU、无账号的讲解路线 |

汇总核算脚本只验证现有记录的算术和内部一致性，不复现原模型训练、推理、评委调用或原始评测。
