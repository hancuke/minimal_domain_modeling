# Proposal: Project Documentation Management Skill

**AI Agent 时代的项目文档组织、维护与一致性治理**

## 1. Problem Statement

随着项目规模扩大、模块增多和持续迭代，文档管理通常会遇到以下问题：

### 1.1 Organization — 文档组织混乱

- 不清楚应该创建哪些文档。
- 不清楚需求、技术方案、变更记录和系统说明应该放在哪里。
- 大型项目缺少合理的模块级文档组织。
- 文档入口不明确，难以快速找到相关信息。

### 1.2 Responsibility — 文档职责不清

- Requirements、Design、System Docs 之间存在内容重复。
- 设计方案与实际实现混在一起。
- 当前有效信息与历史记录混杂。
- 同一事实在多个文档中重复维护，容易出现冲突。

### 1.3 Consistency — 文档与项目不一致

- 需求变化后，相关设计文档没有更新。
- 代码修改后，系统说明仍然描述旧行为。
- 模块边界或接口变化后，全局架构文档没有同步。
- 缺少识别受影响文档的机制。

### 1.4 Lifecycle — 文档生命周期缺失

- 旧方案不知道应该更新、废弃还是归档。
- 不知道哪些文档仍然有效。
- 长期没有验证的文档可能被误认为当前事实。
- 历史决策和变更记录容易被覆盖。

**核心目标：建立一套简单、可持续的文档组织与维护机制，而不是增加文档数量。**

---

## 2. Design Goals

1. 提供清晰、统一的文档分类和目录组织方式。
2. 明确不同文档的职责和权威性。
3. 支持大型项目按模块组织文档。
4. 建立全局文档与模块文档之间的关系。
5. 项目发生变化时，能够识别受影响的文档。
6. 能够发现过时、重复、冲突和失效文档。
7. 尽可能降低文档维护成本。

核心原则：

**Organize once, maintain continuously, verify when changed.**

---

## 3. Documentation Architecture

采用五种核心文档类型。

| 类型 | 主要职责 | 回答的问题 |
|---|---|---|
| Requirements | 业务目标、需求、规则、验收标准 | 系统应该做什么？ |
| Design | 架构设计、模块设计、数据模型、接口方案 | 准备如何实现？ |
| Decisions | 重要技术决策及其理由 | 为什么这样设计？ |
| Changes | 一次变更的背景、范围、影响和结果 | 发生过什么变化？ |
| System Docs | 当前实际架构、模块行为、业务流程 | 系统现在如何工作？ |

### 3.1 Requirements

描述当前已确认的业务需求。

内容包括：
- Business Goals
- Functional Requirements
- Business Rules
- Constraints
- Acceptance Criteria

Requirements 描述当前有效的需求，而不是记录所有历史需求版本。

### 3.2 Design

描述预期的技术实现方案。

内容包括：
- System Architecture
- Module Design
- Data Model
- API / Interface Design
- Interaction Design
- Implementation Constraints

Design 表达设计意图，不应在事后被修改成与实际实现完全一致的描述，以掩盖设计与实现之间的偏差。

### 3.3 Decisions

使用 ADR（Architecture Decision Records）记录重要决策。

重点记录：
- Context
- Decision
- Alternatives
- Consequences

不需要将每一个普通技术选择都写成 ADR。主要记录具有长期影响、跨模块影响或难以逆转的决策。

### 3.4 Changes

记录重要变更的历史。

内容包括：
- Background
- Scope
- Requirements Changes
- Design Changes
- Affected Modules
- Implementation Summary
- Verification Result

Change Record 是历史记录，不应成为当前业务需求的唯一事实来源。

### 3.5 System Docs

描述系统当前真实状态。

内容包括：
- System Overview
- Module Responsibilities
- Business Workflows
- Module Interactions
- Data Flow
- Important Dependencies

优先从代码、Schema、配置等权威来源自动生成技术参考信息，避免手工维护可以直接派生的内容。

---

## 4. Documentation Organization

### 4.1 Organization Strategy

采用混合组织方式：

**第一层：按文档职责组织。**

明确每种文档的内容边界。

**第二层：按业务模块组织。**

将一个模块相关的需求、设计和系统说明集中管理。

