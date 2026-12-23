"""Search a UTF-8 JSON catalog locally."""
import argparse
import json
import re
import sys
from pathlib import Path

DEFAULT = Path(__file__).resolve().parents[1] / "references/catalog.json"


def search(rows, query):
    tokens = re.findall(r"[a-z0-9_-]+|[一-鿿]+", query.casefold())
    pairs = set(re.findall(r"(?=([一-鿿]{2}))", query))
    terms = {word: 1 for word in pairs}
    terms.update(dict.fromkeys(tokens, 3))
    matches = []
    for row in rows:
        title = (row["title"] + " " + row["tags"]).casefold()
        body = row["body"].casefold()
        score = sum(weight * (4 if term in title else int(term in body))
                    for term, weight in terms.items())
        if score:
            matches.append((score, row))
    return [row for _, row in sorted(matches, key=lambda item: -item[0])]


def main():
    parser = argparse.ArgumentParser(description="离线检索画面案例")
    parser.add_argument("query")
    parser.add_argument("--catalog", type=Path, default=DEFAULT)
    parser.add_argument("--id", action="store_true", help="按编号读取完整条目")
    parser.add_argument("--limit", type=int, default=3, choices=range(1, 11))
    args = parser.parse_args()
    try:
        rows = json.loads(args.catalog.read_text(encoding="utf-8-sig"))
        if not isinstance(rows, list) or not all(
            isinstance(row, dict) and all(isinstance(row.get(k), str)
            for k in ("id", "title", "tags", "body")) for row in rows
        ):
            parser.error("目录应为数组，每条需包含字符串 id、title、tags、body")
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    if args.id:
        for row in rows:
            if row["id"] == args.query:
                print(json.dumps(row, ensure_ascii=False, indent=2))
                return
        parser.error("未找到编号")
    hits = search(rows, args.query)
    for row in hits[:args.limit]:
        print(row["id"], row["title"][:87], row["tags"][:54])
    if not hits:
        print("没有匹配条目，可拆成两三个关键词。")


if __name__ == "__main__":
    sys.stderr.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    main()
