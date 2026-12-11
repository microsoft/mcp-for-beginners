# MCP 데이터베이스 및 검색 실습

이 강의는 [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

이 선택형 고급 학습 경로는 모듈 10 다음에 이어지며, 앞서 배운 MCP 개념을
소매 시나리오에 적용합니다. PostgreSQL을 사용해 읽기 전용 소매 분석 서버를 구축하고,
행 수준 보안 (RLS), 그리고 Microsoft
에서 Azure OpenAI를 사용한 상품 검색을 구현합니다. 다음을 사용합니다. **CPython 3.13.17**, **mcp 2.3.0**, 그리고 선택적으로
**MCP Inspector 2.18.0**.
고정된 [종속성](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) 및
[실행 가능한 솔루션](./solution/README.md) 은 이 교육 과정에 포함됩니다.
검색 증강 생성 (RAG) 은 검색된 데이터를 사용해 모델의
응답에 근거를 제공합니다. 다중 왕복 요청 (MRTR) 을 사용하면 서버가 작업을 완료하기 전에 클라이언트에
누락된 입력을 요청할 수 있습니다.

## 다음 실습 선택

이 13개 실습은 하나의 공유 애플리케이션을 사용하며, 별도의 서버가 아닙니다. 실습별로
설치, 다운로드 및 클라우드 프로비저닝 시간을 제외하고 45~90분을 계획하세요.
초반 실습에서는 설계를 설명하고, 후반 실습은 설정 및 데이터베이스
작업을 바탕으로 진행됩니다. 클라우드 및 호스트 실습은 선택 사항이며 추가 서비스가 필요합니다.
이 교육용 샘플은 프로덕션 인증을 의미하지 않습니다.

| 강의 | 주요 내용 | 소스 또는 실습 |
| --- | --- | --- |
| [00 소개](./00-Introduction/README.md) | MCP의 이점, 소매 요구 사항, 아키텍처, 엔터프라이즈 패턴, 기술 | 비즈니스 사례 및 신뢰 경계 |
| [01 아키텍처](./01-Architecture/README.md) | 계층, 멀티테넌시, 풀링, 리소스 수명, 오류 및 절충점 | `server.py`, `retail.py`, `schema.sql` |
| [02 보안](./02-Security/README.md) | RLS, Azure ID, 권한 부여, 감사, 테스트 및 위협 대응 | 주체 확인, 트랜잭션 로컬 컨텍스트, 현재 HTTP 권한 부여 설계 |
| [03 설정](./03-Setup/README.md) | 도구, Azure 프로비저닝, 컨테이너, 연결, 문제 해결, 워크플로 | 먼저 오프라인 설정; 선택형 운영자 제어 서비스 |
| [04 데이터베이스](./04-Database/README.md) | 소매 스키마, pgvector, RLS, 합성 데이터, 성능, 백업 및 복구 | `schema.sql`, `seed.sql`, 실제 데이터베이스 검증 |
| [05 서버](./05-MCP-Server/README.md) | SDK 서버, 풀링, 인트로스펙션, 쿼리 실행, 컨텍스트, 상태 확인, 로컬 테스트 | 공식 `MCPServer`, 탐색, stdio 구성 |
| [06 도구](./06-Tools/README.md) | 검증, 안전한 쿼리, 인트로스펙션, 분석, 오류, 최적화 | 라우팅되는 5개 도구 및 MRTR 매장 선택 |
| [07 검색](./07-Semantic-Search/README.md) | 임베딩, pgvector, 시맨틱/하이브리드 검색, 최적화, 추천 | 공급자 어댑터, 데이터 수집, 순위 지정 및 추천 도구 |
| [08 테스트](./08-Testing/README.md) | 단위/통합 테스트, 디버깅, 현실적인 부하, 모니터링, CI | 오프라인 SDK/와이어 테스트와 선택적 실시간 RLS 테스트 |
| [09 VS Code](./09-VS-Code/README.md) | 호스트 설정, 채팅, 디버깅, 프롬프트, 작업 영역 및 다중 서버 | 현재 stdio 구성 및 명시적 요청 인수 |
| [10 배포](./10-Deployment/README.md) | 다단계 컨테이너, Container Apps, 네트워킹, PostgreSQL HA, CI/CD, 확장, 모니터링 | stdio 컨테이너 및 조건부 원격 배포 실습; 선택 과목 [2개 복제본 실습](./10-Deployment/two-replicas/README.md) |
| [11 모니터링](./11-Monitoring/README.md) | Application Insights, 로그, 메트릭, 경고, 대시보드, 런북 | 로컬 원격 분석 및 선택형 클라우드 관측성 실습 |
| [12 모범 사례](./12-Best-Practices/README.md) | 성능, 보안 강화, 확장, 운영, 비용, 커뮤니티 | 측정 가능한 종합 실습 및 프로덕션 승인 기준 |

## 여기서 시작

**이전 학습 경로:** [모듈 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
MCP 서버와 클라이언트를 운영해 본 경험이 그에 준하는 수준이라면,
이 선택형 과정으로 진행하세요. Python, 터미널, 기본적인
SQL 및 환경 변수에 익숙하면 도움이 됩니다.
먼저 [소개](./00-Introduction/README.md)를 읽은 다음 실습을
순서대로 진행하세요. 먼저 [오프라인 테스트](./solution/README.md#run-without-external-services)
부터 시작하고, 그 전에 어떤 것도 프로비저닝하지 마세요. Python 및 종속성 다운로드는 필요하지만,
오프라인 테스트에는 Azure, PostgreSQL, Docker 및 VS Code가 필요하지 않습니다.

앱은 모델이 작성한 제한 없는 SQL 대신 이름이 지정된 매개변수화 읽기 작업을
제공합니다. 안전한 쿼리 강의에서는 SQL 키워드 필터가 보안 경계라고 주장하지 않으면서도 인트로스펙션과
분석을 다룹니다.
매장 선택은 각 호출에서 명시적으로 지정하며, 선택이 누락되면
다중 왕복 요청 (MRTR)을 사용하며 연결 상태를 사용하지 않습니다.

## 적절한 확인 방법 선택

오프라인 테스트는 다음을 실행합니다. **실제 공식 SDK의**, 탐색, JSON-RPC stdio,
필수 `resultType`, 버전 거부, 5개 도구 전체, MRTR, 인수
검증, stderr 운영자 로그 기록 및 주입된 데이터베이스/공급자 경계.
이 테스트는 <strong>입증하지</strong> 않습니다: PostgreSQL RLS, pgvector 순위 지정 품질, Azure ID,
Foundry 배포 가용성, VS Code 상호 운용성, 컨테이너 빌드
또는 Azure 인프라.

실시간 데이터베이스 테스트는 다음 설정이 `TEST_DATABASE_URL` 이미 프로비저닝되고 시드 데이터가 입력된 일회용 실습 데이터베이스를
가리킬 때만 실행됩니다. 해당 설정이 없으면 pytest는 실시간 테스트를 건너뜁니다. RLS를 확인하려면 실제 데이터베이스를 사용하세요.
기본 테스트 명령은 클라우드 리소스를 배포하거나 Docker를 시작하거나 클라우드 요금을 발생시키지
않습니다.

## 공식 참고 자료

- [개정 내역](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Python SDK 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [권한 부여](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [보안 모범 사례](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [MCP 커뮤니티](https://modelcontextprotocol.io/community/communication)

종합 실습을 마친 후에는 [모듈 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->