同时保留全局架构文档，以及独立的决策和变更记录。

这样可以兼顾：
- 全局信息的统一管理。
- 模块知识的集中维护。
- Agent 按模块加载上下文。
- 跨模块关系的清晰表达。

### 4.2 Recommended Directory Structure

```text
project/
├── README.md
├── AGENTS.md
│
├── docs/
│   ├── index.md
│   │
│   ├── architecture/
│   │   ├── overview.md
│   │   ├── system-context.md
│   │   └── module-map.md
│   │
│   ├── modules/
│   │   ├── order/
│   │   │   ├── index.md
│   │   │   ├── requirements.md
│   │   │   ├── design.md
│   │   │   └── system.md
│   │   │
│   │   ├── payment/
│   │   │   ├── index.md
│   │   │   ├── requirements.md
│   │   │   ├── design.md
│   │   │   └── system.md
│   │   │
│   │   └── inventory/
│   │       ├── index.md
│   │       ├── requirements.md
│   │       ├── design.md
│   │       └── system.md
│   │
│   ├── decisions/
│   │   ├── ADR-001.md
│   │   └── ADR-002.md
│   │
│   └── references/
│       ├── api/
│       └── data-models/
│
├── changes/
│   ├── CR-001.md
│   └── CR-002.md
│
├── src/
└── tests/
```

### 4.3 Global vs Module Documentation

| 信息类型 | 推荐范围 |
|---|---|
| 系统整体目标、架构 | Global |
| 模块边界和职责 | Global |
| 单个模块的业务规则 | Module |
| 单个模块的内部设计 | Module |
| 跨模块交互协议 | Global 或独立接口文档 |
| 跨模块业务流程 | Global |
| 长期技术决策 | Decisions |
| 一次变更的历史记录 | Changes |

### 4.4 Module Organization Rules

不是所有代码目录都应该成为文档模块。

模块应该优先依据业务职责和相对独立的演进边界划分，而不是机械地复制代码目录。

建议遵循：

1. 一个模块有相对独立的业务职责，才值得成为独立文档模块。
2. 模块拥有自己的需求、规则或重要设计时，再创建对应文档。
3. 简单模块可以合并文档，不强制创建完整的四文件结构。
4. 跨模块流程放在全局文档中，并引用模块说明。
5. 模块之间的共享事实应有明确归属，避免多处重复维护。

**模块是知识组织的中心，文档类型是内容职责的约束。**

### 4.5 Documentation Entry Points

- `README.md`：项目入口和基本介绍。
- `AGENTS.md`：Agent 的项目文档维护约定和导航规则。
- `docs/index.md`：全局文档索引。
- `modules/<module>/index.md`：模块文档入口。

索引应该提供导航和关系，不重复复制文档内容。

---

## 5. Documentation Metadata

使用最小化元数据帮助识别和管理文档。

```yaml
---
id: MODULE-ORDER
type: system
status: active
related:
  - REQ-ORDER
  - ADR-001
---
```

建议第一版字段：

| 字段 | 含义 |
|---|---|
| id | 文档唯一标识 |
| type | 文档类型 |
| status | 生命周期状态 |
| related | 关联文档 |

可选字段：

- `last_verified`：最近一次实际验证的日期。
- `owner`：维护责任人或团队。

不要求所有文档一开始都填写可选字段。

注意：

- `last_modified` 不代表内容已经验证。
- 长期未修改不等于过时。
- 缺少验证证据时，应标记 Needs Review，而不是直接判定 Outdated。

---

## 6. Documentation Lifecycle

### 6.1 Common Status

| 状态 | 含义 |
|---|---|
| Draft | 草稿 |
| Active | 当前有效 |
| Deprecated | 已不推荐使用 |
| Superseded | 已被新文档取代 |
| Archived | 已归档 |

不同文档可以拥有不同的状态流转。

例如：

- ADR：Proposed → Accepted / Rejected → Superseded
- CR：Draft → Approved → Implemented → Closed
- System Docs：Active → Needs Review → Active / Deprecated

### 6.2 Lifecycle Rules

1. 新文档创建时明确类型、职责和归属。
2. 更新文档时保留原有职责，不随意扩大范围。
3. 新方案替代旧方案时，明确标记 Superseded。
4. 历史 CR 和 ADR 原则上保留，不直接覆盖。
5. 当前系统说明发现过时时，应修正当前描述，而不是将其当作历史文档保留。
6. 无法确认是否过时时，先标记 Needs Review。

