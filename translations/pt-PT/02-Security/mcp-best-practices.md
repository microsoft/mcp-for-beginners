# Referência rápida de segurança do MCP

Esta lição tem como alvo a [especificação do MCP de 2026-07-28][mcp-spec].

[mcp-spec]: https://modelcontextprotocol.io/specification/2026-07-28/

**Nível:** Referência intermédia. **Tempo estimado:** 30 minutos, sem contar com a
configuração.

**Pré-requisitos:** Conclua primeiro a [lição de segurança](./README.md) primeiro. O
de um token **destinatário** identifica o serviço a que se destina; o seu **âmbito**
indica uma operação permitida. Consulte os [termos avançados](./README.md#terms-for-the-advanced-references)
para obter informações sobre OAuth e a terminologia dos pedidos.

## Objetivos de aprendizagem

Depois de ler esta referência, será capaz de:

- Identificar as verificações de autenticação, autorização e tratamento de entradas de uma ferramenta.
- Explicar por que motivo um identificador de estado ou um filtro de conteúdo não concede autorização.

## Como utilizar esta referência

Numa primeira revisão, concentre-se nos controlos obrigatórios, na validação de entradas,
na autenticação e no estado da aplicação. As secções restantes são ideias opcionais
para implementações mais complexas, não uma lista de produtos que tem de instalar.
Por exemplo, se uma ferramenta ler um ficheiro, verifique se o autor do pedido pode ler esse ficheiro
e se o caminho resolvido permanece dentro do diretório permitido.

**Verificação:** Um identificador de ficheiro imprevisível é suficiente para autorizar a leitura?
Não. Verifique o autor do pedido e o respetivo acesso a esse ficheiro específico em cada pedido.
Utilize a [referência de controlos](./mcp-security-controls.md) para uma análise mais aprofundada.

Este guia abrangente descreve as melhores práticas essenciais de segurança para
implementar sistemas Model Context Protocol (MCP) com base na
**Especificação MCP de 2026-07-28** e nas normas atuais do setor. Estas
práticas abordam tanto as preocupações de segurança tradicionais como as ameaças específicas da IA
exclusivas das implementações do MCP.

Utilize a [especificação `2026-07-28` do MCP](https://modelcontextprotocol.io/specification/2026-07-28/),
[os requisitos de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization),
e as [orientações oficiais de segurança](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)
como fonte dos requisitos do protocolo.

## Modelo de pedidos atual

Envie a versão reservada do protocolo, a identidade do cliente e as capacidades
`_meta` em cada pedido. O HTTP também exige `MCP-Protocol-Version`,
`Mcp-Method`, e `Mcp-Name` para operações identificadas. Utilize `server/discover`;
não existe qualquer handshake nem sessão de protocolo. Valide Host e Origin antes do
encaminhamento. Utilize `resultType` e indicações de cache privado para dados dependentes do autor do pedido.

Utilize MRTR para entradas adicionais, volte a autorizar cada tentativa e associe os
`requestState` ao respetivo principal, operação e prazo de validade. Trate os resultados das ferramentas e o
texto dos recursos como dados não fidedignos. Utilize argumentos explícitos e identificadores associados ao principal,
e não uma ligação, para o estado da aplicação. Consulte a
[lista de verificação completa do modelo de pedidos](./README.md#secure-the-current-request-model)
e o [exemplo de autorização](./samples/cimd-dcr-auth/README.md).

## Requisitos de segurança críticos

### Controlos de segurança obrigatórios (Requisitos MUST)

1. **Validação de tokens**: Os servidores MCP **MUST NOT** aceitar tokens que não tenham sido emitidos explicitamente para o próprio servidor MCP
2. **Verificação da autorização**: Os servidores MCP que implementam autorização **MUST** verificar TODOS os pedidos recebidos
3. **Consentimento do utilizador**: Os servidores proxy MCP que utilizam IDs de cliente estáticos de terceiros **MUST** obter consentimento explícito para cada cliente MCP antes de encaminhar um fluxo de autorização
4. **Segurança dos identificadores de estado**: Os servidores MCP **MUST NOT** considerar que a posse de um
	identificador de estado da aplicação equivale a autenticação e **MUST** autorizar cada
	pedido que o utilize

## Práticas de segurança fundamentais

### 1. Validação e sanitização de entradas
- **Validação de entradas**: Valide os argumentos das ferramentas face a esquemas e regras de negócio. Trate o conteúdo obtido como não fidedigno; só a validação não consegue impedir todas as injeções de prompts.
- **Aplicação do esquema dos parâmetros**: Implemente uma validação rigorosa do esquema JSON para todos os parâmetros das ferramentas e entradas da API
- **Filtragem de conteúdo**: Utilize ferramentas de deteção como o Microsoft Prompt Shields e o Azure Content Safety, quando adequado; um resultado aprovado não garante que o conteúdo seja seguro
- **Sanitização de resultados**: Valide e sanitize todos os resultados do modelo antes de os apresentar aos utilizadores ou a sistemas a jusante

### 2. Excelência na autenticação e autorização  
- **Fornecedores de identidade externos**: Delegue a autenticação em fornecedores de identidade estabelecidos (Microsoft Entra ID, fornecedores OAuth 2.1) em vez de implementar autenticação personalizada
- **Registo de clientes**: Prefira documentos de metadados de ID de cliente ou o pré-registo; utilize o Registo dinâmico de clientes preterido apenas por motivos de compatibilidade
- **Descoberta OAuth**: Publique metadados de recursos RFC 9728 e um
  `resource_metadata` desafio. Inclua RFC 8707 `resource` tanto nos pedidos de
  autorização como nos pedidos de token
- **PKCE e validação de respostas**: Utilize S256. Valide um RFC 9207 `iss`
  presente através de uma comparação exata antes da troca de tokens, mesmo sem anúncio;
  rejeite um `iss` em falta quando o suporte tiver sido anunciado
- **Credenciais associadas ao emissor**: Associe os registos e os tokens ao emissor;
  volte a registar ao mudar de servidor de autorização
- **Obtenção de metadados**: Aplique a identidade CIMD/a validação de redirecionamentos e os controlos SSRF
  a endereços resolvidos, redirecionamentos, alterações de DNS, tamanhos e tempos limite
- **Permissões granulares**: Implemente permissões granulares e específicas das ferramentas, seguindo o princípio do menor privilégio
- **Gestão do ciclo de vida dos tokens**: Utilize tokens de acesso de curta duração, com rotação segura e validação adequada do destinatário
- **Autenticação multifator**: Exija MFA para o acesso administrativo humano; utilize credenciais não interativas adequadas para cargas de trabalho de serviços

### 3. Protocolos de comunicação seguros
- **Segurança da camada de transporte**: Utilize HTTPS com validação adequada de certificados
	para comunicações MCP remotas por HTTP; utilize isolamento de processos e credenciais de ambiente
	para servidores stdio locais
- **Encriptação ponto a ponto**: Implemente camadas de encriptação adicionais para dados altamente sensíveis em trânsito e em repouso
- **Gestão de certificados**: Mantenha uma gestão adequada do ciclo de vida dos certificados, com processos de renovação automatizados
- **Aplicação da versão do protocolo**: Utilize o MCP `2026-07-28`, inclua os metadados de
	versão obrigatórios em cada pedido e rejeite versões não suportadas

### 4. Limitação avançada de pedidos e proteção de recursos
- **Limitação de pedidos em várias camadas**: Implemente a limitação de pedidos por utilizador, credencial,
  operação, ferramenta e recurso para impedir abusos
- **Limitação adaptativa de pedidos**: Utilize uma limitação de pedidos baseada em aprendizagem automática que se adapte aos padrões de utilização e aos indicadores de ameaças
- **Gestão de quotas de recursos**: Defina limites adequados para recursos computacionais, utilização de memória e tempo de execução
- **Proteção contra DDoS**: Implemente sistemas abrangentes de proteção contra DDoS e análise de tráfego

### 5. Registo e monitorização abrangentes
- **Registo de auditoria estruturado**: Implemente registos detalhados e pesquisáveis de todas as operações MCP, execuções de ferramentas e eventos de segurança
- **Monitorização de segurança em tempo real**: Implemente sistemas SIEM com deteção de anomalias baseada em IA para cargas de trabalho MCP
- **Registo em conformidade com a privacidade**: Registe eventos de segurança respeitando os requisitos e regulamentos de privacidade dos dados
- **Integração da resposta a incidentes**: Ligue os sistemas de registo a fluxos de trabalho automatizados de resposta a incidentes

### 6. Práticas reforçadas de armazenamento seguro
- **Módulos de segurança de hardware**: Utilize armazenamento de chaves apoiado por HSM (Azure Key Vault, AWS CloudHSM) para operações criptográficas críticas
- **Gestão de chaves de encriptação**: Implemente rotação, segregação e controlos de acesso adequados para as chaves de encriptação
- **Gestão de segredos**: Armazene todas as chaves de API, tokens e credenciais em sistemas dedicados de gestão de segredos
- **Classificação de dados**: Classifique os dados de acordo com os níveis de sensibilidade e aplique medidas de proteção adequadas

### 7. Gestão avançada de tokens
- **Prevenção da passagem direta de tokens**: Proíba explicitamente padrões de passagem direta de tokens que contornem os controlos de segurança
- **Validação do destinatário**: Verifique sempre se as declarações de destinatário dos tokens correspondem à identidade do servidor MCP pretendido
- **Autorização baseada em declarações**: Implemente uma autorização granular baseada nas declarações dos tokens e nos atributos dos utilizadores
- **Vinculação de tokens**: Valide se os tokens se destinam ao recurso MCP pretendido e
	associe identificadores de estado da aplicação, do lado do servidor, ao principal autenticado

### 8. Estado seguro da aplicação

- **Identificadores de estado criptográficos**: Gere identificadores opacos e não determinísticos
	para o estado que abrange vários pedidos
- **Vinculação específica do utilizador**: Associe cada identificador, do lado do servidor, ao principal
	autenticado; não confie num ID de utilizador fornecido pelo cliente
- **Controlos do ciclo de vida**: Faça expirar e revogue os identificadores e defina como os autores dos pedidos
	recuperam de estados obsoletos
- **Autorização por pedido**: Volte a verificar a autorização sempre que um identificador seja
	apresentado; um identificador é um nome, não uma credencial

### 9. Controlos de segurança específicos da IA
- **Defesa contra injeção de prompts**: Implemente o Microsoft Prompt Shields com técnicas de realce, delimitadores e marcação de dados
- **Prevenção do envenenamento de ferramentas**: Valide os metadados das ferramentas, monitorize alterações dinâmicas e verifique a integridade das ferramentas
- **Validação dos resultados do modelo**: Analise os resultados do modelo para detetar possíveis fugas de dados, conteúdo nocivo ou violações das políticas de segurança
- **Proteção da janela de contexto**: Implemente controlos para impedir ataques de envenenamento e manipulação da janela de contexto

### 10. Segurança da execução de ferramentas
- **Execução em sandbox**: Execute as ferramentas em ambientes isolados e contentorizados, com limites de recursos
- **Isolamento do sistema de ficheiros**: Normalize os caminhos e resolva as ligações simbólicas antes de aplicar
  o diretório permitido; um parâmetro de caminho ou URI de recurso não constitui autorização
- **Separação de privilégios**: Execute as ferramentas com os privilégios mínimos necessários e contas de serviço separadas
- **Isolamento de rede**: Implemente segmentação de rede para os ambientes de execução das ferramentas
- **Monitorização da execução**: Monitorize a execução das ferramentas para detetar comportamentos anómalos, utilização de recursos e violações de segurança

### 11. Validação contínua da segurança
- **Testes de segurança automatizados**: Integre testes de segurança nos pipelines de CI/CD com ferramentas como o GitHub Advanced Security
- **Gestão de vulnerabilidades**: Analise regularmente todas as dependências, incluindo modelos de IA e serviços externos
- **Testes de penetração**: Realize avaliações de segurança regulares que visem especificamente as implementações do MCP
- **Revisões de código de segurança**: Implemente revisões de segurança obrigatórias para todas as alterações de código relacionadas com o MCP

### 12. Segurança da cadeia de fornecimento de IA
- **Verificação de componentes**: Verifique a proveniência, a integridade e a segurança de todos os componentes de IA (modelos, incorporações, APIs)
- **Gestão de dependências**: Mantenha inventários atualizados de todas as dependências de software e IA, com acompanhamento de vulnerabilidades
- **Repositórios fidedignos**: Utilize fontes verificadas e fidedignas para todos os modelos, bibliotecas e ferramentas de IA
- **Monitorização da cadeia de fornecimento**: Monitorize continuamente a ocorrência de comprometimentos em fornecedores de serviços de IA e repositórios de modelos

## Padrões avançados de segurança

### Notas sobre funcionalidades antigas

[Roots, Sampling, Logging e DCR estão obsoletos, não foram removidos](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Prefira argumentos explícitos, APIs diretas de fornecedores de LLM, stderr,/OpenTelemetry,
e CIMD ou pré-registo. O registo do protocolo mantido utiliza, por pedido,
`_meta["io.modelcontextprotocol/logLevel"]`, e não `logging/setLevel`.

### Arquitetura Zero Trust para MCP
- **Nunca confie, verifique sempre**: Implemente a verificação contínua de todos os participantes MCP
- **Microssegmentação**: Isole os componentes MCP com controlos granulares de rede e identidade
- **Acesso condicional**: Implemente controlos de acesso baseados no risco, que se adaptem ao contexto e ao comportamento
- **Avaliação contínua do risco**: Avalie dinamicamente a postura de segurança com base nos indicadores de ameaças atuais

### Implementação de IA com preservação da privacidade
- **Minimização de dados**: Exponha apenas os dados estritamente necessários para cada operação MCP
- **Privacidade diferencial**: Implemente técnicas de preservação da privacidade para o tratamento de dados sensíveis
- **Encriptação homomórfica**: Utilize técnicas avançadas de encriptação para efetuar computação segura sobre dados encriptados
- **Aprendizagem federada**: Implemente abordagens de aprendizagem distribuída que preservem a localidade e a privacidade dos dados

### Resposta a incidentes para sistemas de IA
- **Procedimentos de incidentes específicos de IA**: Desenvolva procedimentos de resposta a incidentes adaptados às ameaças específicas da IA e do MCP
- **Resposta automatizada**: Implemente contenção e correção automatizadas para incidentes comuns de segurança de IA  
- **Capacidades forenses**: Mantenha a preparação forense para comprometimentos de sistemas de IA e violações de dados
- **Procedimentos de recuperação**: Estabeleça procedimentos para recuperar de envenenamento de modelos de IA, ataques de injeção de prompts e comprometimentos de serviços

## Recursos e normas de implementação

### 🏔️ Formação prática em segurança
- **[Workshop do MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)** - Workshop prático abrangente sobre a proteção de servidores MCP no Azure
- **[Guia de segurança do OWASP MCP para Azure](https://microsoft.github.io/mcp-azure-security-guide/)** - Arquitetura de referência e orientações de implementação do OWASP MCP Top 10

### Documentação oficial do MCP
- [Especificação do MCP de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/) - Especificação atual do protocolo MCP
- [Melhores práticas de segurança do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices) - Orientações oficiais de segurança
- [Especificação de autorização do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization) - Padrões de autorização HTTP
- [Transportes do MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/) - Requisitos de transporte

### Soluções de segurança da Microsoft
- [Microsoft Prompt Shields](https://learn.microsoft.com/azure/ai-services/content-safety/concepts/jailbreak-detection) - Proteção avançada contra injeção de prompts
- [Azure Content Safety](https://learn.microsoft.com/azure/ai-services/content-safety/) - Filtragem abrangente de conteúdo de IA
- [Microsoft Entra ID](https://learn.microsoft.com/entra/identity-platform/v2-oauth2-auth-code-flow) - Gestão empresarial de identidade e acesso
- [Azure Key Vault](https://learn.microsoft.com/azure/key-vault/general/basic-concepts) - Gestão segura de segredos e credenciais
- [GitHub Advanced Security](https://github.com/security/advanced-security) - Análise de segurança do código e da cadeia de fornecimento

### Normas e estruturas de segurança
- [Melhores práticas de segurança do OAuth 2.1](https://datatracker.ietf.org/doc/html/draft-ietf-oauth-security-topics) - Orientações atuais de segurança OAuth
- [OWASP Top 10](https://owasp.org/www-project-top-ten/) - Riscos de segurança de aplicações Web
- [OWASP Top 10 para LLMs](https://genai.owasp.org/download/43299/?tmstv=1731900559) - Riscos de segurança específicos da IA
- [Quadro de Gestão de Riscos de IA do NIST](https://www.nist.gov/itl/ai-risk-management-framework) - Gestão abrangente dos riscos de IA
- [ISO 27001:2022](https://www.iso.org/standard/27001) - Sistemas de gestão da segurança da informação

### Guias de implementação e tutoriais
- [Azure API Management como gateway de autenticação MCP](https://techcommunity.microsoft.com/blog/integrationsonazureblog/azure-api-management-your-auth-gateway-for-mcp-servers/4402690) - Padrões de autenticação empresarial
- [Microsoft Entra ID com servidores MCP](https://den.dev/blog/mcp-server-auth-entra-id-session/) - Integração de fornecedores de identidade
- [Implementação de armazenamento seguro de tokens](https://youtu.be/uRdX37EcCwg?si=6fSChs1G4glwXRy2) - Melhores práticas de gestão de tokens
- [IA confidencial](https://learn.microsoft.com/azure/confidential-computing/confidential-ai) - Proteja os dados e os modelos durante a utilização com computação confidencial

### Recursos avançados de segurança
- [Ciclo de vida de desenvolvimento de segurança da Microsoft](https://www.microsoft.com/sdl) - Práticas de desenvolvimento seguro
- [Orientações para red teaming de IA](https://learn.microsoft.com/security/ai-red-team/) - Testes de segurança específicos para IA
- [Modelação de ameaças para sistemas de IA](https://learn.microsoft.com/en-us/security/engineering/threat-modeling-aiml) - Metodologia de modelação de ameaças para IA
- [Engenharia de privacidade para IA](https://www.microsoft.com/en-us/research/group/privacy-preserving-machine-learning-innovation/) - Técnicas de IA que preservam a privacidade

### Conformidade e governação
- [Conformidade com o RGPD para IA](https://learn.microsoft.com/compliance/regulatory/gdpr-data-protection-impact-assessments) - Conformidade com a privacidade em sistemas de IA
- [Quadro de governação da IA](https://learn.microsoft.com/azure/foundry/responsible-use-of-ai-overview) - Implementação de IA responsável
- [SOC 2 para serviços de IA](https://learn.microsoft.com/compliance/regulatory/offering-soc) - Controlos de segurança para fornecedores de serviços de IA
- [Conformidade com a HIPAA para IA](https://learn.microsoft.com/compliance/regulatory/offering-hipaa-hitech) - Requisitos de conformidade para IA na área da saúde

### DevSecOps e automatização
- [Pipeline de DevSecOps para IA](https://learn.microsoft.com/azure/devops/migrate/security-validation-cicd-pipeline) - Pipelines de desenvolvimento seguro de IA
- [Testes de segurança automatizados](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Validação contínua da segurança
- [Segurança da infraestrutura como código](https://learn.microsoft.com/azure/architecture/solution-ideas/articles/devsecops-infrastructure-as-code) - Implementação segura da infraestrutura
- [Segurança de contentores para IA](https://learn.microsoft.com/azure/container-instances/container-instances-image-security) - Segurança da conteinerização de cargas de trabalho de IA

### Monitorização e resposta a incidentes  
- [Azure Monitor para cargas de trabalho de IA](https://learn.microsoft.com/azure/azure-monitor/overview) - Soluções abrangentes de monitorização
- [Resposta a incidentes de segurança de IA](https://learn.microsoft.com/security/compass/incident-response-playbooks) - Procedimentos de resposta a incidentes específicos para IA
- [SIEM para sistemas de IA](https://learn.microsoft.com/azure/sentinel/overview) - Gestão de informações e eventos de segurança
- [Informações sobre ameaças do Microsoft Sentinel](https://learn.microsoft.com/azure/sentinel/threat-intelligence-integration) - Integre feeds de informações sobre ameaças na monitorização de segurança

## 🔄 Melhoria contínua

### Mantenha-se a par da evolução das normas
- **Atualizações da especificação MCP**: Acompanhe as alterações oficiais da especificação MCP e os avisos de segurança
- **Informações sobre ameaças**: Subscreva feeds de ameaças à segurança de IA e bases de dados de vulnerabilidades  
- **Envolvimento da comunidade**: Participe nas discussões e nos grupos de trabalho da comunidade de segurança MCP
- **Avaliação regular**: Realize avaliações trimestrais da postura de segurança e atualize as práticas em conformidade

### Contribuir para a segurança do MCP
- **Investigação em segurança**: Contribua para a investigação em segurança do MCP e para programas de divulgação de vulnerabilidades
- **Partilha de melhores práticas**: Partilhe com a comunidade implementações de segurança e lições aprendidas
- **Desenvolvimento de normas**: Participe no desenvolvimento da especificação MCP e na criação de normas de segurança
- **Desenvolvimento de ferramentas**: Desenvolva e partilhe ferramentas e bibliotecas de segurança para o ecossistema MCP

---

*Este documento reflete as melhores práticas de segurança do MCP a 9 de setembro de 2026,
com base na especificação MCP `2026-07-28`. As práticas de segurança devem ser regularmente
revistas à medida que o protocolo e o panorama de ameaças evoluem.*

## Conclusão

Autorize cada operação de forma independente, trate os conteúdos externos como não fiáveis
e proteja o estado sem depender da posse de um identificador.

## O que se segue

- Anterior: [Lição de segurança](./README.md)
- Seguinte opcional: [Melhores práticas de segurança do MCP](./mcp-security-best-practices.md)
- Voltar a: [Descrição geral do módulo de segurança](./README.md)
- Continue o percurso principal: [Autenticação simples](../03-GettingStarted/11-simple-auth/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->