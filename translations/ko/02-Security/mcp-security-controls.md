# MCP 보안 제어

이 강의는 [MCP 사양 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**수준:** 고급 참고 자료. **예상 소요 시간:** 설정 시간 제외 40분.

**선행 학습:** 먼저 [보안 강의](./README.md) 및
[보안 모범 사례 참고 자료](./mcp-security-best-practices.md) 를 완료하세요.
토큰의 <strong>대상</strong> 은 토큰을 사용할 서비스를 식별하며, <strong>범위</strong> 는
허용되는 작업을 지정합니다. 아래의 고급 용어는 OAuth 및 요청 모델 용어를 [정의합니다](./README.md#terms-for-the-advanced-references)
YAML 블록은
실행 가능한 구성이 아니라 예시 정책입니다.

## 학습 목표

이 참고 자료를 읽은 후에는 다음을 수행할 수 있습니다.

- 요청된 작업을 권한 부여, 상태 및 콘텐츠 처리 제어에 연결합니다.
- 제어가 수행하는 작업과 별도로 검증해야 할 사항을 파악합니다.

## 제어 사용

첫 검토에서는 1~4절, 즉 요청 권한 부여, 토큰, 상태
및 신뢰할 수 없는 콘텐츠를 읽으세요. 실제 작업을 하나 선택하고 호출자,
리소스, 필요한 권한, 검증 실패 시 수행할 동작을 기록하세요.
5~9절에서는 더 복잡한 시스템을 위한 추가 프록시, 격리, 공급망 및 운영
제어를 다룹니다.

**확인:** 호출자에게 유효한 토큰이 있고 다른 사용자에게 속한 핸들이 있습니다.
서버가 해당 사용자의 데이터를 반환해도 될까요? 안 됩니다. 인증된
호출자가 해당 핸들을 사용할 권한이 있는지 확인해야 합니다. 추측하기 어려운 핸들이라고 해서
소유권이 증명되는 것은 아닙니다. 예시 YAML을 프로덕션 구성에 복사하지 마세요.

> **현행 표준:** 이 문서는 다음을 반영합니다.
> [MCP 사양 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> 및 공식
> [MCP 보안 모범 사례](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

이 제어와 함께 [현행 권한 부여 요구사항](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
및 모듈의 [요청 모델 및 OAuth 체크리스트](./README.md#secure-the-current-request-model)
를 사용하세요. 실행 가능한 [권한 부여 예제](./samples/cimd-dcr-auth/README.md)
는 최신 방식 전용 HTTP 서비스 제공 기능과 SDK 2.4.0을 사용합니다.

## 요청 경계

각 POST 요청에 대해 개별적으로 권한을 부여하세요. 예약된 요청별 `_meta`
필드와 일치하는 `MCP-Protocol-Version`, `Mcp-Method`필수 필드 및 해당되는
`Mcp-Name` 헤더를 요구하고 검증하세요. `Host` 및 존재하는 `Origin`도 검증하세요. 여기에는
프록시 뒤의 경우도 포함됩니다. 전달된 헤더는 명시적으로 신뢰하는 프록시에서 온 경우에만 신뢰하세요.
MCP에는 초기화 핸드셰이크, 세션 ID, GET 이벤트 엔드포인트 또는
세션 전체에 적용되는 권한 부여가 없습니다. `2026-07-28`.

다음 항목을 사용하세요. `server/discover` 기능에 적합합니다. 호출자에 따라 달라지는 캐시 결과는
비공개로 유지하세요. (`cacheScope: "private"`); `ttlMs` 는 최신성 힌트이지 권한 부여를 우회할 수 있는 허가가 아닙니다.
결과는 `resultType`를 사용하며, MRTR 재시도에는
`inputResponses` 및 불투명한 `requestState` 이 포함되고 원래 호출과 동일한 권한 부여
검사를 거쳐야 합니다. 민감한 상태가 변조, 사용자 간 재사용, 만료 및 재생 공격에 노출되지 않도록 보호하세요.
상태를 보호하세요.

모델 컨텍스트 프로토콜 (MCP) 은 기존 소프트웨어 보안과 AI 고유의 위협을 모두 다루는 향상된 보안 제어를 통해 크게 발전했습니다. 이 문서는 OWASP MCP Top 10 프레임워크에 부합하는 안전한 MCP 구현을 위한 포괄적인 보안 제어를 제공합니다.

## 🏔️ 실습형 보안 교육

실용적인 보안 구현을 직접 경험하려면 다음을 추천합니다. **[MCP Security Summit Workshop (Sherpa)](https://azure-samples.github.io/sherpa/)** 는 "취약 → 악용 → 수정 → 검증" 방법론을 사용해 Azure에서 MCP 서버를 보호하는 종합 가이드 탐험 과정입니다.

이 문서의 모든 보안 제어는 다음과 부합합니다. **[OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)**, 는 OWASP MCP Top 10 위험에 대한 참조 아키텍처와 Azure 전용 구현 지침을 제공합니다.

## **필수 보안 요구사항**

### **MCP 사양의 중대한 금지 사항:**

> <strong>금지</strong>: MCP 서버는 **해서는 안 됩니다** MCP 서버용으로 명시적으로 발급되지 않은 토큰을 수락
>
> <strong>금지</strong>: MCP 서버는 **해서는 안 됩니다** 상태 핸들을 보유한 것을 인증으로 간주
>
> <strong>필수</strong>: 권한 부여를 구현하는 MCP 서버는 **해야 합니다** 모든 인바운드 요청을 검증
>
> <strong>필수</strong>: 정적 타사 클라이언트 ID를 사용하는 MCP 프록시 서버는
> **해야 합니다** 권한 부여를 전달하기 전에 각 MCP 클라이언트의 동의를 얻기

---

## 1. **인증 및 권한 부여 제어**

### **외부 ID 공급자 통합**

**MCP 사양은 `2026-07-28`** MCP 서버가 인증을 외부 ID 공급자에 위임할 수 있도록 합니다. HTTP
전송의 권한 부여는 요청별로 평가되며, 로컬 stdio 서버는 자격 증명을
환경에서 가져옵니다.
대신

**해결하는 OWASP MCP 위험**: [MCP07 - 불충분한 인증 및 권한 부여](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**보안상 이점:**
1. **맞춤형 인증 위험 감소**: 직접 ID 공급자를 구현하지 않아도 됩니다. 서버는 여전히 토큰을 검증하고 권한을 적용해야 합니다.
2. **엔터프라이즈급 보안**: 고급 보안 기능을 갖춘 Microsoft Entra ID와 같은 검증된 ID 공급자를 활용합니다.
3. **중앙 집중식 ID 관리**: 사용자 수명 주기 관리, 액세스 제어 및 규정 준수 감사가 간소화됩니다.
4. **다단계 인증**: 엔터프라이즈 ID 공급자의 MFA 기능을 활용합니다.
5. **조건부 액세스 정책**: 위험 기반 액세스 제어와 적응형 인증의 이점을 활용합니다.

**구현 요구사항:**
- **클라이언트 등록**: Client ID Metadata Documents 또는
  사전 등록을 우선 사용하세요. 지원을 위해서만 폐기 예정인 Dynamic Client Registration을 사용하세요.
  호환성
- **토큰 대상 검증**: 모든 토큰이 MCP 서버용으로 명시적으로 발급되었는지 확인합니다.
- **발급자 검증**: 토큰 발급자가 예상 ID 공급자와 일치하는지 검증합니다.
- **서명 검증**: 토큰 무결성을 암호학적으로 검증합니다.
- **만료 적용**: 토큰 수명 제한을 엄격하게 적용합니다.
- **범위 검증**: 토큰에 요청된 작업에 적절한 권한이 포함되어 있는지 확인합니다.
- <strong>검색</strong>: RFC 9728 보호된 리소스 메타데이터를 게시하고 해당 메타데이터의
  URL을 `WWW-Authenticate`에 알리세요. 권한 부여 서버 메타데이터는
  검증되지 않은 토큰이 아니라 리소스에서 검색하세요.
- **권한 부여 코드 흐름**: PKCE **S256**, 및 정확한 리디렉션 URI, 그리고
  RFC 8707 `resource` 을 권한 부여 요청과 토큰 요청 모두에 적용하세요.
- **응답 발급자**: RFC 9207 값이 있으면 `iss` 발급자와 정확히 일치하는지 비교하세요.
  광고 여부와 관계없이 리디렉션 전에 기록하고, 지원한다고 알린 경우 코드 교환 전에 값이 누락되면 거부하세요.
  지원한다고 알린 경우 코드 교환 전에 누락을 거부하세요.
- **자격 증명 바인딩**: 발급자를 키로 등록 정보와 토큰을 저장하고,
  권한 부여 서버를 변경할 때 새 등록을 받으세요.
- **메타데이터 가져오기**: CIMD 및/OAuth 이그레스 허용 목록, 확인된 주소
  검증, 리디렉션 재검증 및 크기/와 시간 제한을 적용해 SSRF를 방지하세요.

### **권한 부여 로직 보안**

**중요 제어:**
- **포괄적인 권한 부여 감사**: 모든 권한 부여 결정 지점을 정기적으로 보안 검토합니다.
- **안전 실패 기본값**: 권한 부여 로직이 확정적인 결정을 내릴 수 없으면 액세스를 거부합니다.
- **권한 경계**: 권한 수준과 리소스 액세스를 명확히 분리합니다.
- **감사 로깅**: 보안 모니터링을 위해 모든 권한 부여 결정을 완전하게 기록합니다.
- **정기 액세스 검토**: 사용자 권한과 특권 할당을 주기적으로 검증합니다.

## 2. **토큰 보안 및 전달 방지 제어**

**해결하는 OWASP MCP 위험**: [MCP01 - 토큰 오용 및 비밀 노출](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **토큰 전달 방지**

**토큰 전달은 명시적으로 금지됩니다.** 중대한 보안 위험 때문에 MCP 권한 부여 사양에서

**다루는 보안 위험:**
- **제어 우회**: 속도 제한, 요청 검증 및 트래픽 모니터링과 같은 필수 보안 제어를 우회합니다.
- **책임 추적 위험**: 어떤 클라이언트와 중개자가 작업을 수행했는지 모호해져 감사와 사고 조사가 어려워질 수 있습니다.
- **프록시 기반 데이터 유출**: 악의적인 행위자가 서버를 프록시로 사용해 승인되지 않은 데이터에 액세스할 수 있습니다.
- **신뢰 경계 위반**: 토큰 출처에 대한 다운스트림 서비스의 신뢰 가정을 무너뜨립니다.
- **측면 이동**: 여러 서비스에 걸친 토큰 침해로 공격 범위가 확대될 수 있습니다.

**구현 제어:**
```yaml
Token Validation Requirements:
  audience_validation: MANDATORY
  issuer_verification: MANDATORY  
  signature_check: MANDATORY
  expiration_enforcement: MANDATORY
  scope_validation: MANDATORY
  
Token Lifecycle Management:
  rotation_frequency: "Short-lived tokens preferred"
  secure_storage: "Azure Key Vault or equivalent"
  transmission_security: "TLS 1.3 minimum"
  replay_protection: "Implemented via nonce/timestamp"
```

### **안전한 토큰 관리 패턴**

**모범 사례:**
- **수명이 짧은 토큰**: 토큰을 자주 교체해 노출 시간을 최소화합니다.
- **적시 발급**: 특정 작업에 필요한 경우에만 토큰을 발급합니다.
- **안전한 저장소**: 하드웨어 보안 모듈 (HSM) 또는 안전한 키 보관소를 사용합니다.
- **토큰 바인딩**: 토큰 대상과 발급자가 의도된 MCP
  리소스, 클라이언트 및 작업에 맞는지 검증합니다.
- **모니터링 및 경보**: 토큰 오용 또는 무단 액세스 패턴을 실시간으로 탐지합니다.

## 3. **애플리케이션 상태 보안 제어**

### **상태 핸들 탈취 방지**

**대응하는 공격 벡터:**
- **핸들 추측**: 예측 가능한 식별자는 다른 호출자의 상태를 노출합니다.
- **사용자 간 재사용**: 도난당한 핸들이 다른 ID와 함께 사용됩니다.
- **암묵적 권한 부여**: 핸들 보유를 잘못해서
  액세스 증거로 간주합니다.

**상태 핸들 제어:**

```yaml
State Handle Generation:
  randomness_source: "Cryptographically secure RNG"
  entropy_bits: 128 # Minimum recommended
  format: "Base64url encoded"
  predictability: "MUST be non-deterministic"

State Binding:
  user_binding: "Bind server-side to the authenticated principal"
  authorization: "Recheck on every request"
  client_input: "Never trust a client-supplied user ID"
  
State Lifecycle:
  expiration: "Configurable timeout policies"
  rotation: "After privilege escalation events"
  invalidation: "Immediate on security events"
  cleanup: "Automated expired state removal"
```

**전송 보안:**
- **HTTPS 적용**: 원격 HTTP 전송에는 HTTPS를 요구합니다.
- **자격 증명 처리**: 모든 HTTP 요청에서 권한 부여 정보를 보내고 검증합니다.
- **stdio 격리**: 프로세스 격리 및
  환경 자격 증명 제어를 통해 로컬 stdio 서버를 보호합니다.

### **상태 유지 및 무상태 고려 사항**

MCP `2026-07-28` 는 프로토콜 계층에서 무상태입니다. 애플리케이션은 여전히
한 도구 호출에서 명시적인 핸들을 반환하고 이후 호출에서 이를 일반 인수로
받아 상태를 유지할 수 있습니다.

- 특정 전송 연결과 독립적으로 상태를 저장합니다.
- 서버 측에서 상태 핸들을 인증된 주체에 바인딩합니다.
- 핸들은 전달자 자격 증명이 아니라 이름으로 취급합니다.
- 오래된 핸들의 만료 및 복구 동작을 정의합니다.

## 4. **AI 특화 보안 제어**

**해결하는 OWASP MCP 위험**:
- [MCP06 - 의도 흐름 변조](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - 도구 오염](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - 명령 삽입 및 실행](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **프롬프트 삽입 방어**

**Microsoft Prompt Shields 통합:**
```yaml
Detection Mechanisms:
  - "Advanced ML-based instruction detection"
  - "Contextual analysis of external content"
  - "Real-time threat pattern recognition"
  
Protection Techniques:
  - "Spotlighting trusted vs untrusted content"
  - "Delimiter systems for content boundaries"  
  - "Data marking for content source identification"
  
Integration Points:
  - "Azure Content Safety service"
  - "Real-time content filtering"
  - "Threat intelligence updates"
```

**구현 제어:**

- **입력 검증**: 인수에 스키마와 비즈니스 제약 조건을 적용하고,
  도구 출력, 검색된 콘텐츠 및 메타데이터를 신뢰할 수 없는 데이터로 취급합니다. 이를
  지침이나 권한으로 취급하지 마세요.
- **콘텐츠 경계 정의**: 시스템 지침과 사용자 콘텐츠를 명확히 분리합니다.
- **지침 계층 구조**: 서로 충돌하는 지침에 올바른 우선순위 규칙을 적용합니다.
- **출력 모니터링**: 잠재적으로 유해하거나 조작된 출력을 탐지합니다.

### **도구 오염 방지**

**도구 보안 프레임워크:**
```yaml
Tool Definition Protection:
  validation:
    - "Schema validation against expected formats"
    - "Content analysis for malicious instructions" 
    - "Parameter injection detection"
    - "Hidden instruction identification"
  
  integrity_verification:
    - "Cryptographic hashing of tool definitions"
    - "Digital signatures for tool packages"
    - "Version control with change auditing"
    - "Tamper detection mechanisms"
  
  monitoring:
    - "Real-time change detection"
    - "Behavioral analysis of tool usage"
    - "Anomaly detection for execution patterns"
    - "Automated alerting for suspicious modifications"
```

**동적 도구 관리:**
- **승인 워크플로**: 도구 수정에 대한 명시적인 사용자 동의
- **롤백 기능**: 이전 도구 버전으로 되돌릴 수 있는 기능
- **변경 감사**: 도구 정의 수정 내역 전체
- **위험 평가**: 도구 보안 상태 자동 평가

## 5. **혼란스러운 대리인 공격 방지**

### **OAuth 프록시 보안**

**공격 방지 제어:**
```yaml
Client Registration:
  preferred_methods:
    - "Pre-registration when client and server have an existing relationship"
    - "Client ID Metadata Documents for clients without prior registration"
  compatibility_fallback:
    - "Dynamic Client Registration only when CIMD is unavailable"
    - "Consent bypass prevention mechanisms"  
    - "Cookie-based consent validation"
    - "Redirect URI strict validation"
    
  authorization_flow:
    - "PKCE implementation (OAuth 2.1)"
    - "State parameter validation"
    - "Authorization code binding"
    - "Nonce verification for ID tokens"
```

**구현 요구사항:**
- **클라이언트 등록**: 사전 등록 또는 Client ID Metadata
  Documents를 우선 사용합니다. Dynamic Client Registration은 호환성 대안으로 취급하세요.
- **사용자 동의 확인**: 정적 타사 클라이언트
  ID를 사용하는 MCP 프록시는 권한 부여를 전달하기 전에 클라이언트별 동의를 받아야 합니다.
- **리디렉션 URI 검증**: 허용 목록 기반의 엄격한 리디렉션 대상 검증
- **권한 부여 코드 보호**: 단 한 번만 사용할 수 있고 수명이 짧은 코드
- **클라이언트 ID 검증**: 클라이언트 자격 증명과 메타데이터를 견고하게 검증

## 6. **도구 실행 보안**

### **샌드박싱 및 격리**

**컨테이너 기반 격리:**
```yaml
Execution Environment:
  containerization: "Docker/Podman with security profiles"
  resource_limits:
    cpu: "Configurable CPU quotas"
    memory: "Memory usage restrictions"
    disk: "Storage access limitations"
    network: "Network policy enforcement"
  
  privilege_restrictions:
    user_context: "Non-root execution mandatory"
    capability_dropping: "Remove unnecessary Linux capabilities"
    syscall_filtering: "Seccomp profiles for syscall restriction"
    filesystem: "Read-only root with minimal writable areas"
```

**프로세스 격리:**
- **별도의 프로세스 컨텍스트**: 각 도구 실행을 격리된 프로세스 공간에서 수행
- **프로세스 간 통신**: 검증을 포함한 안전한 IPC 메커니즘
- **프로세스 모니터링**: 런타임 동작 분석 및 이상 탐지
- **리소스 제한**: CPU, 메모리 및 I/O 작업에 대한 엄격한 제한

### **최소 권한 구현**

**권한 관리:**
```yaml
Access Control:
  file_system:
    - "Minimal required directory access"
    - "Canonicalize paths and enforce a filesystem jail, including symlinks"
    - "Read-only access where possible"
    - "Temporary file cleanup automation"
    
  network_access:
    - "Explicit allowlist for external connections"
    - "DNS resolution restrictions" 
    - "Port access limitations"
    - "SSL/TLS certificate validation"
  
  system_resources:
    - "No administrative privilege elevation"
    - "Limited system call access"
    - "No hardware device access"
    - "Restricted environment variable access"
```

## 7. **공급망 보안 제어**

**해결하는 OWASP MCP 위험**: [MCP04 - 소프트웨어 공급망 공격 및 종속성 변조](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **종속성 검증**

**포괄적인 구성 요소 보안:**
```yaml
Software Dependencies:
  scanning: 
    - "Automated vulnerability scanning (GitHub Advanced Security)"
    - "License compliance verification"
    - "Known vulnerability database checks"
    - "Malware detection and analysis"
  
  verification:
    - "Package signature verification"
    - "Checksum validation"
    - "Provenance attestation"
    - "Software Bill of Materials (SBOM)"

AI Components:
  model_verification:
    - "Model provenance validation"
    - "Training data source verification" 
    - "Model behavior testing"
    - "Adversarial robustness assessment"
  
  service_validation:
    - "Third-party API security assessment"
    - "Service level agreement review"
    - "Data handling compliance verification"
    - "Incident response capability evaluation"
```

### **지속적인 모니터링**

**공급망 위협 탐지:**
- **종속성 상태 모니터링**: 모든 종속성의 보안 문제를 지속적으로 평가합니다.
- **위협 인텔리전스 통합**: 새로운 공급망 위협에 관한 실시간 업데이트
- **동작 분석**: 외부 구성 요소의 비정상 동작 탐지
- **자동 대응**: 침해된 구성 요소를 즉시 격리합니다.

## 8. **모니터링 및 탐지 제어**

**해결하는 OWASP MCP 위험**: [MCP08 - 감사 및 원격 분석 부족](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **보안 정보 및 이벤트 관리 (SIEM)**

**포괄적인 로깅 전략:**
```yaml
Authentication Events:
  - "All authentication attempts (success/failure)"
  - "Token issuance and validation events"
  - "Application state handle creation, expiry, and revocation"
  - "Authorization decisions and policy evaluations"

Tool Execution:
  - "Tool name and authorization outcome, with sensitive parameters redacted"
  - "Execution duration and resource usage"
  - "Content analysis outcome without raw sensitive output"
  - "Error conditions and exception handling"

Security Events:
  - "Potential prompt injection attempts"
  - "Tool poisoning detection events"
  - "Cross-principal state handle use"
  - "Unusual access patterns and anomalies"
```

### **실시간 위협 탐지**

**행동 분석:**
- **사용자 행동 분석 (UBA)**: 비정상적인 사용자 접근 패턴 탐지
- **엔터티 행동 분석 (EBA)**: MCP 서버 및 도구 동작 모니터링
- **머신러닝 이상 탐지**: AI 기반 보안 위협 식별
- **위협 인텔리전스 상관 분석**: 관찰된 활동을 알려진 공격 패턴과 대조

## 9. **사고 대응 및 복구**

### **자동화된 대응 기능**

**즉각적인 대응 조치:**
```yaml
Threat Containment:
  access_containment:
    - "Revoke affected credentials and application state handles"
    - "Account lockout procedures"
    - "Access privilege revocation"
  
  system_isolation:
    - "Network segmentation activation"
    - "Service isolation protocols"
    - "Communication channel restriction"

Recovery Procedures:
  credential_rotation:
    - "Automated token refresh"
    - "API key regeneration"
    - "Certificate renewal"
  
  system_restoration:
    - "Clean state restoration"
    - "Configuration rollback"
    - "Service restart procedures"
```

### **포렌식 기능**

**조사 지원:**
- **감사 추적 기록 보존**: 암호학적 무결성을 갖춘 변경 불가능한 로깅
- **증거 수집**: 관련 보안 아티팩트 자동 수집
- **타임라인 재구성**: 보안 사고로 이어진 이벤트의 상세한 순서
- **영향 평가**: 침해 범위 및 데이터 노출 평가

## **주요 보안 아키텍처 원칙**

### **심층 방어**
- **다중 보안 계층**: 보안 아키텍처에서 단일 장애 지점 제거
- **중복 제어**: 중요 기능에 중첩 적용되는 보안 조치
- **안전 장치**: 시스템에서 오류나 공격이 발생했을 때 적용되는 안전한 기본값

### **제로 트러스트 구현**
- **절대 신뢰하지 말고 항상 검증**: 모든 엔터티 및 요청의 지속적인 검증
- **최소 권한 원칙**: 모든 구성 요소에 최소한의 접근 권한 부여
- **마이크로 세분화**: 세분화된 네트워크 및 접근 제어

### **지속적인 보안 발전**
- **위협 환경에 대한 적응**: 새롭게 등장하는 위협에 대응하기 위한 정기 업데이트
- **보안 제어의 효과**: 제어의 지속적인 평가 및 개선
- **사양 준수**: 변화하는 MCP 보안 표준에 부합

---

## **구현 리소스**

### **공식 MCP 문서**
- [MCP 사양 (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP 보안 모범 사례](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [MCP 권한 부여 사양](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **OWASP MCP 보안 리소스**
- [OWASP MCP Azure 보안 가이드](https://microsoft.github.io/mcp-azure-security-guide/) - Azure 구현을 포함한 포괄적인 OWASP MCP Top 10
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - 공식 OWASP MCP 보안 위험
- [MCP 보안 서밋 워크숍 (Sherpa)](https://azure-samples.github.io/sherpa/) - Azure에서 MCP를 위한 실습형 보안 교육

### **Microsoft 보안 솔루션**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **보안 표준**
- [OAuth 2.0 보안 모범 사례 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [대규모 언어 모델을 위한 OWASP Top 10](https://genai.owasp.org/)
- [NIST 사이버 보안 프레임워크](https://www.nist.gov/cyberframework)

---

> **중요:** 이러한 보안 제어는 MCP 사양을 반영합니다
> `2026-07-28`. 표준은 계속 발전하므로 항상 다음을 기준으로 확인하세요:
> [최신 공식 문서](https://modelcontextprotocol.io/specification/2026-07-28/)
> 표준은 계속 발전합니다.

## 핵심 요점

각 신뢰 경계에 맞는 제어를 선택한 다음 구현을 검증하세요;
예시 정책 목록은 강제 적용을 대신할 수 없습니다.

## 다음 단계

- 이전: [MCP 보안 모범 사례](./mcp-security-best-practices.md)
- 돌아가기: [보안 강의](./README.md)
- 핵심 학습 과정 계속하기: [간단한 인증](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**면책 조항**:
이 문서는 AI 번역 서비스 [Co-op Translator](https://github.com/Azure/co-op-translator)를 사용하여 번역되었습니다. 정확성을 기하기 위해 노력하고 있으나, 자동 번역은 오류나 부정확한 부분이 있을 수 있음을 유의하시기 바랍니다. 원본 문서의 원어본이 권위 있는 자료로 간주되어야 합니다. 중요한 정보의 경우, 전문가의 인간 번역을 권장합니다. 이 번역 사용으로 인해 발생하는 오해나 잘못된 해석에 대해 당사는 책임을 지지 않습니다.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->