---

## 7. Documentation Maintenance

这是 Skill 的核心能力。

文档维护不应该只依赖定期检查，而应该在项目发生重要变化时，主动识别可能受到影响的文档。

### 7.1 Change-triggered Maintenance

当项目发生以下变化时，触发文档影响分析：

| 变化类型 | 重点检查 |
|---|---|
| Business Requirements | Requirements、Design、System Docs |
| Business Rules | Requirements、模块说明、业务流程 |
| Architecture | Architecture、Module Design、ADR |
| Data Model | Design、System Docs、Data References |
| API / Interface | Design、System Docs、API References |
| Module Changes | Module Docs、Global Architecture |
| Deployment / Configuration | Operations Docs、System References |

不要求每次代码修改都更新文档。

重点是判断变更是否改变了文档描述的事实、规则、设计或接口。

### 7.2 Documentation Impact Analysis

Agent 根据变更内容识别：

1. 变化涉及哪些业务概念？
2. 涉及哪些模块？
3. 是否影响跨模块交互？
4. 哪些文档描述了相关事实？
5. 是否需要更新全局文档？
6. 是否存在重复或冲突的描述？

输出统一的影响分析报告：

```text
Documentation Impact Report

Change:
Add SHIPPED state to Order

Affected Modules:
- Order
- Inventory
- Logistics

[REQUIRED]
docs/modules/order/requirements.md
Reason:
Missing business state definition.

[REQUIRED]
docs/modules/order/system.md
Reason:
Current workflow does not include SHIPPED.

[REVIEW]
docs/architecture/overview.md
Reason:
May affect module interaction.

[NO CHANGE]
docs/decisions/ADR-001.md
Reason:
Historical decision remains valid.
```

三种判断：

- REQUIRED：有明确证据表明需要更新。
- REVIEW：可能受到影响，需要进一步确认。
- NO CHANGE：已检查，确认无需更新。

Agent 不应该仅凭关键词匹配就修改所有相关文档。

### 7.3 Cross-module Consistency

大型项目尤其需要检查模块之间的一致性。

例如订单状态变化，可能影响：

- Order Module：订单状态定义。
- Inventory Module：库存释放或扣减规则。
- Payment Module：支付状态与退款规则。
- Logistics Module：发货和物流状态。
- Architecture：模块间交互关系。

Agent 应同时检查模块文档和全局流程，但不应将所有模块内容重复写入全局文档。

### 7.4 Periodic Documentation Audit

定期或人工触发全项目文档检查。

重点检查：

| 问题 | 含义 |
|---|---|
| Confirmed Outdated | 有明确证据证明内容过时 |
| Needs Review | 长期未验证或缺少证据 |
| Duplicate | 内容重复 |
| Conflict | 不同文档存在矛盾 |
| Broken Reference | 链接或引用失效 |
| Orphaned | 缺少索引入口，难以发现 |
| Unclear Authority | 无法确定事实的权威来源 |

Audit 默认输出报告，不直接批量修改文档。

---

## 8. Source of Truth

文档治理必须明确不同事实的权威来源。

建议区分三类：

| 类型 | 含义 | 维护策略 |
|---|---|---|
| Authoritative | 权威事实来源 | 通过正式流程维护 |
| Derived | 可从权威来源生成的内容 | 尽可能自动生成 |
| Descriptive | 对系统、架构和业务的解释 | 通过影响分析和验证维护 |

典型示例：

| 事实 | 权威来源 |
|---|---|
| 已确认业务需求 | Requirements |
| 技术决策 | ADR |
| API Schema | API 定义或代码 |
| 数据库结构 | Database Schema |
| 当前系统行为 | 实际实现 + 已确认业务规则 |
| 部署参数 | 实际部署配置 |

重要规则：

1. 不要在多个地方重复维护同一个权威事实。
2. 能够自动生成的技术参考文档，尽量不要手工维护。
3. 文档与代码冲突时，Agent 应报告冲突和证据。
4. Agent 不得擅自判断代码一定正确，或文档一定正确。
5. 业务需求的正确性不能仅通过代码实现反推。

