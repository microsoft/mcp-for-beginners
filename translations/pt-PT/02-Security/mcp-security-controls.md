# Controlos de segurança do MCP

Esta lição aborda a [especificação MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nível:** Referência avançada. **Duração estimada:** 40 minutos, sem contar a configuração.

**Pré-requisitos:** Conclua primeiro a [lição de segurança](./README.md) e a
[referência das melhores práticas de segurança](./mcp-security-best-practices.md) .
O **público-alvo** de um token identifica o serviço a que se destina; um **âmbito** indica uma
operação permitida. Os [termos avançados](./README.md#terms-for-the-advanced-references)
definem os termos OAuth e do modelo de pedidos utilizados abaixo. Os blocos YAML são
políticas ilustrativas, não configurações executáveis.

## Objetivos de aprendizagem

Depois de ler esta referência, será capaz de:

- Associar uma operação solicitada aos controlos de autorização, estado e tratamento de conteúdo.
- Identificar a função de um controlo e o que ainda tem de ser verificado de forma independente.

## Utilizar os controlos

Numa primeira análise, leia as secções 1–4: autorização de pedidos, tokens, estado
e conteúdo não fiável. Escolha uma operação real e registe o autor do pedido, o
recurso, a permissão necessária e o que acontece quando a verificação falha.
As secções 5–9 abrangem controlos adicionais de proxy, isolamento, cadeia de fornecimento e operações
para sistemas mais complexos.

**Verificação:** Um autor do pedido tem um token válido e um identificador pertencente a outro utilizador.
O servidor pode devolver os dados desse utilizador? Não. Tem de verificar se o autor
do pedido autenticado está autorizado a utilizar esse identificador; um identificador difícil de adivinhar não prova a
titularidade. Não copie o YAML ilustrativo para uma configuração de produção.

> **Norma atual:** Este documento reflete a
> [Especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> e as
> [Melhores práticas de segurança do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Utilize os [requisitos de autorização atuais](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
e a [lista de verificação do modelo de pedidos e OAuth](./README.md#secure-the-current-request-model)
do módulo em conjunto com estes controlos. O exemplo executável de [autorização](./samples/cimd-dcr-auth/README.md)
utiliza o SDK 2.4.0 com disponibilização HTTP apenas moderna.

## Limites dos pedidos

Autorize cada POST de forma independente. Exija os campos reservados por pedido `_meta`
e os valores correspondentes `MCP-Protocol-Version`, `Mcp-Method`, bem como os cabeçalhos
`Mcp-Name` aplicáveis. Valide `Host` e a presença de `Origin`, incluindo quando estiver atrás de um
proxy; confie nos cabeçalhos encaminhados apenas quando forem provenientes de um proxy explicitamente fiável.
Não existe handshake de inicialização, ID de sessão, ponto de acesso de eventos GET nem
concessão de permissões ao nível da sessão no MCP `2026-07-28`.

Utilize `server/discover` para capacidades. Mantenha privados os resultados em cache dependentes do autor do pedido
privados (`cacheScope: "private"`); `ttlMs` é uma indicação de atualidade, não uma permissão
para contornar a autorização. Os resultados utilizam `resultType`; as novas tentativas MRTR incluem
`inputResponses` e valores opacos `requestState` e exigem as mesmas verificações de autorização
que a chamada original. Proteja o estado sensível contra adulteração,
reutilização entre utilizadores, expiração e repetição.

O Model Context Protocol ((MCP)) amadureceu significativamente, com controlos de segurança reforçados que abordam tanto a segurança de software tradicional como as ameaças específicas da IA. Este documento apresenta controlos de segurança abrangentes para implementações seguras do MCP, alinhados com o quadro OWASP MCP Top 10.

## 🏔️ Formação prática em segurança

Para adquirir experiência prática na implementação de segurança, recomendamos o **[Workshop MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** — uma expedição guiada abrangente para proteger servidores MCP no Azure, utilizando a metodologia «vulnerável → explorar → corrigir → validar».

Todos os controlos de segurança deste documento estão alinhados com o **[Guia de segurança OWASP MCP para Azure](https://microsoft.github.io/mcp-azure-security-guide/)**, que fornece arquiteturas de referência e orientações de implementação específicas do Azure para os riscos OWASP MCP Top 10.

## **Requisitos de segurança OBRIGATÓRIOS**

### **Proibições críticas da especificação MCP:**

> **PROIBIDO**: Os servidores MCP **NÃO PODEM** aceitar tokens que não tenham sido explicitamente emitidos para o servidor MCP
>
> **PROIBIDO**: Os servidores MCP **NÃO PODEM** considerar a posse de um identificador de estado como autenticação
>
> **OBRIGATÓRIO**: Os servidores MCP que implementam autorização **TÊM DE** verificar TODOS os pedidos recebidos
>
> **OBRIGATÓRIO**: Os servidores proxy MCP que utilizam um ID de cliente estático de terceiros
> **TÊM DE** obter o consentimento de cada cliente MCP antes de encaminhar a autorização

---

## 1. **Controlos de autenticação e autorização**

### **Integração com fornecedor de identidade externo**

**A especificação MCP `2026-07-28`** permite que os servidores MCP deleguem a
autenticação em fornecedores de identidade externos. A autorização para transportes
HTTP é avaliada por pedido; os servidores locais stdio obtêm as credenciais
do respetivo ambiente.

**Risco OWASP MCP abordado**: [MCP07 - Autenticação e autorização insuficientes](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp07-authz/)

**Vantagens de segurança:**
1. **Reduz os riscos de autenticação personalizada**: Evita implementar um fornecedor de identidade; o servidor continua a ter de validar tokens e aplicar permissões
2. **Segurança de nível empresarial**: Utiliza fornecedores de identidade estabelecidos, como o Microsoft Entra ID, com funcionalidades de segurança avançadas
3. **Gestão centralizada de identidades**: Simplifica a gestão do ciclo de vida dos utilizadores, o controlo de acesso e as auditorias de conformidade
4. **Autenticação multifator**: Herda as capacidades de MFA dos fornecedores de identidade empresariais
5. **Políticas de acesso condicional**: Beneficia de controlos de acesso baseados no risco e de autenticação adaptativa

**Requisitos de implementação:**
- **Registo de clientes**: Prefira documentos de metadados de ID de cliente ou o
  pré-registo; utilize o registo dinâmico de clientes, obsoleto, apenas por motivos de
  compatibilidade
- **Validação do público-alvo do token**: Verifique se todos os tokens foram explicitamente emitidos para o servidor MCP
- **Verificação do emissor**: Valide se o emissor do token corresponde ao fornecedor de identidade esperado
- **Verificação da assinatura**: Validação criptográfica da integridade do token
- **Aplicação da expiração**: Aplicação rigorosa dos limites de duração dos tokens
- **Validação do âmbito**: Certifique-se de que os tokens contêm as permissões adequadas para as operações solicitadas
- **Descoberta**: Publique metadados de recursos protegidos RFC 9728 e anuncie o respetivo
  URL em `WWW-Authenticate`; descubra os metadados do servidor de autorização a partir do
  recurso, e não de um token não verificado
- **Fluxo de código de autorização**: Exija PKCE **S256**, URIs de redirecionamento exatos e
  RFC 8707 `resource` nos pedidos de autorização e de token
- **Emissor da resposta**: Compare um valor RFC 9207 `iss` presente exatamente com o emissor
  registado antes do redirecionamento, mesmo sem anúncio; rejeite a sua ausência
  antes de trocar um código, se o servidor tiver anunciado que suporta esta funcionalidade
- **Vinculação de credenciais**: Armazene os registos e tokens associados ao emissor;
  obtenha um novo registo ao mudar de servidor de autorização
- **Obtenção de metadados**: Aplique as listas de permissões de saída CIMD/e OAuth, a validação dos endereços resolvidos,
  a revalidação dos redirecionamentos e os limites de/tamanho e tempo para prevenir SSRF

### **Segurança da lógica de autorização**

**Controlos críticos:**
- **Auditorias abrangentes de autorização**: Revisões regulares de segurança de todos os pontos de decisão de autorização
- **Predefinições seguras**: Negue o acesso quando a lógica de autorização não puder tomar uma decisão definitiva
- **Limites de permissões**: Separação clara entre diferentes níveis de privilégio e acesso a recursos
- **Registo de auditoria**: Registo completo de todas as decisões de autorização para monitorização de segurança
- **Revisões regulares de acesso**: Validação periódica das permissões dos utilizadores e das atribuições de privilégios

## 2. **Segurança dos tokens e controlos contra encaminhamento direto**

**Risco OWASP MCP abordado**: [MCP01 - Gestão incorreta de tokens e exposição de segredos](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp01-token-mismanagement/)

### **Prevenção do encaminhamento direto de tokens**

**O encaminhamento direto de tokens é explicitamente proibido** na especificação de autorização MCP, devido a riscos de segurança críticos:

**Riscos de segurança abordados:**
- **Contorno de controlos**: Contorna controlos de segurança essenciais, como a limitação da taxa, a validação de pedidos e a monitorização do tráfego
- **Risco de responsabilização**: Pode ocultar qual cliente e intermediário executaram uma ação, dificultando as auditorias e a investigação de incidentes
- **Exfiltração através de proxy**: Permite que agentes maliciosos utilizem servidores como proxies para aceder a dados sem autorização
- **Violações dos limites de confiança**: Invalida as premissas de confiança dos serviços a jusante relativamente à origem dos tokens
- **Movimentação lateral**: Tokens comprometidos em vários serviços permitem alargar os ataques

**Controlos de implementação:**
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

### **Padrões de gestão segura de tokens**

**Melhores práticas:**
- **Tokens de curta duração**: Minimize o período de exposição com rotação frequente dos tokens
- **Emissão just-in-time**: Emita tokens apenas quando forem necessários para operações específicas
- **Armazenamento seguro**: Utilize módulos de segurança de hardware ((HSM)) ou cofres de chaves seguros
- **Vinculação de tokens**: Valide o público-alvo e o emissor do token para o
  recurso, cliente e operação MCP pretendidos
- **Monitorização e alertas**: Deteção em tempo real de utilização indevida de tokens ou de padrões de acesso não autorizado

## 3. **Controlos de segurança do estado da aplicação**

### **Prevenção do sequestro de identificadores de estado**

**Vetores de ataque abordados:**
- **Adivinhação de identificadores**: Identificadores previsíveis expõem o estado de outro autor de pedido
- **Reutilização entre utilizadores**: Um identificador roubado é utilizado com uma identidade diferente
- **Autorização implícita**: A posse de um identificador é incorretamente tratada como
  prova de acesso

**Controlos de identificadores de estado:**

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
- **Obrigatoriedade de HTTPS**: Exija HTTPS para transportes HTTP remotos
- **Tratamento de credenciais**: Envie e valide a autorização em todos os pedidos HTTP
- **Isolamento stdio**: Proteja os servidores locais stdio através do isolamento de processos e de
  controlos de credenciais do ambiente

### **Considerações sobre estado com e sem estado**

O MCP `2026-07-28` não tem estado na camada do protocolo. Ainda assim, as aplicações podem
manter estado devolvendo um identificador explícito numa chamada de ferramenta e aceitando-o
como um argumento normal em chamadas posteriores.

- Armazene o estado independentemente de qualquer ligação de transporte.
- Associe os identificadores de estado, no servidor, à entidade principal autenticada.
- Trate um identificador como um nome, não como uma credencial ao portador.
- Defina o comportamento de expiração e recuperação para identificadores obsoletos.

## 4. **Controlos de segurança específicos da IA**

**Riscos OWASP MCP abordados**:
- [MCP06 - Subversão do fluxo de intenções](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp06-prompt-injection/)
- [MCP03 - Envenenamento de ferramentas](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp03-tool-poisoning/)
- [MCP05 - Injeção e execução de comandos](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp05-command-injection/)

### **Defesa contra injeção de prompts**

**Integração do Microsoft Prompt Shields:**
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

**Controlos de implementação:**

- **Validação de entradas**: Aplique esquemas e restrições empresariais aos argumentos;
  trate os resultados das ferramentas, o conteúdo obtido e os metadados como dados não fiáveis, nunca
  como instruções ou autoridade
- **Definição dos limites do conteúdo**: Separação clara entre instruções do sistema e conteúdo do utilizador
- **Hierarquia de instruções**: Regras de precedência adequadas para instruções em conflito
- **Monitorização de resultados**: Deteção de resultados potencialmente nocivos ou manipulados

### **Prevenção do envenenamento de ferramentas**

**Quadro de segurança das ferramentas:**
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

**Gestão dinâmica de ferramentas:**
- **Fluxos de trabalho de aprovação**: Consentimento explícito do utilizador para modificações de ferramentas
- **Capacidades de reversão**: Possibilidade de reverter para versões anteriores das ferramentas
- **Auditoria de alterações**: Histórico completo das modificações das definições das ferramentas
- **Avaliação de riscos**: Avaliação automatizada da postura de segurança das ferramentas

## 5. **Prevenção de ataques do agente confuso**

### **Segurança de proxies OAuth**

**Controlos de prevenção de ataques:**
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
- **Registo de clientes**: Prefira o pré-registo ou os documentos de metadados de ID de cliente
  ; trate o registo dinâmico de clientes como uma alternativa de compatibilidade
- **Verificação do consentimento do utilizador**: Os proxies MCP que utilizam um ID de cliente estático de terceiros
  têm de obter o consentimento de cada cliente antes de encaminhar a autorização
- **Validação do URI de redirecionamento**: Validação rigorosa, com base numa lista de permissões, dos destinos de redirecionamento
- **Proteção do código de autorização**: Códigos de curta duração com utilização única obrigatória
- **Verificação da identidade do cliente**: Validação robusta das credenciais e dos metadados do cliente

## 6. **Segurança da execução de ferramentas**

### **Sandboxing e isolamento**

**Isolamento baseado em contentores:**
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
- **Contextos de processo separados**: Cada execução de ferramenta num espaço de processo isolado
- **Comunicação entre processos**: Mecanismos IPC seguros com validação
- **Monitorização de processos**: Análise do comportamento em tempo de execução e deteção de anomalias
- **Aplicação de limites de recursos**: Limites rígidos de CPU, memória e operações de/E/S

### **Implementação do princípio do menor privilégio**

**Gestão de permissões:**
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

## 7. **Controlos de segurança da cadeia de fornecimento**

**Risco OWASP MCP abordado**: [MCP04 - Ataques à cadeia de fornecimento de software e adulteração de dependências](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp04-supply-chain/)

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

### **Monitorização contínua**

**Deteção de ameaças à cadeia de fornecimento:**
- **Monitorização do estado das dependências**: Avaliação contínua de todas as dependências para detetar problemas de segurança
- **Integração de informações sobre ameaças**: Atualizações em tempo real sobre ameaças emergentes à cadeia de fornecimento
- **Análise comportamental**: Deteção de comportamentos invulgares em componentes externos
- **Resposta automatizada**: Contenção imediata de componentes comprometidos

## 8. **Controlos de monitorização e deteção**

**Risco OWASP MCP abordado**: [MCP08 - Falta de auditoria e telemetria](https://microsoft.github.io/mcp-azure-security-guide/mcp/mcp08-telemetry/)

### **Gestão de Informações e Eventos de Segurança (SIEM)**

**Estratégia Abrangente de Registo:**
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

### **Deteção de Ameaças em Tempo Real**

**Análise Comportamental:**
- **Análise do Comportamento dos Utilizadores (UBA)**: Deteção de padrões invulgares de acesso dos utilizadores
- **Análise do Comportamento das Entidades (EBA)**: Monitorização do comportamento do servidor MCP e das ferramentas
- **Deteção de Anomalias com Aprendizagem Automática**: Identificação de ameaças à segurança com tecnologia de IA
- **Correlação de Informações sobre Ameaças**: Correspondência das atividades observadas com padrões de ataque conhecidos

## 9. **Resposta e Recuperação a Incidentes**

### **Capacidades de Resposta Automatizada**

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

### **Capacidades Forenses**

**Suporte à Investigação:**
- **Preservação do Registo de Auditoria**: Registo imutável com integridade criptográfica
- **Recolha de Provas**: Recolha automatizada dos artefactos de segurança relevantes
- **Reconstrução da Cronologia**: Sequência detalhada dos eventos que conduziram a incidentes de segurança
- **Avaliação do Impacto**: Avaliação do âmbito da violação e da exposição de dados

## **Princípios Fundamentais da Arquitetura de Segurança**

### **Defesa em Profundidade**
- **Múltiplas Camadas de Segurança**: Nenhum ponto único de falha na arquitetura de segurança
- **Controlos Redundantes**: Medidas de segurança sobrepostas para funções críticas
- **Mecanismos de Segurança em Caso de Falha**: Predefinições seguras quando os sistemas encontram erros ou ataques

### **Implementação de Confiança Zero**
- **Nunca Confiar, Verificar Sempre**: Validação contínua de todas as entidades e pedidos
- **Princípio do Privilégio Mínimo**: Direitos de acesso mínimos para todos os componentes
- **Microssegmentação**: Controlos granulares de rede e acesso

### **Evolução Contínua da Segurança**
- **Adaptação ao Panorama de Ameaças**: Atualizações regulares para responder às ameaças emergentes
- **Eficácia dos Controlos de Segurança**: Avaliação e melhoria contínuas dos controlos
- **Conformidade com as Especificações**: Alinhamento com as normas de segurança MCP em evolução

---

## **Recursos de Implementação**

### **Documentação Oficial do MCP**
- [Especificação MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Práticas Recomendadas de Segurança MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Especificação de Autorização MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Recursos de Segurança MCP da OWASP**
- [Guia de Segurança MCP da OWASP para Azure](https://microsoft.github.io/mcp-azure-security-guide/) - OWASP MCP Top 10 abrangente com implementação no Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Riscos de segurança MCP oficiais da OWASP
- [Workshop do Security Summit sobre MCP (Sherpa)](https://azure-samples.github.io/sherpa/) - Formação prática em segurança MCP no Azure

### **Soluções de Segurança da Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [GitHub Advanced Security](https://github.com/security/advanced-security)
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/)

### **Normas de Segurança**
- [Práticas Recomendadas de Segurança do OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 para Modelos de Linguagem de Grande Dimensão](https://genai.owasp.org/)
- [Framework de Cibersegurança do NIST](https://www.nist.gov/cyberframework)

---

> **Importante:** Estes controlos de segurança refletem a Especificação MCP
> `2026-07-28`. Verifique sempre com base na
> [documentação oficial atual](https://modelcontextprotocol.io/specification/2026-07-28/)
> à medida que as normas continuam a evoluir.

## Conclusão

Escolha controlos para cada limite de confiança e, em seguida, verifique a implementação;
as listas de políticas de exemplo não substituem a aplicação dos controlos.

## O que se segue

- Anterior: [práticas recomendadas de segurança MCP](./mcp-security-best-practices.md)
- Voltar a: [lição de segurança](./README.md)
- Continue o percurso principal: [Autenticação simples](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->