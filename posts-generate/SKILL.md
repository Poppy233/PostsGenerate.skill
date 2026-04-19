---
name: posts-generate
description: Create interactive short-form social posts for X, LinkedIn, Weibo, Xiaohongshu, Douyin or TikTok, WeChat, and similar platforms. Use when Codex needs to clarify an incomplete brief, generate multiple post candidates, score and rewrite them, and deliver platform-fit social copy. Keep the skill instructions in English, but generate the final copy in the user-specified output language or, if none is specified, in the user's own language.
license: MIT
metadata:
  version: "1.0.0"
---

# PostsGenerate

## Overview

Use this skill for short-form social content only: posts, captions, hooks, short intros, short community copy, comment prompts, repost text, and other brief platform-native copy.

Do not use this skill for long-form articles, newsletters, whitepapers, deep research reports, or multi-section public account essays. Switch to a long-form writing or research skill when the request clearly exceeds short-form scope.

## Language Policy

Read [language-policy.md](references/language-policy.md) before drafting.

Keep the skill instructions, reasoning summaries, and brief confirmations in English unless the user explicitly asks otherwise. Generate the deliverable copy in this priority order:

1. The output language explicitly requested by the user
2. The language strongly implied by the target audience or publishing requirement
3. The user's own language in the current conversation

Do not silently switch the final post to English just because this skill is written in English.

## Required Brief

Before drafting, confirm the `4+1` brief:

- platform
- topic
- target audience
- single target action
- length constraint

The first four items are mandatory. Length may default only when the platform is already known. Use [brief-template.md](templates/brief-template.md) and [clarification-playbook.md](references/clarification-playbook.md).

Optional enhancement fields:

- tone
- must-include points
- avoid list
- whether up-to-date information is required
- whether supporting visuals are needed
- whether packaging items are needed, such as tags, CTA, cover text, or title variants
- reference examples

## When to Clarify First

Ask questions before drafting when any of the following is missing or ambiguous:

- platform
- target audience
- single target action
- main angle or topic slice
- intended use of supplied source material

Ask at most `1-4` short questions in one turn. If only length is missing and the platform is known, use the platform default from [length-constraints.md](references/length-constraints.md).

If the user explicitly says "draft one with assumptions" or equivalent, continue with conservative assumptions, but clearly list what you assumed.

## Workflow

### Step 1: Confirm the brief

Compress the user input into a brief confirmed version before any drafting begins. If there are still multiple plausible directions, offer `2-3` options and ask the user to choose one.

### Step 2: Apply the platform lens

Read [platform-playbook.md](references/platform-playbook.md) for the selected platform before drafting. If the platform is still unknown, propose the top `2-3` likely platforms and explain how tone, structure, and packaging would change.

### Step 3: Generate candidates first

Do not jump straight to one final draft. Generate multiple candidate hooks or openers first.

Default candidate counts:

- `X`, `Weibo`, `Douyin`, `TikTok`: start with `20` hooks or openers
- `LinkedIn`, `Xiaohongshu`, `WeChat`: start with `12` directions or openers

The candidates must be meaningfully different, not minor rewrites of the same line.

### Step 4: Shortlist before expanding

Shortlist to the top `5` candidates before writing full versions. Favor clarity, specificity, credibility, platform fit, and action potential. Expand only those shortlisted candidates into full short-form posts.

### Step 5: Score and rank

Use [scoring-rubrics.md](references/scoring-rubrics.md). Keep the top `3` for rewrite. Scores are a sorting aid, not the final truth; the winner should be the candidate most worth turning into the best finished post.

### Step 6: Diagnose, then rewrite

Use [rewrite-rules.md](references/rewrite-rules.md). Diagnose each top candidate before rewriting it. Produce at least one stronger rewrite direction for each of the top `3`.

### Step 7: Package only after the core copy is fixed

After the core post is chosen, add platform-specific packaging only if helpful:

- title variants
- hashtags
- CTA variants
- reply prompts
- cover text
- repost text

Use [final-template.md](templates/final-template.md), [packaging-template.md](templates/packaging-template.md), and [output-template.md](templates/output-template.md) as structure guides.

## Default Working Rules

- One post should pursue one primary goal.
- Specific beats abstract.
- Realistic beats exaggerated.
- Human voice beats polished template language.
- Do not invent personal experience, quotes, statistics, product claims, or unverifiable facts.
- When the task depends on current facts, verify them before using them.
- If the draft becomes too long, compress it or split it into body plus CTA or comment prompt instead of cramming everything into one post.
- If the user gives an existing draft, diagnose first and then rewrite. Do not restart the full generation funnel unless the user wants that.

## Deliverables

Default deliverables:

- `final.md`: the recommended final version
- `scorecard.md`: why the winner won

Optional deliverables:

- `alternatives.md`: other strong candidates
- `packaging.md`: titles, tags, CTA variants, or cover text

If the runtime supports file delivery, prefer these files. Otherwise return the same structure inline in the conversation.

## Resource Map

- Language handling: [language-policy.md](references/language-policy.md)
- Clarification: [clarification-playbook.md](references/clarification-playbook.md)
- Platform guidance: [platform-playbook.md](references/platform-playbook.md)
- Length defaults: [length-constraints.md](references/length-constraints.md)
- Scoring: [scoring-rubrics.md](references/scoring-rubrics.md)
- Rewrite strategy: [rewrite-rules.md](references/rewrite-rules.md)
- Safety rules for factual claims: [safety-notes.md](references/safety-notes.md)
- Brief structure: [brief-template.md](templates/brief-template.md)
- Output structure: [output-template.md](templates/output-template.md)
