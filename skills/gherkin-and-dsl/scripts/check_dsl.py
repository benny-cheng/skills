#!/usr/bin/env python3
"""稽核 features/*.feature 與 features/dsl.md：每個步驟要恰好命中 DSL 的一列。

用法：python3 check_dsl.py [專案根]（預設 .）

會失敗（exit 1）的：
  - features/ 沒有 .feature，或沒有 features/dsl.md
  - 步驟沒有命中任何一列（And／But 照它前面的關鍵字算 Given／When／Then）
  - 步驟命中兩列以上
  - 同一節裡兩列句型相同
  - 步驟帶了 Data Table，命中的那一列卻寫「不支援」
只回報、不失敗的：沒有任何步驟用到的列。

句型裡的 {參數}：包在雙引號裡時配一段不含引號的字，否則配任意非空字串。
只讀不寫。
"""
from __future__ import annotations

import re
import sys
from dataclasses import dataclass
from pathlib import Path

KINDS = ("Given", "When", "Then")
STEP_RE = re.compile(r"^\s*(Given|When|Then|And|But|\*)\s+(.+?)\s*$")
BLOCK_RE = re.compile(r"^\s*(Feature|Rule|Background|Scenario|Scenario Outline|Example|Scenario Template):")
PLACEHOLDER_RE = re.compile(r"\{[^{}]+\}")


@dataclass(frozen=True)
class Row:
    kind: str
    phrase: str
    table_ok: bool
    line: int
    pattern: re.Pattern


@dataclass(frozen=True)
class Step:
    path: Path
    line: int
    kind: str
    text: str
    has_table: bool


def compile_phrase(phrase: str) -> re.Pattern:
    parts, cursor = [], 0
    for m in PLACEHOLDER_RE.finditer(phrase):
        parts.append(re.escape(phrase[cursor : m.start()]))
        quoted = phrase[m.start() - 1 : m.start()] == '"' and phrase[m.end() : m.end() + 1] == '"'
        parts.append('[^"]*' if quoted else ".+?")
        cursor = m.end()
    parts.append(re.escape(phrase[cursor:]))
    return re.compile("^" + "".join(parts) + "$")


def parse_dsl(text: str) -> tuple[list[Row], list[str]]:
    rows, errors, kind = [], [], None
    for no, line in enumerate(text.splitlines(), 1):
        if line.startswith("## "):
            kind = next((k for k in KINDS if k in line), None)
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.lstrip().startswith("|") else []
        if kind is None or len(cells) < 3 or cells[0] in ("DSL 句型",) or set(cells[0]) <= set("-: "):
            continue
        m = re.fullmatch(r"`([^`]+)`", cells[0])
        if not m:
            errors.append(f"dsl.md:{no} 句型欄要是一個反引號句型：{cells[0]}")
            continue
        phrase = m.group(1)
        rows.append(Row(kind, phrase, not cells[2].startswith("不支援"), no, compile_phrase(phrase)))
    return rows, errors


def parse_feature(path: Path) -> list[Step]:
    steps: list[Step] = []
    kind, in_doc = None, False
    pending: dict | None = None
    for no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        s = line.strip()
        if s.startswith('"""') or s.startswith("```"):
            in_doc = not in_doc
            continue
        if in_doc or not s or s.startswith("#") or s.startswith("@"):
            continue
        if s.startswith("|"):
            if pending is not None:  # 表緊接在步驟後才是它的 Data Table；Examples: 那一行已先結算步驟
                pending["has_table"] = True
            continue
        if pending is not None:
            steps.append(Step(**pending))
            pending = None
        if BLOCK_RE.match(line):
            kind = None
            continue
        m = STEP_RE.match(line)
        if not m:
            continue
        word, text = m.groups()
        if word in KINDS:
            kind = word
        elif kind is None:
            kind = "Given"
        pending = {"path": path, "line": no, "kind": kind, "text": text, "has_table": False}
    if pending is not None:
        steps.append(Step(**pending))
    return steps


def main(argv: list[str] | None = None) -> int:
    args = sys.argv[1:] if argv is None else argv
    root = Path(args[0] if args else ".")
    features_dir = root / "features"
    features = sorted(features_dir.rglob("*.feature")) if features_dir.is_dir() else []
    dsl_path = features_dir / "dsl.md"
    if not features:
        print(f"✗ {features_dir} 底下沒有任何 .feature")
        return 1
    if not dsl_path.is_file():
        print(f"✗ 找不到 {dsl_path}：有 .feature 就要有 dsl.md")
        return 1

    rows, errors = parse_dsl(dsl_path.read_text(encoding="utf-8"))
    seen: dict[tuple[str, str], Row] = {}
    for row in rows:
        key = (row.kind, row.phrase)
        if key in seen:
            errors.append(f"dsl.md:{row.line} {row.kind} 句型重複（第 {seen[key].line} 行已有）：{row.phrase}")
        else:
            seen[key] = row

    used: set[int] = set()
    count = 0
    for path in features:
        for step in parse_feature(path):
            count += 1
            where = f"{path.relative_to(root)}:{step.line}"
            hits = [r for r in rows if r.kind == step.kind and r.pattern.match(step.text)]
            if not hits:
                errors.append(f"{where} 沒有任何 {step.kind} 列命中：{step.text}")
                continue
            if len(hits) > 1:
                lines = "、".join(str(r.line) for r in hits)
                errors.append(f"{where} 命中 {len(hits)} 列（dsl.md 第 {lines} 行）：{step.text}")
            used.update(r.line for r in hits)
            if step.has_table and not any(r.table_ok for r in hits):
                errors.append(f"{where} 帶了 Data Table，命中的列寫不支援：{step.text}")

    unused = [r for r in rows if r.line not in used]
    print(f"{len(features)} 個 .feature、{count} 個步驟、dsl.md {len(rows)} 列")
    for e in errors:
        print(f"✗ {e}")
    for r in unused:
        print(f"⚠ dsl.md:{r.line} 沒有步驟用到：{r.kind} {r.phrase}")
    if errors:
        return 1
    print("✔ 每個步驟都恰好命中一列")
    return 0


if __name__ == "__main__":
    sys.exit(main())
