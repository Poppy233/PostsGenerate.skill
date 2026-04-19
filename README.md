# PostsGenerate

Language / 语言: [English](#english) | [中文](#中文)

---

## English

`PostsGenerate` is an AgentSkills-compatible skill for interactive short-form social post creation.

It helps an agent:

- clarify incomplete post briefs
- generate multiple candidate hooks or directions
- shortlist and score candidates
- rewrite the strongest options
- deliver platform-fit social copy

The skill documentation is written in English for portability, but the generated post language follows the user's instruction. If the user does not explicitly choose a language, the final copy should follow the user's own language.

### Repository Layout

```text
posts-generate-repo/
├── LICENSE
├── README.md
├── scripts/
│   └── package_skill.py
└── posts-generate/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── references/
    └── templates/
```

### Skill Name

- Technical skill name: `posts-generate`
- Display name: `PostsGenerate`

### What It Covers

Use this skill for short-form social content such as:

- X posts
- LinkedIn posts
- Weibo posts
- Xiaohongshu notes
- Douyin or TikTok hooks and captions
- WeChat Moments, group copy, and short forwarding text

Do not use this skill for long-form reports, newsletters, or article-length writing.

### Language Behavior

The final output language follows this priority:

1. the language explicitly requested by the user
2. the language strongly implied by the target audience or publishing need
3. the language used by the user in the current conversation

### Installation Options

#### Option 1: Use the skill folder directly

Use the `posts-generate/` directory as a normal AgentSkills-compatible skill folder.

#### Option 2: Package it as a `.skill` archive

Run:

```bash
python scripts/package_skill.py
```

This creates:

```text
dist/posts-generate.skill
```

### Publishing

This repository shell is designed to be pushed as a standalone public repository.

Recommended release assets:

- the repository contents
- a tagged release
- the generated `dist/posts-generate.skill` archive

### Notes

- The skill intentionally keeps the skill directory itself minimal and portable.
- Repository-level documentation lives outside the skill folder so the skill stays clean for cross-client reuse.

Back to language switch: [English](#english) | [中文](#中文)

---

## 中文

`PostsGenerate` 是一个兼容 AgentSkills 的技能，用于交互式生成短内容社交媒体文案。

它可以帮助智能体：

- 澄清不完整的发帖需求
- 生成多个候选开头或内容方向
- 对候选内容进行筛选与打分
- 重写并优化最强候选
- 产出更适配平台的社交文案

为了可移植性，技能文档使用英文编写；但最终生成文案的语言遵循用户指令。如果用户没有明确指定语言，最终文案应跟随用户当前会话语言。

### 仓库结构

```text
posts-generate-repo/
├── LICENSE
├── README.md
├── scripts/
│   └── package_skill.py
└── posts-generate/
    ├── SKILL.md
    ├── agents/openai.yaml
    ├── references/
    └── templates/
```

### 技能名称

- 技术名：`posts-generate`
- 展示名：`PostsGenerate`

### 适用范围

本技能适用于以下短内容社交场景：

- X 帖子
- LinkedIn 帖子
- 微博帖子
- 小红书笔记
- 抖音或 TikTok 的钩子和文案
- 微信朋友圈、群发文案和短转发文案

不适用于长报告、newsletter 或文章级长内容写作。

### 语言行为

最终输出语言遵循以下优先级：

1. 用户明确指定的语言
2. 目标受众或发布场景强烈暗示的语言
3. 用户在当前会话中使用的语言

### 安装方式

#### 方式 1：直接使用技能目录

将 `posts-generate/` 目录作为标准 AgentSkills 兼容技能目录直接使用。

#### 方式 2：打包为 `.skill` 归档

运行：

```bash
python scripts/package_skill.py
```

将生成：

```text
dist/posts-generate.skill
```

### 发布说明

该仓库结构可直接作为独立公开仓库进行发布。

推荐的发布资产：

- 仓库内容本身
- 带标签的 Release
- 生成的 `dist/posts-generate.skill` 归档

### 备注

- 技能目录本身保持最小化、便携化设计。
- 仓库级文档放在技能目录外，便于跨客户端复用并保持技能目录整洁。

返回语言切换： [English](#english) | [中文](#中文)