---

## 9. Skill Capabilities

第一版提供四种工作模式。

### 9.1 Initialize

初始化项目文档结构。

职责：
- 分析现有项目和文档。
- 识别全局架构和业务模块。
- 识别现有文档类型和职责。
- 规划文档目录。
- 建立全局和模块索引。
- 发现重复、冲突和缺失的文档。

原则：优先整理现有文档，不要为了符合模板而大规模重写。

### 9.2 Create / Update

创建或更新文档。

职责：
- 判断文档类型。
- 判断全局或模块归属。
- 选择已有文档或创建新文档。
- 遵循对应模板和职责边界。
- 更新相关索引和引用。
- 避免重复描述。

### 9.3 Maintain

根据项目变化维护文档。

职责：
- 分析需求、设计或代码变化。
- 识别受影响的模块和文档。
- 输出 Documentation Impact Report。
- 更新确认需要修改的文档。
- 检查跨模块和全局文档的一致性。
- 对不确定事项提出问题，不擅自做业务决策。

这是日常使用最频繁的模式。

### 9.4 Audit

审查整个项目的文档健康度。

职责：
- 检查过时内容。
- 检查重复和冲突。
- 检查失效引用。
- 检查文档索引。
- 检查权威来源是否明确。
- 输出问题清单和修复建议。

Audit 负责长期治理，不代替日常 Maintain。

---

## 10. Automation Strategy

采用渐进式自动化。

### Phase 1：Manual Invocation

通过 Skill 人工触发：

- Initialize
- Create / Update
- Maintain
- Audit

优先验证文档分类、影响分析和维护规则是否有效。

### Phase 2：Change-aware

接入 Git Diff：

- 识别代码和文档变化。
- 结合模块映射定位相关文档。
- 自动生成影响分析报告。

### Phase 3：CI / PR Integration

在 Commit 或 PR 阶段执行：

- Markdown 格式检查。
- Metadata 检查。
- ID 唯一性检查。
- 链接检查。
- 文档索引检查。
- AI 文档影响分析。

### Phase 4：Periodic Audit

定期执行全项目文档审计，报告文档健康度和待处理问题。

**先验证规则，再自动化触发。**

---

## 11. Implementation Scope

### MVP：第一版必须具备

1. 五类核心文档的分类和职责定义。
2. 全局 + 模块的混合目录结构。
3. 模块划分与文档归属规则。
4. 最小化文档 Metadata。
5. 全局索引和模块索引。
6. 四种 Skill 模式。
7. Documentation Impact Analysis。
8. 基础 Documentation Audit。
9. 少量标准文档模板。

### Out of Scope：第一版暂不实现

- 文档知识图谱。
- 自动生成所有系统文档。
- 复杂文档版本管理系统。
- 多级审批机制。
- 多 Agent 文档治理系统。
- 强制要求每个模块拥有完整文档集合。
- 复杂的文档评分和健康度计算体系。

---

## 12. Success Criteria

第一版是否成功，可以通过以下问题判断：

1. 开发者能否快速判断某类信息应该写在哪里？
2. Agent 能否正确判断文档属于全局还是某个模块？
3. 一个模块的需求、设计和系统说明是否容易找到？
4. 跨模块变化能否识别相关模块和全局文档？
5. 文档更新时能否避免重复和冲突？
6. 是否能够发现明确过时、缺少验证和失效的文档？
7. 是否能够区分当前事实、设计意图和历史记录？
8. 文档治理是否真正降低了信息查找和维护成本？

---

## 13. Core Design Principles

整个 Skill 建立在以下原则之上：

**1. Documentation Taxonomy**

先定义文档类型和职责，避免内容混乱。

**2. Module-oriented Organization**

以业务模块作为知识组织中心，同时保留全局架构和跨模块信息。

**3. Source of Truth**

明确事实来源，避免重复维护和信息冲突。

**4. Documentation Impact Analysis**

项目变化时，识别受影响的文档，而不是机械地更新所有相关文件。

**5. Progressive Automation**

先建立可靠的维护规则，再逐步引入 Git、CI 和定期审计。

**最终目标：让文档成为项目知识的可靠表达，而不是项目开发过程中不断积累的 Markdown 文件。**
