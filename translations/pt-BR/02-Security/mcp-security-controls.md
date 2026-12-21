# Controles de segurança do MCP

Esta lição tem como alvo a [Especificação MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nível:** Referência avançada. **Tempo estimado:** 40 minutos, sem contar a configuração.

**Pré-requisitos:** Conclua primeiro a [lição de segurança](./README.md) e a
[referência de práticas recomendadas de segurança](./mcp-security-best-practices.md) .
O **público-alvo** de um token identifica o serviço a que ele se destina; um **escopo** indica uma
operação permitida. Os [termos avançados](./README.md#terms-for-the-advanced-references)
definem os termos de OAuth e do modelo de requisição usados abaixo. Os blocos YAML são
políticas ilustrativas, não configurações executáveis.

## Objetivos de aprendizagem

Após ler esta referência, você poderá:

- Relacionar uma operação solicitada aos controles de autorização, estado e tratamento de conteúdo.
- Identificar o que um controle faz e o que ainda precisa de verificação independente.

## Uso dos controles

Para uma primeira revisão, leia as seções 1–4: autorização de requisições, tokens, estado,
e conteúdo não confiável. Escolha uma operação real e registre o chamador, o
recurso, a permissão necessária e o que acontece quando a verificação falha.
As seções 5–9 abordam controles adicionais de proxy, isolamento, cadeia de suprimentos e operações
para sistemas mais complexos.

**Verificação:** Um chamador tem um token válido e um identificador pertencente a outro usuário.
O servidor pode retornar os dados desse usuário? Não. Ele precisa verificar se o
chamador autenticado está autorizado a usar esse identificador; um identificador difícil de adivinhar não comprova
a titularidade. Não copie o YAML ilustrativo para uma configuração de produção.

> **Padrão atual:** Este documento reflete a
> [Especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> e as
> [Práticas recomendadas de segurança do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Use os [requisitos de autorização atuais](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
e a [lista de verificação do modelo de requisição e OAuth](./README.md#secure-the-current-request-model)
do módulo junto com estes controles. O [exemplo executável de autorização](./samples/cimd-dcr-auth/README.md)
usa o SDK 2.4.0 com atendimento HTTP somente moderno.

## Limites das requisições

Autorize cada POST de forma independente. Exija os campos reservados por requisição `_meta`
e correspondentes `MCP-Protocol-Version`, `Mcp-Method`, além dos cabeçalhos
`Mcp-Name` aplicáveis. Valide `Host` e um `Origin`presente, inclusive atrás de um
proxy; confie em cabeçalhos encaminhados apenas de um proxy explicitamente confiável.
Não há handshake de inicialização, ID de sessão, endpoint de eventos GET nem
concessão de permissão para toda a sessão no MCP `2026-07-28`.

Use `server/discover` para recursos. Mantenha privados os resultados armazenados em cache que dependem do chamador
; (`cacheScope: "private"`); `ttlMs` é uma indicação de atualização, não uma permissão
para ignorar a autorização. Os resultados usam `resultType`; as novas tentativas de MRTR carregam
`inputResponses` e valores opacos `requestState` e precisam das mesmas verificações de autorização
que a chamada original. Proteja o estado confidencial contra adulteração,
reutilização entre usuários, expiração e repetição.

O Model Context Protocol ((MCP)) amadureceu significativamente, com controles de segurança aprimorados que abordam tanto a segurança tradicional de software quanto ameaças específicas de IA. Este documento apresenta controles de segurança abrangentes para implementações seguras do MCP, alinhados ao framework OWASP MCP Top 10.

## 🏔️ Treinamento prático de segurança

Para adquirir experiência prática na implementação de segurança, recomendamos o **[Workshop MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** — uma expedição guiada abrangente para proteger servidores MCP no Azure usando a metodologia “vulnerável → explorar → corrigir → validar”.

Todos os controles de segurança deste documento estão alinhados ao **[Guia de segurança do MCP no Azure da OWASP](https://microsoft.github.io/mcp-azure-security-guide/)**, , que fornece arquiteturas de referência e orientações de implementação específicas do Azure para os riscos do OWASP MCP Top 10.

## **REQUISITOS OBRIGATÓRIOS de segurança**

### **Proibições críticas da especificação MCP:**

> **PROIBIDO**: servidores MCP **NÃO DEVEM** aceitar tokens que não tenham sido emitidos explicitamente para o servidor MCP
>
> **PROIBIDO**: servidores MCP **NÃO DEVEM** tratar a posse de um identificador de estado como autenticação
>
> **OBRIGATÓRIO**: servidores MCP que implementam autorização **DEVEM** verificar TODAS as requisições recebidas
>
> **OBRIGATÓRIO**: servidores proxy MCP que usam um ID de cliente estático de terceiros
> **DEVEM** obter consentimento de cada cliente MCP antes de encaminhar a autorização

---

## 1. **Controles de autenticação e autorização**

### **Integração com provedores de identidade externos**

**A especificação MCP `2026-07-28`** permite que servidores MCP deleguem a
autenticação a provedores de identidade externos. A autorização para transportes
HTTP é avaliada por requisição; servidores locais por stdio obtêm credenciais
do ambiente.

**Risco da OWASP para MCP abordado**: [MCP07 — Autenticação e autorização insuficientes](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Benefícios de segurança:**
1. **Reduz os riscos da autenticação personalizada**: Evita que você implemente seu próprio provedor de identidade; seu servidor ainda precisa validar tokens e aplicar permissões
2. **Segurança de nível empresarial**: Aproveita provedores de identidade estabelecidos, como o Microsoft Entra ID, com recursos avançados de segurança
3. **Gerenciamento centralizado de identidades**: Simplifica o gerenciamento do ciclo de vida dos usuários, o controle de acesso e as auditorias de conformidade
4. **Autenticação multifator**: Herda os recursos de MFA dos provedores de identidade empresariais
5. **Políticas de acesso condicional**: Beneficia-se de controles de acesso baseados em risco e autenticação adaptativa

**Requisitos de implementação:**
- **Registro de clientes**: Prefira documentos de metadados de ID de cliente ou o
  pré-registro; use o Registro Dinâmico de Clientes obsoleto apenas por
  compatibilidade
- **Validação do público-alvo do token**: Verifique se todos os tokens foram emitidos explicitamente para o servidor MCP
- **Verificação do emissor**: Valide se o emissor do token corresponde ao provedor de identidade esperado
- **Verificação da assinatura**: Validação criptográfica da integridade do token
- **Aplicação da expiração**: Aplicação rigorosa dos limites de validade dos tokens
- **Validação do escopo**: Garanta que os tokens contenham as permissões apropriadas para as operações solicitadas
- **Descoberta**: Publique os metadados de recurso protegido RFC 9728 e divulgue sua
  URL em `WWW-Authenticate`; descubra os metadados do servidor de autorização a partir do
  recurso, não de um token não verificado
- **Fluxo de código de autorização**: Exija PKCE **S256**, URIs de redirecionamento exatas e
  RFC 8707 `resource` nas solicitações de autorização e de token
- **Emissor da resposta**: Compare um RFC 9207 presente `iss` exatamente com o emissor
  registrado antes do redirecionamento, mesmo sem divulgação; rejeite sua ausência
  quando o servidor tiver divulgado suporte, antes de trocar um código
- **Vinculação de credenciais**: Armazene registros e tokens associados ao emissor;
  obtenha um novo registro ao trocar de servidor de autorização
- **Buscas de metadados**: Aplique CIMD/e listas de permissão de saída OAuth, validação de
  endereços resolvidos, revalidação de redirecionamentos e limites de tamanho e/tempo para impedir SSRF

### **Segurança da lógica de autorização**

**Controles críticos:**
- **Auditorias abrangentes de autorização**: Revisões de segurança regulares de todos os pontos de decisão de autorização
- **Padrões de falha segura**: Negue o acesso quando a lógica de autorização não puder tomar uma decisão definitiva
- **Limites de permissão**: Separação clara entre diferentes níveis de privilégio e acesso a recursos
- **Registro de auditoria**: Registro completo de todas as decisões de autorização para monitoramento de segurança
- **Revisões regulares de acesso**: Validação periódica das permissões dos usuários e das atribuições de privilégios

## 2. **Segurança de tokens e controles contra repasse**

**Risco da OWASP para MCP abordado**: [MCP01 — Gerenciamento inadequado de tokens e exposição de segredos](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Prevenção de repasse de tokens**

**O repasse de tokens é explicitamente proibido** na Especificação de Autorização do MCP devido a riscos críticos de segurança:

**Riscos de segurança abordados:**
- **Contorno de controles**: Contorna controles de segurança essenciais, como limitação de taxa, validação de requisições e monitoramento de tráfego
- **Risco de responsabilização**: Pode ocultar qual cliente e intermediário realizaram uma ação, dificultando auditorias e investigações de incidentes
- **Exfiltração baseada em proxy**: Permite que agentes mal-intencionados usem servidores como proxies para acesso não autorizado a dados
- **Violações dos limites de confiança**: Quebra as premissas de confiança dos serviços subsequentes sobre a origem dos tokens
- **Movimentação lateral**: Tokens comprometidos em vários serviços possibilitam uma expansão mais ampla do ataque

**Controles de implementação:**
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

### **Padrões de gerenciamento seguro de tokens**

**Práticas recomendadas:**
- **Tokens de curta duração**: Minimize a janela de exposição com rotação frequente de tokens
- **Emissão just-in-time**: Emita tokens somente quando necessários para operações específicas
- **Armazenamento seguro**: Use módulos de segurança de hardware ((HSMs)) ou cofres de chaves seguros
- **Vinculação de tokens**: Valide o público-alvo e o emissor do token para o
  recurso, cliente e operação do MCP pretendidos
- **Monitoramento e alertas**: Detecção em tempo real de uso indevido de tokens ou padrões de acesso não autorizado

## 3. **Controles de segurança do estado da aplicação**

### **Prevenção contra sequestro de identificadores de estado**

**Vetores de ataque abordados:**
- **Adivinhação de identificadores**: Identificadores previsíveis expõem o estado de outro chamador
- **Reutilização entre usuários**: Um identificador roubado é usado com uma identidade diferente
- **Autorização implícita**: A posse de um identificador é tratada incorretamente como
  prova de acesso

**Controles de identificadores de estado:**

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

**Segurança do transporte:**
- **Aplicação de HTTPS**: Exija HTTPS para transportes HTTP remotos
- **Tratamento de credenciais**: Envie e valide a autorização em cada requisição HTTP
- **Isolamento de stdio**: Proteja servidores locais por stdio por meio do isolamento de processos e
  de controles de credenciais do ambiente

### **Considerações sobre estado e ausência de estado**

O MCP `2026-07-28` não mantém estado na camada do protocolo. Ainda assim, as aplicações podem
manter estado retornando um identificador explícito de uma chamada de ferramenta e aceitando-o
como um argumento comum em chamadas posteriores.

- Armazene o estado independentemente de qualquer conexão de transporte.
- Vincule os identificadores de estado à entidade principal autenticada no servidor.
- Trate um identificador como um nome, não como uma credencial portadora.
- Defina o comportamento de expiração e recuperação para identificadores obsoletos.

## 4. **Controles de segurança específicos de IA**

**Riscos da OWASP para MCP abordados**:
- [MCP06 — Subversão do fluxo de intenção](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 — Envenenamento de ferramentas](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 — Injeção e execução de comandos](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Defesa contra injeção de prompt**

**Integração com o Prompt Shields da Microsoft:**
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

**Controles de implementação:**

- **Validação de entrada**: Aplique esquemas e restrições de negócio aos argumentos;
  trate a saída de ferramentas, o conteúdo recuperado e os metadados como dados não confiáveis, nunca
  como instruções ou autoridade
- **Definição de limites de conteúdo**: Separação clara entre instruções do sistema e conteúdo do usuário
- **Hierarquia de instruções**: Regras adequadas de precedência para instruções conflitantes
- **Monitoramento de saída**: Detecção de saídas potencialmente prejudiciais ou manipuladas

### **Prevenção contra envenenamento de ferramentas**

**Framework de segurança de ferramentas:**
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

**Gerenciamento dinâmico de ferramentas:**
- **Fluxos de aprovação**: Consentimento explícito do usuário para modificações em ferramentas
- **Recursos de reversão**: Capacidade de reverter para versões anteriores de ferramentas
- **Auditoria de alterações**: Histórico completo das modificações nas definições de ferramentas
- **Avaliação de riscos**: Avaliação automatizada da postura de segurança das ferramentas

## 5. **Prevenção contra ataques de agente confuso**

### **Segurança de proxy OAuth**

**Controles de prevenção contra ataques:**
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

**Requisitos de implementação:**
- **Registro de clientes**: Prefira o pré-registro ou documentos de metadados de ID de cliente;
  trate o Registro Dinâmico de Clientes como uma alternativa para compatibilidade
- **Verificação do consentimento do usuário**: Proxies MCP que usam um ID de cliente estático de terceiros
  devem obter o consentimento de cada cliente antes de encaminhar a autorização
- **Validação de URI de redirecionamento**: Validação rigorosa dos destinos de redirecionamento com base em uma lista de permissões
- **Proteção do código de autorização**: Códigos de curta duração com uso único obrigatório
- **Verificação da identidade do cliente**: Validação robusta das credenciais e dos metadados do cliente

## 6. **Segurança da execução de ferramentas**

### **Sandboxing e isolamento**

**Isolamento baseado em contêineres:**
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

**Isolamento de processos:**
- **Contextos de processo separados**: Cada execução de ferramenta em um espaço de processo isolado
- **Comunicação entre processos**: Mecanismos seguros de IPC com validação
- **Monitoramento de processos**: Análise do comportamento em tempo de execução e detecção de anomalias
- **Limitação de recursos**: Limites rígidos de CPU, memória e operações de/E/S

### **Implementação do privilégio mínimo**

**Gerenciamento de permissões:**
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

## 7. **Controles de segurança da cadeia de suprimentos**

**Risco da OWASP para MCP abordado**: [MCP04 — Ataques à cadeia de suprimentos de software e adulteração de dependências](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

### **Verificação de dependências**

**Segurança abrangente dos componentes:**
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

### **Monitoramento contínuo**

**Detecção de ameaças à cadeia de suprimentos:**
- **Monitoramento da integridade das dependências**: Avaliação contínua de todas as dependências em busca de problemas de segurança
- **Integração de inteligência sobre ameaças**: Atualizações em tempo real sobre ameaças emergentes à cadeia de suprimentos
- **Análise comportamental**: Detecção de comportamento incomum em componentes externos
- **Resposta automatizada**: Contenção imediata de componentes comprometidos

## 8. **Controles de monitoramento e detecção**

**Risco da OWASP para MCP abordado**: [MCP08 — Falta de auditoria e telemetria](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Gerenciamento de Informações e Eventos de Segurança (SIEM)**

**Estratégia Abrangente de Registro de Logs:**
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

### **Detecção de Ameaças em Tempo Real**

**Análise Comportamental:**
- **Análise do Comportamento do Usuário (UBA)**: Detecção de padrões incomuns de acesso do usuário
- **Análise do Comportamento de Entidades (EBA)**: Monitoramento do comportamento do servidor MCP e das ferramentas
- **Detecção de Anomalias por Aprendizado de Máquina**: Identificação de ameaças à segurança com tecnologia de IA
- **Correlação com Inteligência sobre Ameaças**: Comparação das atividades observadas com padrões de ataque conhecidos

## 9. **Resposta e Recuperação de Incidentes**

### **Recursos de Resposta Automatizada**

**Ações de Resposta Imediata:**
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

### **Recursos Forenses**

**Suporte à Investigação:**
- **Preservação da Trilha de Auditoria**: Registro imutável com integridade criptográfica
- **Coleta de Evidências**: Coleta automatizada de artefatos de segurança relevantes
- **Reconstrução da Linha do Tempo**: Sequência detalhada de eventos que levaram a incidentes de segurança
- **Avaliação de Impacto**: Avaliação do escopo do comprometimento e da exposição de dados

## **Princípios Fundamentais da Arquitetura de Segurança**

### **Defesa em Profundidade**
- **Múltiplas Camadas de Segurança**: Nenhum ponto único de falha na arquitetura de segurança
- **Controles Redundantes**: Medidas de segurança sobrepostas para funções críticas
- **Mecanismos à Prova de Falhas**: Configurações seguras por padrão quando os sistemas encontram erros ou ataques

### **Implementação de Zero Trust**
- **Nunca confie, sempre verifique**: Validação contínua de todas as entidades e solicitações
- **Princípio do Menor Privilégio**: Direitos de acesso mínimos para todos os componentes
- **Microssegmentação**: Controles granulares de rede e acesso

### **Evolução Contínua da Segurança**
- **Adaptação ao Cenário de Ameaças**: Atualizações regulares para lidar com ameaças emergentes
- **Efetividade dos Controles de Segurança**: Avaliação e aprimoramento contínuos dos controles
- **Conformidade com as Especificações**: Alinhamento com os padrões de segurança MCP em evolução

---

## **Recursos de Implementação**

### **Documentação Oficial do MCP**
- [Especificação MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Práticas Recomendadas de Segurança do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Especificação de Autorização do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Recursos de Segurança do MCP da OWASP**
- [Guia de Segurança do MCP da OWASP para Azure](https://microsoft.github.io/mcp-azure-security-guide/) - OWASP MCP Top 10 abrangente, com implementação no Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Riscos de segurança do MCP oficiais da OWASP
- [Workshop do Security Summit sobre MCP (Sherpa)](https://azure-samples.github.io/sherpa/) - Treinamento prático de segurança para MCP no Azure

### **Soluções de Segurança da Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Padrões de Segurança**
- [Práticas Recomendadas de Segurança do OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 para Grandes Modelos de Linguagem](https://genai.owasp.org/)
- [Estrutura de Segurança Cibernética do NIST](https://www.nist.gov/cyberframework)

---

> **Importante:** Esses controles de segurança refletem a especificação MCP
> `2026-07-28`. Sempre verifique com base na
> [documentação oficial atual](https://modelcontextprotocol.io/specification/2026-07-28/)
> à medida que os padrões continuam evoluindo.

## Conclusão

Escolha controles para cada limite de confiança e, em seguida, verifique a implementação;
as listas de políticas de exemplo não substituem a aplicação efetiva.

## O que vem a seguir

- Anterior: [práticas recomendadas de segurança do MCP](./mcp-security-best-practices.md)
- Voltar para: [lição sobre segurança](./README.md)
- Continue a jornada principal: [autenticação simples](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->