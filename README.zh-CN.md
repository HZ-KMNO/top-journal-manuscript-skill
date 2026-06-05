# 顶刊论文写作技能

<p align="center">
  <img src="assets/skill-icon.png" alt="顶刊论文写作技能标志" width="220">
</p>

## 概览

🧭 这个仓库提供一个面向智能体的科研论文技能，用于规划、撰写、修改和质控面向顶级期刊与领域旗舰期刊的论文稿。

🤖 任何能读取 Markdown 指令的智能体都可以使用这个技能；仓库也包含 OpenAI/Codex 兼容元数据、可复用模板和轻量审查脚本。

🌐 英文说明见 [README.md](README.md)。

## 为什么需要这个技能

🎯 很多论文助手只会润色句子，但高影响力论文往往更早就出问题：中心主张不清楚、创新类型薄弱、图表逻辑拥挤、最强证据没有被放到前台，或者审稿回复策略不足。

🧠 `top-journal-manuscript` 帮助智能体更像论文策略编辑，而不是只做表层语言润色。

🔎 它帮助识别一句话中心主张、判断创新类型和期刊适配度、建立主张-证据矩阵、诊断过度主张和缺失对照、组织论文各部分，并通过已发表论文和期刊标准训练顶刊判断力。

## 支持的智能体

🧩 这个技能不局限于单一产品或单一智能体框架。

🤝 它可用于 OpenAI/Codex 兼容技能系统、能读取仓库说明的本地代码智能体、科研写作智能体、可访问文件的大语言模型智能体，以及由人工提示模型先阅读 `SKILL.md` 的工作流。

📌 通用智能体应先阅读 [AGENTS.md](AGENTS.md) 和 [SKILL.md](SKILL.md)；OpenAI/Codex 兼容环境还可以使用 [agents/openai.yaml](agents/openai.yaml) 作为可选界面元数据。

## 这个技能能做什么

🧭 论文策略：这个技能评估论文想法或结果是否有顶刊潜力，把观察、异常现象或初步发现转化为假设驱动的论文故事，区分领域级贡献和窄技术改进，并在投稿前识别最强拒稿理由。

✍️ 写作与结构：这个技能设计从问题到意义的论文主线，起草和修改题目、摘要、引言、结果、讨论、方法、图注和投稿信，并在重写前给出结构化诊断。

🧪 证据纪律：这个技能建立主张-证据矩阵，标记缺乏支持的因果性、普遍性、优先性和应用性主张，在证据较弱时建议更安全的表述，并推荐下一步实验、分析、对照或降级动作。

🎨 图表与视觉故事：这个技能审核图表层级、信息密度、颜色、图注清晰度和视觉节奏，检查只看图和图注是否能推断中心故事，并帮助把拥挤图组转化为编辑易读的视觉论证。

📝 审稿与修改：这个技能按类型和严重程度分类审稿意见，准确复述审稿人的正面信号，让编辑看见关键价值，起草基于证据的逐点回复，并区分误解、范围蔓延、技术性修改和致命问题。

## 这个技能不做什么

🛡️ 这个技能严格遵守科研诚信。

🚫 它不会编造引用、数据、实验、期刊规则、审稿意见或接收标准。

🚫 它不会保证任何期刊接收，不会替代真实文献检索、统计分析、领域专家评审或伦理审查，不会把弱证据包装成顶刊语言，也不会悄悄加入用户数据不支持的主张。

📚 如果任务依赖当前期刊说明，智能体应先查询该期刊官网最新规则，再给出具体格式、声明、数据政策或投稿建议。

## 仓库结构

📁 这个仓库由一个核心技能文件、一个通用智能体入口、详细参考文件、可复用素材和确定性辅助脚本组成。

```text
top-journal-manuscript/
|-- AGENTS.md
|-- SKILL.md
|-- README.md
|-- README.zh-CN.md
|-- LICENSE
|-- agents/
|   `-- openai.yaml
|-- assets/
|   |-- claim-evidence-matrix.csv
|   |-- cover-letter-template.md
|   |-- manuscript-outline.md
|   |-- response-to-reviewers-template.md
|   `-- skill-icon.png
|-- references/
|   |-- claim-evidence-quality.md
|   |-- figure-aesthetics.md
|   |-- hypothesis-driven-story.md
|   |-- paper-reading-workflow.md
|   |-- reviewer-response-playbook.md
|   `-- top-journal-taste-training.md
`-- scripts/
    |-- claim_evidence_matrix.py
    |-- manuscript_checklist.py
    `-- reference_audit.py
