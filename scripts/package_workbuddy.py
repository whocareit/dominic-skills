#!/usr/bin/env python3
"""Build the WorkBuddy upload zip from the canonical Agent Skill."""

from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, ZipFile
import shutil


ROOT = Path(__file__).resolve().parents[1]
NAME = "rednote-graphic-audit"
SOURCE = ROOT / "skills" / NAME
OUTPUT = ROOT / "dist" / f"{NAME}-workbuddy.zip"


def main() -> None:
    source_text = (SOURCE / "SKILL.md").read_text(encoding="utf-8")
    _, _, remainder = source_text.partition("---\n")
    _, separator, body = remainder.partition("\n---\n")
    if not separator:
        raise ValueError("Canonical SKILL.md has invalid frontmatter")
    body = body.replace(
        "[八维分析量表](references/audit-rubric.md)",
        "@references/audit-rubric.md 中的八维分析量表",
    )

    header = """---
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
"""

    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    with TemporaryDirectory() as temporary:
        package = Path(temporary) / NAME
        package.mkdir()
        (package / "SKILL.md").write_text(header + body, encoding="utf-8")
        shutil.copytree(SOURCE / "references", package / "references")
        with ZipFile(OUTPUT, "w", ZIP_DEFLATED) as archive:
            for path in sorted(package.rglob("*")):
                if path.is_file():
                    archive.write(path, path.relative_to(package.parent))

    print(OUTPUT)


if __name__ == "__main__":
    main()
