# 本地合成数据演示

**全部记录、标签、分数、参数与输出均为独立合成演示，不是原实习数据、原生产规则、原报告结论或原始工程复现。** 演示程序由AI辅助独立编写，基于本对话已有演示材料做匿名化整理；不计作原实习贡献。

## 运行

在本目录使用 Python 3.8 或更高版本：

```bash
python demo.py
```

无需第三方依赖、联网、账号或API Key。程序生成 `synthetic_data/` 与 `demo_output/`；已有文件可直接查看。固定样例断言通过仅表示演示规则与手工预期一致。

可选：在同一目录打开配套 Notebook（需要本地 Jupyter）。它们是独立编写的演示笔记本，不是原始空白 Notebook 的恢复。脚本是本次验证入口。

## 展示路径

1. 查看 `synthetic_data/jobs.csv` 的虚构岗位文本；运行后查看 `demo_output/classification.csv` 的标签、证据及理由。
2. 查看 `summary.json` 中的虚构问卷障碍聚合、等权优先级与情景扫描；这些数值没有业务含义。
3. 查看 `fixture_check`；解释固定样例验证与独立标注集评估的差异。

标签 BUILD / INTEGRATE / USE / OTHER / REVIEW 为演示标签；REVIEW 不等于原工程的置信度或真实审核状态。

[真实录屏](../assets/demo-run.mp4) · [实际截图](../assets/demo-run.png)


## 与作品集的对应

[作品集 V4](../portfolio.pdf) 第02—08页展示研究方法，第09—10页展示原报告定性发现；[核心研究发现](../research-findings.md) 不由本演示计算得出。演示用于讲解处理流程和口径，不用于复现原报告结论。
