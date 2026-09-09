---
name: rednote-graphic-audit
description: Analyze a pre-publication Xiaohongshu/RED (小红书) graphic note from its title, body, tags, and ordered images. Use for 图文笔记自检、发布前检查、标题正文配图一致性分析、逐图作用分析, or actionable revision advice. Ground findings only in submitted material; do not predict traffic or invent platform data.
license: MIT
metadata:
  author: Dominic
  version: "0.1.0"
---

# Rednote Graphic Audit

Audit the note as a complete reading experience, not as four unrelated inputs.

## Inputs

Use whatever the user supplies:

- title, body, and tags;
- images in intended publication order;
- optional content type, target reader, goal, or constraints.

Preserve the stated image order. If order is only encoded in filenames, use their numbering. Do not stop for optional missing inputs: analyze the available material and mark what could not be verified.

## Evidence rules

- Base every finding on visible or supplied content. Separate direct observation from inference.
- Inspect each image and read visible text when image tools are available. Mark text as unreadable instead of guessing.
- Do not claim a note will become viral, predict views, or cite unsupported percentages, trends, algorithm rules, or audience facts.
- Do not treat aesthetic taste as a fact. Explain the likely reading cost or communication impact.
- Preserve the creator's intent and voice. Recommend the smallest change that resolves the issue.

## Workflow

1. Inventory the supplied material and note important gaps.
2. State the note's apparent topic, intended reader, and promised value in one sentence each. Label uncertain inferences.
3. Read [the audit rubric](references/audit-rubric.md), then evaluate all eight dimensions.
4. Build an image-role map in publication order. For every image, describe its observable content, role, key message, problem, and concrete fix.
5. Check the whole chain: title → opening → body → each image → tags/CTA. Flag contradictions, repetition, missing proof, abrupt jumps, and useful information that appears too late.
6. Rank issues by effect on comprehension and credibility. Avoid false precision: use `通过`, `需调整`, or `信息不足`, not invented numeric scores.
7. Give directly usable edits for the highest-priority issues. Do not rewrite the entire note unless the user asks.

## Output

Write in the user's language. Keep the report easy to act on:

1. **发布判断** — `可发布`, `小改后发布`, or `建议重构`, followed by one sentence explaining why.
2. **内容主线** — topic, intended reader, promised value, and any missing input.
3. **优先修改** — at most three issues, each with evidence, impact, and a concrete change.
4. **八维自检** — one concise subsection per rubric dimension, with status and evidence.
5. **逐图分析** — a table in image order: image, observable content, role, issue, recommendation. Include every supplied image.
6. **图文一致性** — what complements, repeats, conflicts, or is missing across title, body, images, and tags.
7. **可直接替换** — only the necessary title, sentence, caption, ordering, or deletion suggestions.
8. **发布前清单** — a short checklist of unresolved items.

When material is incomplete, make the report partial rather than pretending the missing parts were inspected.
