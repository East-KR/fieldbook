---
name: 2026-12-06-deepseek-harness
description: 설정·파일·상태 고정 입력의 실제 관측
---

runtime | dsh0.2.3-alpha.4/Cordis4.2.0-alpha.3/Node24.22.3 | macOS arm64, source/npm 별도식별 | as-of=2026-12-06 | [source: 2026-12-06-deepseek-harness]
file_changes | check0/write2/repeat0/consumer_first2 | 합성 JSON·Markdown 두 파일, 과제당1회 | as-of=2026-12-06 | [source: 2026-12-06-deepseek-harness]
failure_exit | 0/0/0 | missing provider/invalid config/invalid JSON, 보고 없음·입력 유지 | as-of=2026-12-06 | [source: 2026-12-06-deepseek-harness]
maxBytes | 65536→128→256 | 같은 ID config 전체 교체, 앞 explicit candidate 소실 | as-of=2026-12-06 | [source: 2026-12-06-deepseek-harness]
model_calls | 0회 | CLI 설정·자작 Cordis 코드, 모델평가 아님 | as-of=2026-12-06 | [source: 2026-12-06-deepseek-harness]
