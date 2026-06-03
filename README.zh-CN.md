# 顶刊论文写作 Skill

<p align="center">
  <img src="assets/skill-icon.png" alt="顶刊论文写作 Skill 标志" width="220">
</p>

这是一个面向 **AI agents** 的科研论文 skill，用于规划、撰写、修改和质控面向顶级期刊与领域旗舰期刊的 manuscript。

它可以被任何能读取 Markdown 指令的 AI agent 使用，同时也保留了 OpenAI/Codex 兼容的元数据、可复用模板和轻量审查脚本。

英文文档见 [README.md](README.md)。

## 为什么需要这个 Skill

很多论文助手只会润色句子。润色当然有用，但顶刊论文通常不是死在语言上，而是死在更前面的地方：中心 claim 不清楚、novelty 类型模糊、证据链不够、图太拥挤、最强结果没有被放到前台，或者审稿回复没有让 editor 看见关键信号。

`top-journal-manuscript` 旨在让 AI agent 更像一个有经验的论文策略编辑：

- 找出一篇论文真正的一句话中心 claim
- 判断 novelty class 和目标期刊适配度
- 建立 claim-evidence matrix
- 识别 overclaim、缺失 control、证据不足和应用推断过度
- 规划 Abstract、Introduction、Results、Discussion、Methods、图、cover letter 和 reviewer response
- 通过对照已发表论文与期刊标准训练“顶刊鉴赏力”

## 支持哪些 AI Agents

这个仓库不是只面向单一产品。

可以用于：

- OpenAI/Codex 兼容的 skill 系统
- 能读取仓库说明的本地 coding agents
- 科研写作 agents
- 自定义 LLM agents
- 人工 prompt 工作流，也就是让任意 AI 模型先读 `SKILL.md`

对于通用 AI agents，先读 [AGENTS.md](AGENTS.md) 和 [SKILL.md](SKILL.md)。对于 OpenAI/Codex 兼容环境，[agents/openai.yaml](agents/openai.yaml) 只是可选 UI 元数据。

## 这个 Skill 能做什么

### 论文策略

- 判断一个 idea、初步结果或草稿是否有顶刊潜力。
- 把异常现象、初步发现或零散实验变成 hypothesis-driven 的论文故事。
- 区分“领域级贡献”和“窄技术改进”。
- 在投稿前找出最强拒稿理由。

### 写作与结构

- 设计从问题到意义的论文 arc。
- 起草和修改 title、abstract、introduction、results、discussion、methods、figure captions、cover letter。
- 在重写前先给出结构诊断。
- 保持语言克制、具体，并与证据强度匹配。

### 证据纪律

- 建立 claim-evidence matrix。
- 检查没有证据支持的 causality、generality、priority 和 application claim。
- 在证据不足时给出更安全的 wording。
- 建议下一步最值得补的实验、分析、control 或降级表述。

### 图与视觉故事

- 审核 figure hierarchy、density、color、caption clarity 和 visual rhythm。
- 检查只看图和 caption 是否能理解论文主线。
- 把拥挤的图组改成 editor 更容易读懂的视觉论证。

### 审稿回复与大修策略

- 对 reviewer comments 分类和定级。
- 准确复述 reviewer 的正面评价，让 editor 看见。
- 起草基于证据的 point-by-point responses。
- 区分误解、范围蔓延、技术性修改和致命问题。

## 这个 Skill 不做什么

这个 skill 对科研诚信保持严格限制。

它不会：

- 编造引用、数据、实验、期刊规则或审稿意见
- 保证任何期刊接收
- 替代真实文献检索、统计分析、领域专家判断或伦理审查
- 把弱证据包装成顶刊级语言
- 偷偷添加用户数据不支持的 claim

如果任务依赖某个期刊的最新说明，AI agent 应该查询该期刊官网最新 author guidelines，而不是凭记忆给出格式、声明、数据政策或投稿要求。

## 仓库结构

```text
top-journal-manuscript/
├── AGENTS.md
├── SKILL.md
├── README.md
├── README.zh-CN.md
├── LICENSE
├── agents/
│   └── openai.yaml
├── assets/
│   ├── claim-evidence-matrix.csv
│   ├── cover-letter-template.md
│   ├── manuscript-outline.md
│   ├── response-to-reviewers-template.md
│   └── skill-icon.png
├── references/
│   ├── claim-evidence-quality.md
│   ├── figure-aesthetics.md
│   ├── hypothesis-driven-story.md
│   ├── paper-reading-workflow.md
│   ├── reviewer-response-playbook.md
│   └── top-journal-taste-training.md
└── scripts/
    ├── claim_evidence_matrix.py
    ├── manuscript_checklist.py
    └── reference_audit.py
```

