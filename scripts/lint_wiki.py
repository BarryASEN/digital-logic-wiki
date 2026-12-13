#!/usr/bin/env python3
"""《数字逻辑知识库》全站质量体检脚本：检测断链、孤儿页、Frontmatter 规范、重复 ID 与 Anki 闪卡完整性。"""

import csv
import re
import sys
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent
WIKI_DIR = ROOT / "wiki"
INDEX_PATH = WIKI_DIR / "index.md"
ANKI_CSV = ROOT / "outputs" / "anki" / "digital-logic-ch01-ch05.csv"

REQUIRED_FM_KEYS = ("id", "title", "type", "chapter", "updated")
LINK_RE = re.compile(r"(?<!\!)\[[^\]]+\]\(([^)]+)\)")


def strip_code_blocks(text: str) -> str:
    return re.sub(r"```.*?```", "", text, flags=re.S)


def check_links(md_files):
    broken = []
    total_links = 0
    for md in md_files:
        text = strip_code_blocks(md.read_text(encoding="utf-8"))
        for m in LINK_RE.finditer(text):
            raw_target = m.group(1).strip()
            if raw_target.startswith(("http://", "https://", "mailto:", "#")):
                continue
            target_no_anchor = raw_target.split("#", 1)[0]
            if not target_no_anchor:
                continue
            total_links += 1
            resolved = (md.parent / unquote(target_no_anchor)).resolve()
            if not resolved.exists():
                broken.append((md.relative_to(ROOT).as_posix(), raw_target))
    return total_links, broken


def check_frontmatter_and_orphans():
    index_text = INDEX_PATH.read_text(encoding="utf-8")
    index_targets = set()
    for m in LINK_RE.finditer(index_text):
        t = m.group(1).strip().split("#", 1)[0]
        if not t.startswith(("http://", "https://", "#")) and t:
            index_targets.add((INDEX_PATH.parent / unquote(t)).resolve())

    wiki_pages = []
    fm_errors = []
    orphans = []
    seen_ids = {}
    dup_ids = []

    for path in sorted(WIKI_DIR.rglob("*.md")):
        if "_templates" in path.parts or path.name in ("index.md", "log.md"):
            continue
        wiki_pages.append(path)
        text = path.read_text(encoding="utf-8")
        m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n", text, re.S)
        if not m:
            fm_errors.append((path.relative_to(ROOT).as_posix(), "缺少 YAML Frontmatter"))
        else:
            fm_body = m.group(1)
            kv = {}
            for line in fm_body.splitlines():
                km = re.match(r"^([a-zA-Z0-9_]+):\s*(.*)$", line)
                if km:
                    kv[km.group(1)] = km.group(2).strip()
            for req in REQUIRED_FM_KEYS:
                if not kv.get(req):
                    fm_errors.append((path.relative_to(ROOT).as_posix(), f"缺少必填字段 {req}"))
            doc_id = kv.get("id")
            if doc_id:
                if doc_id in seen_ids:
                    dup_ids.append((doc_id, seen_ids[doc_id], path.relative_to(ROOT).as_posix()))
                else:
                    seen_ids[doc_id] = path.relative_to(ROOT).as_posix()

        if path.resolve() not in index_targets:
            orphans.append(path.relative_to(ROOT).as_posix())

    return wiki_pages, fm_errors, dup_ids, orphans


def check_anki():
    if not ANKI_CSV.exists():
        return 0, ["缺少 outputs/anki/digital-logic-ch01-ch05.csv"]
    errors = []
    count = 0
    with ANKI_CSV.open("r", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for idx, row in enumerate(reader, start=2):
            if not row.get("Front", "").strip() or not row.get("Back", "").strip():
                errors.append(f"第 {idx} 行 Front/Back 为空")
            else:
                count += 1
    return count, errors


def main():
    print("=== 数字逻辑知识库 · 全站质量体检（Lint & Audit）===\n")

    md_files = []
    for p in sorted(ROOT.rglob("*.md")):
        if "_templates" in p.parts or "raw/scripts" in p.as_posix():
            continue
        md_files.append(p)

    total_links, broken = check_links(md_files)
    wiki_pages, fm_errors, dup_ids, orphans = check_frontmatter_and_orphans()
    anki_count, anki_errors = check_anki()

    print(f"扫描 Markdown 文档：{len(md_files)} 份")
    print(f"正文知识库词条数  ：{len(wiki_pages)} 篇")
    print(f"检查相对路径链接  ：{total_links} 条")
    print(f"Anki 闪卡数量     ：{anki_count} 张\n")

    failed = False
    if broken:
        failed = True
        print(f"[FAIL] 发现 {len(broken)} 处断链：")
        for src, tgt in broken:
            print(f"  - {src} -> {tgt}")
    else:
        print("[PASS] 全站 0 断链")

    if fm_errors:
        failed = True
        print(f"[FAIL] 发现 {len(fm_errors)} 处 Frontmatter 规范问题：")
        for src, msg in fm_errors:
            print(f"  - {src}: {msg}")
    else:
        print("[PASS] 全部词条 Frontmatter 100% 合规")

    if dup_ids:
        failed = True
        print(f"[FAIL] 发现重复词条 ID：{dup_ids}")
    else:
        print("[PASS] 全站词条 ID 唯一无冲突")

    if orphans:
        failed = True
        print(f"[FAIL] 发现 {len(orphans)} 个孤儿页（未被 wiki/index.md 引用）：")
        for o in orphans:
            print(f"  - {o}")
    else:
        print("[PASS] 全站 0 孤儿页（100% 纳入 wiki/index.md 全局台账）")

    if anki_errors or anki_count < 100:
        failed = True
        print(f"[FAIL] Anki CSV 校验异常：count={anki_count}, errors={anki_errors}")
    else:
        print(f"[PASS] Anki 闪卡 CSV 校验通过（{anki_count} 张）")

    if failed:
        sys.exit(1)
    print("\n✅ 全站质量体检 100% 通过！")


if __name__ == "__main__":
    main()
