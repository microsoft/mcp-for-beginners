# MCP 보안 모범 사례

이 강의는 [MCP 사양 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**수준:** 중급~고급 참고 자료입니다. **예상 소요 시간:** 30분이며,
설정 시간은 제외합니다.

**선행 학습:** 먼저 [보안 강의](./README.md) 를 완료하세요.
**JWT** 는 클레임을 담는 토큰 형식입니다. 대상(audience)은 토큰을 사용할 서버를 지정하고, 범위(scope)는 허용된 작업을 지정합니다.
서비스를 나타내며 범위는 허용된 작업을 나타냅니다.
[고급 용어](./README.md#terms-for-the-advanced-references) 에서는 MRTR,
PKCE 및 클라이언트 등록을 설명합니다.

## 학습 목표

이 참고 자료를 읽고 나면 다음을 수행할 수 있습니다.

- 토큰 검증, 상태 소유권, 도구 콘텐츠 검사를 구분합니다.
- 서버 검토에 적용할 보안 체크리스트 섹션을 선택합니다.

## 검토 경로 선택

토큰 보안, 상태 핸들, AI 관련 위협 및 권한
(섹션 1~4)를 먼저 살펴보세요. 섹션 5~12는 선택적인 운영 및 엔터프라이즈
관행을 다룹니다. 각 제어 항목에 대해 이를 적용하는 구성 요소와 검토할
증거를 식별하세요. 체크리스트만으로는 서버를 보호할 수 없습니다.

**확인:** 호출자가 다른 서버용으로 유효한 토큰을 제시한다면 이
서버는 이를 수락해야 할까요? 아니요. 토큰은 이 서버용으로 발급되어야 하며
필수 범위를 비롯한 서버의 권한 부여 요구 사항을 충족해야 합니다.

> **중요:** 이 문서는 다음을 반영합니다:
> [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> 및 공식
> [MCP 보안 모범 사례](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

다음을 따르세요: [권한 부여 사양](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
및 [최신 요청 모델 체크리스트](./README.md#secure-the-current-request-model).
다음을 사용하세요: [실행 가능한 권한 부여 샘플](./samples/cimd-dcr-auth/README.md) 을 사용해
요청마다 JWT를 검증하고 작업별 범위를 적용하는 방법을 연습하세요.

## 현재 프로토콜 경계

MCP `2026-07-28` 는 상태 비저장 방식입니다. `initialize`, 프로토콜 세션 헤더 또는
독립적인 GET 스트림은 없습니다. `server/discover` 를 사용해 기능을 검색하고
예약된 `_meta` 필드를 모든 요청에 포함해 전송하세요. HTTP에서는 버전,
메서드 및 명명된 작업을 `MCP-Protocol-Version`, `Mcp-Method`에 반영하고
`Mcp-Name`도 반영하세요. `Host` 와 존재하는 `Origin`.

을 검증하세요. 결과에는 `resultType`가 포함됩니다. 호출자별 캐시 힌트는 비공개로 유지하고
캐시된 읽기 작업도 다시 권한을 확인하세요. 추가 입력에는 독립적인 서버 시작 요청이 아니라 MRTR을 사용합니다. 무결성 보호된
를 `requestState` 와 연결하세요.
호출자, 원래 작업 및 만료 시각에 연결하고, 재시도 시 권한을 다시 확인하며
필요한 경우 일회용으로 적용하세요.

## 🏔️ 실습형 보안 교육

실제 구현 경험을 위해 다음을 추천합니다: **[MCP Security Summit 워크숍 (Sherpa)](https://azure-samples.github.io/sherpa/)** — Azure에서 MCP 서버를 보호하는 포괄적인 안내형 여정입니다. 이 워크숍에서는 "취약점 발견 → 악용 → 수정 → 검증" 방법론을 통해 OWASP MCP Top 10의 모든 위험을 다룹니다.

이 문서의 모든 관행은 다음과 일치합니다: **[OWASP MCP Azure 보안 가이드](https://microsoft.github.io/mcp-azure-security-guide/)** Azure별 구현 지침을 참고하세요.

## MCP 구현을 위한 필수 보안 관행

Model Context Protocol에는 기존 소프트웨어 보안을
넘어서는 고유한 보안 문제가 있습니다. 이러한 관행은 기본적인
요구 사항과 프롬프트 인젝션, 도구 포이즈닝, 상태 핸들
하이재킹, 혼동된 대리인 문제 및 토큰
전달 취약점을 비롯한 MCP 고유의 위협을 다룹니다.

### **필수 보안 요구 사항** 

**MCP 사양의 핵심 요구 사항:**

> **해서는 안 됩니다**: MCP 서버는 **해서는 안 됩니다** MCP 서버용으로 명시적으로 발급되지 않은 토큰을 수락
> 
> **해야 합니다**: 권한 부여를 구현하는 MCP 서버는 **해야 합니다** 모든 인바운드 요청을 검증
>  
> **해서는 안 됩니다**: MCP 서버는 **해서는 안 됩니다** 상태 핸들을 가지고 있다는 사실을 인증으로 간주
>
> **해야 합니다**: 정적인 타사 클라이언트 ID를 사용하는 MCP 프록시 서버는 **해야 합니다**
> 권한 부여를 전달하기 전에 각 MCP 클라이언트의 동의를 받아야

---

## 1. **토큰 보안 및 인증**

**인증 및 권한 부여 제어:**
   - **엄격한 권한 부여 검토**: 의도한 사용자와 클라이언트만 리소스에 접근할 수 있도록 MCP 서버의 권한 부여 로직을 종합적으로 감사합니다.
   - **외부 ID 공급자 통합**: 사용자 지정 인증을 구현하지 말고 Microsoft Entra ID와 같은 검증된 ID 공급자를 사용합니다.
   - **토큰 대상 검증**: 토큰이 MCP 서버용으로 명시적으로 발급되었는지 항상 검증합니다. 업스트림 토큰은 절대 수락하지 마세요.
   - **적절한 토큰 수명 주기**: 안전한 토큰 교체 및 만료 정책을 구현하고 토큰 재생 공격을 방지합니다.
   - **리소스 검색**: RFC 9728 메타데이터와 `resource_metadata`
     챌린지를 게시하고, 권한 부여 및 토큰 요청에 RFC 8707 `resource` 을 포함합니다.
   - **발급자 바인딩**: 등록 정보와 토큰을 발급자별로 저장하고
     새로 선택한 권한 부여 서버에 다시 등록합니다.

**보호된 토큰 저장소:**
   - 모든 비밀 정보에 Azure Key Vault 또는 이와 유사한 보안 자격 증명 저장소를 사용합니다.
   - 저장 중이거나 전송 중인 토큰을 암호화합니다.
   - 자격 증명을 정기적으로 교체하고 무단 접근 여부를 모니터링합니다.

## 2. **상태 핸들 및 전송 보안**

**애플리케이션 상태 보안 관행:**

- **불투명 상태 핸들**: 요청 간에 이어지는 애플리케이션 상태에
   안전하고 비결정적인 핸들을 사용합니다.
- **사용자별 바인딩**: 핸들을 인증된 주체에 서버 측에서 바인딩하고
   다른 사용자가 재사용하면 거부합니다.
- **수명 주기 관리**: 취약성 노출
   기간을 제한하도록 핸들을 만료시키고 폐기합니다.
- **요청별 권한 부여**: 상태 핸들을 인증으로 간주하지 말고, 이를 제시하는
   모든 요청에 대해 권한을 확인합니다.

**전송 계층 보안:**

- 프로덕션의 원격 HTTP 전송에는 HTTPS를 요구합니다.
- 로컬 stdio 서버에는 프로세스 격리와 환경 자격 증명을 사용합니다.
- 적절한 인증서 교체 및 검증과 함께 최신 TLS를 구성합니다.

## 3. **AI 관련 위협 방어** 🤖

**프롬프트 인젝션 방어:**
   - **Microsoft Prompt Shields**: 악의적인 지시를 고급 탐지 및 필터링하도록 AI Prompt Shields를 배포합니다.
   - **입력 검증**: 인수를 검증하고 권한을 적용합니다. 입력 검증만으로 모든 프롬프트 인젝션이나 혼동된 대리인 공격을 방지할 수는 없습니다.
   - **콘텐츠 경계**: 도구 출력, 리소스 텍스트 및 메타데이터를
     신뢰할 수 없는 데이터로 취급합니다. 구분 기호와 분류기는 권한 제어 수단이 아닙니다.

**도구 포이즈닝 방지:**
   - **도구 메타데이터 검증**: 도구 정의의 무결성을 확인하고 예상치 못한 변경을 모니터링합니다.
   - **동적 도구 모니터링**: 런타임 동작을 모니터링하고 예상치 못한 실행 패턴에 대한 알림을 설정합니다.
   - **승인 워크플로**: 도구 수정 및 기능 변경에는 사용자의 명시적인 승인을 요구합니다.

## 4. **접근 제어 및 권한**

**최소 권한 원칙:**
   - MCP 서버에 의도한 기능에 필요한 최소 권한만 부여합니다.
   - 역할 기반 접근 제어를 구현합니다. (RBAC) 을 세분화된 권한과 함께 적용합니다.
   - 권한을 정기적으로 검토하고 권한 상승 여부를 지속적으로 모니터링합니다.

**런타임 권한 제어:**
   - 리소스 고갈 공격을 방지하도록 리소스 한도를 적용합니다.
   - 도구 실행 환경에 컨테이너 격리를 사용합니다.  
   - 경로를 정규화하고 심볼릭 링크를 확인한 뒤 파일 시스템 접근을 격리합니다.
     명시적인 경로 인수와 리소스 URI만으로는 권한이 부여되지 않습니다.
   - 관리 기능에는 적시 접근을 구현합니다.

## 5. **콘텐츠 안전 및 모니터링**

**콘텐츠 안전 구현:**
   - **Azure Content Safety 통합**: Azure Content Safety를 사용해 유해 콘텐츠, 탈옥 시도 및 정책 위반을 탐지합니다.
   - **행동 분석**: MCP 서버 및 도구 실행의 이상 징후를 탐지하도록 런타임 행동 모니터링을 구현합니다.
   - **종합적인 로깅**: 모든 인증 시도, 도구 호출 및 보안 이벤트를 변조 방지 기능이 있는 안전한 저장소에 기록합니다.

**지속적인 모니터링:**
   - 의심스러운 패턴과 무단 접근 시도를 실시간으로 알립니다.  
   - 중앙 집중식 보안 이벤트 관리를 위해 SIEM 시스템과 통합합니다.
   - MCP 구현을 정기적으로 보안 감사하고 침투 테스트를 실시합니다.

## 6. **공급망 보안**

**구성 요소 검증:**
   - **종속성 검사**: 모든 소프트웨어 종속성과 AI 구성 요소에 자동화된 취약성 검사를 사용합니다.
   - **출처 검증**: 모델, 데이터 소스 및 외부 서비스의 출처, 라이선스 및 무결성을 검증합니다.
   - **서명된 패키지**: 암호화 서명된 패키지를 사용하고 배포 전에 서명을 검증합니다.

**보안 개발 파이프라인:**
   - **GitHub Advanced Security**: 비밀 정보 검사, 종속성 분석 및 CodeQL 정적 분석을 구현합니다.
   - **CI/CD 보안**: 자동화된 배포 파이프라인 전반에 보안 검증을 통합합니다.
   - **아티팩트 무결성**: 배포된 아티팩트 및 구성을 암호화 방식으로 검증합니다.

## 7. **OAuth 보안 및 혼동된 대리인 방지**

**OAuth 2.1 구현:**

- **PKCE**: 다음과 함께 인증 코드 흐름을 사용합니다: **S256**
- **클라이언트 등록**: Client ID Metadata Documents 또는
  사전 등록을 우선 사용합니다. 사용이 중단된 Dynamic Client Registration은
  호환성 대안으로만 사용합니다.
- **명시적 동의**: 정적인 타사 클라이언트 ID를 사용하는 MCP 프록시는
  권한 부여를 전달하기 전에 각 MCP 클라이언트의 동의를 받아야 합니다.
- **리디렉션 URI 검증**: 리디렉션 URI와 클라이언트 ID를 정확히 확인해야 합니다.
- **응답 발급자**: RFC 9207 발급자가 존재하면 `iss` 리디렉션 전에 기록된
  검증된 발급자와 정확히 일치하는지 비교합니다. 광고 여부와는 무관합니다.
  누락된 `iss` 발급자 지원을 광고한 경우 코드 교환 전에 거부합니다.
- **CIMD 및 검색 SSRF**: 메타데이터 ID와 리디렉션 URI를 검증합니다.
  송신 트래픽, 확인된 IP, 리디렉션, DNS 변경, 응답 크기 및
  시간 제한을 제약합니다. HTTPS URL이라고 해서 가져와도 안전하다고 가정하지 마세요.

### 레거시 참고 사항

[Roots, Sampling, Logging 및 DCR은 폐기 예정이며](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
이번 개정판에서 삭제된 것은 아닙니다. 격리 환경에서 명시적인 경로 인수를 사용하고,
공급자 API를 직접 사용하며, stderr 및/OpenTelemetry, CIMD 또는 사전 등록을 사용하세요.
프로토콜 로깅을 유지한다면 각 요청의 `io.modelcontextprotocol/logLevel` 에
를 설정하고 `_meta`지속적인 로깅 수준 설정은 사용하지 마세요.

**프록시 보안:**

- 정적 클라이언트 ID 악용을 통한 권한 부여 우회를 방지합니다.
- 타사 API 접근을 위한 적절한 동의 워크플로를 구현합니다.
- 권한 부여 코드 탈취 및 무단 API 접근을 모니터링합니다.

## 8. **사고 대응 및 복구**

**신속한 대응 기능:**
   - **자동화된 대응**: 자격 증명 교체 및 위협 억제를 위한 자동화된 시스템을 구현합니다.
   - **롤백 절차**: 정상 작동이 확인된 구성 및 구성 요소로 신속하게 되돌릴 수 있어야 합니다.
   - **포렌식 기능**: 사고 조사를 위한 상세한 감사 추적 및 로깅을 제공합니다.

**소통 및 조정:**
   - 보안 사고에 대한 명확한 에스컬레이션 절차
   - 조직의 사고 대응 팀과 통합
   - 정기적인 보안 사고 시뮬레이션 및 도상 훈련

## 9. **규정 준수 및 거버넌스**

**규정 준수:**
   - MCP 구현이 업계별 요구 사항을 충족하는지 확인합니다. (GDPR, HIPAA, SOC 2)
   - AI 데이터 처리에 데이터 분류 및 개인정보 보호 제어를 구현합니다.
   - 규정 준수 감사를 위한 종합적인 문서를 유지합니다.

**변경 관리:**
   - 모든 MCP 시스템 수정에 공식적인 보안 검토 절차를 적용합니다.
   - 구성 변경에 버전 관리 및 승인 워크플로를 적용합니다.
   - 정기적으로 규정 준수를 평가하고 격차를 분석합니다.

## 10. **고급 보안 제어**

**제로 트러스트 아키텍처:**
   - **절대 신뢰하지 말고 항상 검증**: 사용자, 장치 및 연결을 지속적으로 검증합니다.
   - **마이크로 세분화**: 개별 MCP 구성 요소를 격리하는 세분화된 네트워크 제어
   - **조건부 액세스**: 현재 상황 및 동작에 따라 조정되는 위험 기반 접근 제어

**런타임 애플리케이션 보호:**
   - **런타임 애플리케이션 자체 보호 (RASP)**: 실시간 위협 탐지를 위해 RASP 기법을 배포합니다.
   - **애플리케이션 성능 모니터링**: 공격을 나타낼 수 있는 성능 이상을 모니터링합니다.
   - **동적 보안 정책**: 현재 위협 환경에 따라 조정되는 보안 정책을 구현합니다.

## 11. **Microsoft 보안 에코시스템 통합**

**종합적인 Microsoft 보안:**
   - **Microsoft Defender for Cloud**: MCP 워크로드를 위한 클라우드 보안 태세 관리
   - **Azure Sentinel**: 고급 위협 탐지를 위한 클라우드 네이티브 SIEM 및 SOAR 기능
   - **Microsoft Purview**: AI 워크플로 및 데이터 소스를 위한 데이터 거버넌스 및 규정 준수

**ID 및 액세스 관리:**
   - **Microsoft Entra ID**: 조건부 액세스 정책을 적용하는 엔터프라이즈 ID 관리
   - **Privileged Identity Management (PIM)**: 관리 기능을 위한 적시 접근 및 승인 워크플로
   - **Identity Protection**: 위험 기반 조건부 액세스 및 자동화된 위협 대응

## 12. **지속적인 보안 발전**

**최신 상태 유지:**
   - **사양 모니터링**: MCP 사양 업데이트 및 보안 지침 변경 사항을 정기적으로 검토합니다.
   - **위협 인텔리전스**: AI 관련 위협 피드 및 침해 지표를 통합합니다.
   - **보안 커뮤니티 참여**: MCP 보안 커뮤니티와 취약성 공개 프로그램에 적극적으로 참여합니다.

**적응형 보안:**
   - **머신 러닝 보안**: 새로운 공격 패턴을 식별하기 위해 ML 기반 이상 탐지를 사용합니다.
   - **예측 보안 분석**: 선제적인 위협 식별을 위해 예측 모델을 구현합니다.
   - **보안 자동화**: 위협 인텔리전스 및 사양 변경을 바탕으로 보안 정책 업데이트를 자동화합니다.

---

## **핵심 보안 리소스**

### **공식 MCP 문서**
- [MCP 사양 (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP 보안 모범 사례](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP 권한 부여 사양](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP 보안 자료**
- [OWASP MCP Azure 보안 가이드](https://microsoft.github.io/mcp-azure-security-guide/) - Azure 구현 방법을 포함한 포괄적인 OWASP MCP Top 10
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - OWASP의 공식 MCP 보안 위험
- [MCP Security Summit 워크숍 (Sherpa)](https://azure-samples.github.io/sherpa/) - Azure에서 MCP를 위한 실습형 보안 교육

### **Microsoft 보안 솔루션**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Microsoft Entra ID 보안](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **보안 표준**
- [OAuth 2.0 보안 모범 사례 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [대규모 언어 모델을 위한 OWASP Top 10](https://genai.owasp.org/)
- [NIST AI 위험 관리 프레임워크](https://www.nist.gov/itl/ai-risk-management-framework)

### **구현 가이드**
- [Azure API Management MCP 인증 게이트웨이](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [MCP 서버에서의 Microsoft Entra ID](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **보안 안내:** MCP 보안 관행은 빠르게 변화하므로 구현 전에
> 최신 [MCP 사양](https://modelcontextprotocol.io/specification/2026-07-28/)
> 및 [공식 보안 문서](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> 를 반드시 확인하세요.

## 핵심 요점

토큰 유효성 검사, 액세스 결정, 상태 소유권 확인 및 콘텐츠
검사는 서로 다른 경계를 보호합니다. 어느 하나도 다른 항목을 대체하지 않습니다.

## 다음 단계

- 이전: [보안 빠른 참조](./mcp-best-practices.md)
- 선택적 다음 단계: [MCP 보안 제어](./mcp-security-controls.md)
- 돌아가기: [보안 모듈 개요](./README.md)
- 핵심 과정 계속하기: [간단한 인증](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->