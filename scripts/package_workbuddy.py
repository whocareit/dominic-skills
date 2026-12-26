#!/usr/bin/env python3
"""Build WorkBuddy upload zips from the canonical Agent Skills."""

from dataclasses import dataclass
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile
import shutil


ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"


@dataclass(frozen=True)
class SkillSpec:
    name: str
    header: str
    replacements: tuple[tuple[str, str], ...]


SKILLS: tuple[SkillSpec, ...] = (
    SkillSpec(
        name="rednote-graphic-audit",
        header="""---
name: rednote-graphic-audit
display_name: 小红书图文笔记发布前自检
display_name_en: Rednote Graphic Audit
description: 基于标题、正文、标签和有序配图，完成小红书图文笔记发布前自检与逐图改进建议。
description_zh: 基于标题、正文、标签和有序配图，完成小红书图文笔记发布前自检与逐图改进建议。
description_en: Audit a Xiaohongshu/RED graphic note before publication and provide evidence-based image-by-image revisions.
category: writing
version: 0.2.0
author: Dominic
---
""",
        replacements=(
            (
                "[八维分析量表](references/audit-rubric.md)",
                "@references/audit-rubric.md 中的八维分析量表",
            ),
        ),
    ),
    SkillSpec(
        name="courseware-anti-ai-style",
        header="""---
name: courseware-anti-ai-style
display_name: 公开课课件去 AI 味参考（按需调用）
display_name_en: Courseware Anti-AI Style (On-Demand)
description: 仅在用户明确点名调用时作为参考生效，切勿默认自动触发。为公开课互动课件提供去 AI 味防坑思路、全学科参考色板与希沃大屏指标，保留创作自由，不套死板模板。
description_zh: 仅在用户明确点名调用时作为参考生效，切勿默认自动触发。为公开课互动课件提供去 AI 味防坑思路、全学科参考色板与希沃大屏指标，保留创作自由，不套死板模板。
description_en: Explicit on-demand reference ONLY — DO NOT auto-invoke. Optional anti-AI-slop design guardrails, subject palettes, and classroom large-screen tips for interactive courseware.
category: design
version: 0.1.0
author: Dominic
---
""",
        replacements=(
            (
                "[反 AI 味自检与大屏参考](references/anti-slop-checklist.md)",
                "@references/anti-slop-checklist.md 中的反 AI 味自检与大屏参考",
            ),
            (
                "[全学科参考色板与媒介锚点](references/design-tokens.md)",
                "@references/design-tokens.md 中的全学科参考色板与媒介锚点",
            ),
        ),
    ),
    SkillSpec(
        name="courseware-assets-sfx",
        header="""---
name: courseware-assets-sfx
display_name: 课件无版权音效与素材参考（按需调用）
display_name_en: Courseware Assets & CC0 SFX (On-Demand)
description: 仅在用户明确点名调用时作为参考生效，切勿默认自动触发。内置 10 条原创合成 CC0 无版权课堂交互音效 WAV、20 个统一线性 SVG 图标模板及真实文物/老照片开放图源检索指引。
description_zh: 仅在用户明确点名调用时作为参考生效，切勿默认自动触发。内置 10 条原创合成 CC0 无版权课堂交互音效 WAV、20 个统一线性 SVG 图标模板及真实文物/老照片开放图源检索指引。
description_en: Explicit on-demand reference ONLY — DO NOT auto-invoke. Includes 10 original CC0 synthesized classroom SFX WAVs, Web Audio recipes, 20 unified SVG icon templates, and real artifact/photo sourcing guidelines.
category: design
version: 0.1.0
author: Dominic
---
""",
        replacements=(
            (
                "[音效对照表与 Web Audio 配方](references/sfx-and-webaudio.md)",
                "@references/sfx-and-webaudio.md 中的音效对照表与 Web Audio 配方",
            ),
            (
                "[课件小图标统一方法论](references/icon-guide.md)",
                "@references/icon-guide.md 中的课件小图标统一方法论",
            ),
            (
                "[真实文物与老照片寻源指南](references/real-asset-finder.md)",
                "@references/real-asset-finder.md 中的真实文物与老照片寻源指南",
            ),
        ),
    ),
)


def build_skill(spec: SkillSpec) -> Path:
    source = ROOT / "skills" / spec.name
    output = DIST / f"{spec.name}-workbuddy.zip"

    source_text = (source / "SKILL.md").read_text(encoding="utf-8")
    _, _, remainder = source_text.partition("---\n")
    _, separator, body = remainder.partition("\n---\n")
    if not separator:
        raise ValueError(f"Canonical SKILL.md for {spec.name} has invalid frontmatter")

    for old, new in spec.replacements:
        body = body.replace(old, new)

    output.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory() as temporary:
        package = Path(temporary) / spec.name
        package.mkdir()
        (package / "SKILL.md").write_text(spec.header + body, encoding="utf-8")
        refs = source / "references"
        if refs.exists():
            shutil.copytree(
                refs,
                package / "references",
                ignore=shutil.ignore_patterns("._*", ".DS_Store"),
            )
        assets = source / "assets"
        if assets.exists():
            shutil.copytree(
                assets,
                package / "assets",
                ignore=shutil.ignore_patterns("._*", ".DS_Store"),
            )
        with ZipFile(output, "w", ZIP_DEFLATED) as archive:
            for path in sorted(package.rglob("*")):
                if path.is_file():
                    archive.write(path, path.relative_to(package.parent))

    return output


def main() -> None:
    for spec in SKILLS:
        print(build_skill(spec))


if __name__ == "__main__":
    main()