```

## 快速开始

🚀 通用智能体使用时，先克隆或下载这个仓库，再要求智能体阅读 `AGENTS.md` 和 `SKILL.md`，并只加载与当前论文任务相关的参考文件。

```text
阅读本仓库的 AGENTS.md 和 SKILL.md。使用 top-journal-manuscript 技能评估我的论文任务。回答前只加载相关参考文件。
```

💡 典型诊断提示会要求技能评估论文想法是否有顶刊潜力，并返回中心主张、创新类型、最弱证据、可能审稿反对意见和最高杠杆的下一步动作。

```text
使用 top-journal-manuscript 技能评估这个论文想法是否有顶刊潜力。请返回中心主张、创新类型、最弱证据、可能审稿反对意见和最高杠杆的下一步动作。
```

## OpenAI/Codex 兼容安装

🪟 在 Windows PowerShell 中，可以把仓库克隆到本地技能目录。

```powershell
git clone https://github.com/HZ-KMNO/top-journal-manuscript-skill "$env:USERPROFILE\.codex\skills\top-journal-manuscript"
```

💻 在 macOS 或 Linux 中，可以把仓库克隆到本地技能目录。

```bash
git clone https://github.com/HZ-KMNO/top-journal-manuscript-skill ~/.codex/skills/top-journal-manuscript
```

📦 如果你使用自定义技能目录，请把仓库放到 `$SKILL_HOME/top-journal-manuscript`。

```text
$SKILL_HOME/top-journal-manuscript
```

🧰 对于 Codex 风格系统，常见路径是 `$CODEX_HOME/skills/top-journal-manuscript`。

```text
$CODEX_HOME/skills/top-journal-manuscript
```

## 示例提示

🧪 用这个提示严格评估一个论文想法是否适合广义顶级期刊。

```text
使用 $top-journal-manuscript 严格评估这个想法是否适合广义顶级期刊，重点检查证据和创新性。
```

✍️ 用这个提示在诊断中心主张和证据缺口后，重写一段不过度主张的摘要。

```text
使用 top-journal-manuscript 技能重写这段摘要，不要过度主张。请先诊断中心主张和证据缺口。
```

🧾 用这个提示从结果部分建立主张-证据矩阵。

```text
使用这个技能，从我的结果部分建立主张-证据矩阵。
```

🎨 用这个提示审查图和图注是否具备顶刊可读性。

```text
使用这个技能，审查我的图和图注是否具备顶刊可读性。
```

📝 用这个提示起草审稿回复策略，并为编辑准确重述正面审稿信号。

```text
使用这个技能，为这些审稿意见起草回复策略，并为编辑准确复述正面审稿信号。
```

📚 用这个提示从一组论文训练顶刊判断力，分类创新类型和接收理由。

```text
使用这个技能，根据这三十篇论文训练我的顶刊判断力，并分类它们的创新类型和接收理由。
```

## 核心工作流

🧭 顶刊准备度诊断会返回中心主张、创新类型、目标期刊适配度、最佳证据、最弱证据、可能编辑问题、可能审稿反对意见、准备度等级和最高杠杆下一步。

```text
中心主张:
创新类型:
目标期刊适配度:
最佳证据:
最弱证据:
可能编辑问题:
可能审稿反对意见:
顶刊准备度:
最高杠杆下一步:
```

🧠 假设驱动故事使用默认论文主线，避免论文稿变成按时间顺序排列的实验清单。

```text
异常现象或缺口 -> 假设 -> 决定性测试 -> 机制 -> 意义 -> 限制
```

🧾 主张-证据审查会把每个主要主张都当成必须被支持、收窄或移除的对象。

```text
主张 | 证据 | 图表 | 强度 | 缺失对照 | 风险 | 更安全表述
```

🎨 图表优先审查会检查中心主张能否从图和图注看出、决定性面板是否突出、颜色是否克制一致、图是否拥挤，以及图注是否说明读者应该注意什么。

📝 审稿回复策略会先分类审稿意见，再起草冷静、基于证据且便于编辑阅读的回复。

```text
正面信号 | 技术性修改 | 证据请求 | 表述关切 | 误解 | 范围挑战 | 致命问题
```

## 内置脚本

🧰 这些脚本是可选辅助工具；除非你主动重定向输出，否则不会修改论文稿。

🧾 `claim_evidence_matrix.py` 会从文本文件创建主张-证据矩阵。

```bash
python scripts/claim_evidence_matrix.py claims.txt
```

📥 主张-证据脚本的输入格式是一行一个主张，并可附带证据和图表字段。

```text
主张 | 证据 | 图表
```

📋 `manuscript_checklist.py` 会检查章节存在情况、图表提及、类似引用标记、故事信号、限制性语言和常见过度主张词。

```bash
python scripts/manuscript_checklist.py manuscript.txt
```

🔎 `reference_audit.py` 会标记引用占位符、过宽主张、优先权主张和引用风险模式，但不会在线验证引用。

```bash
python scripts/reference_audit.py manuscript.txt
```

## 开发与验证

✅ 在兼容环境中，可以对仓库路径运行官方技能验证器。

```bash
python path/to/quick_validate.py path/to/top-journal-manuscript
```

🧪 一个小型烟测可以把示例主张通过管道传入主张-证据脚本。

```bash
echo "We show a mechanism | experiment and simulation with controls | Fig. 2" | python scripts/claim_evidence_matrix.py -
```

## 设计原则

🧠 `SKILL.md` 是核心智能体操作指令。

🤖 `AGENTS.md` 是通用智能体的入口。

📚 `references/` 包含按需加载的详细工作流。

🧩 `assets/` 包含可复用模板和技能徽标。

🛠️ `scripts/` 包含确定性检查脚本。

🧬 `agents/openai.yaml` 是可选 OpenAI/Codex 界面元数据。

## 许可证

📄 本项目使用 MIT License，详见 [LICENSE](LICENSE)。
