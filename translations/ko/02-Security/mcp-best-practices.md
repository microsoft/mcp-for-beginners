# MCP 보안 빠른 참조

이 강의는 [MCP 사양 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**수준:** 중급 참고 자료. **예상 소요 시간:** 30분, 다음은 제외
설정.

**선수 조건:** 먼저 [보안 강의](./README.md) 를 완료하세요. 토큰의
토큰의 <strong>대상</strong> 은 토큰이 사용되도록 지정된 서비스를 식별하고, <strong>범위</strong>
는 허용된 작업을 지정합니다. OAuth 및 요청 용어는 [고급 용어](./README.md#terms-for-the-advanced-references)
를 참조하세요.

## 학습 목표

이 참고 자료를 읽은 후 다음을 할 수 있습니다.

- 도구의 인증, 권한 부여, 입력 처리 검사 항목을 식별합니다.
- 상태 핸들이나 콘텐츠 필터가 권한을 부여하지 않는 이유를 설명합니다.

## 이 참고 자료 사용 방법

첫 검토에서는 필수 제어, 입력 검증,
인증 및 애플리케이션 상태에 집중하세요. 나머지 섹션은 선택 사항인
보다 복잡한 배포를 위한 아이디어이며, 반드시 설치해야 하는 제품 목록이 아닙니다.
예를 들어 도구가 파일을 읽는 경우, 호출자에게 해당 파일을 읽을 권한이 있는지
그리고 확인된 경로가 허용된 디렉터리 안에 있는지 확인하세요.

**확인:** 예측하기 어려운 파일 핸들만으로 읽기 권한을 부여하기에 충분한가요?
아니요. 각 요청에서 호출자와 해당 특정 파일에 대한 접근 권한을 검증하세요.
더 자세한 검토는 [제어 참조 자료](./mcp-security-controls.md) 를 이용하세요.

이 종합 가이드는 다음에 기반한
Model Context Protocol (MCP) 시스템의 필수 보안 모범 사례와
**MCP 사양 2026-07-28** 및 최신 업계 표준을 개괄합니다. 이러한
사례는 기존 보안 우려와 AI 고유의 위협 모두를 다룹니다
MCP 배포에서 발생하는.

프로토콜 요구 사항의 기준으로 [MCP `2026-07-28` 사양,](https://modelcontextprotocol.io/specification/2026-07-28/),
[권한 부여 요구 사항](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
및 [공식 보안 지침](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
을 사용하세요.

## 현재 요청 모델

예약된 프로토콜 버전, 클라이언트 ID, 기능을 모든 요청에 포함해 전송하세요
`_meta` 에도 포함해야 하며, HTTP에서는 `MCP-Protocol-Version`,
`Mcp-Method`가 추가로 필요하고 `Mcp-Name` 명명된 작업에 사용해야 합니다. 사용하세요 `server/discover`;
핸드셰이크나 프로토콜 세션은 없습니다. 디스패치 전에 Host와 Origin을 검증하세요. 사용하세요
및 호출자에 따라 달라지는 데이터의 비공개 캐시 힌트를 사용하세요. `resultType` 호출자별 데이터에는

추가 입력에 MRTR을 사용하고, 재시도할 때마다 권한을 다시 확인하며, 보호된
`requestState` 데이터를 주체, 작업, 만료 시간에 연결하세요. 도구 출력과
리소스 텍스트는 신뢰할 수 없는 데이터로 취급하세요. 애플리케이션 상태에는 연결이 아니라 명시적 인수와 주체에 바인딩된
핸들을 사용하세요. 다음을 참조하세요.
[전체 요청 모델 체크리스트](./README.md#secure-the-current-request-model)
및 [권한 부여 예시](./samples/cimd-dcr-auth/README.md).

## 중요 보안 요구 사항

### 필수 보안 제어 (MUST 요구 사항)

1. **토큰 검증**: MCP 서버는 **해서는 안 됩니다** MCP 서버 자체를 대상으로 명시적으로 발급되지 않은 토큰을 수락
2. **권한 부여 확인**: 권한 부여를 구현하는 MCP 서버는 **해야 합니다** 모든 인바운드 요청을 검증
3. **사용자 동의**: 정적 타사 클라이언트 ID를 사용하는 MCP 프록시 서버는 **해야 합니다** 권한 부여 흐름을 전달하기 전에 각 MCP 클라이언트에 대해 명시적 동의를 받아야 합니다
4. **상태 핸들 보안**: MCP 서버는 **해서는 안 됩니다** 다음의 소지만을
	애플리케이션 상태 핸들을 인증으로 간주하고, **해야 합니다** 이를 사용하는 모든
	요청에 대해 권한을 부여

## 핵심 보안 사례

### 1. 입력 검증 및 정제
- **입력 검증**: 도구 인수를 스키마와 비즈니스 규칙에 따라 검증하세요. 검색된 콘텐츠는 신뢰할 수 없는 것으로 취급하세요. 검증만으로는 모든 프롬프트 인젝션을 막을 수 없습니다.
- **매개변수 스키마 적용**: 모든 도구 매개변수와 API 입력에 엄격한 JSON 스키마 검증을 구현하세요
- **콘텐츠 필터링**: 적절한 경우 Microsoft Prompt Shields 및 Azure Content Safety와 같은 탐지 도구를 사용하세요. 검사를 통과해도 콘텐츠가 안전하다는 보장은 없습니다
- **출력 정제**: 사용자나 다운스트림 시스템에 제공하기 전에 모든 모델 출력을 검증하고 정제하세요

### 2. 인증 및 권한 부여 강화  
- **외부 ID 공급자**: 인증은 검증된 ID 공급자에 위임하세요 (Microsoft Entra ID, OAuth 2.1 공급자) 자체 인증을 구현하는 대신
- **클라이언트 등록**: Client ID Metadata Documents 또는 사전 등록을 우선 사용하세요. 폐기 예정인 Dynamic Client Registration은 호환성이 필요한 경우에만 사용하세요
- **OAuth 검색**: RFC 9728 리소스 메타데이터와
  `resource_metadata` 챌린지를 게시하세요. RFC 8707을 포함하세요 `resource` 두 요청 모두에
  권한 부여 및 토큰 요청
- **PKCE 및 응답 검증**: S256을 사용하세요. RFC 9207이 제공된 경우, `iss`
  광고 여부와 무관하게 토큰 교환 전에 정확히 일치하는지 검증하세요.
  누락된 경우 거부하세요 `iss` 지원이 광고된 경우
- **발급자 키 기반 자격 증명**: 등록 및 토큰을 발급자에 바인딩하세요.
  권한 부여 서버를 변경할 때는 다시 등록하세요
- **메타데이터 가져오기**: CIMD ID/리디렉션 검증 및 SSRF
  을 적용해 확인된 주소, 리디렉션, DNS 변경, 크기, 시간 제한을 제어하세요
- **세분화된 권한**: 최소 권한 원칙에 따라 도구별로 세분화된 권한을 구현하세요
- **토큰 수명 주기 관리**: 적절한 대상 검증과 안전한 순환을 적용한 단기 액세스 토큰을 사용하세요
- **다중 요소 인증**: 사람이 수행하는 관리 액세스에는 MFA를 요구하고, 서비스 워크로드에는 적절한 비대화형 자격 증명을 사용하세요

### 3. 안전한 통신 프로토콜
- **전송 계층 보안**: 올바른 인증서 검증을 적용한 HTTPS를 사용하세요
	원격 HTTP MCP 통신에는, 로컬 stdio 서버에는 프로세스 격리와 환경
	자격 증명을 사용하세요
- **종단 간 암호화**: 전송 중이거나 저장된 매우 민감한 데이터에는 추가 암호화 계층을 구현하세요
- **인증서 관리**: 자동 갱신 프로세스를 통해 적절한 인증서 수명 주기 관리를 유지하세요
- **프로토콜 버전 적용**: MCP를 사용하세요 `2026-07-28`, 필요한 항목을 포함하세요
	모든 요청에 버전 메타데이터를 넣고 지원되지 않는 버전은 거부하세요

### 4. 고급 속도 제한 및 리소스 보호
- **다중 계층 속도 제한**: 사용자, 자격 증명,
  작업, 도구, 리소스별로 속도 제한을 구현해 악용을 방지하세요
- **적응형 속도 제한**: 사용 패턴과 위협 지표에 맞게 조정되는 머신러닝 기반 속도 제한을 사용하세요
- **리소스 할당량 관리**: 컴퓨팅 리소스, 메모리 사용량, 실행 시간에 적절한 한도를 설정하세요
- **DDoS 보호**: 종합적인 DDoS 보호 및 트래픽 분석 시스템을 배포하세요

### 5. 종합적인 로깅 및 모니터링
- **구조화된 감사 로깅**: 모든 MCP 작업, 도구 실행, 보안 이벤트에 대해 상세하고 검색 가능한 로그를 구현하세요
- **실시간 보안 모니터링**: MCP 워크로드에 AI 기반 이상 탐지를 적용하는 SIEM 시스템을 배포하세요
- **개인정보 보호 규정을 준수하는 로깅**: 데이터 개인정보 보호 요구 사항과 규정을 준수하면서 보안 이벤트를 기록하세요
- **인시던트 대응 통합**: 로깅 시스템을 자동화된 인시던트 대응 워크플로에 연결하세요

### 6. 강화된 안전한 저장 방식
- **하드웨어 보안 모듈**: HSM 기반 키 저장소를 사용하세요 (Azure Key Vault, AWS CloudHSM) 중요한 암호화 작업에
- **암호화 키 관리**: 암호화 키에 대해 적절한 키 순환, 분리, 액세스 제어를 구현하세요
- **비밀 관리**: 모든 API 키, 토큰, 자격 증명을 전용 비밀 관리 시스템에 저장하세요
- **데이터 분류**: 민감도 수준에 따라 데이터를 분류하고 적절한 보호 조치를 적용하세요

### 7. 고급 토큰 관리
- **토큰 전달 방지**: 보안 제어를 우회하는 토큰 전달 패턴을 명시적으로 금지하세요
- **대상 검증**: 토큰 대상 클레임이 의도한 MCP 서버 ID와 일치하는지 항상 확인하세요
- **클레임 기반 권한 부여**: 토큰 클레임과 사용자 속성에 따라 세분화된 권한 부여를 구현하세요
- **토큰 바인딩**: 토큰이 의도한 MCP 리소스를 대상으로 하는지 검증하고
	애플리케이션 상태 핸들을 서버 측에서 인증된 주체에 바인딩하세요

### 8. 안전한 애플리케이션 상태

- **암호학적 상태 핸들**: 불투명하고 비결정적인 핸들을 생성하세요
	요청 간에 유지되는 상태에 대해
- **사용자별 바인딩**: 각 핸들을 서버 측에서 인증된 주체에 바인딩하세요
	클라이언트가 제공한 사용자 ID를 신뢰하지 마세요
- **수명 주기 제어**: 핸들을 만료 및 폐기하고, 호출자가
	오래된 상태에서 복구하는 방법을 정의하세요
- **요청별 권한 부여**: 핸들이 제시될 때마다 권한을
	다시 확인하세요. 핸들은 이름일 뿐 자격 증명이 아닙니다

### 9. AI 전용 보안 제어
- **프롬프트 인젝션 방어**: 스포트라이트, 구분 기호, 데이터마킹 기법을 활용해 Microsoft Prompt Shields를 배포하세요
- **도구 오염 방지**: 도구 메타데이터를 검증하고, 동적 변경을 모니터링하며, 도구 무결성을 확인하세요
- **모델 출력 검증**: 모델 출력을 검사해 잠재적 데이터 유출, 유해 콘텐츠, 보안 정책 위반을 탐지하세요
- **컨텍스트 윈도 보호**: 컨텍스트 윈도 오염 및 조작 공격을 방지하는 제어를 구현하세요

### 10. 도구 실행 보안
- **실행 샌드박싱**: 리소스 제한을 적용한 컨테이너화된 격리 환경에서 도구를 실행하세요
- **파일 시스템 격리**: 허용된 디렉터리를 적용하기 전에 경로를 표준화하고 심볼릭 링크를 확인하세요
  경로 매개변수나 리소스 URI는 권한 부여가 아닙니다
- **권한 분리**: 필요한 최소 권한으로 도구를 실행하고 서비스 계정을 분리하세요
- **네트워크 격리**: 도구 실행 환경에 네트워크 세분화를 구현하세요
- **실행 모니터링**: 이상 동작, 리소스 사용량, 보안 위반이 있는지 도구 실행을 모니터링하세요

### 11. 지속적인 보안 검증
- **자동화된 보안 테스트**: 보안 테스트를 CI/및 CD 파이프라인에 GitHub Advanced Security와 같은 도구를 사용해 통합하세요
- **취약성 관리**: AI 모델과 외부 서비스를 포함한 모든 종속성을 정기적으로 검사하세요
- **침투 테스트**: MCP 구현을 특별히 대상으로 하는 보안 평가를 정기적으로 수행하세요
- **보안 코드 검토**: 모든 MCP 관련 코드 변경에 필수 보안 검토를 적용하세요

### 12. AI 공급망 보안
- **구성 요소 검증**: 모든 AI 구성 요소의 출처, 무결성, 보안을 검증하세요 (모델, 임베딩, API)
- **종속성 관리**: 취약성 추적을 통해 모든 소프트웨어 및 AI 종속성의 최신 목록을 유지하세요
- **신뢰할 수 있는 저장소**: 모든 AI 모델, 라이브러리, 도구에 대해 검증된 신뢰할 수 있는 출처를 사용하세요
- **공급망 모니터링**: AI 서비스 공급자와 모델 저장소의 침해 여부를 지속적으로 모니터링하세요

## 고급 보안 패턴

### 레거시 참고 사항

[Roots, Sampling, Logging, DCR은 제거된 것이 아니라 사용이 중단되었습니다](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
명시적 인수, 직접 LLM 공급자 API, stderr,/OpenTelemetry,
CIMD 또는 사전 등록을 우선 사용하세요. 유지되는 프로토콜 로깅은 요청별
`_meta["io.modelcontextprotocol/logLevel"]`을 사용하며 `logging/setLevel`.

### MCP를 위한 제로 트러스트 아키텍처
- **절대 신뢰하지 말고 항상 검증하세요**: 모든 MCP 참여자를 지속적으로 검증하세요
- **마이크로 세분화**: 세분화된 네트워크 및 ID 제어를 사용해 MCP 구성 요소를 격리하세요
- **조건부 액세스**: 컨텍스트와 동작에 따라 조정되는 위험 기반 액세스 제어를 구현하세요
- **지속적인 위험 평가**: 현재 위협 지표에 따라 보안 태세를 동적으로 평가하세요

### 개인정보 보호형 AI 구현
- **데이터 최소화**: 각 MCP 작업에 필요한 최소한의 데이터만 노출하세요
- **차등 개인정보 보호**: 민감한 데이터 처리에 개인정보 보호 기법을 구현하세요
- **동형 암호화**: 암호화된 데이터의 안전한 연산에 고급 암호화 기법을 사용하세요
- **연합 학습**: 데이터의 지역성과 개인정보 보호를 유지하는 분산 학습 방식을 구현하세요

### AI 시스템 인시던트 대응
- **AI 전용 인시던트 절차**: AI 및 MCP 전용 위협에 맞춘 인시던트 대응 절차를 개발하세요
- **자동화된 대응**: 일반적인 AI 보안 인시던트에 대해 자동화된 차단 및 복구를 구현하세요  
- **포렌식 역량**: AI 시스템 침해 및 데이터 유출에 대비한 포렌식 준비 태세를 유지하세요
- **복구 절차**: AI 모델 오염, 프롬프트 인젝션 공격, 서비스 침해로부터 복구하는 절차를 수립하세요

## 구현 리소스 및 표준

### 🏔️ 실습 중심 보안 교육
- **[MCP 보안 서밋 워크숍 (Sherpa)](https://azure-samples.github.io/sherpa/)** - Azure에서 MCP 서버를 보호하기 위한 종합 실습 워크숍
- **[OWASP MCP Azure 보안 가이드](https://microsoft.github.io/mcp-azure-security-guide/)** - 참조 아키텍처 및 OWASP MCP Top 10 구현 지침

### 공식 MCP 문서
- [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - 최신 MCP 프로토콜 사양
- [MCP 보안 모범 사례](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - 공식 보안 지침
- [MCP 권한 부여 사양](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - HTTP 권한 부여 패턴
- [MCP 전송 방식](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - 전송 요구 사항

### Microsoft 보안 솔루션
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - 고급 프롬프트 인젝션 방어
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - 종합 AI 콘텐츠 필터링
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - 엔터프라이즈 ID 및 액세스 관리
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - 안전한 비밀 및 자격 증명 관리
- [GitHub Advanced Security](https://github.com/security/advanced-security) - 공급망 및 코드 보안 검사

### 보안 표준 및 프레임워크
- [OAuth 2.1 보안 모범 사례](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - 최신 OAuth 보안 지침
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - 웹 애플리케이션 보안 위험
- [LLM을 위한 OWASP Top 10](https://genai.owasp.org/download/43299/?tmstv=1731900559) - AI 전용 보안 위험
- [NIST AI 위험 관리 프레임워크](https://www.nist.gov/itl/ai-risk-management-framework) - 포괄적인 AI 위험 관리
- [ISO 27001:2022](https://www.iso.org/standard/27001) - 정보 보안 관리 시스템

### 구현 가이드 및 튜토리얼
- [MCP 인증 게이트웨이로서의 Azure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - 엔터프라이즈 인증 패턴
- [MCP 서버와 Microsoft Entra ID](https://den.dev/blog/mcp-server-auth-entra-id-session/) - ID 공급자 통합
- [보안 토큰 저장소 구현](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - 토큰 관리 모범 사례
- [기밀 AI](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - 기밀 컴퓨팅으로 사용 중 데이터와 모델 보호

### 고급 보안 리소스
- [Microsoft 보안 개발 수명 주기](https://www.microsoft.com/sdl) - 안전한 개발 방식
- [AI 레드팀 가이드](https://learn.microsoft.com/security/ai-red-team/) - AI 특화 보안 테스트
- [AI 시스템 위협 모델링](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - AI 위협 모델링 방법론
- [AI 개인정보 보호 엔지니어링](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - 개인정보를 보호하는 AI 기술

### 규정 준수 및 거버넌스
- [AI를 위한 GDPR 규정 준수](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - AI 시스템의 개인정보 보호 규정 준수
- [AI 거버넌스 프레임워크](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - 책임감 있는 AI 구현
- [AI 서비스를 위한 SOC 2](https://learn.microsoft.com/compliance/regulatory/offering-soc) - AI 서비스 제공업체를 위한 보안 통제
- [AI를 위한 HIPAA 규정 준수](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - 의료 분야 AI 규정 준수 요건

### DevSecOps 및 자동화
- [AI를 위한 DevSecOps 파이프라인](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - 안전한 AI 개발 파이프라인
- [자동화된 보안 테스트](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - 지속적인 보안 검증
- [코드형 인프라 보안](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - 안전한 인프라 배포
- [AI 컨테이너 보안](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - AI 워크로드 컨테이너화 보안

### 모니터링 및 사고 대응  
- [AI 워크로드를 위한 Azure Monitor](https://learn.microsoft.com/azure/azure-monitor/overview) - 포괄적인 모니터링 솔루션
- [AI 보안 사고 대응](https://learn.microsoft.com/security/compass/incident-response-playbooks) - AI 특화 사고 대응 절차
- [AI 시스템용 SIEM](https://learn.microsoft.com/azure/sentinel/overview) - 보안 정보 및 이벤트 관리
- [Microsoft Sentinel 위협 인텔리전스](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - 위협 인텔리전스 피드를 보안 모니터링에 통합

## 🔄 지속적인 개선

### 변화하는 표준을 최신 상태로 유지
- **MCP 사양 업데이트**: 공식 MCP 사양의 변경 사항과 보안 권고를 모니터링하세요
- **위협 인텔리전스**: AI 보안 위협 피드와 취약성 데이터베이스를 구독하세요  
- **커뮤니티 참여**: MCP 보안 커뮤니티 토론과 실무 그룹에 참여하세요
- **정기 평가**: 분기별로 보안 상태를 평가하고 그에 따라 관행을 업데이트하세요

### MCP 보안에 기여하기
- **보안 연구**: MCP 보안 연구와 취약성 공개 프로그램에 기여하세요
- **모범 사례 공유**: 보안 구현 사례와 배운 점을 커뮤니티와 공유하세요
- **표준 개발**: MCP 사양 개발과 보안 표준 수립에 참여하세요
- **도구 개발**: MCP 생태계를 위한 보안 도구와 라이브러리를 개발하고 공유하세요

---

*이 문서는 2026년 9월 9일 기준 MCP 보안 모범 사례를 반영하며,
MCP 사양을 기반으로 합니다 `2026-07-28`. 보안 관행은 정기적으로
검토하여 프로토콜과 위협 환경의 변화에 맞춰야 합니다.*

## 핵심 요점

각 작업을 독립적으로 승인하고, 외부 콘텐츠를 신뢰할 수 없는 것으로 취급하며,
핸들을 보유하고 있다는 사실에 의존하지 말고 상태를 보호하세요.

## 다음 단계

- 이전: [보안 강의](./README.md)
- 선택적 다음 항목: [MCP 보안 모범 사례](./mcp-security-best-practices.md)
- 돌아가기: [보안 모듈 개요](./README.md)
- 핵심 여정 계속하기: [간단한 인증](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->