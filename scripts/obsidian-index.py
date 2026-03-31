#!/usr/bin/env python3
"""
Obsidian 语义索引脚本
使用本地 nomic-embed-text 对 Obsidian 知识库进行向量化，支持语义搜索。
调用方式：
  python3 obsidian-index.py --update        # 增量更新索引
  python3 obsidian-index.py --rebuild       # 全量重建索引
  python3 obsidian-index.py --search "关键词" [--top 5]  # 语义搜索
"""

import os
import sys
import json
import hashlib
import argparse
import requests
import glob
from datetime import datetime

VAULT_PATH = os.path.expanduser("~/Documents/Obsidian Vault")
INDEX_FILE = os.path.expanduser("~/.openclaw/cache/obsidian-embeddings.json")
OLLAMA_URL = "http://localhost:11434/api/embeddings"
EMBED_MODEL = "nomic-embed-text"
# 跳过太大的文件（>50KB 纯文本，省 token）
MAX_FILE_SIZE = 50 * 1024


def get_embedding(text):
    """调用本地 Ollama 获取文本向量"""
    # 截断过长文本，只取前 2000 字符用于索引
    text = text[:2000]
    try:
        resp = requests.post(OLLAMA_URL, json={"model": EMBED_MODEL, "prompt": text}, timeout=30)
        return resp.json().get("embedding", [])
    except Exception as e:
        print(f"  [embedding error] {e}", file=sys.stderr)
        return []


def file_hash(path):
    with open(path, "rb") as f:
        return hashlib.md5(f.read()).hexdigest()


def load_index():
    if os.path.exists(INDEX_FILE):
        with open(INDEX_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {}


def save_index(index):
    with open(INDEX_FILE, "w", encoding="utf-8") as f:
        json.dump(index, f, ensure_ascii=False)


def extract_text(path):
    """读取 md 文件内容，去掉 YAML frontmatter"""
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        content = f.read()
    # 去掉 frontmatter
    if content.startswith("---"):
        end = content.find("---", 3)
        if end != -1:
            content = content[end + 3:].strip()
    return content


def update_index(rebuild=False):
    index = {} if rebuild else load_index()
    md_files = glob.glob(os.path.join(VAULT_PATH, "**/*.md"), recursive=True)
    updated = 0
    skipped = 0

    for path in md_files:
        if os.path.getsize(path) > MAX_FILE_SIZE:
            skipped += 1
            continue
        h = file_hash(path)
        rel_path = os.path.relpath(path, VAULT_PATH)
        if not rebuild and rel_path in index and index[rel_path].get("hash") == h:
            continue
        text = extract_text(path)
        if len(text.strip()) < 20:
            continue
        emb = get_embedding(text)
        if emb:
            index[rel_path] = {
                "hash": h,
                "embedding": emb,
                "updated": datetime.now().isoformat(),
                "preview": text[:200].replace("\n", " ")
            }
            updated += 1
            print(f"  ✓ indexed: {rel_path}")

    save_index(index)
    print(f"\n索引完成：更新 {updated} 个文件，跳过 {skipped} 个大文件，总计 {len(index)} 条记录")


def cosine_similarity(a, b):
    if not a or not b:
        return 0
    dot = sum(x * y for x, y in zip(a, b))
    norm_a = sum(x ** 2 for x in a) ** 0.5
    norm_b = sum(x ** 2 for x in b) ** 0.5
    return dot / (norm_a * norm_b + 1e-9)


def search(query, top_k=5):
    index = load_index()
    if not index:
        print("索引为空，请先运行 --update")
        return []
    q_emb = get_embedding(query)
    if not q_emb:
        print("无法获取查询向量，请确认 Ollama 正在运行")
        return []
    scores = []
    for path, data in index.items():
        sim = cosine_similarity(q_emb, data.get("embedding", []))
        scores.append((sim, path, data.get("preview", "")))
    scores.sort(reverse=True)
    results = scores[:top_k]
    print(f'\n语义搜索结果（Top {top_k}）：查询="{query}"\n')
    for i, (score, path, preview) in enumerate(results, 1):
        print(f"{i}. [{score:.3f}] {path}")
        print(f"   {preview[:120]}...")
        print()
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Obsidian 语义索引")
    parser.add_argument("--update", action="store_true", help="增量更新索引")
    parser.add_argument("--rebuild", action="store_true", help="全量重建索引")
    parser.add_argument("--search", type=str, help="语义搜索查询词")
    parser.add_argument("--top", type=int, default=5, help="返回结果数量")
    args = parser.parse_args()

    if args.rebuild:
        print("全量重建索引...")
        update_index(rebuild=True)
    elif args.update:
        print("增量更新索引...")
        update_index(rebuild=False)
    elif args.search:
        search(args.search, top_k=args.top)
    else:
        parser.print_help()
