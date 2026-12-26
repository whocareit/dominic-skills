# dominic-skills

可复用的 Agent Skills，统一放在 `skills/<skill-name>/`。当前先收录小红书图文笔记发布前自检技能，之后其他领域的 skill 直接并列添加，不再额外套一层 `red-skill`，避免安装路径和分类目录耦合。

## Skills

| Skill | 调用方式 | 用途 |
| --- | --- | --- |
| [`rednote-graphic-audit`](skills/rednote-graphic-audit/) | 按需使用 | 基于标题、正文、标签和有序配图，生成有依据的文档式发布前分析报告 |
| [`courseware-anti-ai-style`](skills/courseware-anti-ai-style/) | **仅按需显式调用（不默认触发）** | 公开课互动课件新建防土味与原地修复土味旧课件参考、全学科参考色板与希沃 8 米大屏指标 |
| [`courseware-assets-sfx`](skills/courseware-assets-sfx/) | **仅按需显式调用（不默认触发）** | 10 条原创合成 CC0 无版权课堂交互音效（184 KB）、20 个统一线性 SVG 图标模板与真实文物/老照片开放图源检索指引 |

> 完整多平台安装与「按需参考、绝不默认干扰」说明见：[`docs/courseware-anti-ai-style-安装与使用手册.md`](docs/courseware-anti-ai-style-安装与使用手册.md) 与 [`docs/courseware-assets-sfx-安装与使用手册.md`](docs/courseware-assets-sfx-安装与使用手册.md)。

## 安装

### Codex

把对应 `skills/<skill-name>` 复制到 `~/.agents/skills/`；也可以让 Codex 的 `$skill-installer` 从 GitHub 中的 skill 目录安装。Codex 通常会自动检测，未出现时再重启。

### Claude Code

个人使用时复制到 `~/.claude/skills/`；项目内共享时复制到项目的 `.claude/skills/`。调用名为 `/rednote-graphic-audit`、`/courseware-anti-ai-style` 或 `/courseware-assets-sfx`。

### 豆包工作（教师工作台）

无需打包插件：把 `skills/courseware-anti-ai-style/` 或 `skills/courseware-assets-sfx/` 放进本地参考夹，**平时不提它就完全不影响原习惯**；需要参考时在对话开头显式说明「本次请先参考对应 `SKILL.md`」。详见[去 AI 味手册](docs/courseware-anti-ai-style-安装与使用手册.md)与[无版权音效与素材手册](docs/courseware-assets-sfx-安装与使用手册.md)。

### WorkBuddy

从 [Releases](https://github.com/whocareit/dominic-skills/releases) 下载对应 `*-workbuddy.zip`（如 `rednote-graphic-audit-workbuddy.zip`、`courseware-anti-ai-style-workbuddy.zip` 或 `courseware-assets-sfx-workbuddy.zip`）并上传安装。该附件在打 `v*` tag 时由 CI 自动构建并挂载。

本地也可以自己生成：

```bash
python3 scripts/package_workbuddy.py
```

产物写入 `dist/`，该目录不入库。

## 使用示例

### `rednote-graphic-audit`

```text
请用 rednote-graphic-audit 检查这篇待发布的小红书图文笔记。
标题、正文和标签在 note.md，图片按文件名前的序号发布。
重点看标题与正文是否一致、每张图的作用、图文是否重复；请给我完整的文档式报告、2—3 个标题版本和一版正文整理稿。
```

### `courseware-anti-ai-style`（显式点名才调用）

**一句话让 AI 自动安装（复制发给 AI，敲回车即可）：**

```text
请帮我从公开开源仓库 https://github.com/whocareit/dominic-skills 安装 `courseware-anti-ai-style`（仅按需显式调用的参考技能）：
1. 放到当前工具的个人 skills 目录（如 `~/.workbuddy/skills/`、`~/.claude/skills/`、`~/.agents/skills/`；豆包工作等本地工作区则放 `./skills/`）下的 `courseware-anti-ai-style/`，保持 `SKILL.md` 与 `references/` 结构；
2. 用 `curl`/`python3` 拉取 `main` 分支以下 3 个文件（或从仓库复制）：
   - https://raw.githubusercontent.com/whocareit/dominic-skills/main/skills/courseware-anti-ai-style/SKILL.md
   - https://raw.githubusercontent.com/whocareit/dominic-skills/main/skills/courseware-anti-ai-style/references/anti-slop-checklist.md
   - https://raw.githubusercontent.com/whocareit/dominic-skills/main/skills/courseware-anti-ai-style/references/design-tokens.md
3. 严禁写入全局默认规则/系统提示词；平时我未点名时不要自动触发；
4. 完成后用 3 行告诉我：已安装路径、生效方式、下次调用口令。
```

**点名调用示例：**

```text
本次请按需参考 courseware-anti-ai-style 的去 AI 味思路和希沃大屏指标（不要套死板模板，优先保留我的课题创意），帮我设计一版互动课件。
```

### `courseware-assets-sfx`（显式点名才调用）

**一句话让 AI 自动安装（复制发给 AI，敲回车即可）：**

```text
请帮我从公开开源仓库 https://github.com/whocareit/dominic-skills 安装 `courseware-assets-sfx`（仅按需显式调用的课件无版权音效与素材参考技能）：
1. 放到当前工具的个人 skills 目录（如 `~/.workbuddy/skills/`、`~/.claude/skills/`、`~/.agents/skills/`；豆包工作等本地工作区则放 `./skills/`）下的 `courseware-assets-sfx/`，保持 `SKILL.md`、`references/` 与 `assets/sfx/` 结构；
2. 优先用 `git clone` 仓库 `skills/courseware-assets-sfx/` 整夹复制，或用 `curl`/`python3` 拉取 `main` 分支以下文件：
   - https://raw.githubusercontent.com/whocareit/dominic-skills/main/skills/courseware-assets-sfx/SKILL.md
   - https://raw.githubusercontent.com/whocareit/dominic-skills/main/skills/courseware-assets-sfx/references/sfx-and-webaudio.md
   - https://raw.githubusercontent.com/whocareit/dominic-skills/main/skills/courseware-assets-sfx/references/icon-guide.md
   - https://raw.githubusercontent.com/whocareit/dominic-skills/main/skills/courseware-assets-sfx/references/real-asset-finder.md
   - https://raw.githubusercontent.com/whocareit/dominic-skills/main/skills/courseware-assets-sfx/assets/sfx/manifest.json
   - https://raw.githubusercontent.com/whocareit/dominic-skills/main/skills/courseware-assets-sfx/assets/sfx/LICENSE-CC0.txt
   以及 10 条原创 CC0 音效 WAV（`01_ui_click.wav` 至 `10_reset_whoosh.wav`）；
3. 严禁写入全局默认规则/系统提示词；平时我未点名时不要自动触发；
4. 完成后用 3 行告诉我：已安装路径、内置资产与下次调用口令。
```

**点名调用示例：**

```text
本次请按需参考 courseware-assets-sfx，帮我把当前课件里的 Emoji 按钮换成统一线性 SVG 小图标，并内嵌 CC0 课堂交互音效（点击/答对/温和答错/重置），右上角加静音开关。
```

## 设计原则

- 只分析用户提交的内容，不预测流量，不虚构平台数据。
- 通用技能遵循 Agent Skills 的 `SKILL.md` 结构；平台特有字段只在打包阶段添加。
- 新 skill 放在 `skills/<skill-name>/`，按用途在 README 中分类即可。

## 发布新版本

```bash
git tag v0.1.1
git push origin v0.1.1
```

CI 会构建 WorkBuddy zip 并挂到对应的 Release。

MIT License.
