# Proposal: Semantic Diff Skill for Agent-Era Code Review

**从代码行级变更（Syntactic Diff）到高层意图与行为审视（Semantic Diff）**

## 1. Problem Statement

在 AI Agent 时代，代码生成与重构的门槛极大降低，单次变更的 Git Diff 行数急剧上升。然而传统的代码审查工具和机制仍然基于行级对比（`git diff`、GitHub PR Diff），导致开发者陷入严重的**审查疲劳（Review Fatigue）**：

1. **信息与噪音倒置**：重构、格式化、重命名或大量模板代码的变动（语法级噪音）掩盖了核心行为与约束的改变。
2. **高层意图逆向重建成本高**：开发者必须在脑海中对数百行增删代码进行反向工程，自行推导“到底改了什么业务逻辑”。
3. **隐蔽风险容易漏网**：并发逻辑微调、失败重试遗漏、异常吞咽或边界条件被放宽等致命风险，容易被埋在庞大的 diff 中。
4. **业务不变式失控**：无法清晰确认代码改动是否破坏了既有的领域不变式（`[INV-xx]`）或引入了未达成共识的规则变更。

**核心命题：开发者真正关心的不是代码“怎么写的变动”，而是变更带来的“系统能力、行为契约与风险变化”。**

---

## 2. Five Dimensions of Semantic Diff

Semantic Diff 将低层代码行变化投射到五个高层语义维度：

| 维度 | 审查核心问题 | 关注对象 |
|---|---|---|
| **1. Capability Delta**<br>（能力增量） | 系统新增了什么新能力？删除了什么旧特性？ | 暴露给外界/调用方的新入口、新操作、新能力。 |
| **2. Behavioral & Invariant Shift**<br>（行为与约束迁移） | 既有流程的行为发生了什么改变？业务不变式是否被调整？ | 状态迁移条件、业务规则 `[INV-xx]`、计算公式、前置/后置条件。 |
| **3. Blast Radius & Seams**<br>（爆炸半径与契约缝隙） | 改动影响了哪些上游调用方与外部模块？公共契约是否保持兼容？ | 公开接口、导出函数、跨模块依赖、数据契约破坏性变化。 |
| **4. Risk & Failure Semantics**<br>（潜在风险与故障语义） | 引入了哪些隐蔽风险？失败路径与异常处理是否完备？ | 事务/回滚完整性、并发竞态、超时重试、未处理的错误码、性能降级。 |
| **5. Verification Grounding**<br>（验证真实性） | 行为变更是否被测试真实证明？测试是否只是为了跑通而妥协？ | 新增测试对新行为的覆盖、断言是否被放宽、Mock 是否伪造了真实行为。 |

---

## 3. Position in the Skill Ecosystem

Semantic Diff 补全了从“设计 -> 实现 -> 审查 -> 归档”的完整生命周期闭环：

```text
[minimal-domain-modeling]  <--- (发现业务规则冲突/新约束)
          │
          ▼
   [software-design]       <--- (发现模块边界被侵蚀/公共契约破坏)
          │
          ▼
    [implement/tdd]
          │
          ▼ (代码变更产生)
    [semantic-diff]        ---> [documentation-management] (触发文档同步)
          │
          ▼ (审查通过)
    Commit / PR Merge
```

- **向上回溯**：当发现代码擅自修改了未经验证的业务规则时，阻断并回溯至 `minimal-domain-modeling`；当发现架构边界泄漏时，回溯至 `software-design`。
- **横向联动**：与 `documentation-management` 的 Change-triggered Maintenance 对接，直接为其提供结构化的变更事实（Affected Modules, Invariant Shifts），免去二次解析。
- **向下兜底**：与 `tdd` 对接，审查测试是否真正形成了安全网，防止“测试为代码让路”。

---

## 4. Decision Packet & Output Protocol

遵循仓库的 Decision Packet Protocol 与轻量级、零负担（Zero-Ceremony）原则：
**默认仅作为高层语义审查与语义化 Commit 助手，不强加任何文档更新或流程包袱；仅在用户显式需要时才联动文档同步。**

### In-Session Default (< 15 行)

默认在会话中直接输出紧凑的高信号 Decision Packet，内置语义化 Commit 建议，不产生磁盘临时文件：

```text
[Phase Compass]   [Code Changes: 📦 Inspected] ➔ [Semantic Diff: ⏳ Review Ready] ➔ [Commit/Handoff: ⏸ Pending]
[Commit Proposal] feat(order): refund balance synchronously on cancellation [INV-02]
[Delta Summary]   Order cancellation now refunds balance synchronously before marking CANCELED.
[Top-3 Invariant & Blast Radius]
  1. [INV-02] Shift: Balance refund moved inside cancellation transaction (prevents orphaned payments).
  2. Blast Radius: Public seam `cancelOrder(orderId)` now throws `RefundFailedException` to callers.
  3. Latent Risk: Downstream payment gateway timeout lacks fallback compensation if network partitions.
[Verification]    Unit tests cover refund rollback; missing gateway timeout integration test.
[Bounded Choices] [1] Commit changes with proposed semantic message (in-session)
                  [2] Drill down in chat (inspect behavioral delta & edge cases)
                  [3] Adjust commit message, or trigger documentation sync on demand
```

### Two-Tier On-Demand Disclosure

- **Tier 1 (Chat Drill-down)**：用户选择 `[2]` 时，在对话中展开详细的各维度剖析、行号对齐与时序场景。
- **Tier 2 (File Persistence & Doc Sync)**：仅当用户显式要求（如 `[3]`）时，才联动 `documentation-management` 或生成永久变更审查记录（如 `docs/changes/CR-xxx.md`）。平时绝不产生多余文件或强制修改文档。

---

## 5. Scope & Next Steps

1. **Skill Specification**: 遵循 `docs/skill-policy.md` 编写 `skills/semantic-diff/SKILL.md`。
2. **Standard Reference**: 提供语义分类与风险检查清单（`references/semantic-dimensions.md`）。
3. **Repository Entry**: 更新 `README.md` 与 `docs/maintaining.md`。
