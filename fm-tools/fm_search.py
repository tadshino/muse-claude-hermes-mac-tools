#!/usr/bin/env python3
"""fm-search: web search + Apple fm summarization, running entirely on the Mac.

Usage:
    python3 fm_search.py [--results N] <query words...>

Search backends (first available wins):
    TAVILY_API_KEY set  -> Tavily API (returns extracted page content)
    BRAVE_API_KEY set   -> Brave Search API
    neither set         -> DuckDuckGo HTML (no key needed, best effort)

The result digest is capped so it fits fm's 4,096-token context together
with the instructions and the answer. fm answers ONLY from the digest.
"""
import json
import os
import re
import subprocess
import sys
import urllib.parse
import urllib.request
from html.parser import HTMLParser

UA = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/126.0 Safari/537.36"
    )
}
DIGEST_LIMIT = 4500  # characters fed to fm

INSTRUCTIONS = (
    "あなたは調査アシスタントです。提供された検索結果だけに基づいて日本語で答えてください。"
    "まず結論を2〜3文で述べ、次に根拠となる事実を箇条書きにし、各事実に出典のURLを付けてください。"
    "検索結果に書かれていないことは推測せず、その場合は「検索結果からは分からない」と書いてください。"
)


def http_get(url, headers=None, timeout=25):
    req = urllib.request.Request(url, headers={**UA, **(headers or {})})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def http_post_json(url, payload, headers=None, timeout=30):
    data = json.dumps(payload).encode()
    req = urllib.request.Request(
        url,
        data=data,
        headers={**UA, "Content-Type": "application/json", **(headers or {})},
    )
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode("utf-8", "replace"))


def search_tavily(query, n):
    res = http_post_json(
        "https://api.tavily.com/search",
        {
            "api_key": os.environ["TAVILY_API_KEY"],
            "query": query,
            "max_results": n,
            "search_depth": "basic",
        },
    )
    return [
        {"title": r.get("title", ""), "url": r.get("url", ""), "text": r.get("content", "")}
        for r in res.get("results", [])
    ]


def search_brave(query, n):
    url = "https://api.search.brave.com/res/v1/web/search?" + urllib.parse.urlencode(
        {"q": query, "count": n}
    )
    res = json.loads(
        http_get(
            url,
            {
                "X-Subscription-Token": os.environ["BRAVE_API_KEY"],
                "Accept": "application/json",
            },
        )
    )
    out = []
    for r in (res.get("web", {}).get("results") or []):
        out.append(
            {"title": r.get("title", ""), "url": r.get("url", ""), "text": r.get("description", "")}
        )
    return out


class DDGParser(HTMLParser):
    """Parses html.duckduckgo.com result pages (result__a / result__snippet)."""

    def __init__(self):
        super().__init__()
        self.results = []
        self._cur = None
        self._mode = None

    def handle_starttag(self, tag, attrs):
        if tag != "a":
            return
        a = dict(attrs)
        cls = a.get("class", "")
        if "result__a" in cls:
            href = a.get("href", "")
            m = re.search(r"uddg=([^&]+)", href)
            url = urllib.parse.unquote(m.group(1)) if m else href
            self._cur = {"title": "", "url": url, "text": ""}
            self.results.append(self._cur)
            self._mode = "title"
        elif "result__snippet" in cls and self._cur is not None:
            self._mode = "text"

    def handle_data(self, data):
        if self._cur is not None and self._mode:
            self._cur[self._mode] += data

    def handle_endtag(self, tag):
        if tag == "a":
            self._mode = None


def search_ddg(query, n):
    url = "https://html.duckduckgo.com/html/?" + urllib.parse.urlencode({"q": query})
    parser = DDGParser()
    parser.feed(http_get(url))
    return parser.results[:n]


def build_digest(results):
    parts, total = [], 0
    for i, r in enumerate(results, 1):
        text = re.sub(r"\s+", " ", r.get("text", "")).strip()
        title = re.sub(r"\s+", " ", r.get("title", "")).strip()
        block = f"[{i}] {title}\nURL: {r.get('url', '')}\n{text}\n"
        if total + len(block) > DIGEST_LIMIT:
            block = block[: max(0, DIGEST_LIMIT - total)]
        if block:
            parts.append(block)
            total += len(block)
        if total >= DIGEST_LIMIT:
            break
    return "\n".join(parts)


def ask_fm(query, digest):
    prompt = f"質問: {query}\n\n以下はWeb検索の結果です。\n\n{digest}"
    p = subprocess.run(
        ["fm", "respond", "--no-stream", "-i", INSTRUCTIONS],
        input=prompt,
        capture_output=True,
        text=True,
        timeout=300,
    )
    if p.returncode != 0:
        raise SystemExit(f"fm failed (exit {p.returncode}): {p.stderr.strip()}")
    return p.stdout.strip()


def main(argv):
    n = 6
    args = list(argv)
    if "--results" in args:
        i = args.index("--results")
        n = int(args[i + 1])
        del args[i : i + 2]
    query = " ".join(args).strip()
    if not query:
        raise SystemExit("usage: fm_search.py [--results N] <query>")

    if os.environ.get("TAVILY_API_KEY"):
        backend, search = "tavily", search_tavily
    elif os.environ.get("BRAVE_API_KEY"):
        backend, search = "brave", search_brave
    else:
        backend, search = "duckduckgo(no-key)", search_ddg
    print(f"[backend: {backend}]", file=sys.stderr)

    results = search(query, n)
    if not results:
        raise SystemExit("no search results (backend may be rate-limiting; try again later)")
    digest = build_digest(results)
    print(ask_fm(query, digest))


if __name__ == "__main__":
    main(sys.argv[1:])
