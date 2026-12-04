#!/bin/sh
# End-to-end JSON-RPC check over HTTP with curl. Usage: sh test/curl-check.sh [http://127.0.0.1:5271/mcp]
U=${1:-http://127.0.0.1:5271/mcp}
rpc() { curl -sS "$U" -H 'content-type: application/json' -H 'accept: application/json, text/event-stream' -d "$1"; echo; }
code() { curl -sS -o /dev/null -w '%{http_code}' "$@"; echo; }
echo "initialize:";           rpc '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-06-18","capabilities":{},"clientInfo":{"name":"curl","version":"0"}}}' | cut -c1-160
printf "initialized -> HTTP "; code "$U" -H 'content-type: application/json' -d '{"jsonrpc":"2.0","method":"notifications/initialized"}'
echo "ping:";                 rpc '{"jsonrpc":"2.0","id":2,"method":"ping"}'
echo "tools/list:";           rpc '{"jsonrpc":"2.0","id":3,"method":"tools/list"}' | grep -o '"name":"[a-z]*"' | tr '\n' ' '; echo
for args in \
  '{"name":"search","arguments":{"query":"FE 화면 검증","limit":3}}' \
  '{"name":"show","arguments":{"slug":"gstack","section":"How to run"}}' \
  '{"name":"list","arguments":{"type":"mcp-server"}}' \
  '{"name":"cautions","arguments":{"slug_or_topic":"gstack","min_severity":"high"}}' \
  '{"name":"recommend","arguments":{"goal":"토큰 비용 줄이기"}}' \
  '{"name":"search","arguments":{"query":"Kubernetes 오퍼레이터"}}'; do
  echo "tools/call $args:"
  rpc "{\"jsonrpc\":\"2.0\",\"id\":4,\"method\":\"tools/call\",\"params\":$args}" | node -e 'let s="";process.stdin.on("data",d=>s+=d).on("end",()=>{const r=JSON.parse(s).result;const t=r.content[0].text;console.log(`  isError=${r.isError} ${t.length} chars | `+t.split("\n").slice(1,4).join(" / ").slice(0,220))})'
done
echo "unknown method:";       rpc '{"jsonrpc":"2.0","id":5,"method":"server/discover"}'
printf "GET /mcp -> HTTP ";   code "$U"
printf "OPTIONS -> HTTP ";    code -X OPTIONS "$U" -H 'origin: https://example.com' -H 'access-control-request-method: POST'
