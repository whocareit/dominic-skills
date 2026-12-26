# 课件小图标统一方法论（告别花哨 Emoji & 告别反复逛图标站）

> 一套公开课级课件里，小图标哪怕只有 20px 大，只要混用 3 种画风或堆满系统 Emoji，瞬间就会显得像“AI 拼凑草稿”。按下面 4 条规则让 AI 直接内联输出 SVG，**零外链、永不模糊、风格高度统一、零版权隐患**。

---

## 一、4 条黄金视觉规范

1. **统一画布网格**：全部功能图标统一 `viewBox="0 0 24 24"`，视觉主体落在 `2–22` 安全区内（留出 2px 呼吸边），禁止有的图标贴边、有的缩成小点。
2. **统一线条语言**：同页面功能按钮全用**线性图标**，`fill="none"`、`stroke="currentColor"`、`stroke-width="1.8"`、`stroke-linecap="round"`、`stroke-linejoin="round"`。用 `currentColor` 可以自动跟随按钮文字变色，暗亮态零割裂。
3. **主色克制对齐**：图标颜色只从课件 `:root` 主色里取（如炭黑 `#18181B`、陶土棕 `#C2591A`、松石绿 `#2E6F40`），绝不给每个按钮涂一道彩虹色。
4. **严禁滥用系统 Emoji**：功能操作区（重置、静音、提示、展开、对错、上/下一步）绝不用系统 Emoji，因为 Windows / Mac / 希沃白板渲染出来的 Emoji 画风差异极大且显廉价。

---

## 二、20 个课堂高频极简 SVG 代码模板（AI 直接取用）

全部已遵循 `24×24 / stroke="currentColor" / stroke-width="1.8"`，尺寸建议 `width="20" height="20"` 或大屏 `24×24`：

```html
<!-- 1. compass 指南针/起点 -->
<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9.5"/><polygon points="15.8,8.2 13.4,13.4 8.2,15.8 10.6,10.6"/></svg>

<!-- 2. reset 一键重置 -->
<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M3.5 12a8.5 8.5 0 1 0 2.6-6.1L3.5 8.5"/><polyline points="3.5,3.5 3.5,8.5 8.5,8.5"/></svg>

<!-- 3. play 播放 -->
<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polygon points="7,5 19,12 7,19"/></svg>

<!-- 4. pause 暂停 -->
<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="6.5" y="5" width="3.8" height="14" rx="1"/><rect x="13.7" y="5" width="3.8" height="14" rx="1"/></svg>

<!-- 5. volume-on 开启音效 -->
<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polygon points="4,9 8.5,9 13.5,5 13.5,19 8.5,15 4,15"/><path d="M16.8 8.8a4.5 4.5 0 0 1 0 6.4"/><path d="M19.3 6.3a8 8 0 0 1 0 11.4"/></svg>

<!-- 6. volume-off 静音 -->
<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polygon points="4,9 8.5,9 13.5,5 13.5,19 8.5,15 4,15"/><line x1="17" y1="9.5" x2="21.5" y2="14.5"/><line x1="21.5" y1="9.5" x2="17" y2="14.5"/></svg>

<!-- 7. eye 揭晓/显示 -->
<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M2.5 12S6 6 12 6s9.5 6 9.5 6-3.5 6-9.5 6-9.5-6-9.5-6z"/><circle cx="12" cy="12" r="2.8"/></svg>

<!-- 8. eye-off 隐藏 -->
<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M9.9 5.3A9.8 9.8 0 0 1 12 5c6 0 9.5 7 9.5 7a16 16 0 0 1-3 3.9"/><path d="M6.4 7.7A16 16 0 0 0 2.5 12S6 18 12 18c1.5 0 2.9-.3 4.1-.8"/><line x1="3.5" y1="3.5" x2="20.5" y2="20.5"/></svg>

<!-- 9. lightbulb 启发提示 -->
<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M9 18h6"/><path d="M10 21h4"/><path d="M12 3a6.5 6.5 0 0 0-3.8 11.8c.7.5 1.3 1.4 1.3 2.2h5c0-.8.6-1.7 1.3-2.2A6.5 6.5 0 0 0 12 3z"/></svg>

<!-- 10. check 正确 -->
<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><polyline points="5,12.5 10,17.5 19,7"/></svg>

<!-- 11. close 错误/关闭 -->
<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><line x1="6" y1="6" x2="18" y2="18"/><line x1="18" y1="6" x2="6" y2="18"/></svg>

<!-- 12. arrow-left 上一步 -->
<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><line x1="19" y1="12" x2="5" y2="12"/><polyline points="11,6 5,12 11,18"/></svg>

<!-- 13. arrow-right 下一步 -->
<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><line x1="5" y1="12" x2="19" y2="12"/><polyline points="13,6 19,12 13,18"/></svg>

<!-- 14. zoom 放大镜/看原图 -->
<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="11" cy="11" r="6.8"/><line x1="16" y1="16" x2="20.5" y2="20.5"/><line x1="11" y1="8.2" x2="11" y2="13.8"/><line x1="8.2" y1="11" x2="13.8" y2="11"/></svg>

<!-- 15. book 教材依据 -->
<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M4 5.5A2.5 2.5 0 0 1 6.5 3H20v16H6.5A2.5 2.5 0 0 0 4 21.5z"/><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/></svg>

<!-- 16. image 图片/文物 -->
<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="3.5" y="4.5" width="17" height="15" rx="2"/><circle cx="9" cy="9.5" r="1.5"/><polyline points="20.5,16 15.5,11 7.5,19.5"/></svg>

<!-- 17. timer 倒计时 -->
<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="13" r="8"/><line x1="12" y1="13" x2="12" y2="9"/><line x1="12" y1="13" x2="15" y2="14.5"/><line x1="9.5" y1="2.5" x2="14.5" y2="2.5"/></svg>

<!-- 18. layers 分层/剖切 -->
<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><polygon points="12,3.5 21,8.5 12,13.5 3,8.5"/><polyline points="3,13 12,18 21,13"/><polyline points="3,17 12,21.5 21,17"/></svg>

<!-- 19. spark 重点/亮点 -->
<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l1.9 5.9L20 11l-6.1 2.1L12 19l-1.9-5.9L4 11l6.1-2.1z"/></svg>

<!-- 20. lock 锁定 -->
<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="10.5" width="14" height="10" rx="2"/><path d="M8.5 10.5V7.5a3.5 3.5 0 0 1 7 0v3"/></svg>
```

## 三、复杂具象小图标怎么办？

遇到特别复杂的学科专用图标（如显微镜、圆规、古青铜器剪影）且手写 SVG 容易变形时：
- **统一走「开源矢量库 + 单色提取」路线**：如 Lucide Icons（MIT）、阿里 Iconfont（挑选**同一个作者/同一套系**的线性 SVG，改色为 `#18181B` 或主色，下载后放 `03_参考样式或素材/`）；
- **切记不要跨套混搭**，宁可少放 1 个装饰图标，也不要破坏全屏一致性。
