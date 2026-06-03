# 顶刊论文写作 Skill

<p align="center">
  <img src="assets/skill-icon.png" alt="顶刊论文写作 Skill 标志" width="220">
</p>

这是一个 **Codex skill**，用于帮助研究者规划、撰写、修改和质控面向顶级期刊的科研论文。

它不是普通的英文润色工具，而是一个“论文策略编辑 + 顶刊质控器”。它关注的是论文是否有清晰的中心贡献、是否具备足够证据、是否适合目标期刊、图是否能快速传达核心发现、审稿回复是否能让 editor 看见关键价值。

英文文档见 [README.md](README.md)。

## 这个 Skill 能做什么

`top-journal-manuscript` 可以帮助 Codex 在以下任务中表现得更像一个有经验的论文总编：

- 判断一个 idea、实验结果或初稿是否有冲击顶刊的潜力。
- 把零散结果组织成 hypothesis-driven 的论文故事。
- 明确 central claim、novelty class 和 claim-evidence matrix。
- 规划 Abstract、Introduction、Results、Discussion、Methods、图、cover letter 和 reviewer response。
- 检查 claim 是否过度、证据是否不足、generalization 是否站得住。
- 审核图的逻辑、主次、颜色、留白、caption 和综合期刊可读性。
- 通过阅读目标期刊论文训练“顶刊鉴赏力”。
- 帮助起草和修改 point-by-point reviewer response。

它适用于 Nature 系列、Science 系列、Cell 系列、PRL 类高选择性学科期刊，以及其他领域顶级期刊的投稿准备。

## 这个 Skill 不做什么

这个 skill 对科研诚信保持严格限制。

它不会：

- 编造引用、数据、实验、审稿意见或期刊规则。
- 把证据不足的 claim 包装成顶刊级结论。
- 替代真实文献检索、统计分析、领域专家判断。
- 保证任何期刊接收。
- 鼓励夸大语言。

如果任务依赖某个期刊的最新 author guidelines，Codex 应该查询该期刊官网的最新规则，而不是凭记忆给出格式建议。

## 仓库结构

```text
top-journal-manuscript/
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

## 核心工作流

### 1. 顶刊潜力诊断

当你有一个论文 idea、初步结果、摘要、Introduction 或完整草稿时，可以用这个 skill 判断它离顶刊还有多远。

它会检查：

- 目标期刊或期刊层级。
- 中心 claim 是否清楚。
- novelty 属于哪一类。
- 最强证据是什么。
- 最薄弱环节在哪里。
- editor 可能会问什么。
- reviewer 最可能攻击什么。
- 下一步最值得补的实验、分析或重写动作是什么。

### 2. Hypothesis-Driven 论文故事

顶刊论文通常不是“我们做了很多实验”的流水账，而是一个清晰的科学故事：

```text
异常现象或领域缺口 -> hypothesis -> 决定性测试 -> 机制 -> 意义
```

这个 skill 会帮助你回答：

- 领域当前默认假设是什么？
- 哪个现象或结果不符合这个假设？
- 你的 hypothesis 如何解释这个矛盾？
- 哪个实验、理论、模拟或分析是决定性的？
- 如果读者相信这篇论文，领域认知会发生什么变化？
- 哪些内容只是推测，必须降级表述？

### 3. Claim-Evidence Matrix

顶刊写作的核心不是语言华丽，而是每个 claim 都有对应证据。

这个 skill 内置模板和脚本，用于生成：

```text
Claim | Evidence | Figure/Table | Strength | Missing control | Risk | Safer wording
```

这在写 abstract、cover letter、response letter 和大修回复前尤其有用。

### 4. 文献阅读与顶刊鉴赏力训练

这个 skill 包含一个结构化文献阅读方法：

1. 先读 abstract，把它当作论文压缩版。
2. 再读 conclusion，看作者认为自己证明了什么。
3. 读 Introduction 最后几段，找 gap、创新点和贡献。
4. 看图和 caption，重建 claim chain。
5. 提取创新点、文章结构、可复用表达、评价指标和图的逻辑。

它也支持顶刊鉴赏力训练，例如：

- 收集 20-50 篇目标期刊论文并分类 novelty。
- 对照目标期刊 acceptance criteria 分析论文为什么被接收。
- 去掉 title，混合顶刊和非顶刊 abstract，训练判断力。
- 只看图和 caption，判断 central claim 是否能被看出来。

### 5. Figure Aesthetics Audit

对于顶刊，图不是装饰，而是 editor 和 reviewer 最快理解论文价值的入口。

这个 skill 会检查：

- 主图是否突出。
- panel 是否有清晰主次。
- 颜色是否克制。
- 图是否过挤。
- 留白是否足够。
- 图型是否有节奏。
- caption 是否告诉读者“应该看什么”。
- 只看图和 caption 是否能理解论文主线。

### 6. Reviewer Response Strategy

审稿回复不只是逐条回答问题，还要让 editor 快速看见：

- reviewer 对论文的正面评价。
- 哪些问题已经被实质解决。
- 哪些地方是误解，如何用证据澄清。
- 哪些要求超出合理范围，如何礼貌设边界。
- 哪些 speculative claim 应该降级或移到 Discussion。

这个 skill 会把 reviewer comments 分类为：

- positive signal
- technical fix
- evidence request
- framing concern
- misunderstanding
- scope challenge
- fatal concern

然后生成更适合 editor 阅读的 response strategy。

## 安装方法

把这个仓库 clone 到 Codex skills 目录即可。

### Windows PowerShell

```powershell
git clone https://github.com/HZ-KMNO/top-journal-manuscript-skill "$env:USERPROFILE\.codex\skills\top-journal-manuscript"
```

### macOS 或 Linux

```bash
git clone https://github.com/HZ-KMNO/top-journal-manuscript-skill ~/.codex/skills/top-journal-manuscript
```

如果你设置了自定义 `CODEX_HOME`，则放到：

```text
$CODEX_HOME/skills/top-journal-manuscript
```

## 使用方法

显式调用：

```text
Use $top-journal-manuscript to evaluate whether this paper idea has top-journal potential.
```

更多例子：

```text
Use $top-journal-manuscript to build a claim-evidence matrix from my Results section.
```

```text
Use $top-journal-manuscript to rewrite this abstract for a high-impact journal without overclaiming.
```

```text
Use $top-journal-manuscript to audit my figures and captions for top-journal readability.
```

```text
Use $top-journal-manuscript to draft a response strategy for these reviewer comments.
```

## 内置脚本

这些脚本都是轻量辅助工具，不会自动修改你的原稿，除非你主动重定向输出。

### Claim-Evidence Matrix

```bash
python scripts/claim_evidence_matrix.py claims.txt
```

输入格式：

```text
claim | evidence | figure
```

### Manuscript Checklist

```bash
python scripts/manuscript_checklist.py manuscript.txt
```

用于检查 section、figure mention、citation-like marker、story signal 和常见 overclaim 词。

### Reference Audit

```bash
python scripts/reference_audit.py manuscript.txt
```

用于发现引用占位符、优先权 claim、过宽 claim 和 citation 风险。它不会在线验证引用。

## 验证状态

该 skill 已通过官方 skill validator：

```text
Skill is valid!
```

三个内置脚本也已经用示例输入做过烟测。

## 设计原则

这个仓库的目标是保持一个真正可用的 skill，而不是堆满长文档的资料库。

- `SKILL.md` 保持精炼，负责调度和核心规则。
- `references/` 放详细工作流。
- `assets/` 放可复用模板。
- `scripts/` 放确定性辅助脚本。

## 许可证

本项目使用 MIT License。见 [LICENSE](LICENSE)。
