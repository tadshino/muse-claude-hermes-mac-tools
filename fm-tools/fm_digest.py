#!/usr/bin/env python3
"""fm-digest: compress/process a long text with Apple's on-device fm.

The text is split into chunks that fit fm's 4,096-token context (verified
with `fm count-tokens`), each chunk is processed by `fm respond` (map),
and the partial results are integrated, recursively if needed (reduce),
until one final result remains. Everything runs on the Mac; the caller
only sends the input file and receives the small final result.

Usage:
    python3 fm_digest.py [--instruction "..."] [--chunk-chars 4200]
                         [--out FILE] input.txt

Partial results are kept in <input>.fmwork/ so an interrupted run resumes
where it stopped. Statistics are printed to stderr.
"""
import argparse
import subprocess
import sys
import time
from pathlib import Path

TOKEN_BUDGET = 2900  # input tokens per fm call (context 4096, rest is headroom)

MAP_INSTRUCTION = (
    "あなたは文書圧縮アシスタントです。渡された文章の一部を、重要な事実・数値・日付・"
    "固有名詞・決定事項を落とさずに、短く要約してください。推測や補足は書かず、"
    "原文にあることだけを書いてください。箇条書きでも構いません。"
)
REDUCE_INSTRUCTION = (
    "あなたは文書圧縮アシスタントです。渡された複数の部分要約を、重複を取り除いて"
    "1つの要約に統合してください。数値・日付・固有名詞は原文どおりに残し、"
    "推測は書かないでください。"
)


def count_tokens(text: str) -> int:
    p = subprocess.run(
        ["fm", "count-tokens", "-q"],
        input=text, capture_output=True, text=True, timeout=120,
    )
    if p.returncode != 0:
        raise RuntimeError(f"count-tokens failed: {p.stderr.strip()}")
    return int(p.stdout.strip())


def fm_respond(instructions: str, prompt: str) -> str:
    last_err = ""
    for _ in range(2):  # one retry
        p = subprocess.run(
            ["fm", "respond", "--no-stream", "-i", instructions],
            input=prompt, capture_output=True, text=True, timeout=600,
        )
        if p.returncode == 0 and p.stdout.strip():
            return p.stdout.strip()
        last_err = p.stderr.strip()
    raise RuntimeError(f"fm respond failed: {last_err}")


def split_sentences(text: str):
    parts, buf = [], ""
    for ch in text:
        buf += ch
        if ch in "。．\n":
            parts.append(buf)
            buf = ""
    if buf:
        parts.append(buf)
    return parts


def pack_chunks(text: str, char_budget: int):
    """Split text into chunks of at most ~char_budget chars on natural seams."""
    paragraphs = [p for p in text.split("\n\n") if p.strip()]
    units = []
    for para in paragraphs:
        if len(para) <= char_budget:
            units.append(para)
        else:
            units.extend(split_sentences(para))
    chunks, cur = [], ""
    for u in units:
        if len(u) > char_budget:  # last resort: hard split
            if cur:
                chunks.append(cur)
                cur = ""
            for i in range(0, len(u), char_budget):
                chunks.append(u[i : i + char_budget])
            continue
        if cur and len(cur) + len(u) + 2 > char_budget:
            chunks.append(cur)
            cur = u
        else:
            cur = f"{cur}\n\n{u}" if cur else u
    if cur:
        chunks.append(cur)
    return chunks


def enforce_token_budget(chunks):
    """Verify each chunk with fm count-tokens; split any that are too big."""
    out = []
    for c in chunks:
        while count_tokens(c) > TOKEN_BUDGET and len(c) > 500:
            mid = len(c) // 2
            # prefer a seam near the middle
            seam = c.rfind("。", mid - 200, mid + 200)
            cut = seam + 1 if seam != -1 else mid
            out.append(c[:cut])
            c = c[cut:]
        out.append(c)
    return out


def process_level(texts, instruction, workdir: Path, level: int):
    """Run fm over every text, caching results in workdir for resume."""
    workdir.mkdir(parents=True, exist_ok=True)
    results = []
    for i, t in enumerate(texts):
        cache = workdir / f"L{level}_{i:03d}.md"
        if cache.exists() and cache.read_text(encoding="utf-8").strip():
            results.append(cache.read_text(encoding="utf-8"))
            print(f"  level {level} chunk {i + 1}/{len(texts)}: cached", file=sys.stderr)
            continue
        print(f"  level {level} chunk {i + 1}/{len(texts)}: processing...", file=sys.stderr)
        r = fm_respond(instruction, t)
        cache.write_text(r, encoding="utf-8")
        results.append(r)
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("input")
    ap.add_argument("--instruction", default=None,
                    help="custom per-chunk instruction (default: summarize)")
    ap.add_argument("--chunk-chars", type=int, default=4200)
    ap.add_argument("--out", default=None)
    args = ap.parse_args()

    src = Path(args.input)
    text = src.read_text(encoding="utf-8")
    workdir = Path(str(src) + ".fmwork")
    started = time.time()

    in_tokens = count_tokens(text)
    print(f"input: {len(text)} chars / {in_tokens} tokens", file=sys.stderr)

    map_instruction = args.instruction or MAP_INSTRUCTION
    chunks = enforce_token_budget(pack_chunks(text, args.chunk_chars))
    print(f"level 0: {len(chunks)} chunks", file=sys.stderr)
    results = process_level(chunks, map_instruction, workdir, 0)

    level = 1
    while len(results) > 1:
        joined = "\n\n".join(results)
        if count_tokens(joined) <= TOKEN_BUDGET:
            final = fm_respond(REDUCE_INSTRUCTION, joined)
            results = [final]
            break
        sub = enforce_token_budget(pack_chunks(joined, args.chunk_chars))
        print(f"level {level}: {len(sub)} chunks", file=sys.stderr)
        results = process_level(sub, REDUCE_INSTRUCTION, workdir, level)
        level += 1

    result = results[0]
    elapsed = time.time() - started
    print(
        f"done: {len(text)} chars -> {len(result)} chars "
        f"({len(result) / max(1, len(text)):.1%}) in {elapsed:.0f}s",
        file=sys.stderr,
    )
    if args.out:
        Path(args.out).write_text(result, encoding="utf-8")
    print(result)


if __name__ == "__main__":
    main()
