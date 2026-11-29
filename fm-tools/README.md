# fm-tools

CLI tools built on `fm`, Apple's on-device Foundation Models command-line tool.
Everything runs on the Mac itself, so no external AI quota is consumed.

## fm_search — web search + on-device summarisation

Searches the web, builds a digest that fits fm's 4,096-token context, and has
`fm` answer in Japanese from the digest only, with source URLs.

```sh
python3 fm_search.py [--results N] <query words...>
ruby fm_search.rb [--results N] <query words...>
```

Search backends (first available wins):

| Condition | Backend |
|---|---|
| `TAVILY_API_KEY` set (e.g. in `~/.zshenv`) | Tavily API |
| `BRAVE_API_KEY` set | Brave Search API |
| neither set | DuckDuckGo HTML (no key, best effort) |

## fm_digest — long-text compression (map-reduce)

Splits a long text into chunks verified with `fm count-tokens`, summarises
each chunk with `fm respond`, and recursively integrates the partial results
until one final result remains. Partial results are cached in
`<input>.fmwork/`, so an interrupted run resumes where it stopped.

```sh
python3 fm_digest.py [--instruction "..."] [--out FILE] input.txt
```

## Requirements

- macOS with the `fm` command available (`fm respond`, `fm count-tokens`)
- Python 3 or Ruby (standard library only — no packages to install)

## License

MIT (see the repository root LICENSE).
