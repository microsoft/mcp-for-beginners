# Práticas recomendadas de segurança do MCP

Esta lição tem como público-alvo a [Especificação MCP 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nível:** Referência de intermediário a avançado. **Tempo estimado:** 30 minutos,
sem contar a configuração.

**Pré-requisitos:** Conclua primeiro a [lição de segurança](./README.md) . Um
**JWT** é um formato de token que contém declarações; seu público-alvo identifica o
serviço pretendido e seu escopo identifica as operações permitidas. Os
[termos avançados](./README.md#terms-for-the-advanced-references) explicam MRTR,
PKCE e registro de cliente.

## Objetivos de aprendizagem

Após ler esta referência, você poderá:

- Distinguir validação de token, propriedade do estado e verificações de conteúdo das ferramentas.
- Escolher quais seções da lista de verificação de segurança se aplicam à análise de um servidor.

## Escolher um caminho de análise

Comece pela segurança de tokens, identificadores de estado, ameaças específicas de IA e permissões
(seções 1–4). As seções 5–12 abrangem práticas operacionais e empresariais
opcionais. Para cada controle, identifique o componente que o aplica e as
evidências que você examinaria; uma lista de verificação, por si só, não protege um servidor.

**Verificação:** Se um chamador apresentar um token válido destinado a outro servidor, este servidor deve
aceitá-lo? Não. Um token precisa ser emitido para este servidor e atender aos requisitos de
autorização, incluindo qualquer escopo exigido.

> **Importante:** Este documento reflete a
> [Especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
> e as práticas oficiais de
> [Práticas recomendadas de segurança do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices).

Siga a [especificação de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
e a [lista de verificação atual do modelo de solicitações](./README.md#secure-the-current-request-model).
Use o [exemplo executável de autorização](./samples/cimd-dcr-auth/README.md) para
praticar a validação de JWT por solicitação e o uso de escopos específicos para cada operação.

## Limites atuais do protocolo

O MCP `2026-07-28` não tem estado: não há `initialize`, cabeçalhos de sessão do protocolo nem
um fluxo GET independente. Descubra os recursos com `server/discover` e envie
os campos reservados `_meta` em cada solicitação. Em HTTP, espelhe a versão, o
método e a operação nomeada em `MCP-Protocol-Version`, `Mcp-Method`, e
`Mcp-Name`. Valide `Host` e, quando presente, `Origin`.

Os resultados incluem `resultType`; mantenha privadas as dicas de cache dependentes do chamador e
reautorize as leituras em cache. Entradas adicionais usam MRTR, não solicitações independentes
iniciadas pelo servidor. Vincule um `requestState` protegido contra adulteração ao
chamador, à operação original e ao prazo de validade; reautorize as novas tentativas e exija
uso único quando necessário.

## 🏔️ Treinamento prático de segurança

Para obter experiência prática de implementação, recomendamos o **[Workshop MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** — uma expedição guiada abrangente para proteger servidores MCP no Azure. O workshop aborda todos os riscos do OWASP MCP Top 10 usando a metodologia “vulnerável → explorar → corrigir → validar”.

Todas as práticas deste documento estão alinhadas ao **[Guia de segurança do OWASP MCP para Azure](https://microsoft.github.io/mcp-azure-security-guide/)** para orientações de implementação específicas do Azure.

## Práticas essenciais de segurança para implementações MCP

O Model Context Protocol apresenta desafios de segurança específicos que vão
além da segurança tradicional de software. Estas práticas abordam requisitos
fundamentais e ameaças específicas do MCP, incluindo injeção de prompt, envenenamento de ferramentas,
sequestro de identificadores de estado, problemas de agente confuso e vulnerabilidades de
repasse de tokens.

### **Requisitos de segurança OBRIGATÓRIOS** 

**Requisitos críticos da especificação MCP:**

> **NÃO DEVEM**: Os servidores MCP **NÃO DEVEM** aceitar tokens que não tenham sido emitidos explicitamente para o servidor MCP
> 
> **DEVEM**: Os servidores MCP que implementam autorização **DEVEM** verificar TODAS as solicitações recebidas
>  
> **NÃO DEVEM**: Os servidores MCP **NÃO DEVEM** tratar a posse de um identificador de estado como autenticação
>
> **DEVEM**: Os servidores proxy MCP que usam um ID de cliente estático de terceiros **DEVEM**
> obter o consentimento de cada cliente MCP antes de encaminhar a autorização

---

## 1. **Segurança de tokens e autenticação**

**Controles de autenticação e autorização:**
   - **Análise rigorosa da autorização**: Realize auditorias abrangentes da lógica de autorização do servidor MCP para garantir que somente os usuários e clientes pretendidos possam acessar os recursos
   - **Integração com provedores de identidade externos**: Use provedores de identidade estabelecidos, como o Microsoft Entra ID, em vez de implementar autenticação personalizada
   - **Validação do público-alvo do token**: Sempre valide se os tokens foram emitidos explicitamente para o seu servidor MCP — nunca aceite tokens upstream
   - **Ciclo de vida adequado dos tokens**: Implemente rotação segura de tokens e políticas de expiração, e evite ataques de repetição de tokens
   - **Descoberta de recursos**: Publique metadados RFC 9728 e um `resource_metadata`
     desafio; inclua RFC 8707 `resource` nas solicitações de autorização e de token
   - **Vinculação do emissor**: Armazene registros e tokens indexados pelo emissor e
     registre novamente com o servidor de autorização recém-selecionado

**Armazenamento protegido de tokens:**
   - Use o Azure Key Vault ou um armazenamento seguro de credenciais semelhante para todos os segredos
   - Implemente criptografia para tokens em repouso e em trânsito
   - Faça rotação regular de credenciais e monitore acessos não autorizados

## 2. **Segurança do identificador de estado e do transporte**

**Práticas seguras para o estado da aplicação:**

- **Identificadores de estado opacos**: Use identificadores seguros e não determinísticos para o
   estado da aplicação que persiste entre solicitações
- **Vinculação específica ao usuário**: Vincule os identificadores no servidor à entidade
   autenticada e rejeite reutilizações entre usuários
- **Gerenciamento do ciclo de vida**: Expire e revogue identificadores para limitar as janelas
   de vulnerabilidade
- **Autorização por solicitação**: Nunca trate um identificador de estado como autenticação;
   autorize cada solicitação que o apresentar

**Segurança da camada de transporte:**

- Exija HTTPS para transportes HTTP remotos em produção
- Use isolamento de processos e credenciais de ambiente para servidores stdio locais
- Configure TLS moderno com rotação e validação adequadas de certificados

## 3. **Proteção contra ameaças específicas de IA** 🤖

**Defesa contra injeção de prompt:**
   - **Microsoft Prompt Shields**: Implante o AI Prompt Shields para detecção avançada e filtragem de instruções maliciosas
   - **Validação de entrada**: Valide argumentos e aplique a autorização; a validação de entrada, por si só, não impede todos os ataques de injeção de prompt ou de agente confuso
   - **Limites do conteúdo**: Trate a saída de ferramentas, o texto de recursos e os metadados como
     dados não confiáveis. Delimitadores e classificadores não são controles de autorização

**Prevenção contra envenenamento de ferramentas:**
   - **Validação de metadados de ferramentas**: Implemente verificações de integridade para definições de ferramentas e monitore alterações inesperadas
   - **Monitoramento dinâmico de ferramentas**: Monitore o comportamento em tempo de execução e configure alertas para padrões de execução inesperados
   - **Fluxos de aprovação**: Exija aprovação explícita do usuário para modificações de ferramentas e alterações de recursos

## 4. **Controle de acesso e permissões**

**Princípio do menor privilégio:**
   - Conceda aos servidores MCP somente as permissões mínimas necessárias para a funcionalidade pretendida
   - Implemente controle de acesso baseado em função (RBAC) com permissões granulares
   - Revise regularmente as permissões e monitore continuamente a elevação de privilégios

**Controles de permissão em tempo de execução:**
   - Aplique limites de recursos para evitar ataques de esgotamento de recursos
   - Use isolamento de contêineres para ambientes de execução de ferramentas  
   - Restrinja o acesso ao sistema de arquivos após a canonicalização e a resolução de links simbólicos;
     argumentos de caminho explícitos e URIs de recursos não concedem permissão
   - Implemente acesso just-in-time para funções administrativas

## 5. **Segurança e monitoramento de conteúdo**

**Implementação da segurança de conteúdo:**
   - **Integração com o Azure Content Safety**: Use o Azure Content Safety para detectar conteúdo nocivo, tentativas de jailbreak e violações de políticas
   - **Análise comportamental**: Implemente monitoramento comportamental em tempo de execução para detectar anomalias no servidor MCP e na execução de ferramentas
   - **Registro abrangente**: Registre todas as tentativas de autenticação, invocações de ferramentas e eventos de segurança em armazenamento seguro e à prova de adulteração

**Monitoramento contínuo:**
   - Alertas em tempo real para padrões suspeitos e tentativas de acesso não autorizado  
   - Integração com sistemas SIEM para gerenciamento centralizado de eventos de segurança
   - Realize auditorias de segurança e testes de penetração regulares das implementações MCP

## 6. **Segurança da cadeia de suprimentos**

**Verificação de componentes:**
   - **Verificação de dependências**: Use verificação automatizada de vulnerabilidades para todas as dependências de software e componentes de IA
   - **Validação de procedência**: Verifique a origem, o licenciamento e a integridade de modelos, fontes de dados e serviços externos
   - **Pacotes assinados**: Use pacotes assinados criptograficamente e verifique as assinaturas antes da implantação

**Pipeline de desenvolvimento seguro:**
   - **GitHub Advanced Security**: Implemente verificação de segredos, análise de dependências e análise estática com CodeQL
   - **CI/Segurança de CD**: Integre a validação de segurança em todo o pipeline de implantação automatizado
   - **Integridade de artefatos**: Implemente verificação criptográfica dos artefatos e das configurações implantados

## 7. **Segurança do OAuth e prevenção contra agente confuso**

**Implementação do OAuth 2.1:**

- **PKCE**: Use o fluxo de código de autorização com **S256**
- **Registro de cliente**: Prefira documentos de metadados de ID do cliente ou
  o pré-registro; use o registro dinâmico de cliente, obsoleto, somente como alternativa de
  compatibilidade
- **Consentimento explícito**: Os proxies MCP que usam um ID de cliente estático de terceiros devem
  obter o consentimento de cada cliente MCP antes de encaminhar a autorização
- **Validação de URI de redirecionamento**: Exija verificações exatas da URI de redirecionamento e do ID do cliente
- **Emissor da resposta**: Compare o RFC 9207, quando presente, `iss` exatamente com o emissor
  validado e registrado antes do redirecionamento, mesmo que não tenha sido anunciado.
  Rejeite a ausência de `iss` quando o suporte tiver sido anunciado, antes da troca do código
- **CIMD e SSRF na descoberta**: Valide a identidade dos metadados e as URIs de redirecionamento.
  Restrinja o tráfego de saída, os IPs resolvidos, os redirecionamentos, as alterações de DNS, o tamanho das respostas e
  os tempos limite; não presuma que uma URL HTTPS é segura para buscar

### Observações sobre recursos legados

[Roots, Sampling, Logging e DCR estão obsoletos](https://modelcontextprotocol.io/specification/2026-07-28/deprecated),
e não foram removidos desta revisão. Prefira argumentos de caminho explícitos com uma área restrita,
APIs diretas do provedor, stderr,/OpenTelemetry e CIMD ou pré-registro.
Se o registro em log do protocolo for mantido, defina `io.modelcontextprotocol/logLevel` em
cada solicitação de `_meta`; não use uma configuração persistente do nível de registro em log.

**Segurança de proxy:**

- Impeça o desvio da autorização por meio da exploração de IDs de cliente estáticos
- Implemente fluxos de consentimento adequados para acesso a APIs de terceiros
- Monitore o roubo de códigos de autorização e o acesso não autorizado a APIs

## 8. **Resposta e recuperação de incidentes**

**Capacidades de resposta rápida:**
   - **Resposta automatizada**: Implemente sistemas automatizados para rotação de credenciais e contenção de ameaças
   - **Procedimentos de reversão**: Capacidade de reverter rapidamente para configurações e componentes comprovadamente íntegros
   - **Capacidades forenses**: Trilhas de auditoria detalhadas e registros para investigação de incidentes

**Comunicação e coordenação:**
   - Procedimentos claros de escalonamento para incidentes de segurança
   - Integração com as equipes de resposta a incidentes da organização
   - Realize regularmente simulações de incidentes de segurança e exercícios de mesa

## 9. **Conformidade e governança**

**Conformidade regulatória:**
   - Garanta que as implementações MCP atendam aos requisitos específicos do setor (GDPR, HIPAA, SOC 2)
   - Implemente classificação de dados e controles de privacidade para o processamento de dados por IA
   - Mantenha documentação abrangente para auditorias de conformidade

**Gerenciamento de alterações:**
   - Processos formais de análise de segurança para todas as modificações em sistemas MCP
   - Controle de versão e fluxos de aprovação para alterações de configuração
   - Realize avaliações de conformidade e análises de lacunas regularmente

## 10. **Controles avançados de segurança**

**Arquitetura Zero Trust:**
   - **Nunca confie, sempre verifique**: Verificação contínua de usuários, dispositivos e conexões
   - **Microssegmentação**: Controles de rede granulares que isolam componentes MCP individuais
   - **Acesso condicional**: Controles de acesso baseados em risco que se adaptam ao contexto e ao comportamento atuais

**Proteção de aplicativos em tempo de execução:**
   - **Autoproteção de aplicativos em tempo de execução (RASP)**: Implante técnicas de RASP para detecção de ameaças em tempo real
   - **Monitoramento de desempenho de aplicativos**: Monitore anomalias de desempenho que possam indicar ataques
   - **Políticas de segurança dinâmicas**: Implemente políticas de segurança que se adaptem ao cenário atual de ameaças

## 11. **Integração com o ecossistema de segurança da Microsoft**

**Segurança abrangente da Microsoft:**
   - **Microsoft Defender for Cloud**: Gerenciamento da postura de segurança na nuvem para cargas de trabalho MCP
   - **Azure Sentinel**: Recursos nativos de nuvem de SIEM e SOAR para detecção avançada de ameaças
   - **Microsoft Purview**: Governança de dados e conformidade para fluxos de trabalho de IA e fontes de dados

**Gerenciamento de identidade e acesso:**
   - **Microsoft Entra ID**: Gerenciamento de identidade empresarial com políticas de acesso condicional
   - **Gerenciamento de Identidades Privilegiadas (PIM)**: Acesso just-in-time e fluxos de aprovação para funções administrativas
   - **Proteção de Identidade**: Acesso condicional baseado em risco e resposta automatizada a ameaças

## 12. **Evolução contínua da segurança**

**Manter-se atualizado:**
   - **Acompanhamento da especificação**: Revise regularmente as atualizações da especificação MCP e as alterações nas orientações de segurança
   - **Inteligência contra ameaças**: Integração de feeds de ameaças específicos de IA e indicadores de comprometimento
   - **Participação na comunidade de segurança**: Participação ativa na comunidade de segurança MCP e nos programas de divulgação de vulnerabilidades

**Segurança adaptativa:**
   - **Segurança de aprendizado de máquina**: Use detecção de anomalias baseada em ML para identificar padrões de ataque novos
   - **Análise preditiva de segurança**: Implemente modelos preditivos para identificar ameaças proativamente
   - **Automação de segurança**: Atualizações automatizadas de políticas de segurança com base em inteligência contra ameaças e alterações na especificação

---

## **Recursos essenciais de segurança**

### **Documentação oficial do MCP**
- [Especificação MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Melhores práticas de segurança do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
- [Especificação de autorização do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)

### **Recursos de segurança do MCP da OWASP**
- [Guia de segurança do MCP da OWASP para Azure](https://microsoft.github.io/mcp-azure-security-guide/) - OWASP MCP Top 10 abrangente com implementação no Azure
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/) - Riscos de segurança do MCP identificados oficialmente pela OWASP
- [Workshop do MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) - Treinamento prático de segurança do MCP no Azure

### **Soluções de segurança da Microsoft**
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection)
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/)
- [Segurança do Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/secure-least-privileged-access)
- [GitHub Advanced Security](https://github.com/security/advanced-security)

### **Padrões de segurança**
- [Melhores práticas de segurança do OAuth 2.0 (RFC 9700)](https://datatracker.ietf.org/doc/html/rfc9700)
- [OWASP Top 10 para modelos de linguagem de grande porte](https://genai.owasp.org/)
- [Estrutura de gerenciamento de riscos de IA do NIST](https://www.nist.gov/itl/ai-risk-management-framework)

### **Guias de implementação**
- [Gateway de autenticação do MCP do Azure API Management](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690)
- [Microsoft Entra ID com servidores MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/)

---

> **Aviso de segurança:** As práticas de segurança do MCP evoluem rapidamente. Sempre verifique
> a [especificação atual do MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
> e a [documentação oficial de segurança](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
> antes da implementação.

## Conclusão

A validação de tokens, as decisões de acesso, as verificações de titularidade do estado e a inspeção de conteúdo
protegem limites diferentes. Nenhuma substitui as outras.

## Próximos passos

- Anterior: [Referência rápida de segurança](./mcp-best-practices.md)
- Próxima etapa opcional: [Controles de segurança do MCP](./mcp-security-controls.md)
- Voltar para: [Visão geral do módulo de segurança](./README.md)
- Continue a jornada principal: [Autenticação simples](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->