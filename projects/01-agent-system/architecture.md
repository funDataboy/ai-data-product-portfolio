# 架构与状态流程

## 两级决策与治理边界（设计）

![Two decision loops](assets/decision-loops.png)

项目级策略负责委派、重规划与停止；任务级策略负责观察、决策、行动、评价。宿主拥有身份、权限、状态、成本与验收权。橙色行动循环为目标设计，当前工程验证确定性治理与项目智能基础。

## 事务与执行边界（已有实现）

![Transaction architecture](assets/transaction-architecture.png)

命令携带 command_id 与 expected_version；SQLite 写事务内读取最新状态、检查幂等、决定事实、更新投影与账本。适配器在事务外运行；回执进入第二次事务核对轮次、租约与版本。Judge 之后才验收。事实与投影可重放，但数据库事务不保证外部行动只发生一次。

## Planning 与 Progress

![Plan lifecycle](assets/plan-lifecycle.png)

候选计划与生效计划分离，已开始工作单元不可改写。历史实现采用复杂度启发式、停滞计数与验收缺口驱动重规划；当前保留有限模板规划和审批，真实模型候选 DAG 与动态策略待验证。

![Progress policy（历史源码设计）](assets/progress-policy.png)

## Context、Memory 与知识血缘

![Context assembly](assets/context-assembly.png)

必需资料、前置成果、决策、可选证据、记忆与交接形成轮次冻结包；预算超限时必需内容不截断。候选成果拒绝后，缺口进入交接，验收通过才进入知识账本。

![Handoff flow](assets/handoff-flow.png)

![Evidence lineage](assets/evidence-lineage.png)

## 执行生命周期与恢复

![Target tool protocol（设计）](assets/tool-protocol.png)

真实 Worker 的独立执行日志、fencing、工具沙箱、外部副作用核实为目标协议。当前已有轮次、租约、派发/回执账本与本地模拟恢复。

![Actual event trace](assets/state-flow.png)

A/a1 领取→中断→对账→A/a2 领取→验收。未知状态保留预留，不能盲目重派。质量返工与技术重试独立。

## 多 Agent 与 Evaluation

![Delegation DAG](assets/delegation-dag.png)

按能力、证据和完成定义委派，分支只传递已验收成果。冲突需要保留证据与假设，不能用多数表决替代核验。当前 DAG 与合成并发已验证，真实多 Agent 收益待测量。

![Evaluation layers](assets/evaluation-layers.png)

契约、证据、语义支持、任务效用、人工评审分层。前两层有规则实现，后三层为待验证设计。详见 [技术设计与验证](architecture-and-evidence.md)。
