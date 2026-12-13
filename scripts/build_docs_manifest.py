#!/usr/bin/env python3
"""扫描 wiki/ 与 outputs/ 生成 docs/wiki_manifest.json 与 docs/wiki_data.js（支持在线 GitHub Pages 与本地离线双击运行）。"""

import argparse
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WIKI_DIR = ROOT / "wiki"
DOCS_DIR = ROOT / "docs"
ANKI_CSV = ROOT / "outputs" / "anki" / "digital-logic-ch01-ch05.csv"

CATEGORY_META = {
    "chapters": ("章节主干", 1),
    "concepts": ("核心概念", 2),
    "components": ("器件与特殊门", 3),
    "algorithms": ("手算与化简算法", 4),
    "comparisons": ("高频对比辨析", 5),
    "problem_patterns": ("压轴大题模板", 6),
    "quizzes": ("分章与综合自测卷", 7),
    "exam_prep": ("备考总表（公式/押题/错题）", 8),
    "sources": ("原始资料溯源", 9),
    "outputs": ("考前冲刺成品", 10),
}


def parse_frontmatter(text: str):
    meta = {}
    body = text
    m = re.match(r"^---\r?\n(.*?)\r?\n---\r?\n?", text, re.S)
    if m:
        raw_fm = m.group(1)
        body = text[m.end():]
        for line in raw_fm.splitlines():
            kv = re.match(r"^([a-zA-Z0-9_]+):\s*(.*)$", line)
            if kv:
                key, val = kv.group(1), kv.group(2).strip()
                if val.startswith('"') and val.endswith('"'):
                    val = val[1:-1]
                elif val.startswith("[") and val.endswith("]"):
                    val = [x.strip().strip('"').strip("'") for x in val[1:-1].split(",") if x.strip()]
                meta[key] = val
    return meta, body


def extract_title(meta: dict, body: str, fallback: str) -> str:
    if meta.get("title"):
        return str(meta["title"])
    for line in body.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def classify_path(rel_posix: str) -> str:
    parts = rel_posix.split("/")
    if parts[0] == "outputs":
        return "outputs"
    if len(parts) >= 3 and parts[1] == "exam_prep" and parts[2] in ("problem_patterns", "quizzes"):
        return parts[2]
    if len(parts) >= 2 and parts[1] in CATEGORY_META:
        return parts[1]
    return "exam_prep"


def collect_docs():
    entries = []
    # 收集 wiki/ 下所有正文词条（排除 _templates、index、log）
    for path in sorted(WIKI_DIR.rglob("*.md")):
        rel = path.relative_to(ROOT).as_posix()
        if "/_templates/" in f"/{rel}" or path.name in ("index.md", "log.md"):
            continue
        text = path.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(text)
        cat = classify_path(rel)
        cat_label, cat_order = CATEGORY_META.get(cat, ("其他", 99))
        tags = meta.get("tags", [])
        if not isinstance(tags, list):
            tags = []
        entries.append({
            "id": meta.get("id", path.stem),
            "title": extract_title(meta, body, path.stem),
            "path": rel,
            "category": cat,
            "categoryLabel": cat_label,
            "categoryOrder": cat_order,
            "chapter": meta.get("chapter", "all"),
            "examWeight": meta.get("exam_weight", "medium"),
            "tags": tags,
            "content": body.strip(),
        })

    # 同时收集 outputs/ 下的 Markdown 成品（速记卡、思维导图、团队台账）
    for path in sorted((ROOT / "outputs").rglob("*.md")):
        if path.name == "README.md":
            continue
        rel = path.relative_to(ROOT).as_posix()
        text = path.read_text(encoding="utf-8")
        meta, body = parse_frontmatter(text)
        cat_label, cat_order = CATEGORY_META["outputs"]
        entries.append({
            "id": f"output-{path.stem}",
            "title": extract_title(meta, body, path.stem),
            "path": rel,
            "category": "outputs",
            "categoryLabel": cat_label,
            "categoryOrder": cat_order,
            "chapter": "all",
            "examWeight": "must-know",
            "tags": ["考前冲刺", "导出成品"],
            "content": body.strip(),
        })

    entries.sort(key=lambda x: (x["categoryOrder"], x["chapter"], x["path"]))

    flashcards = []
    if ANKI_CSV.exists():
        with ANKI_CSV.open("r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                if row.get("Front") and row.get("Back"):
                    flashcards.append({
                        "front": row["Front"].strip(),
                        "back": row["Back"].strip(),
                        "tags": row.get("Tags", "").strip().split(),
                    })

    return {
        "course": "数字逻辑电路与系统设计（第 3 版）",
        "team": [
            {"name": "张增焱", "role": "第 1、3 章主责 + 第 4 章组合架构与视频主剪 / 第 2、5 章交叉复核", "video": "Ch1(09:21) + Ch3(05:54) + Ch4 协同"},
            {"name": "宋承阳", "role": "第 2、5 章主责 + 第 4 章器件算术与题库校核 / 第 1、3 章交叉复核", "video": "Ch2(10:33) + Ch5(07:40) + Ch4(07:51)"},
        ],
        "stats": {
            "wikiArticles": sum(1 for e in entries if e["category"] != "outputs"),
            "outputGuides": sum(1 for e in entries if e["category"] == "outputs"),
            "flashcards": len(flashcards),
            "videos": 5,
            "totalVideoDuration": "41:19",
        },
        "articles": entries,
        "flashcards": flashcards,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="仅检查 manifest 是否与当前 wiki 同步")
    args = parser.parse_args()

    payload = collect_docs()
    json_text = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
    js_text = "// Auto-generated by scripts/build_docs_manifest.py — DO NOT EDIT MANUALLY\nwindow.DIGITAL_LOGIC_WIKI = " + json.dumps(payload, ensure_ascii=False) + ";\n"

    json_path = DOCS_DIR / "wiki_manifest.json"
    js_path = DOCS_DIR / "wiki_data.js"

    if args.check:
        if not json_path.exists() or not js_path.exists():
            print("[FAIL] docs/wiki_manifest.json 或 docs/wiki_data.js 不存在，请运行 python scripts/build_docs_manifest.py", file=sys.stderr)
            sys.exit(1)
        if json_path.read_text(encoding="utf-8") != json_text or js_path.read_text(encoding="utf-8") != js_text:
            print("[FAIL] docs manifest 已过期，请重新运行 python scripts/build_docs_manifest.py", file=sys.stderr)
            sys.exit(1)
        print(f"[PASS] docs manifest 同步一致（{payload['stats']['wikiArticles']} 篇词条 + {payload['stats']['flashcards']} 张闪卡）")
        return

    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    json_path.write_text(json_text, encoding="utf-8")
    js_path.write_text(js_text, encoding="utf-8")
    print(f"[OK] 已生成 {json_path.relative_to(ROOT)} 与 {js_path.relative_to(ROOT)}："
          f"{payload['stats']['wikiArticles']} 篇正文词条 + {payload['stats']['outputGuides']} 份冲刺指南 + {payload['stats']['flashcards']} 张 Anki 闪卡")


if __name__ == "__main__":
    main()
