# Registro de alterações: currículo de MCP para iniciantes

Este documento serve como registro de todas as alterações significativas feitas no currículo do Model Context Protocol (MCP) para iniciantes. As alterações são documentadas em ordem cronológica inversa (alterações mais recentes primeiro).

## 10 de dezembro de 2026

### Atualizar ferramentas, exemplos de modelos e dependências

- Adicionado um [exercício opcional de consulta de código local](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  usando um repositório descartável e um cliente e servidor Python stdio. Ele
  explica permissões de processo, caches locais e exposição de dados ao modelo.
- Atualizadas as orientações atuais do Inspector e os comandos executáveis para a versão corrigida
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  A versão anterior 2.17.0 é afetada por um
  [aviso upstream](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  Os registros históricos de validação mantêm as versões que testaram.
- Substituídos os exemplos de modelos obsoletos na configuração do Foundry Toolbox
  e na [lição de geração direta](./05-AdvancedTopics/mcp-sampling/README.md)
  por `gpt-5.6-sol`. O exemplo de geração usa o esforço de raciocínio da Responses API
  em vez de temperature e explica os limites de tokens de saída.
- Atualizadas as dependências do OpenAI, httpx2 e Azure Identity nos exemplos afetados.
  O Módulo 10 agora verifica a consistência do arquivo de lock e valida instalações congeladas `uv` e com
  hash verificado `pip` na CI.
- Fixada a versão da dependência `httpx2` do Módulo 11 em `2.17.1`, compatível com o ambiente de execução Python 3.13 documentado
  e adicionado `aiohttp`, exigido pelo Azure Identity assíncrono.
- Corrigidos os [C# links da lição do cliente](./03-GettingStarted/02-client/README.md)
  para os exemplos oficiais de prompt e recurso.

## 5 de dezembro de 2026

### Resolver os problemas de prontidão para produção

- Atualizada a substituição imutável `cross-spawn` para a versão upstream 7.1.1
  e atualizados os arquivos de lock do npm afetados para o commit
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Isso substitui a mitigação anterior para a versão 7.1.0 diante do aviso recém-publicado;
  o registro de migração datado permanece inalterado.
- Removidas propriedades não aprovadas do baggage antes de encaminhar solicitações ao provedor,
  e rejeitados vários métodos de autenticação do cliente nos dois endpoints
  locais de token. Os testes de regressão em Python e TypeScript cobrem as correções.
- Atualizado o modelo de relatório de segurança da Microsoft e ignoradas variantes
  locais do ambiente, saídas de compilação aninhadas e caches do pytest, mantendo
  os modelos de ambiente.
- Removidos do controle de versão três arquivos gerados do MCP Apps. As instruções
  do exemplo agora compilam o pacote da interface antes da inicialização; a compilação limpa e
  o teste de recurso baseado no SDK regeneram a saída necessária.
- Corrigidos os resumos atuais de conformidade, atualizadas as evidências da CI de exemplo no README
  para a execução mais recente de 37/37 na ramificação principal e substituídos dois destinos inválidos dos selos Watch
  e Star. Os resultados de auditorias anteriores datadas permanecem inalterados.

### Concluir a/etapa de conformidade de cliente e servidor

- Adicionado um driver Python do SDK, restrito a loopback, para todos os 32 cenários upstream exigidos do cliente
  sem uma linha de base de falhas, mantendo registros de transmissão por cenário.
- Adicionado um cliente negativo que deve falhar na verificação exata de metadados ausentes.
  Os testes do executor rejeitam evidências ausentes, aprovações inesperadas e falhas não relacionadas.
- Corrigido o gateway Python canônico para armazenar respostas de assinatura em buffer e adicionados
  metadados de identidade da réplica. Quatro verificações agora passam, reduzindo a linha de base de
  34 para 30; as lacunas restantes são explícitas, sem alegação de conformidade total.
- O reparo subsequente de Origin em loopback reduz essa linha de base para 29 verificações,
  cada uma identificada como `not implemented in lesson scope`. O
  fixture de referência separado passa nos 37/37 cenários de servidor exigidos sem uma linha de base; seu
  resultado não certifica o exemplo da lição sobre cestas.
- Atualizados a [documentação da etapa](./.github/conformance/README.md), os testes da
  lição, a matriz de capacidades e o relatório de implementação. Isso substitui a
  alegação anterior de uma etapa exclusiva de servidor; os resultados históricos permanecem no histórico do Git.

### Manter evidências datadas de interoperabilidade remota

- Adicionadas [observações de transmissão do Microsoft Learn](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  uma sondagem de descoberta de julho recusada e uma conexão legada separada e explícita
  que negociou 2025-06-18 e listou ferramentas. Sem chamadas de ferramentas nem credenciais.
- Adicionados um observador opcional e cinco testes offline que rejeitam rebaixamento silencioso,
  separam falhas de autorização e impedem que um catálogo legado seja
  descrito como evidência de julho. A CI de exemplo também os executa novamente quando uma captura muda.
- Atualizados a matriz de capacidades e o relatório de implementação, mantendo as
  ressalvas sobre endpoints hospedados do Foundry e a observação de 3 de dezembro.

## 4 de dezembro de 2026

### Fechar as lacunas de produção no documento de decisão

- Adicionados laboratórios práticos, cada um com fixtures locais e testes negativos:
  - [Tarefas duráveis](./05-AdvancedTopics/mcp-tasks/README.md): opcional,
    identificadores persistidos, `tasks/update` entrada, intenção de cancelamento e um
    chamador diferente com acesso negado.
  - [Política de gateway](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    roteamento e `Mcp-Param-*` cabeçalhos verificados em relação ao corpo, elevação de escopo,
    e contexto de rastreamento W3C.
  - [Optativa de autenticação empresarial](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    delegação de usuário, credenciais de cliente e troca EMA ID-JAG, com
    três públicos distintos.
  - [Descobrir não é confiar](./06-CommunityContributions/discover-vs-trust/README.md):
    validação `server.json` local, extensões Beta identificadas por estágio e uma
    optativa de Skills que compara uma skill confiável com outra modificada.
  - [Migrar um par de novembro](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    rastros antigos e novos, falha em caso de rebaixamento silencioso e cartão de migração
    por linguagem. As soluções em Python, TypeScript, C#, Rust e Java conduzem os
    mesmos pares congelados com seus próprios SDKs, e cada uma comprova que um erro de
    permissão nunca seleciona a revisão mais antiga.
  - [Duas réplicas reais](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    e [design de ferramentas](./08-BestPractices/tool-design/README.md).
- Lições existentes ampliadas:
  - 3.18 ganha um fluxo de consentimento no modo URL.
  - 3.19 ganha deduplicação no nível da aplicação e um gravador de transmissão.
  - 5.4 agora começa com argumentos explícitos, URIs de recursos e autorização.
  - 5.6 passa a se chamar "Chamar um modelo diretamente".
  - As frases sobre o ciclo de vida em 3.2 e 3.13 já não afirmam que existe uma primeira
    solicitação universal.
- Lição principal sem estado portada para Java e Rust, e lição de várias idas e voltas
  portada para Java. Agora, as cinco linguagens reproduzem uma transcrição de transmissão compartilhada na
  CI de exemplo.
- Descoberto que o `serveStdio` SDK TypeScript 2.4.0 deixa de verificar a versão do protocolo
  após a primeira solicitação moderna. O exemplo principal sem estado em TypeScript
  adiciona uma verificação identificada por solicitação que retorna `-32022`, e o
  [cartão de migração do TypeScript](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  explica o motivo.
- Atualizados os exemplos e testes em C# da versão `ModelContextProtocol` 2.4.0 para 2.4.1.
- Adicionado um fluxo de trabalho de conformidade upstream fixado em
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`. Ele executa o servidor da lição 3.17
  em relação a uma linha de base registrada de falhas conhecidas, exige que um servidor fixture
  passe em todos os cenários exigidos e exige que um servidor deliberadamente defeituoso
  falhe nas verificações de versão.
- Atualizado `AGENTS.md`: o escopo 00–12, a matriz datada de SDKs e a
  distinção entre resultados do Inspector, da restauração de pacotes e de conformidade.
- Adicionadas versões TypeScript das
  [lição de cache](./04-PracticalImplementation/caching/typescript/README.md),
  da [lição de política de gateway](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  e do contrato principal da
  [optativa de autenticação empresarial](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  Todas são executadas na CI de exemplo.
- Adicionados rastros capturados a [transmissão em tempo real](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  e aos [sidecars de confiabilidade](./08-BestPractices/reliability-sidecars/README.md):
  "perguntar novamente mais tarde", "avisar quando o catálogo mudar" e "avisar como está indo esta
  solicitação", lado a lado, cada uma com um rastro de falha.
- Adicionada uma [matriz de capacidades](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  que identifica as evidências, ou um motivo de NÃO VERIFICADO, para cada célula de linguagem.

### Adicionar laboratórios de assinaturas e cache

- Adicionada a [lição 3.19](./03-GettingStarted/19-subscriptions/README.md) em
  Python: um `subscriptions/listen` fluxo com filtro de recurso, o filtro
  confirmado e o ID da assinatura, remoção do cache quando `ResourceUpdated`,
  o servidor é encerrado corretamente e nova escuta com busca novamente, pois os eventos
  perdidos não são reproduzidos. Oito testes do SDK são executados na CI, incluindo EOF abrupto de transporte,
  uma nova conexão, reconciliação de cache obsoleto e atualizações após a recuperação.
- Adicionada a [lição de cache](./04-PracticalImplementation/caching/README.md) ao
  módulo 4: `ttlMs` e `cacheScope` dicas, `use`/`refresh`/`bypass` modos de
  cache, remoção de cursor obsoleto e armazenamentos compartilhados particionados. As partições privadas de cache
  incluem a credencial validada e o contexto de autorização efetivo,
  não apenas um ID de usuário. As regressões cobrem escopos reduzidos, rotação de tokens,
  alterações de política e de locatário para o mesmo sujeito.
- Corrigido o registro de mensagens do Inspector (um exemplo que prioriza a descoberta, não um
  handshake obrigatório), as notas de descoberta e da `ping` lição do cliente, os requisitos e itens de reforço do OAuth da
  lição de segurança `_meta` e a redação sobre recuperação de assinaturas e estágios de extensão do guia
  2026-07-28.
  As práticas recomendadas agora listam o `task` tipo de resultado da extensão Tasks.

### Encaminhar solicitações em blocos pelo novo gateway

- Corrigido o gateway TypeScript da lição 3.17, que retornava HTTP 500 para solicitações válidas em blocos,
  removendo o cabeçalho transfer-encoding recebido antes de encaminhar
  o corpo armazenado em buffer. Os testes entre réplicas agora enviam solicitações em blocos diretamente
  por cada gateway de linguagem, sem o gravador de testes.

### Corrigir a dependência de inicialização de processos dos novos exemplos

- Fixada a dependência transitiva dos dois novos exemplos TypeScript `cross-spawn` em
  para corresponder ao commit verificado da versão upstream 7.1.0, como nos exemplos existentes.
  Isso corrige a [injeção de comandos em arquivos em lote do Windows](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  e a [injeção de argumentos no Windows](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  sem alterar as versões fixadas do MCP SDK.

### Adicionar exemplos de elicitação com várias idas e voltas

- Adicionada a [lição 3.18](./03-GettingStarted/18-multi-round-trip/README.md) em
  Python, TypeScript e C#: seleção de estilo não sensível com decisões explícitas do usuário,
  estado protegido, IDs de nova tentativa inéditos e eco exato do estado.
- Adicionadas verificações de capacidade, aceitação,/recusa,/cancelamento, entrada malformada, adulteração, expiração,
  vinculação de argumentos do/chamador e repetição, usando servidores e clientes reais do SDK. A prévia é somente para leitura; a proteção do estado não impõe uso único.
  O preview é somente para leitura; a proteção do estado não impõe uso único.
- Vinculadas as novas lições de elicitação e de contexto explícito a partir da
  [nota de substituição de Sampling](./03-GettingStarted/14-sampling/README.md).
  Exemplos com provedores diretos continuam sendo a substituição recomendada para geração.

### Adicionar exemplos modernos sem estado

- Adicionada a [lição 3.17](./03-GettingStarted/17-stateless-core/README.md) em Python,
  TypeScript e C#: descoberta real, metadados independentes por solicitação,
  identificadores de cesta explícitos vinculados ao chamador, documentos permitidos e dois listeners de SDK
  por trás de um gateway round-robin.
- Adicionados testes de transmissão e de cliente SDK para continuação entre réplicas, propriedade,
  consistência de cabeçalhos, erros de versão e dicas de cache privado. O exemplo usa
  identidades didáticas de loopback e armazenamento compartilhado em processo, não
  autenticação de produção nem persistência distribuída.

### Corrigir dependências dotenv vulneráveis

- Atualizadas as soluções de cliente de modelo e autenticação com escopo em Python da versão
  `python-dotenv==1.2.1` para `1.2.2`, a primeira versão corrigida para
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  O aviso diz respeito ao seguimento de links simbólicos durante a `.env` reescrita; estes
  exemplos carregam arquivos de ambiente em vez de chamar as APIs de gravação afetadas.
- Os outros dois alertas do dotenv se referiam a manifestos da lição 3.14 excluídos na
  camada de remoção. O GitHub agora informa que os alertas 1602/e 1603 foram corrigidos após as remoções
  chegarem à ramificação padrão; não foram dispensados manualmente.

### Remover exemplos autônomos inválidos de MCP

- Removada a listagem órfã do cliente Rust: seu ciclo de vida legado e o caminho inexistente
  para um exemplo relacionado são substituídos pelo executável
  [cliente Rust moderno](./03-GettingStarted/02-client/solution/rust/README.md).
- Removidos o código autônomo de Sampling da lição 3.14, a atividade de produto e a
  comparação duplicada com provedores diretos. Sampling continua obsoleto mesmo
  dentro do MRTR; [o que substituiu isso](./03-GettingStarted/14-sampling/README.md)
  leva a clientes de provedores diretos, geração direta e elicitação atual.
- Navegação atualizada e associação ao conjunto de exemplos. A integridade da continuação,
  a expiração, a associação da solicitação ao chamador/e as verificações contra repetição continuam em um
  fixture de teste exclusivo para elicitação; nenhum payload obsoleto de Sampling é necessário.
- Preservada a [lição sobre o que mudou](./01-CoreConcepts/mcp-2026-07-28.md),
  e as lições de contexto explícito e geração direta do Módulo 05, além das entradas
  históricas abaixo. Nenhuma versão do SDK foi alterada e nenhum novo exemplo do currículo foi adicionado.
- Os arquivos de tradução não foram editados. As remoções exatas, os links substitutos,
  os limites de validação e as fontes de regeneração estão registrados no
  [registro de migração](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Auditoria da migração dos exemplos MCP de 2026-07-28

Uma auditoria de cada exemplo em relação à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
constatou que o repositório já estava usando os SDKs-alvo, então a migração é pequena. O
inventário completo e os resultados estão em
[working/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Servidor de laboratórios de banco de dados (`11-MCPServerHandsOnLabs/solution`)** não usa mais
  o auxiliar de log de protocolo obsoleto do SDK. A ferramenta de relatórios registra uma
  contagem de linhas sanitizada em stderr usando o `logging` módulo do Python, pois o recurso Logging
  está obsoleto na versão 2026-07-28. Os testes de comunicação e o texto do laboratório
  em inglês foram atualizados para corresponder, e agora o conjunto de testes passa com os avisos de obsolescência
  tratados como erros.
- **Servidor TypeScript via stdio (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  A descrição do pacote agora cita a especificação 2026-07-28 em vez da 2025-11-25.
  O código já usava o `serveStdio` ponto de entrada moderno.
- Nenhuma versão do SDK foi alterada; as versões fixadas existentes já correspondem aos alvos atuais.

## 3 de dezembro de 2026

As entradas desta data estão listadas da mais recente para a mais antiga.

### Cobertura do Microsoft Foundry Toolbox (fases 1–3)

Mescladas em 3 de dezembro de 2026 como três PRs encadeados:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (fase 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (fase 2) e
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (fase 3),
cada uma baseada na anterior.

- **Explicação das diferenças entre Foundry Toolkit, Toolbox e a ponte MCP** na lição 3.7 e
  na lição 5.13. Adicionadas entradas de glossário com links cruzados para Foundry Toolkit, Foundry
  Toolbox e ponte MCP, elevando o
  [glossário](./00-Introduction/glossary.md) a 45 termos (#1335).
- **Adicionada a lição opcional 3.16,
  [O que é o Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  marcada como *Opcional – requer nuvem*. Ela lista as ferramentas de um toolbox com o MCP
  Inspector e um cliente Python, explica que `require_approval=always`
  não bloqueia uma chamada no endpoint e inclui etapas de limpeza. Os testes offline
  estão em `03-GettingStarted/tests/python/test_toolbox.py`; execuções reais
  com um toolbox verdadeiro não foram realizadas (#1336).
- **Adicionada a lição opcional 5.18,
  [Agente hospedado com Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  marcada como *Opcional – requer nuvem*, com exemplos apenas em Python e .NET. Um
  chamador pergunta ao usuário antes de qualquer ferramenta que exija aprovação e nega a solicitação quando ninguém
  pode responder. A lição também aborda a fixação de versões, a pesquisa de ferramentas e
  a autenticação em nome do usuário, identifica os recursos em versão preliminar e inclui
  etapas de limpeza. Os testes offline de aprovação são executados no CI (com pytest para Python e um executor de smoke tests de
  .NET); execuções reais com um toolbox verdadeiro não foram realizadas
  (#1337).
- **As duas lições foram listadas como *Opcional – requer nuvem*** no README raiz,
  no guia de estudos e nas listas de lições dos Módulos 03 e 05. Cada listagem
  informa que a lição requer recursos pagos do (Azure). O registro de validação de exemplos
  (`.github/samples.json`) agora inclui o exemplo Python da lição 3.16 e os projetos .NET da
  lição 5.18, e o Dependabot verifica os pacotes NuGet em
  `05-AdvancedTopics`.
- **Validação da branch principal:** No `main` commit `8c13e61`, a
  [execução de validação dos exemplos](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  foi aprovada nos 31 jobs (um job de seleção e 30 jobs de projetos de exemplo). Eles
  incluem os testes Python do Módulo 03, que abrangem a lição 3.16, e os jobs Python e .NET da lição 5.18. A
  execução do
  [CodeQL](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  foi aprovada nas seis análises de linguagem. As execuções de validação dos exemplos dos dois commits de mesclagem anteriores
  foram canceladas porque o fluxo de trabalho cancela uma execução em andamento
  quando chega um novo push. Os testes dos exemplos são executados offline; nenhum usou um
  toolbox real, recursos do Azure ou um modelo implantado.
- A compatibilidade do Toolbox com MCP `2026-07-28` não foi testada neste
  curso. O problema de acompanhamento,
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334), foi
  encerrado com uma observação de que a validação está sendo acompanhada com a equipe do Toolbox. Nenhum resultado de teste de compatibilidade está registrado aqui.
  As alterações no conteúdo-fonte em inglês precisam de retradução automática, incluindo o novo
- lição e os READMEs dos exemplos. As traduções geradas e as imagens
  traduzidas não foram editadas.
  Jornada de aprendizagem para iniciantes e status atual

### Mesclado nos PRs

até [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
, um [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)PR por área. Esta foi principalmente uma alteração na documentação, mas quatro dos PRs também
alteraram código, notebooks ou testes
listados abaixo (Reorientação do README raiz).

- **para uma introdução rápida, objetivos de aprendizagem, uma jornada de aprendizagem em cinco etapas,** nível e estimativas de tempo, além dos conhecimentos prévios essenciais.
  O material sobre o status de mantenedor foi retirado do texto destinado aos alunos e incluído neste
  changelog e no
  relatório de correção [Adicionado um glossário](./REMEDIATION_REPORT.md).
- **com 42 termos essenciais em** e atualizado
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) o
  guia de estudos [com trilhas de aprendizagem, incluindo uma](./study_guide.md) rota acelerada
  00, 01, 03.01, 03.02, 03.13 e depois 02 (com estimativas de tempo.) Revisados todos os 13 módulos
- **para iniciantes, com objetivos, (00-12)** pré-requisitos e próximas etapas mais claros. O PR de cada módulo lista as fontes em inglês
  alteradas.
  Alterações em código e testes junto com as lições
- **As chamadas de ferramenta sugeridas pelo modelo agora exigem aprovação nas soluções de cliente LLM:**
  - para os cinco idiomas, e a lição MCP Apps identifica seus controles
    A solução TypeScript de autenticação simples gerencia arquivos de token em um
    (#1332).
  - módulo dedicado e inclui testes de token
    Adicionado um teste para a calculadora em Python (#1332).
  - e um teste de documento do
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) laboratório de banco de dados
    Revisados dois notebooks do Módulo 05
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - e atualizado o registro de validação (#1323) dos exemplos
    e seus testes (`.github/samples.json`) Validação da branch principal (#1332).
- **No:** commit `main` , a `5fea3b7`execução de validação dos exemplos
  [foi aprovada nos 29 jobs](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  um job de seleção e 28 jobs de projetos de exemplo (, e a)execução do
  [CodeQL](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  foi aprovada nas seis análises de linguagem. Essas contagens abrangem somente esses fluxos de trabalho.
  Elas não comprovam que todos os trechos de lição são executados e não abrangem provedores
  reais, ferramentas gráficas ou tecnologia assistiva, privacidade dos arquivos de token no Windows
  nem o encerramento de qualquer alerta de segurança.
- As alterações no conteúdo-fonte em inglês precisam de retradução automática. Nenhuma alteração de tradução
  foi incorporada desde 2 de dezembro, então as cópias traduzidas podem estar desatualizadas em relação a estas
  atualizações. As traduções geradas e as imagens traduzidas não foram editadas.

### Migração para MCP 2026-07-28, cobertura de CI e atualizações de dependências

Mesclado em 3 de dezembro de 2026 nos PRs
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) até
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **Migração de lições e exemplos próprios dos Módulos 00–12** para MCP
  `2026-07-28`: solicitações sem estado, `server/discover`, metadados da solicitação,
  `resultType`e as diretrizes revisadas de autorização e segurança. PRs dos
  módulos: [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
  [#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302) (01),
  [#1284](https://github.com/microsoft/mcp-for-beginners/pull/1284) (02),
  [#1289](https://github.com/microsoft/mcp-for-beginners/pull/1289) (03),
  [#1301](https://github.com/microsoft/mcp-for-beginners/pull/1301) (04),
  [#1285](https://github.com/microsoft/mcp-for-beginners/pull/1285) (05),
  [#1296](https://github.com/microsoft/mcp-for-beginners/pull/1296) (06),
  [#1298](https://github.com/microsoft/mcp-for-beginners/pull/1298) (07),
  [#1297](https://github.com/microsoft/mcp-for-beginners/pull/1297) (08),
  [#1286](https://github.com/microsoft/mcp-for-beginners/pull/1286) (09),
  [#1290](https://github.com/microsoft/mcp-for-beginners/pull/1290) (10),
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)e
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **Substituição de exemplos obsoletos ou sem suporte** (APIs inventadas,
  canais auxiliares legados e afirmações sem suporte sobre estatísticas e conformidade) por exemplos atuais executáveis.
  Mesclagem das atualizações de dependências específicas dos módulos
- **para os Módulos 02, 03, 04 e** , e
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282). A
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))migração completa do Módulo 04 em
  1301 substitui a atualização mínima #1282. #Adição de cobertura para validação e atualização de exemplos
- **em** PR
  [: um #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)registro de exemplos, validação nativa com filtros de caminho, descoberta de manifestos e
  cobertura do Dependabot. Também foi adicionado o
  relatório de correção [Comandos ausentes, códigos de saída diferentes de zero e descoberta de testes vazia falham em vez de](./REMEDIATION_REPORT.md).
  serem ignorados.
  Mesclagem das atualizações de documentos históricos
- **no** PR
  [Mesclagem das atualizações rotineiras de dependências #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **2.1.0 no exemplo de autenticação DCR do CIMD:** `@modelcontextprotocol/node` no
  exemplo de autenticação DCR/, Spring Boot starter parent 4.2.0 (#1304)e pydantic, httpx e python-dotenv (#1313),
  1314 até (#As correções mescladas não comprovam que os alertas de segurança do GitHub foram encerrados. #1317).
- Os mantenedores devem confirmar o estado dos alertas, a verificação de segredos e as configurações efetivas do
  CodeQL com acesso autorizado à guia Security. Os detalhes não foram incluídos neste
  arquivo público.
  Referência histórica e navegação de correção

### O

- relatório de auditoria [foi identificado como uma referência histórica de 2 de dezembro](./AUDIT_REPORT.md) sem reescrever suas contagens originais nem os resultados dos exemplos.
  Link para o
- relatório de correção [das alterações subsequentes, da cobertura de verificação atual e dos bloqueios restantes. Este](./REMEDIATION_REPORT.md) documento complementar foi mesclado no
  PR
  Esclarecimento das responsabilidades do host, cliente, servidor e modelo no README raiz
  [e no guia de estudos. As versões do SDK, por si só, não comprovam conformidade. #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- Registro do retrato paginado dos alertas do Dependabot do início de 3 de dezembro
  dos registros retornados, um deles já corrigido,
- como dado histórico, não como o estado atual dos (185
  alertas. Correções abertas não significam encerramentos efetivos; as configurações inacessíveis de verificação de segredos) e de segurança continuam sem verificação.
  2 de dezembro de 2026
  Auditoria de validação e esclarecimentos sobre o protocolo

## Adição de um

### relatório de auditoria

- datado, com uma referência baseada em fontes oficiais, [inventário de exemplos, resultados observados dos comandos, lacunas de cobertura e](./AUDIT_REPORT.md) ações de acompanhamento priorizadas. Esta é uma auditoria parcial, não uma certificação de segurança
  nem uma afirmação de que todos os exemplos funcionam.
  Correção do exemplo
  MRTR, dos campos obrigatórios de resultado e cache,
- das remoções de transporte, dos requisitos de descoberta e das verificações do emissor da resposta de autorização. `2026-07-28` Esclarecimento da proteção de integridade e da associação ao chamador para o estado ecoado.
  Distinção entre exemplos do SDK legado mantidos intencionalmente e a disponibilidade do SDK atual
  e correção dos rótulos Tasks e SSE no guia de estudos.
- As lições e exemplos próprios dos Módulos 00–12 foram migrados
  para MCP 2026-07-28.
- Preparadas correções separadas para dependências e calculadoras com escopo por módulo; o status de
  verificação e mesclagem está registrado no relatório de auditoria e, para a
  migração posterior, no [relatório de correção](./REMEDIATION_REPORT.md).
- Também mesclados em 2 de dezembro: o cliente Python agora segue a paginação do
  catálogo de ferramentas ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  links quebrados para recursos de segurança avançada foram corrigidos
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), exemplos em Python
  foram alinhados às versões compatíveis do MCP SDK
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272)), e
  atualizações rotineiras de dependências foram incorporadas (#1257 a #1269 e #1273 a
  #1276).
- As alterações no texto-fonte em inglês precisam ser traduzidas novamente automaticamente. As traduções geradas
  e as imagens traduzidas não foram editadas.

## 9 de setembro de 2026

### Alinhamento Final com a Especificação MCP 2026-07-28

O currículo em inglês foi atualizado das orientações de versão candidata a lançamento e `2025-11-25`
versão de referência para a especificação MCP `2026-07-28` final.

- **Atualizado**: referências à versão atual, links para a especificação, orientações sobre solicitações sem estado,
  cabeçalhos de `server/discover`, cabeçalhos HTTP Streamable e o ciclo de vida da extensão Tasks em
  38 arquivos de documentação em inglês.
- **Corrigido**: Elicitation agora usa `elicitation/create`, Sampling usa
  `sampling/createMessage`, e `InputRequiredResult.resultType` usa
  `"input_required"`.
- **Substituída**: a lição imprecisa sobre o estado da conversa de Root Context por uma
  lição sobre Roots fiel ao protocolo, que aborda dicas informativas de sistema de arquivos, o
  fluxo atual de várias interações, limites de segurança e opções de migração.
- **Esclarecido**: Roots, Sampling, Logging e Dynamic Client Registration estão
  obsoletos em `2026-07-28`, com as substituições recomendadas e a primeira
  data de remoção documentadas.
- **Identificadas**: amostras que ainda dependem de MCP `2025-11-25`, HTTP+SSE,
  handshakes de inicialização ou sessões de protocolo são mantidas como exemplos de
  compatibilidade legada, em vez de serem apresentadas como implementações atuais.
- **Orientações de segurança**: Os guias de segurança independentes foram atualizados para usar
  autorização por solicitação e identificadores explícitos de estado da aplicação, em vez de
  IDs de sessão de protocolo removidos. Client ID Metadata Documents agora são o
  caminho de registro preferencial, e DCR é documentado apenas para compatibilidade.
- **Material de apoio**: O guia de estudo, a lista de verificação para colaboradores,
  o estudo de caso da Publora e o estudo de caso do APIM foram atualizados. O passo a passo do APIM agora recomenda
  seu endpoint Streamable HTTP atual `/mcp` em vez do obsoleto `/sse`.
- **Links canônicos**: URLs de especificações desativadas e de rascunho foram substituídas no Markdown-fonte em inglês
  por links versionados, preservando `2026-07-28` links
  para versões legadas nos casos em que uma amostra continua vinculada a ferramentas antigas.
- **Nomes de arquivo estáveis**: O guia da especificação final e dois guias de segurança foram renomeados para remover os sufixos de versão candidata a lançamento e de ano; em seguida, todos os
  hiperlinks em inglês foram atualizados para os caminhos estáveis.
  para seus caminhos estáveis.
- **Nova amostra de autorização**: Foi adicionado um servidor de recursos MCP em
  [TypeScript `2026-07-28` testado](./02-Security/samples/cimd-dcr-auth/README.md)
  que compara os Client ID Metadata Documents preferenciais com a alternativa obsoleta de Dynamic
  Client Registration. A amostra inclui descoberta RFC 9728, validação de JWKS,
  escopos por ferramenta, doze testes e um passo a passo de configuração do Auth0.
- **Escopo da tradução**: Somente arquivos-fonte em inglês foram editados; as
  traduções geradas e as imagens traduzidas permanecem inalteradas, pois são traduzidas automaticamente.

## 29 de julho de 2026

### Novo material complementar do Módulo 08: sidecars de confiabilidade e novas tentativas seguras

Foi adicionada uma lição complementar independente de fornecedor para ferramentas MCP que causam
efeitos no mundo real, alinhada à `2026-07-28` especificação final.

- **Novo**: A [lição complementar sobre sidecars de confiabilidade][reliability-sidecar]
  usa uma história de chamado de suporte, dois diagramas Mermaid e um fluxo de
  decisão de nova tentativa para explicar chaves de operação estáveis, admissão atômica de duplicatas,
  reconciliação, evidências e os limites da extensão Tasks.
- **Novo**: Um exercício de injeção de falhas com Python e SQLite usando apenas a biblioteca padrão
  usa armazenamentos separados para operações e chamados para demonstrar uma resposta perdida
  após a confirmação de um efeito externo. Seis testes determinísticos cobrem duplicação ingênua,
  recuperação de reinicialização com proteção, conflitos de payload, resultados em cache,
  reivindicações ativas e admissão concorrente de duplicatas.
- **Atualizado**: O Módulo 08 agora inclui um link para a lição complementar, identifica o
  modelo final de solicitação `2026-07-28` sem estado, distingue a observabilidade do OpenTelemetry
  do recurso obsoleto de logging do MCP e limita seu exemplo genérico de novas tentativas
  a operações somente de leitura.
- **Opcional**: A lição relaciona seus conceitos portáveis a uma implementação comunitária
  identificada por tag, sem incluir o serviço hospedado nem uma chamada de rede como parte
  do exercício.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2 de julho de 2026

### Nova lição: a versão candidata a lançamento da especificação MCP 2026-07-28

Foi adicionada cobertura da próxima versão candidata a lançamento da `2026-07-28` especificação MCP (anunciada em 21 de maio de 2026; lançamento final previsto para 28 de julho de 2026), resumida a partir da [publicação oficial do anúncio](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). A versão de referência do currículo continua sendo **a Especificação MCP 2025-11-25** até o lançamento da nova versão; portanto, isto é apresentado como orientação para o futuro, não como uma reescrita das lições existentes.

- **Novo**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — uma lição completa que aborda o núcleo sem estado do protocolo (remoção do `initialize` handshake e `Mcp-Session-Id`), os novos `Mcp-Method`/`Mcp-Name` cabeçalhos de roteamento, `ttlMs`/`cacheScope` metadados de cache, W3C Trace Context em `_meta`, a estrutura formal de Extensions (MCP Apps e a nova extensão Tasks), seis SEPs para reforço da autorização, a descontinuação de Roots/Sampling/Logging e a adoção completa do JSON Schema 2020-12 para esquemas de ferramentas.
- **Atualizados** com chamadas voltadas para o futuro que apontam para a nova lição:
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): nota sobre a versão do protocolo, seções Sampling/Roots/Logging/Tasks e "O que vem a seguir"
  - [02-Security/README.md](./02-Security/README.md): chamada sobre o reforço da autorização
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): chamada sobre transporte sem estado
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): chamada sobre a descontinuação de Sampling
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): chamada sobre a descontinuação de Logging e a extensão Tasks
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): chamada sobre roteamento de/sessões sem estado
  - [README.md](./README.md): nota "Olhando para o futuro" na seção da especificação e uma nova `1.1` entrada na tabela de módulos do currículo
  - [study_guide.md](./study_guide.md): tópico voltado para o futuro na visão geral de Core Concepts e uma nota complementar com data
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): chamada sobre o `mcp-session-id` mapa de transporte antes do modelo de solicitação sem estado
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): chamada na visão geral do módulo sobre Root Contexts/descontinuações de Sampling e a extensão Tasks
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): chamada sobre o reforço da autorização

## 24 de junho de 2026

### Nova lição: usando MCP no aplicativo Copilot

- [Seção de ferramentas](./12-tooling/README.md) Seção de ferramentas adicionada.
- [MCP no aplicativo Copilot](./12-tooling/01-copilot-app/README.md)

## 16 de junho de 2026

### Alinhamento com a especificação MCP e validação das amostras

O currículo foi validado em relação à **Especificação MCP 2025-11-25** atual e aos SDKs oficiais mais recentes; em seguida, as referências desatualizadas restantes à especificação foram corrigidas e foi confirmado que as amostras principais ainda compilam e são executadas.

#### Correções da versão da especificação (2025-06-18 / 2025-03-26 → 2025-11-25)

O conteúdo em inglês foi atualizado onde ainda afirmava que uma revisão anterior da especificação era o *padrão/atual* mais recente, e os links foram redirecionados para os caminhos canônicos da `modelcontextprotocol.io` especificação:
- **05-AdvancedTopics/mcp-security/README.md**: O banner "Padrão atual", a introdução, o título dos princípios básicos de segurança, o título dos requisitos obrigatórios, a seção Microsoft Entra ID, os links de Referências e recursos e o aviso final de segurança foram atualizados (8 referências) para 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: O link da especificação em Recursos adicionais e o banner "Padrão atual" foram atualizados para 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: O link desatualizado `2025-03-26` security-and-trust foi substituído pelo link para a página atual de práticas recomendadas de segurança 2025-11-25
- **03-GettingStarted/14-sampling/README.md**: O link para a documentação oficial de Sampling foi atualizado para 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: A referência no presente à "especificação MCP atual" e o link da especificação em Recursos adicionais foram atualizados para 2025-11-25 (as notas históricas sobre a descontinuação do SSE foram mantidas intactas por precisão)

#### Validação das amostras com os SDKs atuais

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` foi resolvido `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` aprovado sem erros de tipo — as APIs `McpServer`/`StdioServerTransport` existentes continuam válidas
- **Python (03-GettingStarted/01-first-server/solution/python)**: Validado em um ambiente isolado `.venv` com `mcp[cli]` (1.27.2); `py_compile` foi aprovado e `FastMCP.list_tools()` retornou corretamente o `add` e as `subtract` ferramentas
- Confirmado que todas as amostras `@modelcontextprotocol/sdk` faixas de versão (`>=1.26.0` / `^1.26.0` / `^1.27.0`) são resolvidas sem problemas para a versão atual `1.29.0` sem alterações incompatíveis na API

#### Alinhamento das versões fixadas das dependências (fechando lacunas de versão)

As versões fixadas de SDKs desatualizados foram atualizadas para que cada amostra acompanhe a versão atual do MCP, seguindo a convenção de todo o repositório:
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Atualizado `@modelcontextprotocol/sdk` de `^1.8.0` → `>=1.26.0` e atualizada a `"updated for MCP 2025-06-18"` descrição desatualizada do pacote para `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** e **lab4/code/github_mcp_server/pyproject.toml**: A versão exata fixada foi atualizada `mcp==1.23.0` → `mcp>=1.26.0`; ambos os `uv.lock` arquivos (`uv lock`) foram gerados novamente para que os arquivos de bloqueio resolvam para a versão atual do `mcp 1.27.2` e permaneçam sincronizados com os manifestos

#### Análise de lacunas do currículo — cobertura dos recursos da especificação mais recente

Foi verificado que o currículo já aborda todos os primitivos introduzidos ou/expandidos no MCP 2025-11-25, portanto não há lacunas de conteúdo:
- **Sampling**: Lição 03-GettingStarted/14-sampling e 05-AdvancedTopics/mcp-sampling
- **Elicitation (incluindo o modo URL)**: Documentado em 01-CoreConcepts e 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Documentado em 00-Introduction, 01-CoreConcepts e 05-AdvancedTopics/mcp-root-contexts
- **Tasks (operações experimentais de longa duração)**: Documentado em 01-CoreConcepts e 05-AdvancedTopics/mcp-protocol-features
- **Anotações de ferramentas** (`readOnlyHint` / `destructiveHint`): documentado em 01-CoreConcepts e 05-AdvancedTopics/mcp-protocol-features

### Reforço da segurança e correção de vulnerabilidades em dependências

Foi realizada uma análise de segurança completa em todos os manifestos de dependências e no código-fonte das amostras; em seguida, foram corrigidos todos os avisos do npm e uma descoberta no código. Após as correções, os `npm audit` relatórios indicam **0 vulnerabilidades** em todos os diretórios auditados.

#### Vulnerabilidades em dependências do npm (transitivas) — Corrigidas

Todos os 15 arquivos `package-lock.json` enviados ao repositório foram auditados. As vulnerabilidades estavam limitadas a dependências transitivas incluídas pela ferramenta de desenvolvimento MCP Inspector, pelo cliente OpenAI e pelo MCP SDK; todas foram corrigidas sem quebrar as amostras:
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** e **lab3/code/weather_mcp/inspector**: Atualizado `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), o que eliminou o `ajv`, `brace-expansion`, `diff`, `path-to-regexp` e `ws` aviso. Adicionada uma entrada npm `overrides` forçando o `shell-quote@1.8.4` para eliminar o aviso crítico restante trazido por `concurrently`; ambos os arquivos de lock foram regenerados (agora há 0 vulnerabilidades)
- **03-GettingStarted/samples/typescript**: `npm audit fix` atualizada a dependência transitiva `qs` (moderada) para uma versão corrigida
- **03-GettingStarted/samples/javascript**: `npm audit fix` atualizada a dependência transitiva `hono` (moderada) para uma versão corrigida
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` atualizada a dependência transitiva `form-data` (alta) para uma versão corrigida
- **03-GettingStarted/11-simple-auth/solution/typescript**: Gerado o `package-lock.json` para que o projeto seja reproduzível e auditável (0 vulnerabilidades)

#### Correção de segurança no nível do código (OWASP A03: Injeção)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Removido `shell=True` da `open_in_vscode` ferramenta. O `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` anterior permitia que metacaracteres do shell em um caminho de pasta fossem interpretados como um vetor de `cmd.exe` (injeção de comandos). Agora ele inicia o `Code.exe` resolvido diretamente, com a pasta como argumento — sem shell —, o que é funcionalmente equivalente e seguro

#### Auditoria de dependências Python

- Auditados todos os conjuntos de requisitos Python com `pip-audit`. `05-AdvancedTopics` e `03-GettingStarted/samples/python` não foram relatadas **vulnerabilidades conhecidas** (seus `mcp` / `httpx` / `pydantic` / `python-dotenv` intervalos são resolvidos para versões corrigidas atuais)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` sinalizou a dependência transitiva **`werkzeug` 3.1.1** com três avisos de `safe_join` DoS por nome de dispositivo do Windows — `CVE-2025-66221`, `CVE-2026-21860`, e `CVE-2026-27199` (todos corrigidos na versão 3.1.6). Adicionado um pin de segurança explícito `werkzeug>=3.1.6` para que a versão corrigida seja resolvida; confirmado que a restrição é resolvida corretamente com a `chainlit` / `mcp` / `semantic-kernel` stack

### Rebranding do nome do produto

Atualizado todo o conteúdo do currículo para refletir o rebranding dos produtos da Microsoft:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Link atualizado da comunidade no Discord
- **AGENTS.md**: Referência ao servidor do Discord atualizada
- **README.md**: Referências ao ecossistema de tecnologia atualizadas
- **study_guide.md**: Referências aos estudos de caso atualizadas
- **05-AdvancedTopics/README.md**: Título e descrição do Módulo 5.13 atualizados
- **05-AdvancedTopics/mcp-integration/README.md**: Cabeçalho da seção e descrição atualizados
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Título completo do módulo e conteúdo atualizados
- **05-AdvancedTopics/mcp-security-entra/README.md**: Link de referência cruzada atualizado
- **07-LessonsfromEarlyAdoption/README.md**: Referências aos estudos de caso atualizadas
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Cabeçalho, emblemas e recursos da Seção 9 atualizados
- **08-BestPractices/README.md**: Link atualizado da comunidade no Discord
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Referência ao canal do Discord atualizada
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Referência à implantação do modelo atualizada
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Tabela de AI Services atualizada
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Referências aos recursos atualizadas

#### AI Toolkit / AITK → Extensão Microsoft Foundry Toolkit para VS Code
- **README.md**: Referências principais do currículo atualizadas
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Título, visão geral e todos os cabeçalhos do módulo atualizados
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Título, objetivos de aprendizagem, instruções de configuração e recursos atualizados
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Título, objetivos de aprendizagem, tabela de hosts MCP e referências cruzadas atualizados
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Título, emblemas, pré-requisitos e recursos atualizados
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Referências ao Agent Builder e link de feedback atualizados
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Pré-requisitos e referências à extensão atualizados

---

## 11 de abril de 2026

### Nova aula, correções na documentação e atualizações de dependências

#### Novo conteúdo curricular adicionado

**Módulo 05 - Tópicos avançados**
- **Aula 5.17: Raciocínio multiagente adversarial com MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Novo guia abrangente sobre o padrão de debate adversarial para sistemas multiagentes
  - Diagrama de arquitetura Mermaid: dois agentes → servidor MCP compartilhado → transcrição do debate → juiz → veredito
  - Servidor de ferramentas MCP compartilhado (`web_search` + `run_python`) implementado em Python e TypeScript
  - Prompts de sistema opostos (A FAVOR / CONTRA / Juiz) com requisitos explícitos de uso de ferramentas
  - Orquestrador de debate em Python, TypeScript e C# gerenciando rodadas e direcionando argumentos
  - Integração `ClientSession` para conectar o orquestrador a chamadas reais de ferramentas
  - Tabela de casos de uso (detecção de alucinações, modelagem de ameaças, revisão de design de API, verificação de fatos, seleção de tecnologia)
  - Considerações de segurança: execução em sandbox, validação de chamadas de ferramentas, limitação de taxa, registro de auditoria
  - Exercício estruturado com três cenários práticos (revisão de código, decisão de arquitetura, moderação de conteúdo)

#### Correções na documentação

**Módulo 03 - Introdução**
- **05-stdio-server/README.md**: Corrigido o exemplo incompleto de servidor stdio em TypeScript — adicionada a instanciação de transporte ausente (`new StdioServerTransport()`) e `server.connect(transport)` a chamada para corresponder aos exemplos em Python e .NET na mesma seção
- **14-sampling/README.md**: Erro de digitação corrigido — corrigido `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Atualizações do currículo

**README.md principal**
- Adicionada a entrada 5.17 (Raciocínio multiagente adversarial com MCP) à tabela do currículo, com um link direto para a nova aula

**05-AdvancedTopics/README.md**
- Adicionada a linha da Aula 5.17 à tabela de aulas

**study_guide.md**
- Adicionado o tópico Raciocínio multiagente adversarial ao mapa mental e à descrição em prosa de Tópicos avançados

#### Correções de código e segurança

**Módulo 05 - Agentes adversariais (`mcp-adversarial-agents`)**
- **Correção de segurança — injeção de comandos**: Substituída a `execSync` interpolação de shell por `execFile` + `promisify` na ferramenta TypeScript, `run_python` eliminando a superfície de injeção de comandos (Agora, o código controlado pelo LLM é passado como um elemento literal de argv, sem uso do shell)
- **Integração do loop de ferramentas MCP**: Atualizado o orquestrador de debate em Python para usar o `AsyncAnthropic` client (síncrono bloqueante `Anthropic`), passar um `ClientSession` ativo diretamente a cada turno do agente, buscar definições de ferramentas via `session.list_tools()` a cada turno e despachar `tool_use` blocos via `session.call_tool()` em um loop até que o modelo emita uma resposta final em texto

#### Atualizações de dependências

- Atualizado `hono` para 4.12.12 em vários pacotes (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Atualizado `@hono/node-server` de 1.19.11 para 1.19.13 nos pacotes TypeScript
- Atualizado `cryptography` de 46.0.5 para 46.0.7 nos pacotes Python (laboratórios 3 e 4 de 10-StreamliningAIWorkflows)
- Atualizado `lodash` de 4.17.23 para 4.18.1 no inspector de 10-StreamliningAIWorkflows

#### Traduções

- Sincronizadas as traduções para mais de 48 idiomas com as alterações mais recentes da fonte (atualização de i18n)

---

## 5 de fevereiro de 2026

### Validação em todo o repositório e melhorias na navegação

#### Novo conteúdo curricular adicionado

**Módulo 03 - Introdução**
- **12-mcp-hosts/README.md**: Novo guia abrangente para configurar hosts MCP
  - Exemplos de configuração para Claude Desktop, VS Code, Cursor, Cline e Windsurf
  - Modelos de configuração JSON para todos os principais hosts
  - Tabela comparativa dos tipos de transporte (stdio, SSE/HTTP, WebSocket)
  - Solução de problemas comuns de conexão
  - Práticas recomendadas de segurança para configuração de hosts

- **13-mcp-inspector/README.md**: Novo guia de depuração do MCP Inspector
  - Métodos de instalação (npx, npm global, a partir do código-fonte)
  - Conexão com servidores via stdio e HTTP/SSE
  - Fluxos de trabalho para testar ferramentas, recursos e prompts
  - Integração do VS Code com o MCP Inspector
  - Cenários comuns de depuração e suas soluções

**Módulo 04 - Implementação prática**
- **pagination/README.md**: Novo guia de implementação de paginação
  - Padrões de paginação baseados em cursor em Python, TypeScript e Java
  - Tratamento da paginação no lado do cliente
  - Estratégias de design de cursor (opaco vs. estruturado)
  - Recomendações para otimização de desempenho

**Módulo 05 - Tópicos avançados**
- **mcp-protocol-features/README.md**: Novo aprofundamento nos recursos do protocolo
  - Implementação de notificações de progresso
  - Padrões de cancelamento de solicitações
  - Modelos de recursos com padrões de URI
  - Gerenciamento do ciclo de vida do servidor
  - Controle do nível de registro
  - Padrões de tratamento de erros com códigos JSON-RPC

#### Correções de navegação (Mais de 24 arquivos atualizados)

**READMEs dos módulos principais**
 Agora têm links tanto para a primeira aula QUANTO para o próximo módulo

**Subarquivos de 02-Security**
- Todos os 5 documentos suplementares de segurança agora têm navegação "O que vem a seguir":

**Arquivos de 09-CaseStudy**
- Todos os arquivos de estudos de caso agora têm navegação sequencial:

**Laboratórios de 10-StreamliningAI**
Adicionada a seção O que vem a seguir à visão geral do Módulo 10 e ao Módulo 11

#### Correções de código e conteúdo

**Atualizações de SDK e dependências**
Corrigida a versão vazia de openai para `^4.95.0`
SDK atualizado de `^1.8.0` para `>=1.26.0`
Pins de versão do mcp atualizados para `>=1.26.0`

**Correções de código**
Modelo inválido corrigido `gpt-4o-mini` para `gpt-4.1-mini`

**Correções de conteúdo**
Link quebrado corrigido `READMEmd` → `README.md`, cabeçalho do currículo corrigido `Module 1-3` → `Module 0-3`, caminho com distinção entre maiúsculas e minúsculas corrigido
Removido o conteúdo duplicado e corrompido do Estudo de caso 5

**Melhorias nas orientações para iniciantes**
Adicionadas introdução, objetivos de aprendizagem e pré-requisitos adequados para iniciantes

#### Atualizações do currículo

**README.md principal**
- Adicionadas as entradas 3.12 (Hosts MCP), 3.13 (MCP Inspector), 4.1 (Paginação), 5.16 (Recursos do protocolo) à tabela do currículo

**READMEs dos módulos**
Adicionadas as aulas 12 e 13 à lista de aulas
Adicionada a seção Guias práticos com link para paginação
Adicionadas as aulas 5.15 (Transporte personalizado) e 5.16 (Recursos do protocolo)

**study_guide.md**
- Mapa mental atualizado com todos os novos tópicos: configuração de hosts MCP, MCP Inspector, estratégias de paginação e aprofundamento nos recursos do protocolo

## 28 de janeiro de 2026

### Revisão de conformidade com a especificação MCP 2025-11-25

#### Aprimoramento dos conceitos fundamentais (01-CoreConcepts/)
- **Novo primitivo de cliente - Roots**: Adicionada documentação abrangente sobre o primitivo de cliente Roots, que permite aos servidores entender os limites do sistema de arquivos e as permissões de acesso
- **Anotações de ferramentas**: Adicionada documentação sobre anotações de comportamento de ferramentas (`readOnlyHint`, `destructiveHint`) para ajudar a tomar melhores decisões de execução de ferramentas
- **Chamada de ferramentas em Sampling**: Documentação de Sampling atualizada para incluir `tools` e `toolChoice` parâmetros para invocação de ferramentas orientada pelo modelo durante solicitações de sampling
- **Elicitação no modo URL**: Adicionada documentação sobre elicitação baseada em URL para interações externas na web iniciadas pelo servidor
- **Tarefas (Experimental)**: Adicionada uma nova seção que documenta o recurso experimental Tasks para wrappers de execução durável e recuperação de resultados adiados
- **Suporte a ícones**: Observado que ferramentas, recursos, modelos de recursos e prompts agora podem incluir ícones como metadados adicionais

#### Atualizações da documentação
- **README.md**: Adicionada referência à versão MCP Specification 2025-11-25 e explicação sobre o versionamento baseado em datas
- **study_guide.md**: Atualizado o mapa curricular para incluir Tasks e Anotações de ferramentas na seção Conceitos básicos; atualizado o registro de data do documento

#### Verificação de conformidade com a especificação
- **Versão do protocolo**: Verificado que todas as referências da documentação apontam para a MCP Specification 2025-11-25 atual
- **Alinhamento da arquitetura**: Confirmada a arquitetura de duas camadas (Camada de dados + Camada de transporte) precisão da documentação
- **Documentação de primitivas**: Validadas as primitivas do servidor (Recursos, Prompts, Ferramentas) e primitivas do cliente (Amostragem, Elicitação, Registro em log, Raízes)
- **Mecanismos de transporte**: Verificada a precisão da documentação dos transportes STDIO e HTTP com streaming
- **Orientações de segurança**: Confirmado o alinhamento com a documentação atual das práticas recomendadas de segurança do MCP

#### Principais recursos do MCP 2025-11-25 documentados
- **Descoberta do OpenID Connect**: Descoberta do servidor de autenticação por meio do OIDC
- **Documentos de metadados de ID do cliente OAuth**: Mecanismo recomendado para registro de clientes
- **JSON Schema 2020-12**: Dialeto padrão para definições de esquema MCP
- **Sistema de níveis de SDK**: Formalização dos requisitos de suporte e manutenção de recursos do SDK
- **Estrutura de governança**: Formalização de Grupos de Trabalho e Grupos de Interesse na governança do MCP

### Grande atualização da documentação de segurança (02-Security/)

#### Workshop do MCP Security Summit (Sherpa) Integração
- **Novo recurso de treinamento prático**: Adicionada integração abrangente com o [Workshop do MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) em toda a documentação de segurança
- **Cobertura da rota da expedição**: Documentada a progressão completa de acampamento a acampamento, do Acampamento Base ao Cume
- **Alinhamento com OWASP**: Todas as orientações de segurança agora correspondem aos riscos do OWASP MCP Azure Security Guide

#### Integração com o OWASP MCP Top 10
- **Nova seção**: Adicionada à documentação principal de Segurança uma tabela de riscos do OWASP MCP Top 10 com mitigações do Azure
- **Documentação baseada em riscos**: Atualizado mcp-security-controls-2025.md com referências aos riscos do OWASP MCP para cada domínio de segurança
- **Arquitetura de referência**: Link para a arquitetura de referência e os padrões de implementação do OWASP MCP Azure Security Guide

#### Arquivos de segurança atualizados
- **README.md**: Adicionados uma visão geral do Sherpa Workshop, uma tabela da rota da expedição, um resumo dos riscos do OWASP MCP Top 10 e uma seção de treinamento prático
- **mcp-security-controls-2025.md**: Cabeçalho atualizado para fevereiro de 2026; adicionadas referências aos riscos do OWASP (MCP01-MCP08), corrigida a inconsistência da versão da especificação
- **mcp-security-best-practices-2025.md**: Adicionada uma seção de recursos do Sherpa e do OWASP; registro de data atualizado
- **mcp-best-practices.md**: Adicionada uma seção de treinamento prático com links do Sherpa e do OWASP
- **azure-content-safety-implementation.md**: Adicionada referência ao OWASP MCP06, alinhamento com o Sherpa Camp 3 e uma seção de recursos adicionais

#### Novos links de recursos adicionados
- [Workshop do MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Páginas individuais de riscos do OWASP MCP (MCP01-MCP10)

### Alinhamento de todo o currículo com a MCP Specification 2025-11-25

#### Módulo 03 - Introdução
- **Documentação do SDK**: Adicionado o SDK Go à lista oficial de SDKs; todas as referências a SDKs atualizadas para alinhamento com a MCP Specification 2025-11-25
- **Esclarecimento sobre transporte**: Descrições dos transportes STDIO e HTTP Streaming atualizadas com referências explícitas à especificação

#### Módulo 04 - Implementação prática
- **Atualizações do SDK**: Adicionado o SDK Go; lista de SDKs atualizada com referência à versão da especificação
- **Especificação de autorização**: Link da especificação de autorização do MCP atualizado para a versão atual 2025-11-25

#### Módulo 05 - Tópicos avançados
- **Novos recursos**: Adicionada uma nota sobre os novos recursos da MCP Specification 2025-11-25 (Tasks, Anotações de ferramentas, Elicitação no modo URL, Raízes)
- **Recursos de segurança**: Adicionados links para o OWASP MCP Top 10 e o workshop Sherpa às referências adicionais

#### Módulo 06 - Contribuições da comunidade
- **Lista de SDKs**: Adicionados os SDKs Swift e Rust; link da especificação atualizado para 2025-11-25
- **Referência à especificação**: Link da MCP Specification atualizado para o URL direto da especificação

#### Módulo 07 - Lições das primeiras adoções
- **Atualizações de recursos**: Adicionados o link da MCP Specification 2025-11-25 e o OWASP MCP Top 10 aos recursos adicionais

#### Módulo 08 - Práticas recomendadas
- **Versão da especificação**: Referência à MCP Specification atualizada para 2025-11-25
- **Recursos de segurança**: Adicionados o OWASP MCP Top 10 e o workshop Sherpa às referências adicionais

#### Módulo 10 - Simplificação de fluxos de trabalho de IA
- **Atualização do selo**: O selo da versão do MCP foi alterado da versão do SDK (1.9.3) para a versão da especificação (2025-11-25)
- **Links de recursos**: Link da MCP Specification atualizado; OWASP MCP Top 10 adicionado

#### Módulo 11 - Laboratórios práticos de servidor MCP
- **Referência à especificação**: Link da MCP Specification atualizado para a versão 2025-11-25
- **Recursos de segurança**: OWASP MCP Top 10 adicionado aos recursos oficiais

## 18 de dezembro de 2025

### Atualização da documentação de segurança - MCP Specification 2025-11-25

#### Práticas recomendadas de segurança do MCP (02-Security/mcp-best-practices.md) - Atualização da versão da especificação
- **Atualização da versão do protocolo**: Atualizado para fazer referência à versão mais recente da MCP Specification 2025-11-25 (lançada em 25 de novembro de 2025)
  - Todas as referências à versão da especificação atualizadas de 2025-06-18 para 2025-11-25
  - Referências de data do documento atualizadas de 18 de agosto de 2025 para 18 de dezembro de 2025
  - Verificado que todos os URLs da especificação apontam para a documentação atual
- **Validação do conteúdo**: Validação abrangente das práticas recomendadas de segurança em relação aos padrões mais recentes
  - **Soluções de segurança da Microsoft**: Terminologia e links atuais do Prompt Shields verificados (anteriormente "Detecção de risco de jailbreak"), Azure Content Safety, Microsoft Entra ID e Azure Key Vault
  - **Segurança do OAuth 2.1**: Confirmado o alinhamento com as práticas recomendadas de segurança mais recentes do OAuth
  - **Padrões OWASP**: Validado que as referências ao OWASP Top 10 for LLMs continuam atuais
  - **Serviços do Azure**: Verificados todos os links da documentação do Microsoft Azure e as práticas recomendadas
- **Alinhamento com padrões**: Confirmado que todos os padrões de segurança citados estão atuais
  - NIST AI Risk Management Framework
  - ISO 27001:2022
  - Práticas recomendadas de segurança do OAuth 2.1
  - Estruturas de segurança e conformidade do Azure
- **Recursos de implementação**: Validados todos os links e recursos dos guias de implementação
  - Padrões de autenticação do Azure API Management
  - Guias de integração do Microsoft Entra ID
  - Gerenciamento de segredos do Azure Key Vault
  - Pipelines de DevSecOps e soluções de monitoramento

### Garantia de qualidade da documentação
- **Conformidade com a especificação**: Garantido que todos os requisitos obrigatórios de segurança do MCP (DEVEM/NÃO DEVEM) estejam alinhados com a especificação mais recente
- **Atualidade dos recursos**: Verificados todos os links externos para a documentação da Microsoft, os padrões de segurança e os guias de implementação
- **Cobertura das práticas recomendadas**: Confirmada a cobertura abrangente de autenticação, autorização, ameaças específicas de IA, segurança da cadeia de suprimentos e padrões empresariais

## 6 de outubro de 2025

### Ampliação da seção Introdução – Uso avançado do servidor e autenticação simples

#### Uso avançado do servidor (03-GettingStarted/10-advanced)
- **Novo capítulo adicionado**: Apresentado um guia abrangente sobre o uso avançado do servidor MCP, abrangendo arquiteturas de servidor convencionais e de baixo nível.
  - **Servidor convencional versus servidor de baixo nível**: Comparação detalhada e exemplos de código em Python e TypeScript para ambas as abordagens.
  - **Design baseado em manipuladores**: Explicação do gerenciamento de ferramentas baseado em manipuladores/recursos/e prompts para implementações de servidor escaláveis e flexíveis.
  - **Padrões práticos**: Cenários do mundo real em que os padrões de servidor de baixo nível são vantajosos para recursos e arquiteturas avançados.

#### Autenticação simples (03-GettingStarted/11-simple-auth)
- **Novo capítulo adicionado**: Guia passo a passo para implementar autenticação simples em servidores MCP.
  - **Conceitos de autenticação**: Explicação clara da diferença entre autenticação e autorização e do tratamento de credenciais.
  - **Implementação de autenticação básica**: Padrões de autenticação baseados em middleware em Python (Starlette) e TypeScript (Express), com exemplos de código.
  - **Progressão para segurança avançada**: Orientações para começar com autenticação simples e avançar para OAuth 2.1 e RBAC, com referências a módulos avançados de segurança.

Essas adições oferecem orientações práticas e mão na massa para criar implementações de servidor MCP mais robustas, seguras e flexíveis, conectando conceitos fundamentais a padrões avançados para produção.

## 29 de setembro de 2025

### Laboratórios de integração de banco de dados para servidores MCP - trilha de aprendizado prática abrangente

#### 11-MCPServerHandsOnLabs - novo currículo completo de integração de banco de dados
- **Trilha completa de aprendizado com 13 laboratórios**: Adicionado um currículo prático abrangente para criar servidores MCP prontos para produção com integração a bancos de dados PostgreSQL
  - **Implementação do mundo real**: Caso de uso de análise de varejo da Zava, demonstrando padrões de nível empresarial
  - **Progressão estruturada de aprendizado**:
    - **Laboratórios 00-03: Fundamentos** - Introdução, arquitetura principal, segurança e multilocação, configuração do ambiente
    - **Laboratórios 04-06: Criação do servidor MCP** - Design e esquema do banco de dados, implementação do servidor MCP, desenvolvimento de ferramentas  
    - **Laboratórios 07-09: Recursos avançados** - Integração de pesquisa semântica, testes e depuração, integração com VS Code
    - **Laboratórios 10-12: Produção e práticas recomendadas** - Estratégias de implantação, monitoramento e observabilidade, práticas recomendadas e otimização
  - **Tecnologias empresariais**: Framework FastMCP, PostgreSQL com pgvector, embeddings do Azure OpenAI, Azure Container Apps, Application Insights
  - **Recursos avançados**: Segurança em nível de linha (RLS), pesquisa semântica, acesso a dados multilocatário, embeddings vetoriais, monitoramento em tempo real

#### Padronização da terminologia - conversão de módulo para laboratório
- **Atualização abrangente da documentação**: Todos os arquivos README em 11-MCPServerHandsOnLabs foram atualizados sistematicamente para usar a terminologia "Laboratório" em vez de "Módulo"
  - **Cabeçalhos de seção**: "O que este módulo aborda" foi atualizado para "O que este laboratório aborda" nos 13 laboratórios
  - **Descrição do conteúdo**: "Este módulo oferece..." foi alterado para "Este laboratório oferece..." em toda a documentação
  - **Objetivos de aprendizagem**: "Ao final deste módulo..." foi atualizado para "Ao final deste laboratório..." 
  - **Links de navegação**: Todas as referências a "Módulo XX:" foram convertidas para "Laboratório XX:" nas referências cruzadas e na navegação
  - **Acompanhamento de conclusão**: "Após concluir este módulo..." foi atualizado para "Após concluir este laboratório..."
  - **Referências técnicas preservadas**: Referências a módulos Python mantidas nos arquivos de configuração (por exemplo, `"module": "mcp_server.main"`)

#### Aprimoramento do guia de estudo (study_guide.md)
- **Mapa curricular visual**: Adicionada uma nova seção "11. Laboratórios de integração de banco de dados" com visualização abrangente da estrutura dos laboratórios
- **Estrutura do repositório**: Atualizada de dez para onze seções principais, com descrição detalhada de 11-MCPServerHandsOnLabs
- **Orientações sobre a trilha de aprendizado**: Instruções de navegação aprimoradas para abranger as seções 00-11
- **Cobertura tecnológica**: Adicionados detalhes de integração do FastMCP, PostgreSQL e serviços do Azure
- **Resultados de aprendizagem**: Enfatizados o desenvolvimento de servidores prontos para produção, os padrões de integração com bancos de dados e a segurança empresarial

#### Aprimoramento da estrutura do README principal
- **Terminologia baseada em laboratórios**: README.md principal em 11-MCPServerHandsOnLabs atualizado para usar de forma consistente a estrutura de "Laboratório"
- **Organização da trilha de aprendizado**: Progressão clara dos conceitos fundamentais à implementação avançada e à implantação em produção
- **Foco no mundo real**: Ênfase no aprendizado prático e mão na massa, com padrões e tecnologias de nível empresarial

### Melhorias na qualidade e consistência da documentação
- **Ênfase no aprendizado prático**: Abordagem prática baseada em laboratórios reforçada em toda a documentação
- **Foco em padrões empresariais**: Destacadas implementações prontas para produção e considerações de segurança empresarial
- **Integração de tecnologias**: Cobertura abrangente de serviços modernos do Azure e padrões de integração de IA
- **Progressão de aprendizado**: Trilha clara e estruturada, dos conceitos básicos à implantação em produção

## 26 de setembro de 2025

### Aprimoramento de estudos de caso - integração com o GitHub MCP Registry

#### Estudos de caso (09-CaseStudy/) - Foco no desenvolvimento do ecossistema
- **README.md**: Grande expansão com um estudo de caso abrangente sobre o GitHub MCP Registry
  - **Estudo de caso do GitHub MCP Registry**: Novo estudo de caso abrangente que examina o lançamento do MCP Registry do GitHub em setembro de 2025
    - **Análise do problema**: Exame detalhado dos desafios de descoberta e implantação de servidores MCP fragmentados
    - **Arquitetura da solução**: Abordagem de registro centralizado do GitHub, com instalação no VS Code em um clique
    - **Impacto nos negócios**: Melhorias mensuráveis na integração de desenvolvedores e na produtividade
    - **Valor estratégico**: Foco na implantação modular de agentes e na interoperabilidade entre ferramentas
    - **Desenvolvimento do ecossistema**: Posicionamento como plataforma fundamental para integração agêntica
  - **Estrutura aprimorada dos estudos de caso**: Todos os sete estudos de caso atualizados com formatação consistente e descrições abrangentes
    - Agentes de viagem do Azure AI: ênfase na orquestração multiagente
    - Integração com Azure DevOps: foco na automação de fluxos de trabalho
    - Recuperação de documentação em tempo real: implementação de cliente de console em Python
    - Gerador interativo de planos de estudo: aplicativo web conversacional em Chainlit
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Conclusão abrangente**: Seção de conclusão reescrita, destacando sete estudos de caso que abrangem várias dimensões de implementação do MCP
    - Integração empresarial, orquestração multiagente, produtividade do desenvolvedor
    - Desenvolvimento de ecossistema, categorização de aplicações educacionais
    - Insights aprimorados sobre padrões arquiteturais, estratégias de implementação e práticas recomendadas
    - Ênfase no MCP como protocolo maduro e pronto para produção

#### Atualizações do Guia de Estudos (study_guide.md)
- **Mapa visual do currículo**: Mapa mental atualizado para incluir o GitHub MCP Registry na seção Estudos de caso
- **Descrição dos estudos de caso**: Descrições genéricas aprimoradas com detalhamento dos sete estudos de caso abrangentes
- **Estrutura do repositório**: Seção 10 atualizada para refletir a cobertura abrangente dos estudos de caso, com detalhes específicos de implementação
- **Integração do registro de alterações**: Adicionada uma entrada de 26 de setembro de 2025, documentando a inclusão do GitHub MCP Registry e os aprimoramentos dos estudos de caso
- **Atualizações de data**: Carimbo de data/hora do rodapé atualizado para refletir a revisão mais recente (26 de setembro de 2025)

### Melhorias na qualidade da documentação
- **Aprimoramento da consistência**: Formatação e estrutura dos estudos de caso padronizadas nos sete exemplos
- **Cobertura abrangente**: Os estudos de caso agora abrangem cenários empresariais, de produtividade do desenvolvedor e de desenvolvimento de ecossistema
- **Posicionamento estratégico**: Ênfase ampliada no MCP como plataforma fundamental para a implantação de sistemas agênticos
- **Integração de recursos**: Recursos adicionais atualizados para incluir o link do GitHub MCP Registry

## 15 de setembro de 2025

### Expansão dos tópicos avançados - transportes personalizados e engenharia de contexto

#### Transportes personalizados do MCP (05-AdvancedTopics/mcp-transport/) - Novo guia avançado de implementação
- **README.md**: Guia completo de implementação de mecanismos de transporte personalizados do MCP
  - **Transporte do Azure Event Grid**: Implementação abrangente de transporte sem servidor orientado a eventos
    - C#, exemplos em TypeScript e Python com integração do Azure Functions
    - Padrões de arquitetura orientada a eventos para soluções MCP escaláveis
    - Receptores de webhook e processamento de mensagens baseado em push
  - **Transporte do Azure Event Hubs**: Implementação de transporte de streaming de alta taxa de transferência
    - Recursos de streaming em tempo real para cenários de baixa latência
    - Estratégias de particionamento e gerenciamento de pontos de verificação
    - Lotes de mensagens e otimização de desempenho
  - **Padrões de integração empresarial**: Exemplos arquiteturais prontos para produção
    - Processamento distribuído do MCP em várias instâncias do Azure Functions
    - Arquiteturas de transporte híbridas que combinam vários tipos de transporte
    - Durabilidade, confiabilidade e estratégias de tratamento de erros de mensagens
  - **Segurança e monitoramento**: Integração com o Azure Key Vault e padrões de observabilidade
    - Autenticação de identidade gerenciada e acesso com privilégios mínimos
    - Telemetria do Application Insights e monitoramento de desempenho
    - Disjuntores e padrões de tolerância a falhas
  - **Frameworks de teste**: Estratégias abrangentes de teste para transportes personalizados
    - Testes unitários com dublês de teste e frameworks de simulação
    - Testes de integração com Azure Test Containers
    - Considerações sobre testes de desempenho e carga

#### Engenharia de contexto (05-AdvancedTopics/mcp-contextengineering/) - Disciplina emergente
- **README.md**: Exploração abrangente da engenharia de contexto como um campo emergente
  - **Princípios fundamentais**: Compartilhamento completo de contexto, consciência das decisões de ação e gerenciamento da janela de contexto
  - **Alinhamento com o protocolo MCP**: Como o design do MCP aborda os desafios da engenharia de contexto
    - Limitações da janela de contexto e estratégias de carregamento progressivo
    - Determinação de relevância e recuperação dinâmica de contexto
    - Tratamento de contexto multimodal e considerações de segurança
  - **Abordagens de implementação**: Arquiteturas de thread único versus multiagente
    - Técnicas de segmentação e priorização de contexto
    - Estratégias de carregamento progressivo e compactação de contexto
    - Abordagens de contexto em camadas e otimização da recuperação
  - **Estrutura de avaliação**: Métricas emergentes para avaliar a eficácia do contexto
    - Considerações sobre eficiência de entrada, desempenho, qualidade e experiência do usuário
    - Abordagens experimentais para otimização do contexto
    - Análise de falhas e metodologias de aprimoramento

#### Atualizações da navegação do currículo (README.md)
- **Estrutura aprimorada dos módulos**: Tabela do currículo atualizada para incluir novos tópicos avançados
  - Engenharia de contexto (5.14) e transporte personalizado (5.15) adicionados
  - Formatação consistente e links de navegação em todos os módulos
  - Descrições atualizadas para refletir o escopo atual do conteúdo

### Melhorias na estrutura de diretórios
- **Padronização de nomenclatura**: "mcp transport" renomeado para "mcp-transport" para manter a consistência com as outras pastas de tópicos avançados
- **Organização do conteúdo**: Todas as pastas de 05-AdvancedTopics agora seguem um padrão de nomenclatura consistente (mcp-[topic])

### Aprimoramentos na qualidade da documentação
- **Alinhamento com a especificação MCP**: Todo o conteúdo novo faz referência à especificação MCP atual, 2025-06-18
- **Exemplos em várias linguagens**: Exemplos de código abrangentes em C#, TypeScript e Python
- **Foco empresarial**: Padrões prontos para produção e integração com a nuvem Azure em todo o conteúdo
- **Documentação visual**: Diagramas Mermaid para visualização de arquitetura e fluxos

## 18 de agosto de 2025

### Atualização abrangente da documentação - padrões MCP 2025-06-18

#### Práticas recomendadas de segurança do MCP (02-Security/) - Modernização completa
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Reescrita completa, alinhada à especificação MCP 2025-06-18
  - **Requisitos obrigatórios**: Adicionados requisitos explícitos MUST/MUST NOT da especificação oficial, com indicadores visuais claros
  - **12 práticas fundamentais de segurança**: Reestruturadas de uma lista de 15 itens para domínios de segurança abrangentes
    - Segurança de tokens e autenticação com integração a provedores externos de identidade
    - Gerenciamento de sessão e segurança de transporte com requisitos criptográficos
    - Proteção contra ameaças específicas de IA com integração ao Microsoft Prompt Shields
    - Controle de acesso e permissões com o princípio do menor privilégio
    - Segurança e monitoramento de conteúdo com integração ao Azure Content Safety
    - Segurança da cadeia de suprimentos com verificação abrangente de componentes
    - Segurança do OAuth e prevenção de confused deputy com implementação de PKCE
    - Resposta e recuperação de incidentes com recursos automatizados
    - Conformidade e governança alinhadas às regulamentações
    - Controles avançados de segurança com arquitetura zero trust
    - Integração com o ecossistema de segurança da Microsoft por meio de soluções abrangentes
    - Evolução contínua da segurança com práticas adaptáveis
  - **Soluções de segurança da Microsoft**: Orientações aprimoradas de integração para Prompt Shields, Azure Content Safety, Entra ID e GitHub Advanced Security
  - **Recursos de implementação**: Links abrangentes de recursos categorizados por documentação oficial do MCP, soluções de segurança da Microsoft, padrões de segurança e guias de implementação

#### Controles avançados de segurança (02-Security/) - Implementação empresarial
- **MCP-SECURITY-CONTROLS-2025.md**: Revisão completa com uma estrutura de segurança de nível empresarial
  - **9 domínios abrangentes de segurança**: Expandido de controles básicos para uma estrutura empresarial detalhada
    - Autenticação e autorização avançadas com integração ao Microsoft Entra ID
    - Segurança de tokens e controles contra repasse, com validação abrangente
    - Controles de segurança de sessão com prevenção contra sequestro
    - Controles de segurança específicos de IA com prevenção contra injeção de prompt e envenenamento de ferramentas
    - Prevenção contra ataques confused deputy com segurança de proxy OAuth
    - Segurança da execução de ferramentas com sandbox e isolamento
    - Controles de segurança da cadeia de suprimentos com verificação de dependências
    - Controles de monitoramento e detecção com integração a SIEM
    - Resposta e recuperação de incidentes com recursos automatizados
  - **Exemplos de implementação**: Adicionados blocos detalhados de configuração YAML e exemplos de código
  - **Integração com soluções da Microsoft**: Cobertura abrangente dos serviços de segurança do Azure, GitHub Advanced Security e gerenciamento de identidade empresarial

#### Segurança de tópicos avançados (05-AdvancedTopics/mcp-security/) - Implementação pronta para produção
- **README.md**: Reescrita completa para implementação de segurança empresarial
  - **Alinhamento com a especificação atual**: Atualizado para a especificação MCP 2025-06-18, com requisitos de segurança obrigatórios
  - **Autenticação aprimorada**: Integração com o Microsoft Entra ID, com exemplos abrangentes para .NET e Java Spring Security
  - **Integração de segurança de IA**: Implementação do Microsoft Prompt Shields e do Azure Content Safety com exemplos detalhados em Python
  - **Mitigação avançada de ameaças**: Exemplos abrangentes de implementação para
    - Prevenção contra ataques confused deputy com PKCE e validação do consentimento do usuário
    - Prevenção contra repasse de tokens com validação de audiência e gerenciamento seguro de tokens
    - Prevenção contra sequestro de sessão com vinculação criptográfica e análise comportamental
  - **Integração de segurança empresarial**: Monitoramento do Azure Application Insights, pipelines de detecção de ameaças e segurança da cadeia de suprimentos
  - **Lista de verificação de implementação**: Distinção clara entre controles de segurança obrigatórios e recomendados, com os benefícios do ecossistema de segurança da Microsoft

### Alinhamento dos padrões e da qualidade da documentação
- **Referências à especificação**: Todas as referências atualizadas para a especificação MCP atual, 2025-06-18
- **Ecossistema de segurança da Microsoft**: Orientações de integração aprimoradas em toda a documentação de segurança
- **Implementação prática**: Adicionados exemplos detalhados de código em .NET, Java e Python com padrões empresariais
- **Organização de recursos**: Categorização abrangente de documentação oficial, padrões de segurança e guias de implementação
- **Indicadores visuais**: Identificação clara de requisitos obrigatórios e práticas recomendadas


#### Conceitos fundamentais (01-CoreConcepts/) - Modernização completa
- **Atualização da versão do protocolo**: Atualizado para fazer referência à especificação MCP atual, 2025-06-18, com versionamento baseado em data (formato AAAA-MM-DD)
- **Aprimoramento da arquitetura**: Descrições aprimoradas de Hosts, Clients e Servers para refletir os padrões atuais da arquitetura MCP
  - Hosts agora claramente definidos como aplicações de IA que coordenam várias conexões de clientes MCP
  - Clients descritos como conectores de protocolo que mantêm relações um para um com os servidores
  - Servers aprimorados com cenários de implantação local e remota
- **Reestruturação de primitivas**: Revisão completa das primitivas de servidor e cliente
  - Primitivas do servidor: Resources (fontes de dados), Prompts (modelos), Tools (funções executáveis) com explicações e exemplos detalhados
  - Primitivas do cliente: Sampling (conclusões de LLM), Elicitation (entrada do usuário), Logging (depuração/monitoramento)
  - Atualizado com padrões atuais de descoberta (`*/list`), recuperação (`*/get`)e execução (`*/call`) de métodos
- **Arquitetura do protocolo**: Introduzido um modelo de arquitetura em duas camadas
  - Camada de dados: base JSON-RPC 2.0 com gerenciamento de ciclo de vida e primitivas
  - Camada de transporte: STDIO (local) e HTTP Streamable com SSE (remoto) mecanismos de transporte
- **Estrutura de segurança**: Princípios abrangentes de segurança, incluindo consentimento explícito do usuário, proteção da privacidade dos dados, segurança na execução de ferramentas e segurança da camada de transporte
- **Padrões de comunicação**: Mensagens do protocolo atualizadas para mostrar fluxos de inicialização, descoberta, execução e notificação
- **Exemplos de código**: Exemplos atualizados em várias linguagens (.NET, Java, Python, JavaScript) para refletir os padrões atuais dos SDKs do MCP

#### Segurança (02-Security/) - Revisão abrangente da segurança  
- **Alinhamento com padrões**: Alinhamento completo com os requisitos de segurança da especificação MCP 2025-06-18
- **Evolução da autenticação**: Evolução documentada de servidores OAuth personalizados para delegação a provedores externos de identidade (Microsoft Entra ID)
- **Análise de ameaças específicas de IA**: Cobertura aprimorada de vetores modernos de ataque à IA
  - Cenários detalhados de ataques de injeção de prompt com exemplos do mundo real
  - Mecanismos de envenenamento de ferramentas e padrões de ataque "rug pull"
  - Ataques de envenenamento da janela de contexto e confusão do modelo
- **Soluções de segurança de IA da Microsoft**: Cobertura abrangente do ecossistema de segurança da Microsoft
  - AI Prompt Shields com técnicas avançadas de detecção, destaque e delimitadores
  - Padrões de integração do Azure Content Safety
  - GitHub Advanced Security para proteção da cadeia de suprimentos
- **Mitigação avançada de ameaças**: Controles de segurança detalhados para
  - Sequestro de sessão com cenários de ataque específicos do MCP e requisitos criptográficos para IDs de sessão
  - Problemas de confused deputy em cenários de proxy MCP, com requisitos explícitos de consentimento
  - Vulnerabilidades de repasse de tokens com controles obrigatórios de validação
- **Segurança da cadeia de suprimentos**: Cobertura ampliada da cadeia de suprimentos de IA, incluindo modelos de base, serviços de embeddings, provedores de contexto e APIs de terceiros
- **Segurança fundamental**: Integração aprimorada com padrões de segurança empresarial, incluindo arquitetura zero trust e o ecossistema de segurança da Microsoft
- **Organização de recursos**: Links abrangentes de recursos categorizados por tipo (Documentação oficial, padrões, pesquisas, soluções da Microsoft e guias de implementação)

### Melhorias na qualidade da documentação
- **Objetivos de aprendizagem estruturados**: Objetivos de aprendizagem aprimorados com resultados específicos e acionáveis 
- **Referências cruzadas**: Adicionados links entre tópicos relacionados de segurança e conceitos fundamentais
- **Informações atuais**: Todas as referências de data e links para especificações atualizados de acordo com os padrões atuais
- **Orientações de implementação**: Adicionadas diretrizes de implementação específicas e acionáveis em ambas as seções

## 16 de julho de 2025

### Melhorias no README e na navegação
- Navegação do currículo no README.md completamente reformulada
- Substituídas as `<details>` tags por um formato mais acessível baseado em tabelas
- Criadas opções alternativas de layout na nova pasta "alternative_layouts"
- Adicionados exemplos de navegação em cartões, abas e acordeões
- Seção da estrutura do repositório atualizada para incluir todos os arquivos mais recentes
- Seção "Como usar este currículo" aprimorada com recomendações claras
- Links da especificação MCP atualizados para apontar para os URLs corretos
- Adicionada a seção Engenharia de contexto (5.14) à estrutura do currículo

### Atualizações do Guia de Estudos
- Guia de estudos totalmente revisado para alinhamento com a estrutura atual do repositório
- Adicionadas novas seções sobre clientes e ferramentas MCP e servidores MCP populares
- Mapa visual do currículo atualizado para refletir com precisão todos os tópicos
- Descrições dos tópicos avançados aprimoradas para abranger todas as áreas especializadas
- Seção Estudos de caso atualizada para refletir os exemplos reais
- Adicionado este registro de alterações abrangente

### Contribuições da comunidade (06-CommunityContributions/)
- Adicionadas informações detalhadas sobre servidores MCP para geração de imagens
- Adicionada seção abrangente sobre o uso do Claude no VSCode
- Adicionadas instruções de configuração e uso do cliente de terminal Cline
- Seção de clientes MCP atualizada para incluir todas as opções populares de cliente
- Exemplos de contribuição aprimorados com amostras de código mais precisas

### Tópicos avançados (05-AdvancedTopics/)
- Pastas de tópicos especializados organizadas com nomenclatura consistente
- Adicionados materiais e exemplos de engenharia de contexto
- Adicionada documentação de integração com agentes do Foundry
- Documentação de integração de segurança do Entra ID aprimorada

## 11 de junho de 2025

### Criação inicial
- Lançada a primeira versão do currículo MCP para Iniciantes
- Criada a estrutura básica para todas as 10 seções principais
- Implementado o Mapa Visual do Currículo para navegação
- Adicionados projetos de exemplo iniciais em várias linguagens de programação

### Primeiros passos (03-GettingStarted/)
- Criados exemplos da primeira implementação de servidor
- Adicionadas orientações para o desenvolvimento de clientes
- Incluídas instruções de integração com clientes LLM
- Adicionada documentação de integração com o VS Code
- Implementados exemplos de servidor com eventos enviados pelo servidor (SSE) de eventos enviados pelo servidor

### Conceitos fundamentais (01-CoreConcepts/)
- Adicionada uma explicação detalhada da arquitetura cliente-servidor
- Criada documentação sobre os principais componentes do protocolo
- Documentados os padrões de mensagens no MCP

## 23 de maio de 2025

### Estrutura do repositório
- Repositório inicializado com uma estrutura básica de pastas
- Criados arquivos README para cada seção principal
- Configurada a infraestrutura de tradução
- Adicionados recursos de imagem e diagramas

### Documentação
- Criado o README.md inicial com uma visão geral do currículo
- Adicionado CODE_OF_CONDUCT.md e SECURITY.md
- Configurado o SUPPORT.md com orientações para obter ajuda
- Criada a estrutura preliminar do guia de estudos

## 15 de abril de 2025

### Planejamento e estrutura
- Planejamento inicial do currículo MCP para Iniciantes
- Definidos os objetivos de aprendizagem e o público-alvo
- Estrutura de 10 seções do currículo delineada
- Desenvolvida a estrutura conceitual para exemplos e estudos de caso
- Criados exemplos de protótipo iniciais para conceitos-chave

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->