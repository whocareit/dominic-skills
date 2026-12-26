---
name: courseware-assets-sfx
description: EXPLICIT ON-DEMAND REFERENCE ONLY — DO NOT auto-invoke on general HTML, courseware, or coding tasks. Only load when the user explicitly names courseware-assets-sfx or explicitly asks to use the "课件素材与无版权音效技能" / "自动补齐小图标音效与找真实图源". 仅按需显式调用的参考技能，切勿默认自动触发或覆盖用户原有习惯。
license: MIT
metadata:
  author: Dominic
  version: "0.1.0"
  invocation_policy: explicit-on-demand-only
---

# Courseware Assets & CC0 SFX（课件无版权音效、图标与真实图源按需参考）

## 调用边界（按需参考，绝不默认触发）

- **本技能只作为「点名才用的素材工具包」**：仅当用户明确点名 `courseware-assets-sfx`，或明确要求「使用课件无版权音效 / 统一小图标规范 / 协助查找真实文物与老照片图源」时才启用。
- **绝不默认介入常规任务**：普通写网页、做课件、改代码时，若用户未主动点名，不要自动套用本技能，也不要把本技能写入全局默认系统指令。
- **版权安全底线**：本技能内置 `assets/sfx/` 的 10 条课堂交互音效均为**纯数学程序合成的 CC0-1.0 无版权原创音频**，不含任何外部录音或受版权保护素材，可放心离线内嵌与分享。

## 核心分工（极简二分法 · 帮老师把繁琐找素材砍掉 80%）

1. **交给 AI 自动搞定的 3 类素材（不用老师满世界逛站注册）**：
   - **课堂交互音效（10 条 CC0 原创 WAV + Web Audio 零依赖配方）** → 见 [音效对照表与 Web Audio 配方](references/sfx-and-webaudio.md)
   - **统一风格矢量小图标（方法论 + 20 个高频 SVG 代码模板）** → 见 [课件小图标统一方法论](references/icon-guide.md)
   - **真实文物 / 实景老照片开放图源检索指引（AI 帮你找准权威链接，防幻觉防爬虫瞎编）** → 见 [真实文物与老照片寻源指南](references/real-asset-finder.md)
2. **由老师用主力图像/视频模型平台直接生成的高颜值视觉素材**：
   - 高颜值留白底图、统一画风纯白/透明底教具元件、3–5 秒微动态情境视频（如即梦 Seedream / Seedance、豆包高阶、可灵、Liblib）；
   - 生成后放入本地 `03_参考样式或素材/` 文件夹，代码 AI 负责**本地体检压小、相对路径或小图 base64 内嵌挂接**，严禁写死在线外链 URL！

## 按需工作流程

启用本技能后，按用户需求执行对应步骤：

1. **加课堂交互音效**：
   - 优先使用 `assets/sfx/*.wav`（Python/Node 脚本读取并转 `data:audio/wav;base64,...` 内嵌进单文件 `.html`，彻底断网秒响，**必须配右上角静音开关与用户点击后播放防浏览器拦截**）；
   - 若用户要求极限零体积单文件，改用 [音效对照表与 Web Audio 配方](references/sfx-and-webaudio.md) 中的 Web Audio API 实时合成函数。
2. **加界面小图标**：
   - 按 [课件小图标统一方法论](references/icon-guide.md) 直接内联输出同粗细（`stroke-width="1.8"`）、同尺寸（`24×24 viewBox`）、同主色板的干净 SVG 图标，**严禁混用花哨系统 Emoji 替代功能按钮图标**。
3. **找真实文物 / 实景老照片（教材原页通常老师自有）**：
   - 严格按 [真实文物与老照片寻源指南](references/real-asset-finder.md) 联网搜索权威博物馆数字库或 CC0/公有领域开放图源，只返回**真实核验可访问的页面链接 + 建议搜索词 + 出处标注文字**；遇到登录墙或防爬虫站点如实告知用户右键保存，**绝不编造图片 URL 或假装已下载**。
4. **挂接外部生图/生视频素材（本地防裂图红线）**：
   - 扫描项目内 `03_参考样式或素材/` 文件夹，提醒超过 `300KB` 的图片或过长视频；
   - 只引用本地相对路径或 base64 内嵌，视频加 `muted loop playsinline` 与 `poster` 封面，保证教室断网也能双击秒开。
