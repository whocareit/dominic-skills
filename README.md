# dominic-skills

可复用的 Agent Skills，统一放在 `skills/<skill-name>/`。当前先收录小红书图文笔记发布前自检技能，之后其他领域的 skill 直接并列添加，不再额外套一层 `red-skill`，避免安装路径和分类目录耦合。

## Skills

| Skill | 用途 |
| --- | --- |
| [`rednote-graphic-audit`](skills/rednote-graphic-audit/) | 基于标题、正文、标签和有序配图，生成有依据的文档式发布前分析报告 |

## 安装

### Codex

把 `skills/rednote-graphic-audit` 复制到 `~/.agents/skills/`；也可以让 Codex 的 `$skill-installer` 从 GitHub 中的 skill 目录安装。Codex 通常会自动检测，未出现时再重启。

### Claude Code

个人使用时复制到 `~/.claude/skills/`；项目内共享时复制到项目的 `.claude/skills/`。调用名为 `/rednote-graphic-audit`。

### WorkBuddy

从 [Releases](https://github.com/whocareit/dominic-skills/releases) 下载 `rednote-graphic-audit-workbuddy.zip` 并上传安装。该附件在打 `v*` tag 时由 CI 自动构建并挂载。

本地也可以自己生成：

```bash
python3 scripts/package_workbuddy.py
```

产物写入 `dist/`，该目录不入库。

## 使用示例

```text
请用 rednote-graphic-audit 检查这篇待发布的小红书图文笔记。
标题、正文和标签在 note.md，图片按文件名前的序号发布。
重点看标题与正文是否一致、每张图的作用、图文是否重复；请给我完整的文档式报告、2—3 个标题版本和一版正文整理稿。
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
