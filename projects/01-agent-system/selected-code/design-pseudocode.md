# 设计伪代码｜关键治理契约

以下为重新撰写的说明性伪代码，不是可执行源码。真实源码与权属核查保留私有。

```text
handle(command_id, expected_version, action):
    begin transaction
    if command_id exists: return stored_ack
    require project.version == expected_version
    facts_or_work = decide(project, action)
    if facts_or_work is work:
        exit transaction without a new acknowledgement
        candidate = execute adapter outside transaction
        begin receipt transaction
        recheck command, version, attempt and lease
        append receipt; update inbox and projection; persist ack
        commit
    else:
        append facts; update projection and ledgers; persist ack
        commit
```

命令与回执去重已离线验证。适配器在事务外执行，因此真实行动仍需独立派发、持久执行日志与业务幂等键。

```text
claim(unit):
    require approved_plan and accepted_dependencies
    context = freeze(required_evidence, dependencies, decision, memory, handoff)
    if required_context exceeds budget: block
    reserve cost; bind attempt_id and lease

receive(candidate):
    require matching attempt, lease and version
    record candidate receipt
    verdict = independent_contract_check(candidate, frozen_context)
    if rejected: record gap and handoff; bounded quality retry
    if accepted: update accepted memory; release dependencies

unknown(attempt):
    hold reservation
    require reconciliation before redispatch
```

下面是目标行动策略，不是当前已运行的模型循环：

```text
policy(goal, state, observation, memory, budget):
    propose one action with expected observation and stop condition
    host validates capability, scope, arguments and risk
    persist result and evaluate gap / utility
    continue, repair, replan, ask human or stop
```

目标策略需用真实模型、工具反馈和独立评审验证；不能把上述伪代码当作真实自主执行证据。
