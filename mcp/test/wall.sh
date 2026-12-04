#!/bin/sh
# Wall-clock proxy for CPU per request against a running local server (no I/O inside these handlers,
# so handler wall time ~ CPU time). Prints median time-to-first-byte in ms per call, minus ping.
U=${1:-http://127.0.0.1:5271/mcp}; N=${2:-15}
t() { curl -sS -o /dev/null -w '%{time_starttransfer}\n' "$U" -H 'content-type: application/json' -d "$1"; }
med() { sort -n | awk '{a[NR]=$1} END {printf "%.2f", a[int((NR+1)/2)]*1000}'; }
call() { echo "{\"jsonrpc\":\"2.0\",\"id\":1,\"method\":\"tools/call\",\"params\":$1}"; }
first() { t "$1" | awk '{printf "%.2f", $1*1000}'; }
P='{"jsonrpc":"2.0","id":1,"method":"ping"}'
for i in 1 2 3; do t "$P" >/dev/null; done
base=$(for i in $(seq $N); do t "$P"; done | med)
echo "ping median ${base} ms (baseline)"
for a in '{"name":"search","arguments":{"query":"FE 화면 검증"}}' '{"name":"search","arguments":{"query":"토큰 비용 줄이기"}}' '{"name":"recommend","arguments":{"goal":"FE 화면 검증"}}' '{"name":"cautions","arguments":{"slug_or_topic":"텔레메트리"}}' '{"name":"list","arguments":{}}'; do
  f=$(first "$(call "$a")")
  m=$(for i in $(seq $N); do t "$(call "$a")"; done | med)
  echo "$a first ${f} ms, median ${m} ms (minus ping: $(echo "$m - $base" | bc) ms)"
done
