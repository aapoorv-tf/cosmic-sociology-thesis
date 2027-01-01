"""
Automated Structural & GitHub-Safe Mathematical Formatting Audit for THESIS.md
"""
from __future__ import annotations

import pathlib
import re

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
THESIS_PATH = REPO_ROOT / "THESIS.md"


def main() -> None:
    txt = THESIS_PATH.read_text(encoding="utf-8")

    # 1. Count fenced ```math display blocks and list-indented $`\displaystyle ...`$ equations
    math_fences = re.findall(r"```math\s*(.*?)```", txt, flags=re.S)
    disp_inline = re.findall(r"\$`\\displaystyle .*?`\$", txt)

    # 2. Verify all inline math uses GitHub-safe $`...`$ and zero unbalanced/bare $ remain
    clean = re.sub(r"```.*?```", "", txt, flags=re.S)
    inline_gh = re.findall(r"\$`[^`]+`\$", clean)
    no_gh_math = re.sub(r"\$`[^`]+`\$", "", clean)
    for idx, line in enumerate(no_gh_math.splitlines(), 1):
        l2 = line.replace(r"\$", "")
        l2 = re.sub(r"`[^`]*`", "", l2)
        if "$" in l2:
            raise AssertionError(f"Unprotected or unbalanced $ on line {idx}: {line}")

    # 3. Verify all relative markdown file links resolve inside the repository
    rel_links = re.findall(r"(?<!!)\[[^\]]+\]\(([^)#\s]+)(?:#[^)\s]*)?\)", txt)
    checked_links = 0
    for lnk in rel_links:
        if lnk.startswith(("http://", "https://", "mailto:")):
            continue
        p = REPO_ROOT / lnk
        assert p.exists(), f"Broken relative link in THESIS.md: {lnk}"
        checked_links += 1
    assert checked_links >= 6, f"Expected >=6 repo file links, found {checked_links}"

    # 4. Verify all 6 embedded images exist inside figures/
    imgs = re.findall(r"!\[[^\]]*\]\(([^)]+)\)", txt)
    assert len(imgs) == 6, f"Expected 6 embedded images, found {len(imgs)}"
    for im in imgs:
        p = REPO_ROOT / im
        assert p.exists(), f"Missing embedded image: {im}"

    # 5. Verify Mermaid block has no HTML tags
    mermaid_blocks = re.findall(r"```mermaid\s*(.*?)```", txt, flags=re.S)
    assert len(mermaid_blocks) == 1
    assert "<br" not in mermaid_blocks[0] and "<div" not in mermaid_blocks[0]

    # 6. Verify no stale typos or inconsistent counts
    assert "Cardashev" not in txt, "Typo 'Cardashev' found"
    assert "six distinct equilibrium regimes" not in txt, "Stale regime count 'six' found"

    print(
        f"AUDIT PASSED: {len(txt.splitlines())} lines, {len(txt.split())} words, "
        f"{len(math_fences)} math fences + {len(disp_inline)} list display eqs, "
        f"{len(inline_gh)} GitHub-safe inline eqs, {checked_links} verified relative links, "
        f"{len(imgs)} verified figures!"
    )


if __name__ == "__main__":
    main()
