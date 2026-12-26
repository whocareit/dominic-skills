# 原创 CC0 课堂交互音效对照表 & Web Audio 零外链合成配方

> **版权声明**：`assets/sfx/` 内全部 10 条 `.wav` 音频均为纯 Python 数学 DSP 原创合成（`24000 Hz / 16-bit / mono`），采用 **CC0-1.0 公共领域奉献协议**，10 条合计仅 **184.2 KB**，零版权风险，可放心离线内嵌、修改与教学分发。

---

## 一、10 条内置 CC0 课堂音效调用表

| ID | 文件路径 | 听感名称 | 时长 | 体积 | 推荐课堂交互场景 |
| :--- | :--- | :--- | :---: | :---: | :--- |
| `sfx_01_ui_click` | `assets/sfx/01_ui_click.wav` | 温润短点击 | 65 ms | 3.1 KB | 按钮点击、标签切换、拖拽释放 |
| `sfx_02_toggle_snap` | `assets/sfx/02_toggle_snap.wav` | 轻脆拨动开关 | 95 ms | 4.5 KB | 显示/隐藏答案、图层开关切换 |
| `sfx_03_correct_chime` | `assets/sfx/03_correct_chime.wav` | 答对明亮双音 | 500 ms | 23.5 KB | 配对正确、选对答案、正向反馈 |
| `sfx_04_wrong_soft` | `assets/sfx/04_wrong_soft.wav` | 温和错误提示 | 380 ms | 17.9 KB | 答错回弹、温柔提醒重想（不刺耳） |
| `sfx_05_card_flip` | `assets/sfx/05_card_flip.wav` | 纸张翻页微扫 | 260 ms | 12.2 KB | 翻翻卡、展开知识点弹窗、翻屏 |
| `sfx_06_pop_hint` | `assets/sfx/06_pop_hint.wav` | 气泡提示弹出 | 170 ms | 8.0 KB | 启发提示气泡、线索收集、热点展开 |
| `sfx_07_bell_chime` | `assets/sfx/07_bell_chime.wav` | 清透小铜铃 | 950 ms | 44.6 KB | 文物揭晓、丝路驼铃氛围、重点强调 |
| `sfx_08_timer_tick` | `assets/sfx/08_timer_tick.wav` | 柔和木鱼滴答 | 80 ms | 3.8 KB | 课堂倒计时、节拍提示、步骤推进 |
| `sfx_09_level_clear` | `assets/sfx/09_level_clear.wav` | 温暖过关和弦 | 1100 ms | 51.6 KB | 完成全部任务、实验通关、课堂收官 |
| `sfx_10_reset_whoosh` | `assets/sfx/10_reset_whoosh.wav` | 清空重置柔风 | 320 ms | 15.0 KB | 一键重置归零、切换下一题、清屏 |

### 把 `.wav` 安全内嵌进单文件 `.html`（Python 示例）
```python
import base64
raw = open("assets/sfx/03_correct_chime.wav", "rb").read()
data_uri = "data:audio/wav;base64," + base64.b64encode(raw).decode("ascii")
```
**播放铁律**：
- 务必在页面右上角放置明显的 **静音开关**（`isMuted`）；
- 仅在用户点击/拖拽等真实手势事件里触发 `new Audio(dataUri).play().catch(() => {})`，避免浏览器自动播放限制报错。

---

## 二、零文件依赖 · Web Audio API 实时合成 JS 配方（兜底 / 极限小体积）

如果当前环境没有把 `.wav` 打包进来，可直接把下面这段不到 2 KB 的纯原生 JS 放进课件 `<script>` 里，**断网必响、零外部文件**：

```javascript
const ClassroomSFX = (() => {
  let ctx = null;
  let muted = false;
  const ensureCtx = () => {
    if (!ctx) ctx = new (window.AudioContext || window.webkitAudioContext)();
    if (ctx.state === 'suspended') ctx.resume().catch(() => {});
    return ctx;
  };
  const tone = (freq, startOffset, dur, gainPeak = 0.16, type = 'sine', slideTo = null) => {
    if (muted) return;
    const c = ensureCtx();
    const t0 = c.currentTime + startOffset;
    const osc = c.createOscillator();
    const g = c.createGain();
    osc.type = type;
    osc.frequency.setValueAtTime(freq, t0);
    if (slideTo) osc.frequency.exponentialRampToValueAtTime(slideTo, t0 + dur);
    g.gain.setValueAtTime(0.0001, t0);
    g.gain.linearRampToValueAtTime(gainPeak, t0 + 0.008);
    g.gain.exponentialRampToValueAtTime(0.0001, t0 + dur);
    osc.connect(g).connect(c.destination);
    osc.start(t0);
    osc.stop(t0 + dur + 0.02);
  };
  return {
    setMuted: v => { muted = Boolean(v); },
    click: () => tone(560, 0, 0.06, 0.12, 'sine', 880),
    toggle: () => { tone(440, 0, 0.045, 0.09, 'sine', 700); tone(680, 0.03, 0.05, 0.11, 'sine', 980); },
    correct: () => { tone(523.25, 0, 0.22, 0.15, 'triangle'); tone(659.25, 0.10, 0.30, 0.17, 'triangle'); },
    wrong: () => { tone(329.63, 0, 0.14, 0.12, 'sine'); tone(261.63, 0.13, 0.20, 0.13, 'sine'); },
    pop: () => tone(380, 0, 0.12, 0.11, 'sine', 820),
    bell: () => { tone(1046.5, 0, 0.55, 0.13, 'sine'); tone(2093, 0, 0.32, 0.05, 'sine'); },
    tick: () => tone(880, 0, 0.045, 0.08, 'sine'),
    clear: () => [523.25, 659.25, 783.99, 1046.5].forEach((f, i) => tone(f, i * 0.085, 0.38, 0.13, 'triangle')),
  };
})();
```
