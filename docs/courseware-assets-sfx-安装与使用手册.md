# `courseware-assets-sfx` 安装与使用手册

> **定位**：公开课互动课件配套开源工具包，对齐 [`courseware-anti-ai-style`](../skills/courseware-anti-ai-style/) 的按需调用规范——**平时不点名绝不干扰你原来的 AI 习惯**，点名就能让 AI 自动补齐 **10 条原创 CC0 无版权课堂音效、统一风格 SVG 小图标和真实文物/老照片检索指引**。

---

## 一、包里有什么？

```text
skills/courseware-assets-sfx/
├── SKILL.md                           # 核心规范（仅按需显式调用）
├── agents/openai.yaml                 # 平台展示元数据
├── references/
│   ├── sfx-and-webaudio.md            # 10 条 CC0 音效对照表 + 零依赖 Web Audio 配方
│   ├── icon-guide.md                  # 小图标统一方法论 + 20 个高频 SVG 模板
│   └── real-asset-finder.md           # 真实文物与实景老照片寻源指南
└── assets/sfx/
    ├── 01_ui_click.wav … 10_reset_whoosh.wav   # 10 条纯数学合成 CC0 原创 WAV（共 184 KB）
    ├── manifest.json                  # 机器可读索引（时长/体积/适用场景）
    └── LICENSE-CC0.txt                # 无版权公共领域声明
```

---

## 二、3 种安装方式（任选其一）

1. **一句话让 AI 自动装（推荐）**：复制 [README 里的自动安装提示词](../README.md#courseware-assets-sfx显式点名才调用) 发给你的 AI 敲回车即可。
2. **WorkBuddy 离线一键导入**：从 [Releases](https://github.com/whocareit/dominic-skills/releases) 下载 **`courseware-assets-sfx-workbuddy.zip`** 上传安装，或本地运行 `python3 scripts/package_workbuddy.py` 生成。
3. **豆包工作 / 其他本地工作区离线用**：把 `skills/courseware-assets-sfx/` 放进当前备课参考夹，对话时点名让 AI 读取 `SKILL.md`。

---

## 三、最常用的 3 句点名口令

### 1. 给已有课件补齐无版权音效和统一小图标
```text
本次请按需参考 courseware-assets-sfx，帮我把当前课件里的 Emoji 按钮替换成统一粗细的线性 SVG 小图标，并从它内置的 CC0 音效（或 Web Audio 配方）里补上点击、答对、温和答错、重置提示音，右上角加静音开关，全部离线内嵌不要外链。
```

### 2. 让 AI 帮我找真实文物 / 实景老照片来源
```text
本次请按需参考 courseware-assets-sfx 的真实图源指引，帮我为《丝绸之路》搜集 2–3 条可核验的真实唐三彩骆驼/丝路文物或实景图权威来源页链接和搜索关键词，标明建议保存文件名与出处文字（不要编造图片直链）。
```

### 3. 搭配我在即梦/可灵生好的图视频组装课件
```text
本次请按需参考 courseware-assets-sfx，结合我放到 `03_参考样式或素材/` 的高清底图和透明底元件，帮我组装断网可双击秒开的互动课件：小图标直接内联 SVG，交互音效直接内嵌 CC0 音效或 Web Audio，严禁写在线外链 URL。
```
