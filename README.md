# PostsGenerate
### Turn incomplete social-post requests into platform-fit short-form copy.

![License: MIT](https://img.shields.io/badge/license-MIT-16a34a.svg)
![Format: .skill](https://img.shields.io/badge/format-.skill-111827.svg)
![Category: Social Copy](https://img.shields.io/badge/category-social_copy-2563eb.svg)

Language: **English** | [简体中文](README_ZH.md)

Have a topic but no clear angle yet? Need multiple hooks before you commit to a final draft? Want platform-native copy instead of generic "AI-sounding" social posts?

`PostsGenerate` is an AgentSkills-compatible skill for interactive short-form social writing. It helps an agent clarify the brief, generate multiple candidates, shortlist and score them, rewrite the strongest options, and package the final output for the target platform.

This repository includes both the editable skill folder and a prebuilt `.skill` archive for distribution.

## Quick Facts

- Technical skill name: `posts-generate`
- Display name: `PostsGenerate`
- Primary use: interactive short-form social post generation
- Distribution formats: skill folder and `.skill` archive
- Output language: follows the user's requested language or implied publishing language

## Why Use PostsGenerate

- Turn vague requests into a usable brief before drafting.
- Generate multiple genuinely different hooks or directions instead of settling on the first draft.
- Apply platform-specific structure and tone before expanding the final copy.
- Score and rewrite the strongest candidates instead of polishing weak ones.
- Keep factual claims conservative and avoid inventing quotes, data, or personal experience.

## Best For

- X posts
- LinkedIn posts
- Weibo posts
- Xiaohongshu notes
- Douyin or TikTok hooks and captions
- WeChat Moments copy, short forwarding text, and group copy
- hashtags, title variants, CTA variants, reply prompts, and cover text

## Not Designed For

- long-form articles
- newsletters
- whitepapers
- deep research reports
- multi-section public account essays

If the request clearly exceeds short-form scope, switch to a long-form writing or research skill instead.

## How The Skill Works

1. Confirm the `4+1` brief: platform, topic, target audience, single target action, and length constraint.
2. Apply the platform lens before drafting.
3. Generate multiple hooks or directions first.
4. Shortlist the best options before expanding them.
5. Score and rank the strongest candidates.
6. Diagnose weaknesses and rewrite the top contenders.
7. Add packaging only after the core copy is already working.

Default generation ranges:

- `X`, `Weibo`, `Douyin`, `TikTok`: start with `20` hooks or openers
- `LinkedIn`, `Xiaohongshu`, `WeChat`: start with `12` directions or openers

## Quick Start

If your agent runtime supports skill-name invocation, ask it to use `$posts-generate`.

Example:

```text
Use $posts-generate to create 12 LinkedIn post directions about how small teams
can adopt AI workflows without adding process overhead. Audience: startup
operators. Goal: get saves and thoughtful comments. Keep the final copy in
English.
```

## Installation

### Option 1: Use the skill folder directly

Use [`posts-generate/`](posts-generate) as a standard AgentSkills-compatible skill directory in your runtime.

### Option 2: Use the packaged archive

Install the prebuilt archive from:

```text
dist/posts-generate.skill
```

### Rebuild the `.skill` package

Run:

```bash
python scripts/package_skill.py
```

This recreates:

```text
dist/posts-generate.skill
```

## Repository Layout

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

## Language Behavior

The skill documentation is written in English for portability, but the final social copy follows this priority:

1. the language explicitly requested by the user
2. the language implied by the audience, platform, or campaign context
3. the language used by the user in the current conversation

The skill should not default to English output just because the instructions are written in English.

## Default Deliverables

Default outputs:

- `final.md`: the recommended final version
- `scorecard.md`: why the winning version won

Optional outputs:

- `alternatives.md`: other strong candidates
- `packaging.md`: hashtags, CTA variants, title options, cover text, or related extras

If the runtime supports file delivery, prefer files. Otherwise, return the same structure inline in the conversation.

## Resource Map

- Skill definition: [`posts-generate/SKILL.md`](posts-generate/SKILL.md)
- Agent entry: [`posts-generate/agents/openai.yaml`](posts-generate/agents/openai.yaml)
- Platform guidance: [`posts-generate/references/platform-playbook.md`](posts-generate/references/platform-playbook.md)
- Language policy: [`posts-generate/references/language-policy.md`](posts-generate/references/language-policy.md)
- Brief structure: [`posts-generate/templates/brief-template.md`](posts-generate/templates/brief-template.md)
- Output structure: [`posts-generate/templates/output-template.md`](posts-generate/templates/output-template.md)

Back to language switch: **English** | [简体中文](README_ZH.md)
