표의 QA 정확도(Mem0, Hindsight, EverOS, Cognee, OpenViking)를 재현하지 못함. 이유: API 키와 큰 모델, 긴 실행 필요. 확인하려면 각 하네스(mem0ai/memory-benchmarks, AMB, 프로젝트 벤치마크 폴더)와 키가 필요.
deja-vu의 LongMemEval-S R@5 97.2%와 ai-memory의 hit@5 0.953을 재현하지 않음. 이유: 이번 글 범위 밖(새 실행 없음). 둘 다 키 없이 레포 드라이버로 돌릴 수 있다고 문서에 적혀 있어 다음에 확인 가능.
MemPalace의 LLM 재정렬 ≥99%를 재현하지 못함. 이유: 키 필요.
MemPalace 제품 경로(`mempalace search`)로 잰 LongMemEval 점수는 없음. 벤치마크 스크립트 안의 검색만 쟀다.
Hindsight README 그림 속 숫자와 Virginia Tech·The Washington Post의 독립 재현을 확인하지 못함. 이유: 그림이고 외부 자료를 읽지 않음.
locomo-audit의 수치(99문항 오류, judge가 틀린 답 62.81% 인정, 전체 컨텍스트 92.62%)를 검증하지 못함. 감사 저장소의 스크립트와 키가 필요.
Hindsight 블로그가 적은 Mem0 49.0%·67.6%가 어느 버전·어느 하네스의 값인지 확인하지 못함.
LoCoMo·LongMemEval 논문 본문을 읽지 않음. 문항 범주와 원래 채점 방식은 README와 Cognee 보고서 설명을 따랐다.
BEAM, ConvoMem, MemBench는 다루지 않음(범위 밖).
한국어 대화나 코딩 세션으로 같은 방식의 재현율을 재면 어떻게 나오는지 모름. 직접 만든 질문 세트가 필요.
