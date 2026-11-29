#!/usr/bin/env ruby
# frozen_string_literal: true

# fm-search: web search + Apple fm summarization, running entirely on the Mac.
#
# Usage:
#     ruby fm_search.rb [--results N] <query words...>
#
# Search backends (first available wins):
#     TAVILY_API_KEY set  -> Tavily API (returns extracted page content)
#     BRAVE_API_KEY set   -> Brave Search API
#     neither set         -> DuckDuckGo HTML (no key needed, best effort)
#
# The result digest is capped so it fits fm's 4,096-token context together
# with the instructions and the answer. fm answers ONLY from the digest.
# Ruby stdlib only (macOS system ruby 2.6 compatible).

Encoding.default_external = Encoding::UTF_8

require "cgi"
require "json"
require "net/http"
require "open3"
require "timeout"
require "uri"

UA = "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) " \
     "AppleWebKit/537.36 (KHTML, like Gecko) " \
     "Chrome/126.0 Safari/537.36"
DIGEST_LIMIT = 4500 # characters fed to fm

INSTRUCTIONS =
  "あなたは調査アシスタントです。提供された検索結果だけに基づいて日本語で答えてください。" \
  "まず結論を2〜3文で述べ、次に根拠となる事実を箇条書きにし、各事実に出典のURLを付けてください。" \
  "検索結果に書かれていないことは推測せず、その場合は「検索結果からは分からない」と書いてください。"

def http_request(uri, method: :get, body: nil, headers: {}, redirects: 3)
  http = Net::HTTP.new(uri.host, uri.port)
  http.use_ssl = uri.scheme == "https"
  http.open_timeout = 15
  http.read_timeout = 30
  req = method == :post ? Net::HTTP::Post.new(uri) : Net::HTTP::Get.new(uri)
  req["User-Agent"] = UA
  headers.each { |k, v| req[k] = v }
  if body
    req["Content-Type"] = "application/json"
    req.body = body
  end
  res = http.request(req)
  if res.is_a?(Net::HTTPRedirection) && redirects > 0 && res["location"]
    return http_request(URI.parse(res["location"]), method: :get, headers: headers, redirects: redirects - 1)
  end
  res.body.to_s.force_encoding("UTF-8").scrub
end

def search_tavily(query, n)
  body = http_request(
    URI.parse("https://api.tavily.com/search"),
    method: :post,
    body: JSON.generate(
      "api_key" => ENV["TAVILY_API_KEY"],
      "query" => query,
      "max_results" => n,
      "search_depth" => "basic"
    )
  )
  JSON.parse(body).fetch("results", []).map do |r|
    { "title" => r["title"] || "", "url" => r["url"] || "", "text" => r["content"] || "" }
  end
end

def search_brave(query, n)
  uri = URI.parse("https://api.search.brave.com/res/v1/web/search")
  uri.query = URI.encode_www_form("q" => query, "count" => n)
  body = http_request(uri, headers: { "X-Subscription-Token" => ENV["BRAVE_API_KEY"], "Accept" => "application/json" })
  results = JSON.parse(body).dig("web", "results") || []
  results.map do |r|
    { "title" => r["title"] || "", "url" => r["url"] || "", "text" => r["description"] || "" }
  end
end

def strip_tags(html)
  CGI.unescapeHTML(html.gsub(/<[^>]+>/, "")).gsub(/\s+/, " ").strip
end

def search_ddg(query, n)
  uri = URI.parse("https://html.duckduckgo.com/html/")
  uri.query = URI.encode_www_form("q" => query)
  html = http_request(uri)
  results = []
  current = nil
  html.scan(/<a\b([^>]*)>(.*?)<\/a>/mi) do |attrs, inner|
    if attrs.include?("result__a")
      href = attrs[/href="([^"]*)"/, 1] || attrs[/href='([^']*)'/, 1] || ""
      href = CGI.unescapeHTML(href)
      uddg = href[/[?&]uddg=([^&]+)/, 1]
      url = uddg ? URI.decode_www_form_component(uddg) : href
      current = { "title" => strip_tags(inner), "url" => url, "text" => "" }
      results << current
    elsif attrs.include?("result__snippet") && current
      current["text"] = strip_tags(inner)
    end
  end
  results.first(n)
end

def build_digest(results)
  parts = []
  total = 0
  results.each_with_index do |r, i|
    text = r["text"].gsub(/\s+/, " ").strip
    block = "[#{i + 1}] #{r['title']}\nURL: #{r['url']}\n#{text}\n"
    block = block[0, DIGEST_LIMIT - total] if total + block.length > DIGEST_LIMIT
    next if block.empty?

    parts << block
    total += block.length
    break if total >= DIGEST_LIMIT
  end
  parts.join("\n")
end

def ask_fm(query, digest)
  query = query.dup.force_encoding("UTF-8")
  digest = digest.dup.force_encoding("UTF-8")
  prompt = "質問: #{query}\n\n以下はWeb検索の結果です。\n\n#{digest}"
  out = err = nil
  status = nil
  Timeout.timeout(300) do
    out, err, status = Open3.capture3(
      "fm", "respond", "--no-stream", "-i", INSTRUCTIONS, stdin_data: prompt
    )
  end
  raise "fm failed: #{err.to_s.strip}" unless status.success?

  out.strip
end

def main(argv)
  args = argv.dup
  n = 6
  if (i = args.index("--results"))
    n = args[i + 1].to_i
    args.slice!(i, 2)
  end
  query = args.join(" ").dup.force_encoding("UTF-8").strip
  abort("usage: fm_search.rb [--results N] <query>") if query.empty?

  if ENV["TAVILY_API_KEY"] && !ENV["TAVILY_API_KEY"].empty?
    backend = "tavily"
    results = search_tavily(query, n)
  elsif ENV["BRAVE_API_KEY"] && !ENV["BRAVE_API_KEY"].empty?
    backend = "brave"
    results = search_brave(query, n)
  else
    backend = "duckduckgo(no-key)"
    results = search_ddg(query, n)
  end
  warn "[backend: #{backend}]"
  abort("no search results (backend may be rate-limiting; try again later)") if results.empty?

  puts ask_fm(query, build_digest(results))
end

main(ARGV) if __FILE__ == $PROGRAM_NAME