## 快速开始

### 通用 AI-Agent 用法

clone 或下载这个仓库，然后给你的 AI agent 这条指令：

```text
Read AGENTS.md and SKILL.md in this repository. Use the top-journal-manuscript skill to evaluate my manuscript task. Load only the relevant reference file before answering.
```

示例：

```text
Use the top-journal-manuscript skill to assess whether this paper idea has top-journal potential. Return the central claim, novelty class, weakest evidence, likely reviewer objection, and highest-leverage next move.
```

### OpenAI/Codex 兼容安装方式

Windows PowerShell：

```powershell
git clone https://github.com/HZ-KMNO/top-journal-manuscript-skill "$env:USERPROFILE\.codex\skills\top-journal-manuscript"
```

macOS 或 Linux：

```bash
git clone https://github.com/HZ-KMNO/top-journal-manuscript-skill ~/.codex/skills/top-journal-manuscript
```

如果你使用自定义 skill home，把仓库放到：

```text
$SKILL_HOME/top-journal-manuscript
```

对于 Codex 风格系统，通常是：

```text
$CODEX_HOME/skills/top-journal-manuscript
```

## 示例 Prompt

```text
Use $top-journal-manuscript to evaluate this idea for a broad top journal. Be strict about evidence and novelty.
```

```text
Use the top-journal-manuscript skill to rewrite this abstract without overclaiming. First diagnose the central claim and evidence gap.
```

```text
Use this skill to build a claim-evidence matrix from my Results section.
```

```text
Use this skill to audit my figures and captions for top-journal readability.
```

```text
Use this skill to draft a response strategy for these reviewer comments. Repeat positive reviewer signals accurately for the editor.
```

```text
Use this skill to train my top-journal taste from these 30 papers. Classify their novelty classes and acceptance rationale.
```

## 核心工作流

### 1. 顶刊潜力诊断

输出格式：

```text
Central claim:
Novelty class:
Target-journal fit:
Best evidence:
Weakest evidence:
Likely editor question:
Likely reviewer objection:
Top-journal readiness:
Highest-leverage next move:
```

### 2. Hypothesis-Driven Story

默认论文 arc：

```text
Anomaly or gap -> hypothesis -> decisive test -> mechanism -> implication -> limitation
```

这样可以避免 manuscript 变成“按时间顺序列实验”的流水账。

### 3. Claim-Evidence Audit

这个 skill 会把每个主要 claim 都当成必须被支持、降级或删除的对象。

```text
Claim | Evidence | Figure/Table | Strength | Missing control | Risk | Safer wording
```

### 4. Figure-First Audit

顶刊编辑往往会很快扫图。这个 skill 会检查：

- 只看图和 caption 是否能看出 central claim
- 决定性 panel 是否足够突出
- 颜色是否克制且一致
- 图是否拥挤
- caption 是否告诉读者应该看什么

### 5. Reviewer Response Strategy

审稿意见会被分类为：

```text
positive signal | technical fix | evidence request | framing concern | misunderstanding | scope challenge | fatal concern
```

然后再起草冷静、基于证据、便于 editor 阅读的回复。

## 内置脚本

这些脚本是可选辅助工具，不会自动修改你的原稿，除非你主动重定向输出。

### Claim-Evidence Matrix

```bash
python scripts/claim_evidence_matrix.py claims.txt
```

输入：

```text
claim | evidence | figure
```

### Manuscript Checklist

```bash
python scripts/manuscript_checklist.py manuscript.txt
```

用于检查 section、figure mentions、citation-like markers、story signals、limitation language 和常见 overclaim terms。

### Reference Audit

```bash
python scripts/reference_audit.py manuscript.txt
```

用于发现引用占位符、过宽 claim、priority claim 和 citation-risk patterns。它不会在线验证引用真实性。

## 开发与验证

在兼容环境中运行官方 skill validator：

```bash
python path/to/quick_validate.py path/to/top-journal-manuscript
```

用小输入烟测脚本：

```bash
echo "We show a mechanism | experiment and simulation with controls | Fig. 2" | python scripts/claim_evidence_matrix.py -
```

## 设计原则

- `SKILL.md` 是核心 agent 操作指令。
- `AGENTS.md` 是通用 AI agents 的入口。
- `references/` 放按需加载的详细工作流。
- `assets/` 放可复用模板和徽标。
- `scripts/` 放确定性检查脚本。
- `agents/openai.yaml` 是可选 OpenAI/Codex UI 元数据。

## 许可证

MIT License。见 [LICENSE](LICENSE)。
