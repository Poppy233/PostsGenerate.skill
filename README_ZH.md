# PostsGenerate
### 把不完整的社交平台发帖需求，整理成真正可发布的短内容文案。

![License: MIT](https://img.shields.io/badge/license-MIT-16a34a.svg)
![Format: .skill](https://img.shields.io/badge/format-.skill-111827.svg)
![Category: Social Copy](https://img.shields.io/badge/category-social_copy-2563eb.svg)

语言: [English](README.md) | **简体中文**

只有一个主题，还没想清楚切入角度？想先看一批候选开头，再决定往哪个方向写？希望文案更像平台原生表达，而不是“很像 AI 写的”那种统一腔调？

`PostsGenerate` 是一个兼容 AgentSkills 的短内容写作 Skill，专门用于互动式社交平台文案生成。它会先帮智能体澄清 brief，再生成多组候选方向，对优先候选做筛选、打分和重写，最后输出更贴合目标平台的成稿与配套包装内容。

这个仓库同时包含可直接编辑的技能目录，以及可分发的 `.skill` 打包产物。

## 快速信息

- 技术名: `posts-generate`
- 展示名: `PostsGenerate`
- 核心用途: 互动式短内容社交文案生成
- 分发形式: 技能目录 + `.skill` 压缩包
- 输出语言: 跟随用户指定语言，或跟随明确的受众/发布场景语言

## 这个 Skill 能解决什么

- 在真正开始写之前，先把模糊需求压缩成可执行 brief。
- 先产出多条差异化方向，而不是一上来就锁死在第一稿。
- 先套用平台写法，再展开正文，减少“同一段话改个平台名”的机械感。
- 先筛选、打分，再重写最值得优化的候选，而不是反复打磨弱稿。
- 控制事实风险，不捏造经历、引语、数据或无法验证的说法。

## 适用场景

- X 帖子
- LinkedIn 帖子
- 微博内容
- 小红书笔记
- 抖音或 TikTok 的开头与 caption
- 微信朋友圈文案、群发短文案、短转发文案
- 标题变体、标签、CTA、评论引导、封面文案等包装内容

## 不适用场景

- 长文章
- newsletter
- 白皮书
- 深度研究报告
- 多章节公众号长文

如果需求明显超出短内容范围，应该切换到长文写作或研究型 Skill。

## 工作方式

1. 先确认 `4+1` brief：平台、主题、目标受众、单一目标动作、长度限制。
2. 在动笔前先应用目标平台的表达逻辑。
3. 先生成多组候选开头或内容方向。
4. 先筛出更强的候选，再扩写正文。
5. 对强候选进行打分与排序。
6. 先诊断问题，再重写前几名版本。
7. 只有核心文案成立后，再补充标签、CTA、标题、封面文案等包装项。

默认生成范围：

- `X`、`微博`、`抖音`、`TikTok`：默认先给 `20` 条 hook 或开头
- `LinkedIn`、`小红书`、`微信生态短内容`：默认先给 `12` 个方向或开头

## 快速开始

如果你的 Agent 宿主支持按技能名调用，可以直接让它使用 `$posts-generate`。

示例：

```text
请使用 $posts-generate，围绕“10 人以下团队如何在不增加流程负担的前提下
引入 AI 工作流”生成 12 个 LinkedIn 发帖方向。受众是创业团队运营负责人，
目标是获得收藏和高质量评论，最终文案语言保持英文。
```

## 安装方式

### 方式 1：直接使用技能目录

把 [`posts-generate/`](posts-generate) 当作标准的 AgentSkills 兼容技能目录直接安装到你的运行环境中。

### 方式 2：使用已经打包好的归档

预构建产物位于：

```text
dist/posts-generate.skill
```

### 重新打包 `.skill`

执行：

```bash
python scripts/package_skill.py
```

会重新生成：

```text
dist/posts-generate.skill
```

## 仓库结构

```text
posts-generate-repo/
|-- LICENSE
|-- README.md
|-- README_ZH.md
|-- dist/
|   `-- posts-generate.skill
|-- posts-generate/
|   |-- SKILL.md
|   |-- agents/
|   |   `-- openai.yaml
|   |-- references/
|   |   |-- clarification-playbook.md
|   |   |-- language-policy.md
|   |   |-- length-constraints.md
|   |   |-- platform-playbook.md
|   |   |-- rewrite-rules.md
|   |   |-- safety-notes.md
|   |   `-- scoring-rubrics.md
|   `-- templates/
|       |-- alternatives-template.md
|       |-- brief-template.md
|       |-- final-template.md
|       |-- output-template.md
|       |-- packaging-template.md
|       `-- scorecard-template.md
`-- scripts/
    `-- package_skill.py
```

## 语言规则

为了可移植性，这个 Skill 的说明文档使用英文编写；但最终产出的社交文案应按以下优先级决定语言：

1. 用户明确指定的语言
2. 由受众、平台或发布场景明确暗示的语言
3. 用户当前会话所使用的语言

不能因为 Skill 文档是英文，就默认把最终成稿写成英文。

## 默认交付物

默认输出：

- `final.md`：推荐采用的最终版本
- `scorecard.md`：为什么这个版本胜出的简要说明

可选输出：

- `alternatives.md`：其他仍然值得保留的候选版本
- `packaging.md`：标签、CTA 变体、标题方案、封面文案等补充包装内容

如果运行环境支持文件交付，优先输出文件；否则就在对话中按相同结构返回。

## 资源索引

- 技能定义：[`posts-generate/SKILL.md`](posts-generate/SKILL.md)
- Agent 入口：[`posts-generate/agents/openai.yaml`](posts-generate/agents/openai.yaml)
- 平台写法参考：[`posts-generate/references/platform-playbook.md`](posts-generate/references/platform-playbook.md)
- 语言策略：[`posts-generate/references/language-policy.md`](posts-generate/references/language-policy.md)
- Brief 模板：[`posts-generate/templates/brief-template.md`](posts-generate/templates/brief-template.md)
- 输出模板：[`posts-generate/templates/output-template.md`](posts-generate/templates/output-template.md)

回到语言切换： [English](README.md) | **简体中文**
