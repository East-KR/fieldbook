수백 쪽 문서(컨텍스트에 통째로 안 들어가는 크기)에서 PageIndex와 BM25·임베딩의 정답률·토큰 차이를 재지 못했다. 로컬 8B 모델로는 색인 시간이 길어 범위 밖. 확인하려면 300쪽 이상 PDF와 더 빠른 모델이 필요하다.
채팅 모델을 큰 모델로 바꾸면 쪽을 안 열고 답하는 일(N1)과 틀린 쪽을 여는 일(R3)이 줄어드는지 확인하지 못했다. 키 필요.
색인 때 요약에 들어간 글이 PyPDF2 추출본과 다른지(요약이 MUST NOT을 제대로 적은 이유) 확인하지 못했다. flash 파서의 중간 출력을 꺼내 봐야 한다.
LITELLM_LOCAL_MODEL_COST_MAP 없이 돌릴 때 실제로 어떤 요청이 나가는지 재지 않았다(코드만 읽음). 프록시로 기록하면 된다.
Cloud 모드(스캔 문서, 호스팅 MCP, 상자 인용, Page Search/Extract API)는 실행하지 않았다. PageIndex API 키 필요.
pageindex[claude]의 claude-code/ 모델 경로(구독 사용)와 as_claude_mcp()는 실행하지 않았다.
여러 문서 중에서 문서를 고르는 browse_documents 경로와 mode="standard" 색인은 쓰지 않았다.
한국어 PDF는 넣어 보지 않았다.
