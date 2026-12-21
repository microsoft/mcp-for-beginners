# Referência rápida de segurança do MCP

Esta lição tem como alvo a [especificação do MCP de 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nível:** Referência intermediária. **Tempo estimado:** 30 minutos, sem incluir a
configuração.

**Pré-requisitos:** Conclua primeiro a [lição de segurança](./README.md) . Um
de um token **público-alvo** identifica o serviço ao qual ele se destina; seu **escopo**
indica uma operação permitida. Consulte os [termos avançados](./README.md#terms-for-the-advanced-references)
para ver a terminologia de OAuth e de solicitações.

## Objetivos de aprendizagem

Após ler esta referência, você poderá:

- Identificar verificações de autenticação, autorização e tratamento de entradas para uma ferramenta.
- Explicar por que um identificador de estado ou filtro de conteúdo não concede permissão.

## Como usar esta referência

Para uma primeira análise, concentre-se nos controles obrigatórios, na validação de entradas,
na autenticação e no estado da aplicação. As seções restantes são ideias
opcionais para implantações mais complexas, não uma lista de produtos que você precisa instalar.
Por exemplo, se uma ferramenta lê um arquivo, verifique se o chamador pode ler esse arquivo
e se o caminho resolvido permanece dentro do diretório permitido.

**Verificação:** Um identificador de arquivo imprevisível basta para autorizar a leitura?
Não. Verifique o chamador e o acesso dele a esse arquivo específico em cada solicitação.
Use a [referência de controles](./mcp-security-controls.md) para uma análise mais aprofundada.

Este guia abrangente apresenta as práticas recomendadas essenciais de segurança para
implementar sistemas do Model Context Protocol ((MCP)) com base na
**Especificação do MCP de 2026-07-28** e nos padrões atuais do setor. Essas
práticas abordam tanto preocupações tradicionais de segurança quanto ameaças específicas de IA
exclusivas das implantações do MCP.

Use a [especificação do `2026-07-28` MCP](https://modelcontextprotocol.io/specification/2026-07-28/),
[requisitos de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
e as [orientações oficiais de segurança](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
como fonte dos requisitos do protocolo.

## Modelo atual de solicitação

Envie a versão reservada do protocolo, a identidade do cliente e os recursos
`_meta` em cada solicitação. O HTTP também exige `MCP-Protocol-Version`,
`Mcp-Method`e `Mcp-Name` para operações nomeadas. Use `server/discover`;
não há handshake nem sessão de protocolo. Valide Host e Origin antes do
despacho. Use `resultType` e indicações de cache privado para dados dependentes do chamador.

Use MRTR para entradas adicionais, reautorize cada tentativa e vincule os dados protegidos
`requestState` à entidade principal, à operação e à expiração. Trate a saída da ferramenta e o
texto do recurso como dados não confiáveis. Use argumentos explícitos e identificadores vinculados à entidade principal,
não uma conexão, para o estado da aplicação. Consulte a
[lista de verificação completa do modelo de solicitação](./README.md#secure-the-current-request-model)
e o [exemplo de autorização](./samples/cimd-dcr-auth/README.md).

## Requisitos críticos de segurança

### Controles de segurança obrigatórios (Requisitos MUST)

1. **Validação de tokens**: Os servidores MCP **MUST NOT** aceitar tokens que não tenham sido emitidos explicitamente para o próprio servidor MCP
2. **Verificação de autorização**: Os servidores MCP que implementam autorização **MUST** verificar TODAS as solicitações recebidas
3. **Consentimento do usuário**: Os servidores proxy MCP que usam IDs de cliente estáticos de terceiros **MUST** obter consentimento explícito para cada cliente MCP antes de encaminhar um fluxo de autorização
4. **Segurança de identificadores de estado**: Os servidores MCP **MUST NOT** considerar a posse de um
	identificador de estado da aplicação como autenticação e **MUST** autorizar todas as
	solicitações que o utilizem

## Práticas essenciais de segurança

### 1. Validação e sanitização de entradas
- **Validação de entradas**: Valide os argumentos das ferramentas de acordo com esquemas e regras de negócio. Trate o conteúdo recuperado como não confiável; somente a validação não pode evitar toda injeção de prompt.
- **Aplicação de esquemas de parâmetros**: Implemente validação rigorosa de esquema JSON para todos os parâmetros de ferramentas e entradas de API
- **Filtragem de conteúdo**: Use ferramentas de detecção, como Microsoft Prompt Shields e Azure Content Safety, quando apropriado; um resultado aprovado não garante que o conteúdo seja seguro
- **Sanitização de saída**: Valide e sanitize todas as saídas do modelo antes de apresentá-las aos usuários ou a sistemas subsequentes

### 2. Excelência em autenticação e autorização  
- **Provedores de identidade externos**: Delegue a autenticação a provedores de identidade consolidados (Microsoft Entra ID, provedores OAuth 2.1) em vez de implementar autenticação personalizada
- **Registro de clientes**: Prefira Documentos de Metadados de ID de Cliente ou pré-registro; use o Registro Dinâmico de Clientes obsoleto apenas para compatibilidade
- **Descoberta OAuth**: Publique metadados de recursos RFC 9728 e um
  `resource_metadata` desafio. Inclua RFC 8707 `resource` tanto nas solicitações de
  autorização quanto de token
- **PKCE e validação de resposta**: Use S256. Valide um RFC 9207 `iss`
  presente por comparação exata antes da troca de token, mesmo sem anúncio;
  rejeite a ausência de um `iss` quando o suporte tiver sido anunciado
- **Credenciais vinculadas ao emissor**: Vincule registros e tokens ao emissor;
  faça novo registro ao mudar de servidor de autorização
- **Busca de metadados**: Aplique identidade CIMD/validação de redirecionamento e SSRF
  aos endereços resolvidos, redirecionamentos, alterações de DNS, tamanhos e tempos limite
- **Permissões granulares**: Implemente permissões granulares e específicas para cada ferramenta, seguindo o princípio do menor privilégio
- **Gerenciamento do ciclo de vida de tokens**: Use tokens de acesso de curta duração, com rotação segura e validação adequada do público-alvo
- **Autenticação multifator**: Exija MFA para acesso administrativo humano; use credenciais não interativas adequadas para cargas de trabalho de serviço

### 3. Protocolos de comunicação seguros
- **Segurança da camada de transporte**: Use HTTPS com validação adequada de certificados
	para comunicações MCP remotas por HTTP; use isolamento de processos e credenciais
	de ambiente para servidores stdio locais
- **Criptografia de ponta a ponta**: Implemente camadas adicionais de criptografia para dados altamente confidenciais em trânsito e em repouso
- **Gerenciamento de certificados**: Mantenha o gerenciamento adequado do ciclo de vida dos certificados, com processos automatizados de renovação
- **Aplicação da versão do protocolo**: Use o MCP `2026-07-28`, inclua os metadados de versão exigidos
	em cada solicitação e rejeite versões não compatíveis

### 4. Limitação avançada de taxa e proteção de recursos
- **Limitação de taxa em várias camadas**: Implemente limitação de taxa por usuário, credencial,
  operação, ferramenta e recurso para evitar abusos
- **Limitação adaptativa de taxa**: Use limitação de taxa baseada em aprendizado de máquina, que se adapte a padrões de uso e indicadores de ameaça
- **Gerenciamento de cotas de recursos**: Defina limites adequados para recursos computacionais, uso de memória e tempo de execução
- **Proteção contra DDoS**: Implemente sistemas abrangentes de proteção contra DDoS e análise de tráfego

### 5. Registro e monitoramento abrangentes
- **Registro de auditoria estruturado**: Implemente registros detalhados e pesquisáveis para todas as operações MCP, execuções de ferramentas e eventos de segurança
- **Monitoramento de segurança em tempo real**: Implemente sistemas SIEM com detecção de anomalias baseada em IA para cargas de trabalho MCP
- **Registro em conformidade com a privacidade**: Registre eventos de segurança respeitando os requisitos e regulamentos de privacidade de dados
- **Integração com resposta a incidentes**: Conecte os sistemas de registro a fluxos de trabalho automatizados de resposta a incidentes

### 6. Práticas aprimoradas de armazenamento seguro
- **Módulos de segurança de hardware**: Use armazenamento de chaves respaldado por HSM (Azure Key Vault, AWS CloudHSM) para operações criptográficas críticas
- **Gerenciamento de chaves de criptografia**: Implemente rotação, segregação e controles de acesso adequados para chaves de criptografia
- **Gerenciamento de segredos**: Armazene todas as chaves de API, tokens e credenciais em sistemas dedicados de gerenciamento de segredos
- **Classificação de dados**: Classifique os dados de acordo com os níveis de confidencialidade e aplique medidas de proteção adequadas

### 7. Gerenciamento avançado de tokens
- **Prevenção de repasse de tokens**: Proíba explicitamente padrões de repasse de tokens que contornem os controles de segurança
- **Validação de público-alvo**: Verifique sempre se as declarações de público-alvo dos tokens correspondem à identidade do servidor MCP pretendido
- **Autorização baseada em declarações**: Implemente autorização granular com base nas declarações do token e nos atributos do usuário
- **Vinculação de tokens**: Valide se os tokens se destinam ao recurso MCP pretendido e
	vincule os identificadores de estado da aplicação no servidor à entidade principal autenticada

### 8. Estado seguro da aplicação

- **Identificadores de estado criptográficos**: Gere identificadores opacos e não determinísticos
	para estados que persistem entre solicitações
- **Vinculação específica ao usuário**: Vincule cada identificador no servidor à entidade principal
	autenticada; não confie em um ID de usuário fornecido pelo cliente
- **Controles de ciclo de vida**: Faça os identificadores expirarem e revogue-os; defina como os chamadores
	se recuperam de estados obsoletos
- **Autorização por solicitação**: Verifique novamente a autorização sempre que um identificador for
	apresentado; um identificador é um nome, não uma credencial

### 9. Controles de segurança específicos para IA
- **Defesa contra injeção de prompt**: Implemente o Microsoft Prompt Shields com técnicas de destaque, delimitadores e marcação de dados
- **Prevenção contra envenenamento de ferramentas**: Valide os metadados das ferramentas, monitore alterações dinâmicas e verifique a integridade das ferramentas
- **Validação da saída do modelo**: Analise as saídas do modelo em busca de possível vazamento de dados, conteúdo nocivo ou violações de políticas de segurança
- **Proteção da janela de contexto**: Implemente controles para evitar ataques de envenenamento e manipulação da janela de contexto

### 10. Segurança na execução de ferramentas
- **Isolamento em sandbox de execução**: Execute ferramentas em ambientes isolados e conteinerizados, com limites de recursos
- **Isolamento do sistema de arquivos**: Normalize os caminhos e resolva os links simbólicos antes de aplicar as restrições ao
  diretório permitido; um parâmetro de caminho ou URI de recurso não é autorização
- **Separação de privilégios**: Execute ferramentas com os privilégios mínimos necessários e contas de serviço separadas
- **Isolamento de rede**: Implemente segmentação de rede para ambientes de execução de ferramentas
- **Monitoramento de execução**: Monitore a execução de ferramentas para detectar comportamentos anômalos, uso de recursos e violações de segurança

### 11. Validação contínua de segurança
- **Testes de segurança automatizados**: Integre testes de segurança aos pipelines de CI/CD com ferramentas como GitHub Advanced Security
- **Gerenciamento de vulnerabilidades**: Analise regularmente todas as dependências, incluindo modelos de IA e serviços externos
- **Testes de penetração**: Realize avaliações de segurança regulares voltadas especificamente para implementações do MCP
- **Revisões de código de segurança**: Implemente revisões de segurança obrigatórias para todas as alterações de código relacionadas ao MCP

### 12. Segurança da cadeia de suprimentos de IA
- **Verificação de componentes**: Verifique a procedência, a integridade e a segurança de todos os componentes de IA (modelos, embeddings, APIs)
- **Gerenciamento de dependências**: Mantenha inventários atualizados de todas as dependências de software e IA, com acompanhamento de vulnerabilidades
- **Repositórios confiáveis**: Use fontes verificadas e confiáveis para todos os modelos, bibliotecas e ferramentas de IA
- **Monitoramento da cadeia de suprimentos**: Monitore continuamente possíveis comprometimentos em provedores de serviços de IA e repositórios de modelos

## Padrões avançados de segurança

### Observações sobre recursos legados

[Roots, Sampling, Logging e DCR estão obsoletos, mas não foram removidos](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Prefira argumentos explícitos, APIs diretas de provedores de LLM, stderr,/OpenTelemetry
e CIMD ou pré-registro. O registro de protocolo mantido usa por solicitação
`_meta["io.modelcontextprotocol/logLevel"]`, não `logging/setLevel`.

### Arquitetura Zero Trust para MCP
- **Nunca confie, sempre verifique**: Implemente verificação contínua para todos os participantes do MCP
- **Microssegmentação**: Isole os componentes do MCP com controles granulares de rede e identidade
- **Acesso condicional**: Implemente controles de acesso baseados em risco, que se adaptem ao contexto e ao comportamento
- **Avaliação contínua de riscos**: Avalie dinamicamente a postura de segurança com base nos indicadores de ameaça atuais

### Implementação de IA com preservação da privacidade
- **Minimização de dados**: Exponha apenas os dados mínimos necessários para cada operação MCP
- **Privacidade diferencial**: Implemente técnicas de preservação da privacidade para o processamento de dados confidenciais
- **Criptografia homomórfica**: Use técnicas avançadas de criptografia para computação segura com dados criptografados
- **Aprendizado federado**: Implemente abordagens de aprendizado distribuído que preservem a localidade e a privacidade dos dados

### Resposta a incidentes para sistemas de IA
- **Procedimentos de incidentes específicos para IA**: Desenvolva procedimentos de resposta a incidentes adaptados a ameaças específicas de IA e MCP
- **Resposta automatizada**: Implemente contenção e correção automatizadas para incidentes comuns de segurança de IA  
- **Recursos forenses**: Mantenha prontidão forense para comprometimentos de sistemas de IA e violações de dados
- **Procedimentos de recuperação**: Estabeleça procedimentos de recuperação contra envenenamento de modelos de IA, ataques de injeção de prompt e comprometimentos de serviços

## Recursos e padrões de implementação

### 🏔️ Treinamento prático em segurança
- **[Workshop do MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** - Workshop prático abrangente para proteger servidores MCP no Azure
- **[Guia de segurança do OWASP MCP para Azure](https://microsoft.github.io/mcp-azure-security-guide/)** - Arquitetura de referência e orientações de implementação do OWASP MCP Top 10

### Documentação oficial do MCP
- [Especificação do MCP de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Especificação atual do protocolo MCP
- [Práticas recomendadas de segurança do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Orientações oficiais de segurança
- [Especificação de autorização do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - Padrões de autorização HTTP
- [Transportes do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Requisitos de transporte

### Soluções de segurança da Microsoft
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Proteção avançada contra injeção de prompt
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Filtragem abrangente de conteúdo de IA
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Gerenciamento empresarial de identidade e acesso
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Gerenciamento seguro de segredos e credenciais
- [GitHub Advanced Security](https://github.com/security/advanced-security) - Verificação da cadeia de suprimentos e da segurança do código

### Padrões e estruturas de segurança
- [Práticas recomendadas de segurança do OAuth 2.1](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Orientações atuais de segurança do OAuth
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Riscos de segurança de aplicativos Web
- [OWASP Top 10 para LLMs](https://genai.owasp.org/download/43299/?tmstv=1731900559) - Riscos de segurança específicos de IA
- [NIST AI Risk Management Framework](https://www.nist.gov/itl/ai-risk-management-framework) - Gerenciamento abrangente de riscos de IA
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Sistemas de gerenciamento de segurança da informação

### Guias de implementação e tutoriais
- [Azure API Management como gateway de autenticação MCP](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Padrões de autenticação empresarial
- [Microsoft Entra ID com servidores MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Integração com provedores de identidade
- [Implementação de armazenamento seguro de tokens](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Práticas recomendadas de gerenciamento de tokens
- [IA confidencial](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Proteja dados e modelos durante o uso com computação confidencial

### Recursos avançados de segurança
- [Ciclo de vida de desenvolvimento de segurança da Microsoft](https://www.microsoft.com/sdl) - Práticas de desenvolvimento seguro
- [Orientações de red teaming para IA](https://learn.microsoft.com/security/ai-red-team/) - Testes de segurança específicos para IA
- [Modelagem de ameaças para sistemas de IA](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Metodologia de modelagem de ameaças para IA
- [Engenharia de privacidade para IA](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Técnicas de IA que preservam a privacidade

### Conformidade e governança
- [Conformidade com o GDPR para IA](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Conformidade com a privacidade em sistemas de IA
- [Estrutura de governança de IA](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Implementação de IA responsável
- [SOC 2 para serviços de IA](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Controles de segurança para provedores de serviços de IA
- [Conformidade com a HIPAA para IA](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Requisitos de conformidade para IA na área da saúde

### DevSecOps e automação
- [Pipeline DevSecOps para IA](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Pipelines seguros de desenvolvimento de IA
- [Testes de segurança automatizados](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Validação contínua de segurança
- [Segurança de infraestrutura como código](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Implantação segura de infraestrutura
- [Segurança de contêineres para IA](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Segurança da conteinerização de cargas de trabalho de IA

### Monitoramento e resposta a incidentes  
- [Azure Monitor para cargas de trabalho de IA](https://learn.microsoft.com/azure/azure-monitor/overview) - Soluções abrangentes de monitoramento
- [Resposta a incidentes de segurança de IA](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Procedimentos de resposta a incidentes específicos para IA
- [SIEM para sistemas de IA](https://learn.microsoft.com/azure/sentinel/overview) - Gerenciamento de eventos e informações de segurança
- [Microsoft Sentinel: inteligência contra ameaças](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Integre feeds de inteligência contra ameaças ao monitoramento de segurança

## 🔄 Melhoria contínua

### Mantenha-se atualizado sobre a evolução dos padrões
- **Atualizações da especificação MCP**: Acompanhe as alterações oficiais na especificação MCP e os avisos de segurança
- **Inteligência contra ameaças**: Inscreva-se em feeds de ameaças à segurança de IA e em bancos de dados de vulnerabilidades  
- **Participação da comunidade**: Participe de discussões e grupos de trabalho da comunidade de segurança MCP
- **Avaliação regular**: Realize avaliações trimestrais da postura de segurança e atualize as práticas de acordo

### Como contribuir para a segurança do MCP
- **Pesquisa em segurança**: Contribua para a pesquisa de segurança do MCP e para os programas de divulgação de vulnerabilidades
- **Compartilhamento de práticas recomendadas**: Compartilhe implementações de segurança e aprendizados com a comunidade
- **Desenvolvimento de padrões**: Participe do desenvolvimento da especificação MCP e da criação de padrões de segurança
- **Desenvolvimento de ferramentas**: Desenvolva e compartilhe ferramentas e bibliotecas de segurança para o ecossistema MCP

---

*Este documento reflete as práticas recomendadas de segurança do MCP em 9 de setembro de 2026,
com base na especificação MCP `2026-07-28`. As práticas de segurança devem ser revisadas
regularmente à medida que o protocolo e o cenário de ameaças evoluem.*

## Conclusão

Autorize cada operação de forma independente, trate conteúdo externo como não confiável
e proteja o estado sem depender da posse de um identificador.

## Próximos passos

- Anterior: [Lição de segurança](./README.md)
- Próximo opcional: [Práticas recomendadas de segurança do MCP](./mcp-security-best-practices.md)
- Voltar para: [Visão geral do módulo de segurança](./README.md)
- Continue a jornada principal: [Autenticação simples](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->