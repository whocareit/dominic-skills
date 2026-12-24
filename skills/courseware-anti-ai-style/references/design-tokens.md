# 全学科参考色板与媒介锚点（按需选用，可自由微调）

> **使用原则**：以下 3 套方案只是帮助你快速摆脱“紫蓝后台模板”的**灵感起点，不是死板制服**。实际制作时，请根据具体课题气质（如盛唐豪放、深海探秘、童趣绘本、工业机械）自由调整色值、排版与留白，不要把所有课件都做成一模一样的米白卡片。

---

## 一、物理媒介锚点（替代“高级/炫酷/科技感”等虚词）

| 学科 / 课题气质 | 可参考的现实实体锚点 | 推荐起点主题 |
| :--- | :--- | :--- |
| **语文古诗 / 散文 / 历史 / 美术** | 博物馆实体展板、宣纸装帧画册、宋画留白与极简题签 | `Theme A · 人文宣纸画廊风` |
| **数学 / 物理 / 化学 / 信息技术** | 瑞士平面设计海报、极简实体实验室仪器面板、清晰刻度表盘 | `Theme B · 实验室纯净冷白风` |
| **生物 / 地理 / 科学探究** | 自然博物馆植物图鉴、博物学手账折页、克制矿彩画谱 | `Theme C · 自然博物馆柔绿风` |

> 若课题有更鲜明的场景气质（例如夜间星空天文观测、复古航海地图、剧场舞台光影），完全可以改锚到对应现实媒介，只要避免廉价霓虹发光和后台仪表盘拼贴即可。

---

## 二、3 套全学科 `:root` 参考变量（70% 主底 / 20% 墨字 / 10% 强调色）

建议将选定或自定义的配色集中在 `<style>` 顶部 `:root` 中，方便日后 1 句话全站换肤。

### Theme A · 人文宣纸画廊风（参考起点）
```css
:root {
  --bg: #F6F3EB;                   /* 温润宣纸米白底（70%） */
  --surface: #FDFBF6;              /* 轻柔浮层底（避免厚重阴影） */
  --ink: #1C1917;                  /* 浓墨主字（20%） */
  --ink-soft: #57534E;             /* 淡墨辅助文字 */
  --line: rgba(28, 25, 23, 0.14);  /* 1px 极细分割线 */
  --accent: #B83B2A;               /* 朱砂印章强调色（10%） */
  --accent-soft: rgba(184, 59, 42, 0.08);
  --font-display: "Songti SC", "STSong", "Noto Serif SC", "Source Han Serif SC", Georgia, serif;
  --font-body: "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif;
  --num-variant: normal;
}
```

### Theme B · 实验室纯净冷白风（参考起点）
```css
:root {
  --bg: #F4F7FA;                   /* 极简冷白底（70%） */
  --surface: #FFFFFF;              /* 仪器净白面 */
  --ink: #0F172A;                  /* 墨黑蓝主字（20%） */
  --ink-soft: #475569;             /* 理性灰辅标 */
  --line: rgba(15, 23, 42, 0.12);
  --accent: #1D4ED8;               /* 精准钴蓝强调色（10%） */
  --accent-soft: rgba(29, 78, 216, 0.08);
  --font-display: "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif;
  --font-body: "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif;
  --num-variant: tabular-nums;
}
```

### Theme C · 自然博物馆柔绿风（参考起点）
```css
:root {
  --bg: #F3F5F0;                   /* 象牙柔绿展板底（70%） */
  --surface: #FAFBF8;              /* 博物纸浅面 */
  --ink: #1A2E22;                  /* 松石墨绿主字（20%） */
  --ink-soft: #4A6355;             /* 苍苔辅助文字 */
  --line: rgba(26, 46, 34, 0.14);
  --accent: #2E6F40;               /* 石绿主强调色（10%） */
  --accent-gold: #B89B5E;          /* 克制泥金次级点缀（仅细线/角标） */
  --accent-soft: rgba(46, 111, 64, 0.09);
  --font-display: "Songti SC", "STSong", "Noto Serif SC", serif;
  --font-body: "PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif;
  --num-variant: tabular-nums;
}
```

---

## 三、微质感与克制动效参考

1. **轻量纸纹 / 肌理层（可选）**：浅色系页面可在背景上叠一层极淡 SVG `feTurbulence` 细噪点肌理（`opacity: 0.03–0.045; pointer-events: none;`），缓解网页“死白塑料感”。
2. **只留 1–2 个服务教学的主动效**：
   - 画卷/赏析类：柔和的 Canvas 水流、云雾、光尘微动 + 缓慢聚焦推镜（如 `cubic-bezier(0.22, 1, 0.36, 1)`、`0.8s–1.2s`）；
   - 探究实验类：真实规则驱动的状态变化与平滑数值过渡。
3. **避免廉价装饰噪音**：减少无意义的按钮常驻抖动闪烁、背景乱飘气泡、以及所有模块统一 `hover` 弹起。
4. **兼顾教室一体机性能**：若包含粒子或 Canvas 动效，建议顺手提供一个简洁的「动效 开/关」按钮。
