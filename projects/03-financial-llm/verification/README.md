# 汇总结果核算

这里的Python脚本是展示材料的辅助核算工具，读取公开CSV并重算部分统计量，不是原训练/推理源码，不调用模型或外部API，不重新执行原解析器。仅依赖Python 3标准库。

从项目目录执行：

```bash
python verification/verify-results.py
```

输出可与 [expected-output.txt](expected-output.txt) 对照。核算内容包括D5参数占比、D7/D13比例和Wilson区间、历史三次结果的样本标准差、7组保存的人工构造解析器测试、D15金额单位换算、D19分块与M4耗时。Wilson区间是各组比例区间，不是配对差值区间。D15只确认数值等价；D19空分母记N/A。

[返回实验与评测证据](../evidence-summary.md) · [返回实验记录讲解](../evidence-walkthrough.md)
