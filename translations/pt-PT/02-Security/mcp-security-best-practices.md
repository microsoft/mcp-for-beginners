# Melhores práticas de segurança do MCP

Esta lição destina-se à [Especificação MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nível:** Referência intermédia a avançada. **Tempo estimado:** 30 minutos,
sem contar com a configuração.

**Pré-requisitos:** Conclua primeiro a [lição de segurança](./README.md) . Um
**JWT** é um formato de token que transporta afirmações; o respetivo público identifica o
serviço pretendido e o âmbito identifica as operações permitidas. Os
[termos avançados](./README.md#terms-for-the-advanced-references) explicam MRTR,
PKCE e o registo de clientes.

## Objetivos de aprendizagem

Depois de ler esta referência, será capaz de:

- Distinguir a validação de tokens, a propriedade do estado e as verificações do conteúdo das ferramentas.
- Escolher as secções da lista de verificação de segurança aplicáveis à análise de um servidor.

## Escolher um percurso de análise

Comece pelas secções sobre segurança de tokens, identificadores de estado, ameaças específicas de IA e permissões
(1–4). As secções 5–12 abrangem práticas operacionais e empresariais opcionais
. Para cada controlo, identifique o componente que o aplica e as
provas que analisaria; uma lista de verificação, por si só, não protege um servidor.

**Verificação:** Se um autor do pedido apresentar um token válido destinado a outro servidor, deverá
este servidor aceitá-lo? Não. Um token tem de ser emitido para este servidor e cumprir os seus
requisitos de autorização, incluindo qualquer âmbito obrigatório.

> **Importante:** Este documento reflete a
> [Especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> e as
> [Melhores práticas de segurança do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Siga a [especificação de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
e a [lista de verificação atual do modelo de pedidos](./README.md#secure-the-current-request-model).
Utilize o [exemplo de autorização executável](./samples/cimd-dcr-auth/README.md) para
praticar a validação de JWT por pedido e os âmbitos específicos das operações.

## Limites do protocolo atual

O MCP `2026-07-28` é sem estado: não há `initialize`, cabeçalhos de sessão do protocolo nem
fluxo GET autónomo. Descubra as capacidades com `server/discover` e envie
os campos reservados `_meta` em cada pedido. Em HTTP, replique a versão, o
método e a operação identificada em `MCP-Protocol-Version`, `Mcp-Method`, e
`Mcp-Name`. Valide `Host` e um `Origin`.

Os resultados incluem `resultType`; mantenha privadas as sugestões de cache dependentes do autor do pedido e
volte a autorizar as leituras em cache. As entradas adicionais utilizam MRTR, não pedidos independentes
iniciados pelo servidor. Associe os elementos protegidos contra alterações `requestState` ao
autor do pedido, à operação original e à validade; volte a autorizar as tentativas e exija
utilização única quando necessário.

## 🏔️ Formação prática em segurança

Para adquirir experiência prática de implementação, recomendamos o **[Workshop do MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** - uma expedição guiada abrangente para proteger servidores MCP no Azure. O workshop aborda todos os riscos do OWASP MCP Top 10 através de uma metodologia «vulnerável → explorar → corrigir → validar».

Todas as práticas deste documento estão alinhadas com o **[Guia de segurança do OWASP MCP para Azure](https://microsoft.github.io/mcp-azure-security-guide/)** para obter orientações de implementação específicas do Azure.

## Práticas essenciais de segurança para implementações MCP

O Model Context Protocol introduz desafios de segurança específicos que vão
além da segurança de software tradicional. Estas práticas abordam requisitos
fundamentais e ameaças específicas do MCP, incluindo injeção de comandos, envenenamento de ferramentas,
sequestro de identificadores de estado, problemas do agente confuso e vulnerabilidades de
retransmissão de tokens.

### **Requisitos de segurança OBRIGATÓRIOS** 

**Requisitos críticos da especificação MCP:**

> **NÃO DEVEM**: Os servidores MCP **NÃO DEVEM** aceitar tokens que não tenham sido explicitamente emitidos para o servidor MCP
> 
> **DEVEM**: Os servidores MCP que implementam autorização **DEVEM** verificar TODOS os pedidos recebidos
>  
> **NÃO DEVEM**: Os servidores MCP **NÃO DEVEM** considerar que a posse de um identificador de estado constitui autenticação
>
> **DEVEM**: Os servidores proxy MCP que utilizem um ID de cliente estático de terceiros **DEVEM**
> obter consentimento para cada cliente MCP antes de reencaminharem a autorização

---

## 1. **Segurança de tokens e autenticação**

**Controlos de autenticação e autorização:**
   - **Análise rigorosa da autorização**: Realize auditorias abrangentes da lógica de autorização do servidor MCP para garantir que apenas os utilizadores e clientes pretendidos podem aceder aos recursos
   - **Integração com fornecedores de identidade externos**: Utilize fornecedores de identidade estabelecidos, como o Microsoft Entra ID, em vez de implementar autenticação personalizada
   - **Validação do público do token**: Valide sempre se os tokens foram explicitamente emitidos para o seu servidor MCP; nunca aceite tokens a montante
   - **Gestão adequada do ciclo de vida dos tokens**: Implemente a rotação segura de tokens e políticas de expiração, e evite ataques de repetição de tokens
   - **Descoberta de recursos**: Publique metadados RFC 9728 e um `resource_metadata`
     desafio; inclua RFC 8707 `resource` nos pedidos de autorização e de token
   - **Vinculação ao emissor**: Armazene registos e tokens indexados pelo emissor e
     registe novamente junto do servidor de autorização recém-selecionado

**Armazenamento seguro de tokens:**
   - Utilize o Azure Key Vault ou um repositório seguro de credenciais semelhante para todos os segredos
   - Implemente a encriptação dos tokens, tanto em repouso como em trânsito
   - Rode regularmente as credenciais e monitorize o acesso não autorizado

## 2. **Segurança dos identificadores de estado e do transporte**

**Práticas seguras de estado da aplicação:**

- **Identificadores de estado opacos**: Utilize identificadores seguros e não determinísticos para o
   estado da aplicação que persiste entre pedidos
- **Associação específica ao utilizador**: Associe os identificadores no servidor ao
   principal autenticado e rejeite a reutilização entre utilizadores
- **Gestão do ciclo de vida**: Faça expirar e revogue os identificadores para limitar as
   janelas de vulnerabilidade
- **Autorização por pedido**: Nunca considere um identificador de estado como autenticação;
   autorize todos os pedidos que o apresentem

**Segurança da camada de transporte:**

- Exija HTTPS para transportes HTTP remotos em produção
- Utilize isolamento de processos e credenciais de ambiente para servidores stdio locais
- Configure TLS moderno com rotação e validação adequadas dos certificados

## 3. **Proteção contra ameaças específicas de IA** 🤖

**Defesa contra injeção de comandos:**
   - **Microsoft Prompt Shields**: Implemente o AI Prompt Shields para deteção avançada e filtragem de instruções maliciosas
   - **Validação de entradas**: Valide argumentos e aplique a autorização; a validação de entradas, por si só, não impede todos os ataques de injeção de comandos ou de agente confuso
   - **Limites do conteúdo**: Trate a saída das ferramentas, o texto dos recursos e os metadados como
     dados não fidedignos. Os delimitadores e classificadores não são controlos de autorização

**Prevenção do envenenamento de ferramentas:**
   - **Validação dos metadados das ferramentas**: Implemente verificações de integridade das definições das ferramentas e monitorize alterações inesperadas
   - **Monitorização dinâmica de ferramentas**: Monitorize o comportamento em tempo de execução e configure alertas para padrões de execução inesperados
   - **Fluxos de aprovação**: Exija a aprovação explícita do utilizador para alterações às ferramentas e às capacidades

## 4. **Controlo de acesso e permissões**

**Princípio do menor privilégio:**
   - Conceda aos servidores MCP apenas as permissões mínimas necessárias para a funcionalidade pretendida
   - Implemente controlo de acesso baseado em funções (RBAC) com permissões granulares
   - Reveja regularmente as permissões e monitorize continuamente a escalada de privilégios

**Controlos de permissões em tempo de execução:**
   - Aplique limites de recursos para evitar ataques de esgotamento de recursos
   - Utilize isolamento de contentores para os ambientes de execução das ferramentas  
   - Restrinja o acesso ao sistema de ficheiros após a canonicalização e a resolução de ligações simbólicas;
     os argumentos de caminho explícitos e os URIs de recursos não concedem permissões
   - Implemente acesso just-in-time para funções administrativas

## 5. **Segurança e monitorização de conteúdos**

**Implementação da segurança de conteúdos:**
   - **Integração do Azure Content Safety**: Utilize o Azure Content Safety para detetar conteúdos nocivos, tentativas de jailbreak e violações de políticas
   - **Análise comportamental**: Implemente a monitorização do comportamento em tempo de execução para detetar anomalias no servidor MCP e na execução das ferramentas
   - **Registo abrangente**: Registe todas as tentativas de autenticação, invocações de ferramentas e eventos de segurança num armazenamento seguro e inviolável

**Monitorização contínua:**
   - Alertas em tempo real para padrões suspeitos e tentativas de acesso não autorizado  
   - Integração com sistemas SIEM para gestão centralizada de eventos de segurança
   - Auditorias de segurança e testes de penetração regulares das implementações MCP

## 6. **Segurança da cadeia de fornecimento**

**Verificação de componentes:**
   - **Análise de dependências**: Utilize a análise automatizada de vulnerabilidades para todas as dependências de software e componentes de IA
   - **Validação da proveniência**: Verifique a origem, as licenças e a integridade dos modelos, das fontes de dados e dos serviços externos
   - **Pacotes assinados**: Utilize pacotes assinados criptograficamente e verifique as assinaturas antes da implementação

**Pipeline de desenvolvimento seguro:**
   - **GitHub Advanced Security**: Implemente a deteção de segredos, a análise de dependências e a análise estática CodeQL
   - **CI/CD seguro**: Integre a validação de segurança em todos os pipelines de implementação automatizados
   - **Integridade dos artefactos**: Implemente a verificação criptográfica dos artefactos e configurações implementados

## 7. **Segurança OAuth e prevenção do agente confuso**

**Implementação de OAuth 2.1:**

- **PKCE**: Utilize o fluxo de código de autorização com **S256**
- **Registo de clientes**: Prefira Documentos de Metadados de ID de Cliente ou o
  pré-registo; utilize o Registo Dinâmico de Clientes obsoleto apenas como
  alternativa de compatibilidade
- **Consentimento explícito**: Os proxies MCP que utilizem um ID de cliente estático de terceiros têm de
  obter consentimento para cada cliente MCP antes de reencaminharem a autorização
- **Validação do URI de redirecionamento**: Exija verificações exatas do URI de redirecionamento e do ID de cliente
- **Emissor da resposta**: Compare o RFC 9207, se presente, `iss` exatamente com o
  emissor validado e registado antes do redirecionamento, mesmo que não tenha sido anunciado.
  Rejeite um valor `iss` em falta quando o suporte tiver sido anunciado, antes da troca do código
- **CIMD e SSRF na descoberta**: Valide a identidade dos metadados e os URIs de redirecionamento.
  Restrinja o tráfego de saída, os IP resolvidos, os redirecionamentos, as alterações de DNS, os tamanhos das respostas e os
  tempos limite; não pressuponha que um URL HTTPS é seguro para obter

### Notas sobre funcionalidades legadas

[Roots, Sampling, Logging e DCR foram descontinuados,](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
mas não removidos nesta revisão. Prefira argumentos de caminho explícitos com uma restrição,
APIs diretas do fornecedor, stderr,/OpenTelemetry e CIMD ou pré-registo.
Se mantiver o registo ao nível do protocolo, defina `io.modelcontextprotocol/logLevel` em
cada pedido; não utilize uma definição persistente do nível de registo `_meta`.

**Segurança do proxy:**

- Evite a evasão da autorização através da exploração de um ID de cliente estático
- Implemente fluxos de consentimento adequados para o acesso a APIs de terceiros
- Monitorize o roubo de códigos de autorização e o acesso não autorizado a APIs

## 8. **Resposta e recuperação de incidentes**

**Capacidades de resposta rápida:**
   - **Resposta automatizada**: Implemente sistemas automatizados para a rotação de credenciais e a contenção de ameaças
   - **Procedimentos de reversão**: Capacidade de reverter rapidamente para configurações e componentes de confiança
   - **Capacidades forenses**: Registos de auditoria detalhados para a investigação de incidentes

**Comunicação e coordenação:**
   - Procedimentos de escalada claros para incidentes de segurança
   - Integração com as equipas de resposta a incidentes da organização
   - Simulações regulares de incidentes de segurança e exercícios de mesa

## 9. **Conformidade e governação**

**Conformidade regulamentar:**
   - Garanta que as implementações MCP cumprem os requisitos específicos do setor (RGPD, HIPAA, SOC 2)
   - Implemente controlos de classificação de dados e privacidade para o tratamento de dados de IA
   - Mantenha documentação abrangente para auditorias de conformidade

**Gestão de alterações:**
   - Processos formais de análise de segurança para todas as modificações dos sistemas MCP
   - Controlo de versões e fluxos de aprovação para alterações de configuração
   - Avaliações regulares de conformidade e análise de lacunas

## 10. **Controlos de segurança avançados**

**Arquitetura de confiança zero:**
   - **Nunca confiar, verificar sempre**: Verificação contínua de utilizadores, dispositivos e ligações
   - **Microssegmentação**: Controlos de rede granulares que isolam componentes MCP individuais
   - **Acesso condicional**: Controlos de acesso baseados no risco, adaptados ao contexto e comportamento atuais

**Proteção de aplicações em tempo de execução:**
   - **Proteção automática de aplicações em tempo de execução (RASP)**: Implemente técnicas RASP para a deteção de ameaças em tempo real
   - **Monitorização do desempenho das aplicações**: Monitorize anomalias de desempenho que possam indicar ataques
   - **Políticas de segurança dinâmicas**: Implemente políticas de segurança que se adaptem ao panorama atual de ameaças

## 11. **Integração com o ecossistema de segurança da Microsoft**

**Segurança abrangente da Microsoft:**
   - **Microsoft Defender for Cloud**: Gestão da postura de segurança na cloud para cargas de trabalho MCP
   - **Azure Sentinel**: Capacidades nativas da cloud de SIEM e SOAR para deteção avançada de ameaças
   - **Microsoft Purview**: Governação de dados e conformidade para fluxos de trabalho de IA e fontes de dados

**Gestão de identidades e acessos:**
   - **Microsoft Entra ID**: Gestão de identidades empresariais com políticas de acesso condicional
   - **Privileged Identity Management (PIM)**: Acesso just-in-time e fluxos de aprovação para funções administrativas
   - **Proteção de identidade**: Acesso condicional baseado no risco e resposta automatizada a ameaças

## 12. **Evolução contínua da segurança**

**Manter-se atualizado:**
   - **Acompanhamento da especificação**: Reveja regularmente as atualizações da especificação MCP e as alterações das orientações de segurança
   - **Informações sobre ameaças**: Integração de feeds de ameaças e indicadores de compromisso específicos de IA
   - **Participação na comunidade de segurança**: Participação ativa na comunidade de segurança MCP e nos programas de divulgação de vulnerabilidades

**Segurança adaptativa:**
   - **Segurança de aprendizagem automática**: Utilize a deteção de anomalias baseada em ML para identificar novos padrões de ataque
   - **Análise preditiva de segurança**: Implemente modelos preditivos para identificar ameaças proativamente
   - **Automatização da segurança**: Atualizações automatizadas das políticas de segurança com base nas informações sobre ameaças e nas alterações da especificação

---

## **Recursos de segurança críticos**

### **Documentação oficial do MCP**
- [Especificação MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Boas práticas de segurança do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Especificação de autorização do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Recursos de segurança do MCP da OWASP**
- [Guia de segurança do MCP no Azure da OWASP](https://microsoft.github.io/mcp-azure-security-guide/) - OWASP MCP Top 10 abrangente com implementação no Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Riscos de segurança do MCP identificados oficialmente pela OWASP
- [Workshop da Cimeira de Segurança do MCP (Sherpa)](https://azure-samples.github.io/sherpa/) - Formação prática em segurança do MCP no Azure

### **Soluções de segurança da Microsoft**
- [Prompt Shields da Microsoft](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Segurança do Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Normas de segurança**
- [Boas práticas de segurança do OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 para Modelos de Linguagem de Grande Dimensão](https://genai.owasp.org/)
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework)

### **Guias de implementação**
- [Gateway de autenticação MCP do Azure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID com servidores MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Aviso de segurança:** As práticas de segurança do MCP evoluem rapidamente. Verifique sempre
> a [especificação atual do MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
> e consulte a [documentação oficial de segurança](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> antes da implementação.

## Em suma

A validação de tokens, as decisões de acesso, as verificações de propriedade do estado e a
inspeção de conteúdo protegem fronteiras diferentes. Nenhuma substitui as outras.

## Próximos passos

- Anterior: [Referência rápida de segurança](./mcp-best-practices.md)
- Seguinte, opcional: [Controlos de segurança do MCP](./mcp-security-controls.md)
- Voltar a: [Descrição geral do módulo de segurança](./README.md)
- Continuar o percurso principal: [Autenticação simples](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->