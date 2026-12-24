# `courseware-anti-ai-style` 安装与使用手册（按需参考 · 绝不默认干扰）

> **核心承诺（非常重要）**
> 本 Skill **不是**强制全局接管你 AI 的死板模板，而是放在工具箱里的**「点名才用的参考手册」**。
> 安装后：
> - **平时你不点名它**：你的 AI 依然 100% 按你原来的习惯工作，**零干扰**；
> - **只有你明确喊它时**：它才会按需打开，帮你避开“紫蓝渐变、卡片套卡片、Emoji 堆砌、手画简笔画、蚂蚁小字”等典型 AI 味，并给出希沃白板 8 米后排大屏参考；
> - **你随时可以改它**：觉得某条规矩不合口味，直接删掉或换成你自己的配色，**你的想法永远优先于本 Skill**。

仓库地址：[`https://github.com/whocareit/dominic-skills`](https://github.com/whocareit/dominic-skills)  
技能路径：`skills/courseware-anti-ai-style/`

---

## 一、给任意 AI 助手「一键代装」提示词（直接复制发送）

如果你平时在 **Claude Code / Codex / Cursor / Antigravity** 或其他支持本地文件的 AI 助手里使用，直接复制下面这段话发给它即可：

```text
请帮我从仓库 https://github.com/whocareit/dominic-skills 中的 `skills/courseware-anti-ai-style` 安装这个 Skill 到当前工具的个人 skills 目录。

【安装与调用要求 — 必须严格遵守】
1. 务必把它安装为「仅按需显式调用的参考技能（Explicit On-Demand Reference Only）」；
2. 严禁把它写入全局默认规则、系统提示词或 AGENTS.md/CLAUDE.md 的默认强制指令中；
3. 以后平时我做普通网页、课件或写代码时，只要我没有明确点名 `courseware-anti-ai-style` 或明确说「参考去 AI 味规范」，绝对不要自动调用它，不要影响我原来的使用习惯；
4. 即使我点名调用时，它也只是防坑参考而不是死板模板，优先以我当次的具体创意和要求为准。

安装完成后请告诉我它被装在了哪个路径，以及我下次怎么点名调用它。
```

---

## 二、WorkBuddy（企鹅教师助手）安装与使用

### 1. 获取上传包
- 方式 A：前往 [Releases](https://github.com/whocareit/dominic-skills/releases) 下载 `courseware-anti-ai-style-workbuddy.zip`（发布版本 Tag 后自动挂载）；
- 方式 B：如果你拿到的是配套资料包中的 `courseware-anti-ai-style-workbuddy.zip`，直接使用即可；
- 方式 C：本地克隆仓库后自行打包：
  ```bash
  python3 scripts/package_workbuddy.py
  # 产物位置：dist/courseware-anti-ai-style-workbuddy.zip
  ```

### 2. 上传安装
1. 打开 **WorkBuddy** → 进入「技能 / Skills」管理入口 → 选择「上传本地技能包（zip）」；
2. 选中 `courseware-anti-ai-style-workbuddy.zip` 完成导入；
3. 你会看到它的显示名称为 **`公开课课件去 AI 味参考（按需调用）`**，简介中已写明“仅在用户明确点名调用时作为参考生效”。

### 3. 日常怎么用（点名才调用，平时不打扰）
- **不想用它时**：像平时一样直接提问，不要提它的名字，WorkBuddy 会按原习惯工作；
- **想用它时**：在提示词开头加一句显式点名，例如：
  ```text
  这次请按需参考 `courseware-anti-ai-style` 的去 AI 味思路和希沃大屏指标（不要套死板卡片模板，保留我的课题特点），帮我做一版《望庐山瀑布》互动课件。
  ```
- **只想用它的一部分时**：
  ```text
  这次只参考 `courseware-anti-ai-style` 里“避开卡片套卡片、零 Emoji 和 52px 大按钮”这三条，配色继续用我刚才指定的深蓝星空风。
  ```

---

## 三、豆包工作（教师工作台）零门槛用法

豆包工作不需要打包上传插件，直接把文件夹放进本地目录即可，而且**天然做到“点名才读、平时不碰”**：

1. 在电脑里建一个单独存放参考规范的文件夹（例如 `我的参考Skill/courseware-anti-ai-style/`）；
2. 把仓库里 `skills/courseware-anti-ai-style/` 下的 `SKILL.md` 和整个 `references/` 文件夹放进去；
3. **日常不用时**：正常使用你的备课文件夹，不要把参考夹挂进去，完全零影响；
4. **这次想参考时**：把它放进当前工作区文件夹（或直接粘贴路径），在对话开头明确说一句：
   ```text
   本次制作请先按需参考当前目录里的 `SKILL.md` 和 `references/`（只作防坑和审美参考，不要套死板模板，优先按我的课题创意来），帮我完成下面这个互动课件：
   ```

---

## 四、Codex / Claude Code / Cursor / Antigravity 手动安装

- **Codex**：将 `skills/courseware-anti-ai-style` 复制到 `~/.agents/skills/`（调用示例：`$courseware-anti-ai-style`）。
- **Claude Code**：个人使用复制到 `~/.claude/skills/`；仅某个项目使用复制到 `.claude/skills/`（调用示例：`/courseware-anti-ai-style`）。
- **其他支持 Agent Skills 的工具**：把 `skills/courseware-anti-ai-style` 整夹放到工具指定的 skills 目录，保持 `SKILL.md` 与 `references/` 同级即可。

---

## 五、两个最实用的调用口令（新建防土味 & 修复旧课件）

你不需要研究内部写了什么，只要在需要时复制下面任意一句即可：

1. **新建课件时防土味**：
   ```text
   本次请按需参考 courseware-anti-ai-style 的去 AI 味思路和希沃大屏指标（不要套死板模板，优先按我的课题创意来），帮我做一份《xxx》互动课件。
   ```
2. **已有土味旧课件，用 AI 原地修复**：
   ```text
   请保留当前旧课件的知识点和交互功能不动，按需参考 courseware-anti-ai-style 帮我原地修复它的“AI 土味”（去掉套娃卡片、紫蓝渐变、Emoji 和大段小字，对齐希沃大屏字号和 52px 按钮），另存为新版 HTML。
   ```
3. **按需增删喜好**：打开 `references/anti-slop-checklist.md` 或 `references/design-tokens.md`，不合口味的条目直接删改即可。

---

## 六、常见问题

- **Q：安装后会不会把我原来的 AI 变死板、所有课件都长一个样？**  
  A：不会。一方面本技能的描述与正文都写明了“**仅按需显式调用，切勿默认触发**”；另一方面它本身只提供防坑底线与参考色板，并明确允许 AI 按具体课题自由发挥。如果你发现某个模型偶尔自己套用了，只需直接说明“这次不用 `courseware-anti-ai-style`，按我自己的风格来”即可。
- **Q：如果我已经有做好的丑课件，可以直接用它让 AI 修复吗？**  
  A：可以。把旧 HTML 和本参考一起交给 AI，用上面第 2 条“原地修复”口令，就能在不动教学功能的前提下清掉大部分 AI 土味。
