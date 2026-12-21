# Registo de alterações: currículo MCP para principiantes

Este documento serve de registo de todas as alterações significativas efetuadas ao Model Context Protocol (MCP) para principiantes. As alterações são documentadas por ordem cronológica inversa (alterações mais recentes primeiro).

## 10 de dezembro de 2026

### Atualizar ferramentas, exemplos de modelos e dependências

- Foi adicionado um exercício opcional de [pesquisa local de código](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  utilizando um repositório descartável e um cliente e servidor Python stdio. Explica
  as permissões dos processos, as caches locais e a exposição de dados aos modelos.
- Atualizadas as orientações atuais do Inspector e os comandos executáveis para a versão corrigida
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  A versão 2.17.0 anterior é afetada por um
  [aviso de segurança upstream](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  Os registos históricos de validação mantêm as versões que testaram.
- Substituídos os exemplos de modelos obsoletos na configuração do Foundry Toolbox
  e [na lição de geração direta](./05-AdvancedTopics/mcp-sampling/README.md)
  por `gpt-5.6-sol`. O exemplo de geração utiliza o esforço de raciocínio da Responses API
  em vez da temperatura e explica os limites de tokens de saída.
- Atualizadas as dependências OpenAI, httpx2 e Azure Identity nos exemplos afetados.
  O módulo 10 verifica agora a consistência do ficheiro de bloqueio e valida instalações congeladas `uv` e
  com hash verificado `pip` na CI.
- Fixada a dependência do módulo 11 `httpx2` na versão `2.17.1`, compatível com o runtime Python 3.13 documentado, e adicionado
  , necessário para o Azure Identity assíncrono. `aiohttp`, necessário para o Azure Identity assíncrono.
- Corrigidas as [C# ligações da lição de cliente](./03-GettingStarted/02-client/README.md)
  para os exemplos oficiais de prompts e recursos.

## 5 de dezembro de 2026

### Resolver problemas identificados para a preparação pública

- Atualizada a substituição imutável `cross-spawn` para a versão upstream 7.1.1
  do commit e atualizados os ficheiros de bloqueio npm afetados para
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Isto substitui a mitigação anterior da versão 7.1.0 para o aviso de segurança publicado recentemente;
  o registo de migração datado mantém-se inalterado.
- Removidas as propriedades de bagagem não aprovadas antes de reencaminhar os pedidos ao fornecedor,
  e rejeitados vários métodos de autenticação do cliente em ambos os pontos finais
  de tokens locais. Os casos de regressão em Python e TypeScript abrangem as correções.
- Atualizado o modelo de comunicação de problemas de segurança da Microsoft e ignoradas as variantes
  locais do ambiente, os resultados de compilação aninhados e as caches do pytest, mantendo
  os modelos de ambiente.
- Removidos do controlo de versões três ficheiros MCP Apps gerados. As instruções
  do exemplo compilam agora o pacote da interface antes do arranque; a compilação limpa e o
  teste de recursos baseado no SDK regeneram o resultado necessário.
- Corrigidos os resumos de conformidade atuais, atualizadas as evidências da CI do exemplo no README
  para a execução mais recente 37/37 na ramificação principal, e substituídos dois destinos avariados dos emblemas Watch
  e Star. Os resultados de auditoria datados anteriormente mantêm-se inalterados.

### Concluir a/verificação de conformidade de cliente-servidor

- Adicionado um controlador Python do SDK, limitado ao loopback, para os 32 cenários obrigatórios do cliente upstream,
  sem uma linha de base de falhas, mantendo os registos de comunicação por cenário.
- Adicionado um cliente negativo que tem de falhar exatamente na verificação de metadados em falta.
  Os testes do executor rejeitam evidências em falta, aprovações inesperadas e falhas não relacionadas.
- Corrigido o gateway Python canónico para armazenar em buffer as respostas de subscrição e adicionados
  metadados de identidade da réplica. Quatro verificações passam agora, reduzindo a linha de base de
  34 para 30; as lacunas restantes são explícitas, não se alegando conformidade total.
- A correção subsequente de Origin do loopback reduz essa linha de base para 29 verificações,
  cada uma identificada como `not implemented in lesson scope`. O conjunto separado de
  testes de referência passa 37/37 cenários de servidor obrigatórios sem linha de base; o seu
  resultado não certifica o exemplo de lição basket.
- Atualizada a [documentação da verificação](./.github/conformance/README.md), testando a
  lição, a matriz de capacidades e o relatório de implementação. Isto substitui a
  alegação anterior de verificação apenas do servidor; os resultados históricos permanecem no histórico do Git.

### Manter evidências datadas de interoperabilidade remota

- Adicionadas [observações de comunicação do Microsoft Learn](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  uma tentativa de descoberta de julho recusada e uma ligação legada separada e explícita
  que negociou 2025-06-18 e enumerou ferramentas. Sem chamadas a ferramentas ou credenciais.
- Adicionado um observador opcional e cinco testes offline que rejeitam a degradação silenciosa,
  distinguem falhas de autorização e impedem que um catálogo legado seja
  descrito como evidência de julho. A CI do exemplo também os volta a executar quando uma captura é alterada.
- Atualizados a matriz de capacidades e o relatório de implementação, mantendo as
  ressalvas sobre os pontos finais alojados do Foundry e a observação de 3 de dezembro.

## 4 de dezembro de 2026

### Colmatar as lacunas de produção no documento de decisão

- Adicionados laboratórios práticos, cada um com dispositivos locais e testes negativos:
  - [Tarefas duradouras](./05-AdvancedTopics/mcp-tasks/README.md): opcional,
    identificadores persistidos, `tasks/update` entrada, intenção de cancelamento e um
    chamador diferente recusado.
  - [Política de gateway](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    encaminhamento e `Mcp-Param-*` cabeçalhos verificados face ao corpo, aumento do âmbito,
    e contexto de rastreio W3C.
  - [Opção de autenticação empresarial](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    delegação de utilizador, credenciais de cliente e troca EMA ID-JAG, com
    três públicos distintos.
  - [Descobrir não é confiar](./06-CommunityContributions/discover-vs-trust/README.md):
    validação `server.json` local, extensões Beta identificadas por fase e uma
    opção de Skills que compara uma competência fidedigna com uma alterada.
  - [Migrar um parceiro de novembro](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    rastos antigos e novos, uma falha em caso de degradação silenciosa e um cartão de migração
    por linguagem. As soluções em Python, TypeScript, C#, Rust e Java conduzem os
    mesmos parceiros congelados com os respetivos SDK e provam, cada uma, que um erro
    de permissão nunca seleciona a revisão mais antiga.
  - [Duas réplicas reais](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    e [conceção de ferramentas](./08-BestPractices/tool-design/README.md).
- Foram alargadas as lições existentes:
  - A 3.18 inclui um fluxo de consentimento no modo URL.
  - A 3.19 inclui deduplicação ao nível da aplicação e um gravador de comunicações.
  - A 5.4 dá agora prioridade a argumentos explícitos, URIs de recursos e autorização.
  - A 5.6 passa a chamar-se «Chamar um modelo diretamente».
  - As frases sobre o ciclo de vida nas lições 3.2 e 3.13 já não afirmam que existe um primeiro pedido universal.
    pedido.
- Adaptada a lição sobre o núcleo sem estado para Java e Rust, e a lição com várias viagens de ida e volta
  para Java. As cinco linguagens reproduzem agora uma transcrição de comunicação partilhada na
  CI dos exemplos.
- Verificou-se que o método `serveStdio` do SDK TypeScript 2.4.0 deixa de verificar a versão do protocolo
  após o primeiro pedido moderno. O exemplo TypeScript do núcleo sem estado
  adiciona uma verificação identificada por pedido, que devolve `-32022`, e o
  [cartão de migração TypeScript](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  explica porquê.
- Atualizados os exemplos e testes C# da versão `ModelContextProtocol` 2.4.0 para a 2.4.1.
- Adicionado um fluxo de trabalho de conformidade upstream fixado em
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`. Executa o servidor da lição 3.17
  face a uma linha de base registada de falhas conhecidas, exige que um servidor de dispositivos
  passe todos os cenários obrigatórios e exige que um servidor deliberadamente avariado
  falhe as verificações de versão.
- Atualizados `AGENTS.md`: o âmbito 00–12, a matriz de SDK datada e a
  distinção entre resultados do Inspector, da restauração de pacotes e da conformidade.
- Adaptações TypeScript dos laboratórios de
  [caching](./04-PracticalImplementation/caching/typescript/README.md),
  do [política de gateway](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  e do contrato essencial da
  [opção de autenticação empresarial](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  Cada uma é executada na CI dos exemplos.
- Adicionados rastos capturados ao [fluxo em tempo real](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  e aos [complementos de fiabilidade](./08-BestPractices/reliability-sidecars/README.md):
  «perguntar novamente mais tarde», «avisar-me quando o catálogo mudar» e «dizer-me como está a correr este
  pedido», lado a lado, cada um com um rasto de falha.
- Adicionada uma [matriz de capacidades](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  que indica as evidências ou o motivo de NÃO VERIFICADO para cada célula de linguagem.

### Adicionar laboratórios de subscrições e caching

- Adicionada a [lição 3.19](./03-GettingStarted/19-subscriptions/README.md) em
  Python: um `subscriptions/listen` fluxo com um filtro de recursos, o
  filtro confirmado e o identificador de subscrição, expulsão da cache quando `ResourceUpdated`,
  o servidor fecha corretamente e nova escuta com nova obtenção, uma vez que os
  eventos perdidos não são reproduzidos. Oito testes do SDK são executados na CI, incluindo EOF abrupto do transporte,
  uma nova ligação, reconciliação de cache desatualizada e atualizações após a recuperação.
- Adicionado o [laboratório de caching](./04-PracticalImplementation/caching/README.md) ao
  módulo 4: `ttlMs` e `cacheScope` sugestões, `use`/`refresh`/`bypass` modos de
  cache, expulsão de cursores desatualizados e armazenamentos partilhados particionados. As partições privadas da cache
  incluem as credenciais validadas e o contexto de autorização efetivo,
  não apenas um ID de utilizador. As regressões abrangem âmbitos reduzidos, rotação de tokens,
  alterações de política e alterações de inquilino para o mesmo sujeito.
- Corrigido o registo de mensagens do Inspector (um exemplo que começa pela descoberta, não um
  handshake obrigatório), as notas sobre o cliente e a descoberta da lição `ping` de cliente, os requisitos da
  lição de segurança `_meta` e os itens de reforço do OAuth, e a formulação sobre a recuperação de subscrições e as fases das extensões no
  guia de 2026-07-28.
  As práticas recomendadas enumeram agora o tipo de resultado da extensão `task` Tasks.

### Encaminhar pedidos em blocos através do novo gateway

- Corrigido o gateway TypeScript da lição 3.17, que devolvia HTTP 500 para pedidos válidos em blocos,
  removendo o cabeçalho transfer-encoding recebido antes de encaminhar
  o respetivo corpo armazenado em buffer. Os testes entre réplicas enviam agora pedidos em blocos diretamente
  através do gateway de cada linguagem, sem o gravador de testes.

### Corrigir a dependência de criação de processos dos novos exemplos

- Fixada a dependência transitiva de ambos os novos exemplos TypeScript `cross-spawn` na versão
  do commit upstream 7.1.0 verificado, tal como nos exemplos existentes.
  Isto corrige a [injeção de comandos em ficheiros batch do Windows](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  e a [injeção de argumentos no Windows](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  sem alterar as versões fixadas do SDK MCP.

### Adicionar exemplos de elicitação com várias viagens de ida e volta

- Adicionada a [lição 3.18](./03-GettingStarted/18-multi-round-trip/README.md) em
  Python, TypeScript e C#: seleção de estilo não sensível, com decisões explícitas do utilizador,
  estado protegido, novos IDs de repetição e eco exato do estado.
- Adicionadas verificações de capacidade, aceitação,/recusa,/cancelamento, entrada malformada, adulteração e expiração,
  associação de argumentos do/chamador e reprodução, face a servidores e clientes SDK reais. A pré-visualização é só de leitura; a proteção do estado não impõe uma utilização única.
  A pré-visualização é só de leitura; a proteção do estado não impõe uma utilização única.
- Ligadas as novas lições de elicitação e de contexto explícito a partir da
  [nota de substituição de Sampling](./03-GettingStarted/14-sampling/README.md).
  Os exemplos de fornecedores diretos continuam a ser a substituição recomendada para a geração.

### Adicionar exemplos modernos sem estado

- Adicionada a [lição 3.17](./03-GettingStarted/17-stateless-core/README.md) em Python,
  TypeScript e C#: descoberta real, metadados de pedido independentes, identificadores explícitos de basket associados ao
  chamador, documentos permitidos por lista e dois listeners de SDK
  por detrás de um gateway round-robin.
- Adicionados testes de comunicação e de cliente SDK para continuação entre réplicas, propriedade,
  consistência de cabeçalhos, erros de versão e sugestões de cache privada. O exemplo utiliza
  identidades de ensino de loopback e armazenamento partilhado em processo, não
  autenticação de produção nem persistência distribuída.

### Corrigir dependências dotenv vulneráveis

- Atualizadas as soluções de cliente de modelo Python e de autenticação com âmbito, da versão
  `python-dotenv==1.2.1` para `1.2.2`, a primeira versão corrigida para
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  O aviso de segurança diz respeito ao seguimento de ligações simbólicas durante a `.env` reescrita; estes
  exemplos carregam ficheiros de ambiente em vez de chamarem as APIs de escrita afetadas.
- Os outros dois alertas dotenv referiam-se a manifestos da lição 3.14 eliminados na
  camada de remoção. O GitHub indica agora que os alertas 1602/e 1603 foram corrigidos depois de as remoções
  chegarem à ramificação predefinida; não foram dispensados manualmente.

### Remover exemplos MCP autónomos inválidos

- Removada a listagem isolada do cliente Rust: o seu ciclo de vida legado e o caminho inexistente para o
  exemplo irmão são substituídos pelo
  [cliente Rust moderno](./03-GettingStarted/02-client/solution/rust/README.md).
- Removidos o código Sampling autónomo da lição 3.14, a atribuição de produto e a
  comparação duplicada com fornecedores diretos. Sampling continua obsoleto mesmo
  no MRTR; [o que o substituiu](./03-GettingStarted/14-sampling/README.md)
  liga a clientes de fornecedores diretos, geração direta e elicitação atual.
- Navegação e inclusão de conjuntos de exemplos atualizadas. A integridade da continuação,
  a expiração, os pedidos/a associação ao chamador e as verificações de repetição continuam num
  conjunto de testes apenas para elicitação; não é necessário qualquer payload Sampling obsoleto.
- Preservada a [lição sobre o que mudou](./01-CoreConcepts/mcp-2026-07-28.md),
  as lições de contexto explícito e geração direta do Módulo 05 e as entradas
  históricas abaixo. Não foram alteradas versões do SDK nem adicionados novos exemplos ao currículo.
- Os ficheiros de tradução não foram editados. As remoções exatas, as ligações de substituição,
  os limites da validação e as origens de regeneração estão registados no
  [registo de migração](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Auditoria da migração de exemplos MCP 2026-07-28

Uma auditoria de todos os exemplos face à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
concluiu que o repositório já utilizava os SDK de destino, pelo que a migração é pequena. O
inventário completo e os resultados estão em
[trabalho/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Servidor de laboratórios de bases de dados (`11-MCPServerHandsOnLabs/solution`)** já não chama
  o auxiliar de registo de protocolo obsoleto do SDK. A ferramenta de relatório regista um
  número de linhas sanitizado em stderr através do módulo Python `logging` , uma vez que a capacidade de registo
  está obsoleta na versão 2026-07-28. Os testes do protocolo e o texto do laboratório em inglês
  foram atualizados em conformidade, e o conjunto de testes passa agora com os avisos de
  obsolescência tratados como erros.
- **Servidor stdio TypeScript (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  A descrição do pacote identifica agora a especificação 2026-07-28 em vez da 2025-11-25.
  O código já utilizava o `serveStdio` ponto de entrada moderno.
- Não foram alteradas versões do SDK; as versões fixadas existentes já correspondem aos destinos atuais.

## 3 de dezembro de 2026

As entradas desta data estão listadas da mais recente para a mais antiga.

### Cobertura do Foundry Toolbox da Microsoft (fases 1–3)

Integradas a 3 de dezembro de 2026 como três PR empilhados:
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (fase 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (fase 2) e
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (fase 3),
cada uma baseada na anterior.

- **Explicação das diferenças entre Foundry Toolkit, Toolbox e a ponte MCP** na lição 3.7 e
  na lição 5.13. Adicionadas entradas de glossário com ligações cruzadas para Foundry Toolkit, Foundry
  Toolbox e ponte MCP, elevando o
  [glossário](./00-Introduction/glossary.md) para 45 termos (#1335).
- **Adicionada a lição opcional 3.16,
  [O que é o Foundry Toolbox?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  assinalada como *Opcional – requer cloud*. Apresenta as ferramentas de um toolbox com o MCP
  Inspector e um cliente Python, explica que `require_approval=always`
  não impede uma chamada no endpoint e inclui passos de limpeza. Os testes offline
  estão em `03-GettingStarted/tests/python/test_toolbox.py`; não foram realizadas execuções em direto
  com um toolbox real (#1336).
- **Adicionada a lição opcional 5.18,
  [Agente alojado com Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  assinalada como *Opcional – requer cloud*, apenas com exemplos Python e .NET. Um
  chamador pergunta ao utilizador antes de qualquer ferramenta que necessite de aprovação e recusa a chamada quando não há
  ninguém disponível para responder. A lição também aborda a fixação de versões, a pesquisa de ferramentas e
  a autenticação em nome do utilizador, identifica as funcionalidades Preview e inclui
  passos de limpeza. Os testes offline de aprovação são executados no CI (com pytest para Python e um executor de testes rápidos
  .NET); não foram realizadas execuções em direto com um toolbox real
  (#1337).
- **As duas lições foram listadas como *Opcional – requer cloud*** no README raiz,
  no guia de estudo e nas listas de lições dos Módulos 03 e 05. Cada listagem
  indica que a lição requer recursos Azure (pagos). O registo de validação de exemplos
  (`.github/samples.json`) inclui agora o exemplo Python da lição 3.16 e os projetos .NET da
  lição 5.18, e o Dependabot verifica os pacotes NuGet em
  `05-AdvancedTopics`.
- **Validação do ramo principal:** No `main` commit `8c13e61`, a
  [execução de validação de exemplos](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  passou os 31 trabalhos (um trabalho de seleção e 30 trabalhos de projetos de exemplo). Estes
  incluem os testes Python do Módulo 03, que abrangem a lição 3.16, e os trabalhos Python e .NET da lição 5.18. A
  execução
  [do CodeQL](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  passou as análises das seis linguagens. As execuções de validação de exemplos dos dois commits de integração anteriores
  foram canceladas porque o fluxo de trabalho cancela uma execução em curso quando chega um novo push. Os testes de exemplo são executados offline; nenhum utilizou um
  toolbox em direto, recursos Azure ou um modelo implementado.
  A compatibilidade do Toolbox com MCP
- não foi testada neste `2026-07-28` curso. A issue de acompanhamento,
  , foi
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)encerrada com uma nota a indicar que a validação está a ser acompanhada com a equipa do Toolbox. Não está registado aqui qualquer resultado de testes de compatibilidade.
  As alterações às fontes em inglês têm de ser retransmitidas automaticamente, incluindo a nova
  lição e os README dos exemplos. As traduções geradas e as imagens traduzidas
- não foram editadas.
  Jornada de aprendizagem para principiantes e estado atual
  Integrada através de PR

### até

, um [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
PR por área. Tratou-se sobretudo de uma alteração à documentação, mas quatro dos PR também [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)alteraram código, notebooks ou testes
indicados abaixo
Refocalização do README raiz (num início rápido, objetivos de aprendizagem, uma jornada de aprendizagem em cinco etapas,).

- **estimativas de nível e duração e conhecimentos prévios essenciais.** O material sobre o estado de manutenção foi retirado do texto destinado aos formandos e incluído neste
  registo de alterações e no
  relatório de remediação
  Adição de um glossário [com 42 termos fundamentais em](./REMEDIATION_REPORT.md).
- **e atualização do** guia de estudo
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) com percursos de aprendizagem, incluindo um
  percurso rápido [00, 01, 03.01, 03.02, 03.13 e, em seguida, 02](./study_guide.md) com estimativas de duração.
  Revisão dos 13 módulos (para principiantes, com objetivos,) pré-requisitos e próximos passos mais claros. O PR de cada módulo lista as fontes em inglês alteradas.
- **Alteração de código e testes em conjunto com as lições (00-12)** As chamadas a ferramentas sugeridas pelo modelo requerem agora aprovação nas soluções para clientes LLM
  em todos os cinco idiomas, e a lição MCP Apps identifica os controlos
  A solução TypeScript de autenticação simples gere os ficheiros de tokens num módulo dedicado
- **e inclui testes de tokens:**
  - Adicionado um teste ao calculador Python
    e um
    (#1332).
  - teste documental do laboratório de bases de dados
    Revisão de dois notebooks do Módulo 05 (#1332).
  - e atualização do registo de validação de exemplos
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) e dos respetivos testes
    Validação do ramo principal
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - No (#1323) commit
    , a (`.github/samples.json`) execução de validação de exemplos (#1332).
- **passou os 29 trabalhos:** um trabalho de seleção e 28 trabalhos de projetos de exemplo `main` , e a `5fea3b7`execução
  [do CodeQL](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  passou as análises das seis linguagens. Estas contagens abrangem apenas esses fluxos de trabalho. (Não comprovam que todos os excertos das lições são executados e não abrangem fornecedores em direto, ferramentas gráficas ou tecnologia de assistência,)a privacidade dos ficheiros de tokens no Windows
  [ou o encerramento de qualquer alerta de segurança.](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  As alterações às fontes em inglês têm de ser retransmitidas automaticamente. Não foram integradas alterações às traduções
  desde 2 de dezembro, pelo que as cópias traduzidas podem estar desatualizadas em relação a estas
  atualizações. As traduções geradas e as imagens traduzidas não foram editadas.
  Migração MCP 2026-07-28, cobertura de CI e atualizações de dependências
- Integrada a 3 de dezembro de 2026 nos PR
  até
  Migração das lições e dos exemplos próprios dos módulos 00–12

### para MCP

: pedidos sem estado,
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) metadados de pedidos,
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **e orientações revistas sobre autorização e segurança. PR** dos módulos:
  `2026-07-28`, e `server/discover`Substituição de exemplos obsoletos ou não suportados
  `resultType`AP inventadas, canais auxiliares legados e alegações não suportadas sobre estatísticas e conformidade
  por exemplos atuais executáveis. [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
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
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)Integração das atualizações de dependências específicas dos módulos
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **dos módulos 02, 03, 04 e** (, e
  . A) migração completa do Módulo 04 em
  1301 substitui a atualização mínima
- **1282.** Adição da validação de exemplos e da cobertura de atualizações
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)em
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277))PR
  : um #registo de exemplos, validação nativa filtrada por caminho, descoberta de manifestos e #cobertura do Dependabot. Também foi adicionado o
- **relatório de remediação** A falta de comandos, os códigos de saída diferentes de zero e a descoberta de testes vazia fazem a validação falhar, em vez de serem ignorados.
  [Integração das atualizações de documentos históricos #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)em
  PR
  Integração das atualizações de dependências de rotina [2.1.0 no](./REMEDIATION_REPORT.md).
  exemplo de autenticação CIMD
  DCR
- **, Spring Boot starter parent 4.2.0** e pydantic, httpx e python-dotenv
  [1314 até #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **As correções integradas não comprovam que os alertas de segurança do GitHub estejam encerrados.:** `@modelcontextprotocol/node` Os responsáveis pela manutenção devem confirmar o estado dos alertas, a análise de segredos e as definições efetivas do CodeQL com acesso autorizado ao separador Security. Os detalhes não constam deste ficheiro público.
  Navegação pela referência histórica e pela remediação/Identificação do (#1304)relatório de auditoria (#1313),
  como uma referência histórica de 2 de dezembro, sem reescrever as contagens originais nem os resultados dos exemplos. (#Ligação para o #1317).
- relatório de remediação
  relativo às
  alterações subsequentes, à cobertura de verificação atual e aos bloqueios ainda existentes. Este documento complementar foi integrado no
  PR

### Clarificação das responsabilidades do anfitrião, do cliente, do servidor e do modelo no README raiz

- e no guia de estudo. As versões do SDK, por si só, não comprovam a conformidade. [Registo da captura inicial paginada dos alertas do Dependabot de 3 de dezembro](./AUDIT_REPORT.md) como histórica: os registos devolvidos, um dos quais já corrigido,
  não representam o estado atual dos
- alertas. As correções em aberto não equivalem a encerramentos efetivos; a análise de segredos inacessível [e as definições de segurança continuam por verificar.](./REMEDIATION_REPORT.md) 2 de dezembro de 2026
  Auditoria da validação e clarificações do protocolo
  Adição de um
  [relatório de auditoria #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- datado, com uma referência baseada em fontes oficiais, um inventário de exemplos, resultados de comandos observados, lacunas de cobertura e
  trabalho de acompanhamento prioritário. Trata-se de uma auditoria parcial, não de uma certificação de segurança
- nem de uma afirmação de que todos os exemplos funcionam. (185
  Correção do) exemplo MRTR, dos campos obrigatórios de resultado e de cache,
  das remoções de transporte, dos requisitos de descoberta e das
  verificações do emissor da resposta de autorização. Clarificação da proteção da integridade e da associação ao chamador para o estado devolvido.

## Distinção entre os exemplos do SDK legado, intencionalmente mantidos, e a disponibilidade do SDK atual

### e correção dos rótulos Tasks e SSE no guia de estudo.

- Adição de um [relatório de auditoria](./AUDIT_REPORT.md) datado, com uma
  referência baseada em fontes oficiais, inventário de exemplos, resultados de comandos observados, lacunas de cobertura e
  trabalho de acompanhamento prioritário. Trata-se de uma auditoria parcial, não de uma certificação de segurança
  nem de uma afirmação de que todos os exemplos funcionam.
- Correção do `2026-07-28` exemplo MRTR, dos campos obrigatórios de resultado e de cache,
  das remoções de transporte, dos requisitos de descoberta e das verificações do emissor da resposta de autorização. Clarificação da proteção da integridade e da associação ao chamador para o estado devolvido.
  Distinção entre os exemplos do SDK legado, intencionalmente mantidos, e a disponibilidade do SDK atual
- e correção dos rótulos Tasks e SSE no guia de estudo.
  As traduções geradas e as imagens traduzidas não foram editadas.
- Foram preparadas correções independentes, ao nível dos módulos, para dependências e calculadoras; o respetivo
  estado de verificação e de integração está registado no relatório de auditoria e, no caso da
  migração posterior, no [relatório de remediação](./REMEDIATION_REPORT.md).
- Também integradas a 2 de dezembro: o cliente Python passou a seguir a paginação do catálogo de ferramentas
  corrigida ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  foram corrigidas ligações quebradas a recursos de segurança avançada
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), os exemplos Python
  foram alinhados com as versões suportadas do SDK MCP
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272))e
  foram integradas atualizações de dependências de rotina (#1257 a #1269 e #1273 a
  #1276).
- As alterações à fonte inglesa precisam de tradução automática novamente. As traduções
  geradas e as imagens traduzidas não foram editadas.

## 9 de setembro de 2026

### Alinhamento final com a especificação MCP de 2026-07-28

A fonte do currículo em inglês foi atualizada, passando das orientações para a versão candidata e de `2025-11-25`
base para as orientações da especificação MCP `2026-07-28` final.

- **Atualizadas**: as referências às versões atuais, as ligações à especificação, as orientações para
  pedidos `server/discover`sem estado, os cabeçalhos Streamable HTTP e o ciclo de vida da extensão Tasks em
  38 ficheiros de documentação em inglês.
- **Corrigido**: Elicitation passa agora a usar `elicitation/create`, Sampling passa a usar
  `sampling/createMessage`e `InputRequiredResult.resultType` passa a usar
  `"input_required"`.
- **Substituída**: a lição imprecisa sobre o estado da conversação Root Context por uma lição sobre Roots, fiel ao
  protocolo, que aborda sugestões informativas do sistema de ficheiros, o
  fluxo atual de várias rondas, os limites de segurança e as opções de migração.
- **Esclarecido**: Roots, Sampling, Logging e Dynamic Client Registration estão
  obsoletos na `2026-07-28`, com as substituições recomendadas e a primeira data de
  remoção documentadas.
- **Identificadas**: as amostras que ainda dependem de MCP `2025-11-25`, HTTP+SSE,
  handshakes de inicialização ou sessões de protocolo foram mantidas como exemplos
  de compatibilidade legados, em vez de serem apresentadas como implementações atuais.
- **Orientações de segurança**: Os guias de segurança autónomos foram atualizados para usar
  autorização por pedido e identificadores explícitos do estado da aplicação, em vez de
  IDs de sessão do protocolo, que foram removidos. Os documentos de metadados do ID de cliente são agora a
  forma de registo preferida, estando a DCR documentada apenas para compatibilidade.
- **Materiais de apoio**: O guia de estudo, a lista de verificação para colaboradores,
  o estudo de caso da Publora e o estudo de caso da APIM foram atualizados. O tutorial da APIM recomenda agora o
  endpoint Streamable HTTP atual, `/mcp` em vez do endpoint obsoleto `/sse`.
- **Ligações canónicas**: Os URLs retirados de uso e provisórios da especificação foram substituídos na
  fonte Markdown em inglês por ligações com versão, `2026-07-28` preservando as ligações explícitas
  a versões legadas quando uma amostra continua associada a ferramentas mais antigas.
- **Nomes de ficheiro estáveis**: O guia da especificação final e dois guias de segurança foram renomeados para remover os sufixos de versão candidata e de ano; em seguida, foram atualizadas todas as
  hiperligações em inglês para apontarem para os respetivos caminhos estáveis.
  Amostra de autorização nova
- **Adicionada uma amostra testada de**: servidor de recursos MCP em TypeScript
  [que compara os documentos de metadados do ID de cliente preferidos com a alternativa obsoleta de registo dinâmico de clientes. A amostra inclui descoberta RFC 9728, validação de JWKS, âmbitos por ferramenta, doze testes e um tutorial de configuração do Auth0. `2026-07-28` Âmbitos de tradução](./02-Security/samples/cimd-dcr-auth/README.md)
  Foram editados apenas ficheiros de origem em inglês; as traduções
  geradas e as imagens traduzidas permanecem inalteradas, uma vez que são traduzidas automaticamente.
  29 de julho de 2026
- **Novo complemento do Módulo 08: sidecars de fiabilidade e novas tentativas seguras**: Adicionada uma lição complementar independente de fornecedor para ferramentas MCP que produzem efeitos no mundo real, alinhada com a
  especificação

## final.

### Novo

A
lição complementar sobre sidecars de fiabilidade `2026-07-28` usa uma história de um pedido de suporte, dois diagramas Mermaid e um

- **fluxo de decisão para novas tentativas para explicar chaves de operação estáveis, admissão atómica de duplicados,**: reconciliação, evidências e os limites da extensão Tasks. [Novo][reliability-sidecar]
  Um exercício de injeção de falhas com Python e SQLite da biblioteca padrão
  usa bases de dados separadas para operações e pedidos de suporte para demonstrar a perda de uma resposta
  após a confirmação de um efeito externo. Seis testes determinísticos abrangem duplicação ingénua, recuperação após reinício com proteção, conflitos de payload, resultados em cache,
- **reivindicações ativas e admissão concorrente de duplicados.**: Atualizado
  O Módulo 08 inclui agora uma ligação à lição complementar, identifica o
  modelo final de pedidos
  sem estado, distingue a observabilidade do OpenTelemetry da funcionalidade obsoleta de registo do MCP e limita o seu exemplo genérico de novas tentativas a operações só de leitura.
  Opcional
- **A lição associa os seus conceitos portáveis a uma implementação comunitária identificada por etiqueta, sem tornar o serviço alojado ou uma chamada de rede parte**: do exercício.
  2 de julho de 2026 `2026-07-28` Nova lição: a versão candidata de lançamento da especificação MCP de 2026-07-28
  Adicionada cobertura da próxima
  versão candidata de lançamento da especificação MCP
- **anunciada a 21 de maio de 2026; lançamento final previsto para 28 de julho de 2026**: , resumida a partir da
  publicação oficial do anúncio no blogue
  . A referência de base do currículo continua a ser a

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## especificação MCP 2025-11-25

### até ao lançamento da nova versão; por isso, este conteúdo é apresentado como orientação prospetiva, e não como uma revisão das lições existentes.

Novo `2026-07-28` 01-CoreConcepts (mcp-2026-07-28.md)— uma lição completa que aborda o núcleo do protocolo sem estado [remoção do](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)handshake e **, os novos** cabeçalhos de encaminhamento,

- **metadados de cache, W3C Trace Context em**: [, o enquadramento formal de Extensions/MCP Apps e a nova extensão Tasks](./01-CoreConcepts/mcp-2026-07-28.md) , seis SEPs para reforçar a segurança da autorização, a obsolescência de Roots (Sampling `initialize` Logging e a adoção integral de JSON Schema 2020-12 para os esquemas das ferramentas. `Mcp-Session-Id`)Atualizados `Mcp-Method`/`Mcp-Name` com destaques prospetivos que apontam para a nova lição: `ttlMs`/`cacheScope` 01-CoreConcepts `_meta`README.md (: nota sobre a versão do protocolo, secções Sampling)Roots/Logging/Tasks e «O que vem a seguir»
- **02-Security** README.md
  - [: destaque sobre o reforço da segurança da autorização/03-GettingStarted](./01-CoreConcepts/README.md)06-http-streaming/README.md/: destaque sobre o transporte sem estado/03-GettingStarted
  - [14-sampling/README.md](./02-Security/README.md): destaque sobre a obsolescência de Sampling
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./03-GettingStarted/06-http-streaming/README.md): destaque sobre a obsolescência de Logging e a extensão Tasks
  - [05-AdvancedTopics/mcp-transport/README.md](./03-GettingStarted/14-sampling/README.md): destaque sobre o encaminhamento de sessões
  - [sem estado/README.md/: nota «Perspetivas futuras» na secção da especificação e uma nova](./05-AdvancedTopics/mcp-protocol-features/README.md)entrada na tabela dos módulos do currículo
  - [.md/: ponto prospetivo na visão geral dos conceitos fundamentais e nota adicional datada/03-GettingStarted](./05-AdvancedTopics/mcp-transport/README.md)11-simple-auth/README.md
  - [: destaque sobre o](./README.md)mapa de transporte antes do modelo de pedidos sem estado `1.1` 05-AdvancedTopics
  - [study_guideREADME.md](./study_guide.md): destaque na visão geral do módulo sobre Root Contexts
  - [obsolescência de Sampling e a extensão Tasks/05-AdvancedTopics/mcp-security](./03-GettingStarted/11-simple-auth/README.md)README.md `mcp-session-id` : destaque sobre o reforço da segurança da autorização
  - [24 de junho de 2026/Nova lição: utilizar MCP na aplicação Copilot](./05-AdvancedTopics/README.md)Secção de ferramentas/Adicionada a secção de ferramentas.
  - [MCP na aplicação Copilot/16 de junho de 2026/Alinhamento com a especificação MCP e validação das amostras](./05-AdvancedTopics/mcp-security/README.md)O currículo foi validado face à

## especificação MCP 2025-11-25

### atual e aos SDKs oficiais mais recentes; em seguida, foram corrigidas as referências desatualizadas que restavam à especificação e confirmou-se que as amostras fundamentais continuam a compilar e a ser executadas.

- [Correções das versões da especificação](./12-tooling/README.md) O conteúdo em inglês foi atualizado nos pontos em que ainda indicava uma revisão mais antiga da especificação como
- [versão](./12-tooling/01-copilot-app/README.md)

## mais recente

### em vigor, e as ligações foram redirecionadas para os caminhos canónicos da

especificação: **05-AdvancedTopics** mcp-security

#### README.md (2025-06-18 / 2025-03-26 → 2025-11-25)

O destaque «Norma atual», a introdução, o título dos princípios fundamentais de segurança, o título dos requisitos obrigatórios, a secção Microsoft Entra ID, as ligações de Referências e recursos e o aviso de segurança final foram atualizados *8 referências/para 2025-11-25* 05-AdvancedTopics `modelcontextprotocol.io` mcp-transport
- **README.md/A ligação da secção Recursos adicionais para a especificação e o destaque «Norma atual» foram atualizados para 2025-11-25/05-AdvancedTopics**: mcp-realtimesearch (README.md) A ligação desatualizada
- **security-and-trust foi substituída pela página atual de boas práticas de segurança 2025-11-25/03-GettingStarted/14-sampling**: README.md
- **A ligação para a documentação oficial de Sampling foi atualizada para 2025-11-25/03-GettingStarted/05-stdio-server**: README.md `2025-03-26` A referência no presente à «especificação MCP atual» e a ligação para a especificação na secção Recursos adicionais foram atualizadas para 2025-11-25
- **as notas históricas sobre a obsolescência de SSE foram mantidas para garantir a exatidão/Validação das amostras com os SDKs atuais/TypeScript**: 03-GettingStarted
- **01-first-server/solution/typescript**: resolvido (passou sem erros de tipos — as)

#### APIs existentes continuam válidas

- **Python (03-GettingStarted/01-first-server/solution/python)**: `npm install` Validado num ambiente isolado `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` com `McpServer`/`StdioServerTransport` passou e
- **devolveu corretamente o (e as/ferramentas/Confirmou-se que todos os intervalos de/versões das amostras)**: são resolvidos sem problemas para a versão atual `.venv` sem alterações incompatíveis da API `mcp[cli]` (1.27.2); `py_compile` Alinhamento das versões fixadas das dependências `FastMCP.list_tools()` resolução das lacunas entre versões `add` As versões fixadas dos SDKs desatualizadas foram atualizadas para que todas as amostras acompanhem a versão atual do MCP, de acordo com a convenção de todo o repositório: `subtract` 03-GettingStarted
- 05-stdio-server `@modelcontextprotocol/sdk` solution (`>=1.26.0` / `^1.26.0` / `^1.27.0`) typescript `1.29.0` package.json

#### Atualizado (de)

e a descrição desatualizada do pacote foi alterada para
- **10-StreamliningAIWorkflows.../lab3/code/pyproject.toml/e**: lab4 `@modelcontextprotocol/sdk` code `^1.8.0` → `>=1.26.0` pyproject.toml `"updated for MCP 2025-06-18"` A versão fixada exata foi atualizada `"aligned with MCP Specification 2025-11-25"`
- **; os dois ficheiros foram novamente/gerados/para que os ficheiros de bloqueio sejam resolvidos para a versão atual/weather_mcp/e permaneçam sincronizados com os manifestos** Análise das lacunas do currículo — cobertura das funcionalidades da especificação mais recente **Verificou-se que o currículo já abrange todas as primitivas introduzidas ou/expandidas no MCP 2025-11-25, pelo que não subsistem lacunas de conteúdo:/github_mcp_server/Sampling**: A lição 03-GettingStarted `mcp==1.23.0` → `mcp>=1.26.0`14-sampling e 05-AdvancedTopics `uv.lock` mcp-sampling (`uv lock`) Elicitation `mcp 1.27.2` incluindo o modo URL

#### Documentado em 01-CoreConcepts e 05-AdvancedTopics

mcp-protocol-features/Roots
- **Documentado em 00-Introduction, 01-CoreConcepts e 05-AdvancedTopics**: mcp-root-contexts/Tasks/operações experimentais e de longa duração
- **Documentado em 01-CoreConcepts e 05-AdvancedTopics (mcp-protocol-features)**: Anotações de ferramentas/: documentadas em 01-CoreConcepts e 05-AdvancedTopics
- **mcp-protocol-features**: Reforço da segurança e correção de vulnerabilidades nas dependências/Foi realizada uma análise completa de segurança de todos os manifestos de dependências e do código-fonte das amostras; em seguida, foram corrigidos todos os avisos do npm reportados e uma falha ao nível do código. Após as correções, os
- **relatórios indicam (0 vulnerabilidades)**: em todos os diretórios auditados./Vulnerabilidades nas dependências npm
- **transitivas** (`readOnlyHint` / `destructiveHint`)— corrigidas/Foram auditados os 15 ficheiros

### incluídos no repositório. As vulnerabilidades limitavam-se a dependências transitivas introduzidas pela ferramenta de desenvolvimento MCP Inspector, pelo cliente OpenAI e pelo SDK MCP; estão todas resolvidas, sem comprometer o funcionamento das amostras:

Preparadas correções independentes, ao nível dos módulos, para dependências e calculadoras; o respetivo `npm audit` estado de verificação e de integração está registado no relatório de auditoria e, no caso da **migração posterior, no** relatório de remediação

#### Também integradas a 2 de dezembro: o cliente Python passou a seguir a paginação do catálogo de ferramentas (corrigida) foram corrigidas ligações quebradas a recursos de segurança avançada

, os exemplos Python `package-lock.json` foram alinhados com as versões suportadas do SDK MCP
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** e **lab3/code/weather_mcp/inspector**: Atualizada `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), o que eliminou as `ajv`, `brace-expansion`, `diff`, `path-to-regexp` e `ws` avisos. Adicionada uma entrada npm `overrides` a entrada que força a versão corrigida `shell-quote@1.8.4` para eliminar o aviso crítico restante transportado por `concurrently`; ambos os ficheiros de bloqueio foram regenerados (agora existem 0 vulnerabilidades)
- **03-GettingStarted/samples/typescript**: `npm audit fix` atualizou a dependência transitiva `qs` (moderada) para uma versão corrigida
- **03-GettingStarted/samples/javascript**: `npm audit fix` atualizou a dependência transitiva `hono` (moderada) para uma versão corrigida
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` atualizou a dependência transitiva `form-data` (alta) para uma versão corrigida
- **03-GettingStarted/11-simple-auth/solution/typescript**: Foi gerado o `package-lock.json` em falta, para que o projeto seja reproduzível e auditável (0 vulnerabilidades)

#### Correção de segurança ao nível do código (OWASP A03: Injeção)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Removido `shell=True` do `open_in_vscode` tool. O anterior `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` permitia que metacaracteres da shell num caminho de pasta fossem interpretados por `cmd.exe` (vetor de injeção de comandos). Agora inicia diretamente o `Code.exe` resolvido, passando a pasta como argumento — sem shell —, o que é funcionalmente equivalente e seguro

#### Auditoria das dependências de Python

- Auditados todos os conjuntos de requisitos de Python com `pip-audit`. `05-AdvancedTopics` e `03-GettingStarted/samples/python` reportou **nenhuma vulnerabilidade conhecida** (os respetivos `mcp` / `httpx` / `pydantic` / `python-dotenv` intervalos resolvem para versões corrigidas atuais)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` assinalou a dependência transitiva **`werkzeug` 3.1.1** com três avisos de DoS relacionados com nomes de dispositivos do Windows `safe_join` — `CVE-2025-66221`, `CVE-2026-21860`, todos corrigidos na versão 3.1.6 `CVE-2026-27199` (()). Adicionada uma restrição de segurança explícita `werkzeug>=3.1.6` para garantir que é resolvida a versão corrigida; verificou-se que a restrição é resolvida corretamente com a `chainlit` / `mcp` / `semantic-kernel` pilha

### Rebranding do nome do produto

Todo o conteúdo curricular foi atualizado para refletir o rebranding dos produtos da Microsoft:

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Ligação atualizada para a comunidade no Discord
- **AGENTS.md**: Referência atualizada ao servidor do Discord
- **README.md**: Referências atualizadas ao ecossistema tecnológico
- **study_guide.md**: Referências atualizadas aos estudos de caso
- **05-AdvancedTopics/README.md**: Título e descrição do Módulo 5.13 atualizados
- **05-AdvancedTopics/mcp-integration/README.md**: Cabeçalho da secção e descrição atualizados
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Título completo do módulo e conteúdo atualizados
- **05-AdvancedTopics/mcp-security-entra/README.md**: Ligação de referência cruzada atualizada
- **07-LessonsfromEarlyAdoption/README.md**: Referências atualizadas aos estudos de caso
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: Cabeçalho, emblemas e capacidades da Secção 9 atualizados
- **08-BestPractices/README.md**: Ligação atualizada para a comunidade no Discord
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Referência ao canal do Discord atualizada
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Referência à implementação do modelo atualizada
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Tabela de serviços de IA atualizada
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Referências aos recursos atualizadas

#### AI Toolkit / AITK → Extensão Microsoft Foundry Toolkit para VS Code
- **README.md**: Referências principais do currículo atualizadas
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Título do módulo, descrição geral e todos os cabeçalhos do módulo atualizados
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Título, objetivos de aprendizagem, instruções de configuração e recursos atualizados
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Título, objetivos de aprendizagem, tabela de anfitriões MCP e referências cruzadas atualizados
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Título, emblemas, pré-requisitos e recursos atualizados
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Referências ao Agent Builder e ligação para comentários atualizadas
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Pré-requisitos e referências à extensão atualizados

---

## 11 de abril de 2026

### Nova lição, correções da documentação e atualizações de dependências

#### Novo conteúdo curricular adicionado

**Módulo 05 - Tópicos avançados**
- **Lição 5.17: Raciocínio adversarial multiagente com MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Novo guia abrangente sobre o padrão de debate adversarial para sistemas multiagente
  - Diagrama de arquitetura Mermaid: dois agentes → servidor MCP partilhado → transcrição do debate → juiz → veredito
  - Servidor de ferramentas MCP partilhado (`web_search` + `run_python`) implementado em Python e TypeScript
  - Instruções de sistema opostas (A FAVOR / CONTRA / Juiz) com requisitos explícitos de utilização de ferramentas
  - Orquestrador de debate em Python, TypeScript e C# que gere rondas e encaminha argumentos
  - Ligação MCP `ClientSession` do orquestrador a chamadas reais de ferramentas
  - Tabela de casos de utilização (deteção de alucinações, modelação de ameaças, revisão de conceção de APIs, verificação factual, seleção de tecnologias)
  - Considerações de segurança: execução em ambiente isolado, validação de chamadas a ferramentas, limitação de taxa, registo de auditoria
  - Exercício estruturado com três cenários práticos (revisão de código, decisão de arquitetura, moderação de conteúdo)

#### Correções da documentação

**Módulo 03 - Introdução**
- **05-stdio-server/README.md**: Corrigido o exemplo incompleto do servidor stdio em TypeScript — adicionada a instanciação de transporte em falta (`new StdioServerTransport()`) e `server.connect(transport)` a chamada, para corresponder aos exemplos em Python e .NET na mesma secção
- **14-sampling/README.md**: Erro tipográfico corrigido — corrigido `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Atualizações do currículo

**README.md principal**
- Adicionada a entrada 5.17 (Raciocínio adversarial multiagente com MCP) à tabela do currículo, com uma ligação direta à nova lição

**05-AdvancedTopics/README.md**
- Adicionada a linha da Lição 5.17 à tabela de lições

**study_guide.md**
- Adicionado o tema Raciocínio adversarial multiagente ao mapa mental e à descrição em prosa dos Tópicos avançados

#### Correções de código e segurança

**Módulo 05 - Agentes adversariais (`mcp-adversarial-agents`)**
- **Correção de segurança — injeção de comandos**: Substituída a `execSync` interpolação da shell por `execFile` + `promisify` na ferramenta TypeScript `run_python` , eliminando a superfície de injeção de comandos (O código controlado pelo LLM é agora passado como um elemento argv literal, sem intervenção da shell)
- **Ligação do ciclo de ferramentas MCP**: Orquestrador de debate Python atualizado para utilizar o `AsyncAnthropic` cliente (substituindo a sincronização bloqueante `Anthropic`), passando um `ClientSession` ativo diretamente a cada turno do agente, obtendo definições de ferramentas através de `session.list_tools()` em cada turno e encaminhando blocos `tool_use` através de `session.call_tool()` num ciclo até o modelo emitir uma resposta de texto final

#### Atualizações de dependências

- Atualizada a versão de `hono` para 4.12.12 em vários pacotes (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Atualizada a versão de `@hono/node-server` de 1.19.11 para 1.19.13 nos pacotes TypeScript
- Atualizada a versão de `cryptography` de 46.0.5 para 46.0.7 nos pacotes Python (laboratórios 3 e 4 de 10-StreamliningAIWorkflows)
- Atualizada a versão de `lodash` de 4.17.23 para 4.18.1 no inspector de 10-StreamliningAIWorkflows

#### Traduções

- Sincronizadas as traduções para mais de 48 idiomas com as alterações mais recentes da origem (atualização i18n)

---

## 5 de fevereiro de 2026

### Validação de todo o repositório e melhorias de navegação

#### Novo conteúdo curricular adicionado

**Módulo 03 - Introdução**
- **12-mcp-hosts/README.md**: Novo guia abrangente para configurar anfitriões MCP
  - Exemplos de configuração para Claude Desktop, VS Code, Cursor, Cline e Windsurf
  - Modelos de configuração JSON para todos os principais anfitriões
  - Tabela de comparação dos tipos de transporte (stdio, SSE/HTTP, WebSocket)
  - Resolução de problemas comuns de ligação
  - Melhores práticas de segurança para a configuração de anfitriões

- **13-mcp-inspector/README.md**: Novo guia de depuração do MCP Inspector
  - Métodos de instalação (npx, npm global, a partir do código-fonte)
  - Ligação a servidores através de stdio e HTTP/SSE
  - Testar fluxos de trabalho de ferramentas, recursos e prompts
  - Integração do VS Code com o MCP Inspector
  - Cenários comuns de depuração e respetivas soluções

**Módulo 04 - Implementação prática**
- **pagination/README.md**: Novo guia de implementação da paginação
  - Padrões de paginação baseados em cursores em Python, TypeScript e Java
  - Gestão da paginação no cliente
  - Estratégias de conceção de cursores (opacos vs. estruturados)
  - Recomendações para otimização do desempenho

**Módulo 05 - Tópicos avançados**
- **mcp-protocol-features/README.md**: Nova análise aprofundada das funcionalidades do protocolo
  - Implementação de notificações de progresso
  - Padrões de cancelamento de pedidos
  - Modelos de recursos com padrões URI
  - Gestão do ciclo de vida do servidor
  - Controlo do nível de registo
  - Padrões de tratamento de erros com códigos JSON-RPC

#### Correções de navegação (Mais de 24 ficheiros atualizados)

**READMEs dos módulos principais**
 Agora incluem ligações tanto para a primeira lição como para o módulo seguinte

**Ficheiros secundários de 02-Security**
- Todos os 5 documentos suplementares de segurança têm agora navegação «O que se segue»:

**Ficheiros de 09-CaseStudy**
- Todos os ficheiros de estudos de caso têm agora navegação sequencial:

**Laboratórios de 10-StreamliningAI**
Adicionada uma secção «O que se segue» à descrição geral do Módulo 10 e ao Módulo 11

#### Correções de código e conteúdo

**Atualizações do SDK e das dependências**
Corrigida a versão vazia de openai para `^4.95.0`
SDK atualizado de `^1.8.0` para `>=1.26.0`
Versões fixas de mcp atualizadas para `>=1.26.0`

**Correções de código**
Modelo inválido corrigido `gpt-4o-mini` para `gpt-4.1-mini`

**Correções de conteúdo**
Ligação quebrada corrigida `READMEmd` → `README.md`, cabeçalho do currículo corrigido `Module 1-3` → `Module 0-3`, caminho com distinção entre maiúsculas e minúsculas corrigido
Removido conteúdo duplicado e corrompido do Estudo de Caso 5

**Melhorias nas orientações para principiantes**
Adicionadas uma introdução adequada, objetivos de aprendizagem e pré-requisitos para principiantes

#### Atualizações do currículo

**README.md principal**
- Adicionadas as entradas 3.12 (Anfitriões MCP), 3.13 (MCP Inspector), 4.1 (Paginação), 5.16 (Funcionalidades do protocolo) à tabela do currículo

**READMEs dos módulos**
Adicionadas as lições 12 e 13 à lista de lições
Adicionada a secção Guias práticos com uma ligação para a paginação
Adicionadas as lições 5.15 (Transporte personalizado) e 5.16 (Funcionalidades do protocolo)

**study_guide.md**
- Mapa mental atualizado com todos os novos temas: configuração de anfitriões MCP, MCP Inspector, estratégias de paginação e análise aprofundada das funcionalidades do protocolo

## 28 de janeiro de 2026

### Revisão de conformidade com a especificação MCP 2025-11-25

#### Melhorias dos conceitos fundamentais (01-CoreConcepts/)
- **Novo primitivo de cliente - Roots**: Adicionada documentação abrangente sobre o primitivo de cliente Roots, que permite aos servidores compreender os limites do sistema de ficheiros e as permissões de acesso
- **Anotações de ferramentas**: Adicionada documentação sobre anotações do comportamento das ferramentas (`readOnlyHint`, `destructiveHint`) para melhorar as decisões de execução das ferramentas
- **Chamadas a ferramentas em Sampling**: Documentação de Sampling atualizada para incluir `tools` e `toolChoice` parâmetros para invocação de ferramentas orientada pelo modelo durante pedidos de sampling
- **Elicitação em modo URL**: Adicionada documentação sobre elicitação baseada em URL para interações Web externas iniciadas pelo servidor
- **Tarefas (Experimental)**: Adicionada uma nova secção que documenta a funcionalidade experimental Tasks para wrappers de execução durável e obtenção diferida de resultados
- **Suporte para ícones**: Referido que as ferramentas, os recursos, os modelos de recursos e os prompts podem agora incluir ícones como metadados adicionais

#### Atualizações da documentação
- **README.md**: Adicionada uma referência à versão 2025-11-25 da especificação MCP e uma explicação sobre o versionamento baseado em datas
- **study_guide.md**: Atualizado o mapa curricular para incluir Tasks e Anotações de Ferramentas na secção Conceitos Fundamentais; atualizada a data do documento

#### Verificação da conformidade com a especificação
- **Versão do protocolo**: Verificadas todas as referências à documentação da especificação MCP 2025-11-25 atual
- **Alinhamento da arquitetura**: Confirmada a arquitetura de duas camadas (Camada de Dados + Camada de Transporte) precisão da documentação
- **Documentação das primitivas**: Primitivas do servidor validadas (Recursos, Prompts, Ferramentas) e primitivas do cliente (Amostragem, Solicitação de informação, Registo, Raízes)
- **Mecanismos de transporte**: Verificada a precisão da documentação dos transportes STDIO e HTTP com Streaming
- **Orientações de segurança**: Confirmado o alinhamento com a documentação atual das Melhores Práticas de Segurança MCP

#### Principais funcionalidades do MCP 2025-11-25 documentadas
- **Descoberta do OpenID Connect**: Descoberta do servidor de autenticação através de OIDC
- **Documentos de metadados do ID de cliente OAuth**: Mecanismo recomendado para o registo de clientes
- **JSON Schema 2020-12**: Dialeto predefinido para definições de esquemas MCP
- **Sistema de níveis dos SDK**: Formalizados os requisitos de suporte e manutenção de funcionalidades dos SDK
- **Estrutura de governação**: Formalizados os grupos de trabalho e os grupos de interesse na governação MCP

### Grande atualização da documentação de segurança (02-Security/)

#### Workshop da Cimeira de Segurança MCP (Sherpa) Integração
- **Novo recurso de formação prática**: Adicionada uma integração abrangente com o [Workshop da Cimeira de Segurança MCP (Sherpa)](https://azure-samples.github.io/sherpa/) em toda a documentação de segurança
- **Cobertura do percurso da expedição**: Documentada a progressão completa de acampamento em acampamento, do Acampamento Base ao Cume
- **Alinhamento com OWASP**: Todas as orientações de segurança estão agora associadas aos riscos do OWASP MCP Azure Security Guide

#### Integração do OWASP MCP Top 10
- **Nova secção**: Adicionada à README principal de Segurança uma tabela dos 10 principais riscos de segurança do OWASP MCP, com medidas de mitigação do Azure
- **Documentação baseada em riscos**: Atualizado mcp-security-controls-2025.md com referências aos riscos OWASP MCP para cada domínio de segurança
- **Arquitetura de referência**: Ligação à arquitetura de referência e aos padrões de implementação do OWASP MCP Azure Security Guide

#### Ficheiros de segurança atualizados
- **README.md**: Adicionadas uma visão geral do Workshop Sherpa, uma tabela do percurso da expedição, um resumo dos 10 principais riscos OWASP MCP e uma secção de formação prática
- **mcp-security-controls-2025.md**: Cabeçalho atualizado para fevereiro de 2026 e referências a riscos OWASP adicionadas (MCP01-MCP08), corrigida a inconsistência na versão da especificação
- **mcp-security-best-practices-2025.md**: Adicionada uma secção de recursos Sherpa e OWASP; data atualizada
- **mcp-best-practices.md**: Adicionada uma secção de formação prática com ligações Sherpa e OWASP
- **azure-content-safety-implementation.md**: Adicionada uma referência ao OWASP MCP06, alinhamento com o Sherpa Camp 3 e uma secção de recursos adicionais

#### Novas ligações para recursos adicionadas
- [Workshop da Cimeira de Segurança MCP (Sherpa)](https://azure-samples.github.io/sherpa/)
- [OWASP MCP Azure Security Guide](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Páginas individuais dos riscos OWASP MCP (MCP01-MCP10)

### Alinhamento de todo o currículo com a especificação MCP 2025-11-25

#### Módulo 03 - Introdução
- **Documentação dos SDK**: Adicionado o SDK Go à lista oficial de SDK; todas as referências aos SDK foram atualizadas para corresponder à especificação MCP 2025-11-25
- **Esclarecimento sobre transportes**: Atualizadas as descrições dos transportes STDIO e HTTP com Streaming, incluindo referências explícitas à especificação

#### Módulo 04 - Implementação prática
- **Atualizações dos SDK**: Adicionado o SDK Go; lista de SDK atualizada com a referência à versão da especificação
- **Especificação de autorização**: Ligação à especificação de autorização MCP atualizada para a versão 2025-11-25

#### Módulo 05 - Tópicos avançados
- **Novas funcionalidades**: Adicionada uma nota sobre as novas funcionalidades da especificação MCP 2025-11-25 (Tasks, Anotações de Ferramentas, Solicitação de informação no modo URL, Raízes)
- **Recursos de segurança**: Adicionadas ligações ao OWASP MCP Top 10 e ao workshop Sherpa nas referências adicionais

#### Módulo 06 - Contributos da comunidade
- **Lista de SDK**: Adicionados os SDK Swift e Rust; ligação à especificação atualizada para 2025-11-25
- **Referência à especificação**: Ligação à especificação MCP atualizada para o URL direto da especificação

#### Módulo 07 - Lições da adoção inicial
- **Atualizações de recursos**: Adicionadas uma ligação à especificação MCP 2025-11-25 e o OWASP MCP Top 10 aos recursos adicionais

#### Módulo 08 - Melhores práticas
- **Versão da especificação**: Referência à especificação MCP atualizada para 2025-11-25
- **Recursos de segurança**: Adicionados o OWASP MCP Top 10 e o workshop Sherpa às referências adicionais

#### Módulo 10 - Simplificação dos fluxos de trabalho de IA
- **Atualização do distintivo**: O distintivo da versão MCP foi alterado da versão do SDK (1.9.3) para a versão da especificação (2025-11-25)
- **Ligações para recursos**: Ligação à especificação MCP atualizada; OWASP MCP Top 10 adicionado

#### Módulo 11 - Laboratórios práticos de servidor MCP
- **Referência à especificação**: Ligação à especificação MCP atualizada para a versão 2025-11-25
- **Recursos de segurança**: OWASP MCP Top 10 adicionado aos recursos oficiais

## 18 de dezembro de 2025

### Atualização da documentação de segurança - Especificação MCP 2025-11-25

#### Melhores práticas de segurança MCP (02-Security/mcp-best-practices.md) - Atualização da versão da especificação
- **Atualização da versão do protocolo**: Atualizada para fazer referência à versão mais recente da especificação MCP 2025-11-25 (lançada em 25 de novembro de 2025)
  - Atualizadas todas as referências à versão da especificação, de 2025-06-18 para 2025-11-25
  - Atualizadas as datas de referência dos documentos, de 18 de agosto de 2025 para 18 de dezembro de 2025
  - Verificado que todos os URL da especificação apontam para a documentação atual
- **Validação do conteúdo**: Validação abrangente das melhores práticas de segurança com base nas normas mais recentes
  - **Soluções de segurança da Microsoft**: Verificados os termos e as ligações atuais relativos ao Prompt Shields (anteriormente «Deteção de riscos de jailbreak»), Azure Content Safety, Microsoft Entra ID e Azure Key Vault
  - **Segurança do OAuth 2.1**: Confirmado o alinhamento com as mais recentes melhores práticas de segurança OAuth
  - **Normas OWASP**: Validado que as referências ao OWASP Top 10 for LLMs continuam atuais
  - **Serviços do Azure**: Verificadas todas as ligações para a documentação e as melhores práticas do Microsoft Azure
- **Alinhamento com as normas**: Confirmado que todas as normas de segurança referenciadas estão atualizadas
  - NIST AI Risk Management Framework
  - ISO 27001:2022
  - Melhores práticas de segurança do OAuth 2.1
  - Normas de segurança e conformidade do Azure
- **Recursos de implementação**: Validadas todas as ligações e os recursos dos guias de implementação
  - Padrões de autenticação do Azure API Management
  - Guias de integração do Microsoft Entra ID
  - Gestão de segredos do Azure Key Vault
  - Pipelines DevSecOps e soluções de monitorização

### Garantia de qualidade da documentação
- **Conformidade com a especificação**: Garantido que todos os requisitos obrigatórios de segurança MCP (DEVEM/NÃO DEVEM) estão alinhados com a especificação mais recente
- **Atualidade dos recursos**: Verificadas todas as ligações externas para a documentação Microsoft, as normas de segurança e os guias de implementação
- **Cobertura das melhores práticas**: Confirmada a cobertura abrangente da autenticação, autorização, ameaças específicas de IA, segurança da cadeia de fornecimento e padrões empresariais

## 6 de outubro de 2025

### Expansão da secção de introdução – Utilização avançada de servidores e autenticação simples

#### Utilização avançada de servidores (03-GettingStarted/10-advanced)
- **Novo capítulo adicionado**: Introduzido um guia abrangente sobre a utilização avançada de servidores MCP, que abrange arquiteturas de servidor regulares e de baixo nível.
  - **Servidor regular vs. servidor de baixo nível**: Comparação detalhada e exemplos de código em Python e TypeScript para ambas as abordagens.
  - **Conceção baseada em handlers**: Explicação da gestão de ferramentas/recursos/e prompts baseada em handlers para implementações de servidor flexíveis e escaláveis.
  - **Padrões práticos**: Cenários reais em que os padrões de servidor de baixo nível são vantajosos para funcionalidades e arquiteturas avançadas.

#### Autenticação simples (03-GettingStarted/11-simple-auth)
- **Novo capítulo adicionado**: Guia passo a passo para implementar autenticação simples em servidores MCP.
  - **Conceitos de autenticação**: Explicação clara da diferença entre autenticação e autorização, e do tratamento de credenciais.
  - **Implementação de autenticação básica**: Padrões de autenticação baseados em middleware em Python (Starlette) e TypeScript (Express), com exemplos de código.
  - **Progressão para segurança avançada**: Orientações para começar com autenticação simples e avançar para OAuth 2.1 e RBAC, com referências a módulos de segurança avançada.

Estas adições fornecem orientações práticas e detalhadas para criar implementações de servidores MCP mais robustas, seguras e flexíveis, fazendo a ponte entre os conceitos fundamentais e os padrões avançados de produção.

## 29 de setembro de 2025

### Laboratórios de integração de bases de dados para servidores MCP - percurso de aprendizagem prático abrangente

#### 11-MCPServerHandsOnLabs - Novo currículo completo de integração de bases de dados
- **Percurso de aprendizagem completo com 13 laboratórios**: Adicionado um currículo prático abrangente para criar servidores MCP prontos para produção com integração de bases de dados PostgreSQL
  - **Implementação no mundo real**: Caso de utilização de análise de retalho da Zava, que demonstra padrões de nível empresarial
  - **Progressão de aprendizagem estruturada**:
    - **Laboratórios 00-03: Fundamentos** - Introdução, arquitetura principal, segurança e multi-inquilino, configuração do ambiente
    - **Laboratórios 04-06: Construção do servidor MCP** - Conceção e esquema da base de dados, implementação do servidor MCP, desenvolvimento de ferramentas  
    - **Laboratórios 07-09: Funcionalidades avançadas** - Integração da pesquisa semântica, testes e depuração, integração do VS Code
    - **Laboratórios 10-12: Produção e melhores práticas** - Estratégias de implementação, monitorização e observabilidade, melhores práticas e otimização
  - **Tecnologias empresariais**: Framework FastMCP, PostgreSQL com pgvector, embeddings do Azure OpenAI, Azure Container Apps, Application Insights
  - **Funcionalidades avançadas**: Segurança ao nível da linha (RLS), pesquisa semântica, acesso a dados multi-inquilino, embeddings vetoriais, monitorização em tempo real

#### Normalização da terminologia - conversão de módulos em laboratórios
- **Atualização abrangente da documentação**: Atualizados sistematicamente todos os ficheiros README em 11-MCPServerHandsOnLabs para usar a terminologia «Laboratório» em vez de «Módulo»
  - **Cabeçalhos das secções**: «O que este módulo aborda» foi alterado para «O que este laboratório aborda» nos 13 laboratórios
  - **Descrição do conteúdo**: «Este módulo fornece...» foi alterado para «Este laboratório fornece...» em toda a documentação
  - **Objetivos de aprendizagem**: «No final deste módulo...» foi alterado para «No final deste laboratório...» 
  - **Ligações de navegação**: Todas as referências «Módulo XX:» foram convertidas para «Laboratório XX:» nas referências cruzadas e na navegação
  - **Acompanhamento da conclusão**: «Depois de concluir este módulo...» foi alterado para «Depois de concluir este laboratório...»
  - **Referências técnicas preservadas**: Mantidas as referências a módulos Python nos ficheiros de configuração (por exemplo, `"module": "mcp_server.main"`)

#### Melhoria do guia de estudo (study_guide.md)
- **Mapa curricular visual**: Adicionada uma nova secção «11. Laboratórios de integração de bases de dados», com uma visualização abrangente da estrutura dos laboratórios
- **Estrutura do repositório**: Atualizada de dez para onze secções principais, com uma descrição detalhada de 11-MCPServerHandsOnLabs
- **Orientações sobre o percurso de aprendizagem**: Instruções de navegação melhoradas para abranger as secções 00-11
- **Cobertura tecnológica**: Adicionados detalhes sobre a integração do FastMCP, PostgreSQL e serviços do Azure
- **Resultados de aprendizagem**: Realçado o desenvolvimento de servidores prontos para produção, os padrões de integração de bases de dados e a segurança empresarial

#### Melhoria da estrutura da README principal
- **Terminologia baseada em laboratórios**: A README.md principal em 11-MCPServerHandsOnLabs foi atualizada para usar consistentemente a estrutura «Laboratório»
- **Organização do percurso de aprendizagem**: Progressão clara dos conceitos fundamentais à implementação avançada e à implementação em produção
- **Foco no mundo real**: Ênfase na aprendizagem prática e detalhada, com padrões e tecnologias de nível empresarial

### Melhorias na qualidade e consistência da documentação
- **Ênfase na aprendizagem prática**: Reforçada em toda a documentação a abordagem prática baseada em laboratórios
- **Foco em padrões empresariais**: Realçadas as implementações prontas para produção e as considerações de segurança empresarial
- **Integração tecnológica**: Cobertura abrangente dos serviços modernos do Azure e dos padrões de integração de IA
- **Progressão de aprendizagem**: Percurso claro e estruturado dos conceitos básicos à implementação em produção

## 26 de setembro de 2025

### Melhoria dos estudos de caso - Integração com o GitHub MCP Registry

#### Estudos de caso (09-CaseStudy/) - Foco no desenvolvimento do ecossistema
- **README.md**: Expansão significativa com um estudo de caso abrangente sobre o GitHub MCP Registry
  - **Estudo de caso do GitHub MCP Registry**: Novo estudo de caso abrangente que analisa o lançamento do MCP Registry do GitHub em setembro de 2025
    - **Análise do problema**: Análise detalhada dos desafios da descoberta e implementação de servidores MCP fragmentadas
    - **Arquitetura da solução**: Abordagem de registo centralizado do GitHub, com instalação do VS Code com um clique
    - **Impacto empresarial**: Melhorias mensuráveis na integração e produtividade dos programadores
    - **Valor estratégico**: Foco na implementação modular de agentes e na interoperabilidade entre ferramentas
    - **Desenvolvimento do ecossistema**: Posicionamento como plataforma fundamental para a integração agêntica
  - **Estrutura melhorada dos estudos de caso**: Atualizados os sete estudos de caso com formatação consistente e descrições abrangentes
    - Azure AI Travel Agents: ênfase na orquestração multiagente
    - Integração do Azure DevOps: foco na automatização de fluxos de trabalho
    - Obtenção de documentação em tempo real: implementação de um cliente de consola Python
    - Gerador interativo de planos de estudo: aplicação Web conversacional Chainlit
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Conclusão abrangente**: Secção de conclusão reescrita, destacando sete estudos de caso que abrangem várias dimensões de implementação do MCP
    - Integração empresarial, orquestração multiagente, produtividade dos programadores
    - Desenvolvimento do ecossistema, categorização de aplicações educativas
    - Perspetivas aprofundadas sobre padrões arquitetónicos, estratégias de implementação e boas práticas
    - Ênfase no MCP como protocolo maduro, pronto para produção

#### Atualizações do guia de estudo (study_guide.md)
- **Mapa visual do currículo**: Mapa mental atualizado para incluir o GitHub MCP Registry na secção de estudos de caso
- **Descrição dos estudos de caso**: Descrições genéricas substituídas por uma análise detalhada de sete estudos de caso abrangentes
- **Estrutura do repositório**: Secção 10 atualizada para refletir a cobertura abrangente dos estudos de caso, com detalhes específicos de implementação
- **Integração do registo de alterações**: Adicionada uma entrada de 26 de setembro de 2025, documentando a inclusão do GitHub MCP Registry e as melhorias dos estudos de caso
- **Atualizações da data**: Data no rodapé atualizada para refletir a revisão mais recente (26 de setembro de 2025)

### Melhorias da qualidade da documentação
- **Melhoria da consistência**: Formatação e estrutura dos estudos de caso uniformizadas nos sete exemplos
- **Cobertura abrangente**: Os estudos de caso abrangem agora cenários empresariais, de produtividade dos programadores e de desenvolvimento do ecossistema
- **Posicionamento estratégico**: Maior enfoque no MCP como plataforma fundamental para a implementação de sistemas agênticos
- **Integração de recursos**: Recursos adicionais atualizados para incluir a ligação para o GitHub MCP Registry

## 15 de setembro de 2025

### Expansão de tópicos avançados — transportes personalizados e engenharia de contexto

#### Transportes personalizados do MCP (05-AdvancedTopics/mcp-transport/) - Novo guia avançado de implementação
- **README.md**: Guia de implementação completo para mecanismos de transporte personalizados do MCP
  - **Transporte do Azure Event Grid**: Implementação abrangente de transporte sem servidor e orientada por eventos
    - Exemplos em C#, TypeScript e Python com integração do Azure Functions
    - Padrões de arquitetura orientada por eventos para soluções MCP escaláveis
    - Recetores de webhook e gestão de mensagens baseada em push
  - **Transporte do Azure Event Hubs**: Implementação de transporte de streaming de elevado débito
    - Capacidades de streaming em tempo real para cenários de baixa latência
    - Estratégias de particionamento e gestão de pontos de verificação
    - Agrupamento de mensagens e otimização do desempenho
  - **Padrões de integração empresarial**: Exemplos arquitetónicos prontos para produção
    - Processamento MCP distribuído em várias instâncias do Azure Functions
    - Arquiteturas de transporte híbridas que combinam vários tipos de transporte
    - Durabilidade das mensagens, fiabilidade e estratégias de tratamento de erros
  - **Segurança e monitorização**: Integração do Azure Key Vault e padrões de observabilidade
    - Autenticação de identidade gerida e acesso com privilégios mínimos
    - Telemetria do Application Insights e monitorização do desempenho
    - Padrões de disjuntores e tolerância a falhas
  - **Estruturas de teste**: Estratégias abrangentes de teste para transportes personalizados
    - Testes unitários com objetos de teste e estruturas de simulação
    - Testes de integração com Azure Test Containers
    - Considerações sobre testes de desempenho e de carga

#### Engenharia de contexto (05-AdvancedTopics/mcp-contextengineering/) - Disciplina emergente de IA
- **README.md**: Análise abrangente da engenharia de contexto enquanto área emergente
  - **Princípios fundamentais**: Partilha completa do contexto, conhecimento das decisões de ação e gestão da janela de contexto
  - **Alinhamento com o protocolo MCP**: Como a conceção do MCP aborda os desafios da engenharia de contexto
    - Limitações da janela de contexto e estratégias de carregamento progressivo
    - Determinação da relevância e obtenção dinâmica de contexto
    - Gestão de contexto multimodal e considerações de segurança
  - **Abordagens de implementação**: Arquiteturas de agente único versus multiagente
    - Técnicas de divisão do contexto em blocos e de definição de prioridades
    - Estratégias de carregamento progressivo e compressão do contexto
    - Abordagens de contexto em camadas e otimização da obtenção
  - **Estrutura de medição**: Métricas emergentes para avaliar a eficácia do contexto
    - Considerações sobre eficiência da entrada, desempenho, qualidade e experiência do utilizador
    - Abordagens experimentais à otimização do contexto
    - Análise de falhas e metodologias de melhoria

#### Atualizações da navegação do currículo (README.md)
- **Estrutura dos módulos melhorada**: Tabela do currículo atualizada para incluir os novos tópicos avançados
  - Adicionada Engenharia de Contexto (5.14) e Transporte Personalizado (5.15) entradas
  - Formatação consistente e ligações de navegação em todos os módulos
  - Descrições atualizadas para refletir o âmbito atual do conteúdo

### Melhorias da estrutura de diretórios
- **Uniformização dos nomes**: Nome «mcp transport» alterado para «mcp-transport» para manter a consistência com outras pastas de tópicos avançados
- **Organização do conteúdo**: Todas as pastas 05-AdvancedTopics seguem agora um padrão de nomenclatura consistente (mcp-[topic])

### Melhorias da qualidade da documentação
- **Alinhamento com a especificação MCP**: Todo o conteúdo novo faz referência à especificação MCP atual, de 2025-06-18
- **Exemplos multilingues**: Exemplos de código abrangentes em C#, TypeScript e Python
- **Enfoque empresarial**: Padrões prontos para produção e integração com a cloud Azure em todo o conteúdo
- **Documentação visual**: Diagramas Mermaid para visualizar a arquitetura e os fluxos

## 18 de agosto de 2025

### Atualização abrangente da documentação — normas MCP 2025-06-18

#### Boas práticas de segurança do MCP (02-Security/) - Modernização completa
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Reescrita completa, alinhada com a especificação MCP 2025-06-18
  - **Requisitos obrigatórios**: Adicionados requisitos explícitos MUST/e MUST NOT da especificação oficial, com indicadores visuais claros
  - **12 práticas fundamentais de segurança**: Lista de 15 itens reestruturada em domínios de segurança abrangentes
    - Segurança de tokens e autenticação com integração de fornecedor de identidade externo
    - Gestão de sessões e segurança de transportes com requisitos criptográficos
    - Proteção contra ameaças específicas de IA com integração do Microsoft Prompt Shields
    - Controlo de acesso e permissões segundo o princípio do menor privilégio
    - Segurança de conteúdos e monitorização com integração do Azure Content Safety
    - Segurança da cadeia de fornecimento com verificação abrangente de componentes
    - Segurança OAuth e prevenção do agente confuso com implementação de PKCE
    - Resposta a incidentes e recuperação com capacidades automatizadas
    - Conformidade e governação alinhadas com os requisitos regulamentares
    - Controlos de segurança avançados com arquitetura de confiança zero
    - Integração abrangente com o ecossistema de segurança da Microsoft
    - Evolução contínua da segurança com práticas adaptativas
  - **Soluções de segurança da Microsoft**: Orientações de integração melhoradas para Prompt Shields, Azure Content Safety, Entra ID e GitHub Advanced Security
  - **Recursos de implementação**: Ligações abrangentes para recursos categorizadas por documentação oficial do MCP, soluções de segurança da Microsoft, normas de segurança e guias de implementação

#### Controlos de segurança avançados (02-Security/) - Implementação empresarial
- **MCP-SECURITY-CONTROLS-2025.md**: Reformulação completa com uma estrutura de segurança de nível empresarial
  - **9 domínios de segurança abrangentes**: Expansão de controlos básicos para uma estrutura empresarial detalhada
    - Autenticação e autorização avançadas com integração do Microsoft Entra ID
    - Segurança de tokens e controlos contra passagem direta, com validação abrangente
    - Controlos de segurança de sessões com prevenção de sequestro
    - Controlos de segurança específicos de IA com prevenção de injeção de comandos e envenenamento de ferramentas
    - Prevenção de ataques de agente confuso com segurança de proxy OAuth
    - Segurança da execução de ferramentas com sandboxing e isolamento
    - Controlos de segurança da cadeia de fornecimento com verificação de dependências
    - Controlos de monitorização e deteção com integração de SIEM
    - Resposta a incidentes e recuperação com capacidades automatizadas
  - **Exemplos de implementação**: Adicionados blocos detalhados de configuração YAML e exemplos de código
  - **Integração com soluções Microsoft**: Cobertura abrangente dos serviços de segurança do Azure, do GitHub Advanced Security e da gestão de identidades empresariais

#### Segurança dos tópicos avançados (05-AdvancedTopics/mcp-security/) - Implementação pronta para produção
- **README.md**: Reescrita completa para implementação de segurança empresarial
  - **Alinhamento com a especificação atual**: Atualizado para a especificação MCP 2025-06-18, com requisitos de segurança obrigatórios
  - **Autenticação melhorada**: Integração do Microsoft Entra ID com exemplos abrangentes de .NET e Java Spring Security
  - **Integração da segurança de IA**: Implementação do Microsoft Prompt Shields e do Azure Content Safety, com exemplos detalhados em Python
  - **Mitigação avançada de ameaças**: Exemplos de implementação abrangentes para
    - Prevenção de ataques de agente confuso com PKCE e validação do consentimento do utilizador
    - Prevenção da passagem direta de tokens com validação do público-alvo e gestão segura de tokens
    - Prevenção do sequestro de sessões com associação criptográfica e análise comportamental
  - **Integração de segurança empresarial**: Monitorização do Azure Application Insights, pipelines de deteção de ameaças e segurança da cadeia de fornecimento
  - **Lista de verificação de implementação**: Distinção clara entre controlos de segurança obrigatórios e recomendados, com as vantagens do ecossistema de segurança da Microsoft

### Qualidade da documentação e alinhamento com as normas
- **Referências às especificações**: Todas as referências atualizadas para a especificação MCP atual, de 2025-06-18
- **Ecossistema de segurança da Microsoft**: Orientações de integração melhoradas em toda a documentação de segurança
- **Implementação prática**: Adicionados exemplos detalhados de código em .NET, Java e Python, com padrões empresariais
- **Organização dos recursos**: Categorização abrangente da documentação oficial, das normas de segurança e dos guias de implementação
- **Indicadores visuais**: Identificação clara dos requisitos obrigatórios e das práticas recomendadas


#### Conceitos fundamentais (01-CoreConcepts/) - Modernização completa
- **Atualização da versão do protocolo**: Atualizado para fazer referência à especificação MCP atual, de 2025-06-18, com controlo de versões baseado em datas (formato AAAA-MM-DD)
- **Refinamento da arquitetura**: Descrições melhoradas de Hosts, Clients e Servers para refletir os padrões atuais da arquitetura MCP
  - Os Hosts estão agora claramente definidos como aplicações de IA que coordenam várias ligações de clientes MCP
  - Os Clients são descritos como conectores de protocolo que mantêm relações individuais com os servidores
  - Os Servers foram melhorados com cenários de implementação locais e remotos
- **Reestruturação das primitivas**: Reformulação completa das primitivas do servidor e do cliente
  - Primitivas do servidor: Resources (origens de dados), Prompts (modelos), Tools (funções executáveis) com explicações e exemplos detalhados
  - Primitivas do cliente: Sampling (conclusões de LLM), Elicitation (entrada do utilizador), Logging (depuração/monitorização)
  - Atualizado com os métodos atuais de descoberta (`*/list`), obtenção (`*/get`)e execução (`*/call`) de métodos
- **Arquitetura do protocolo**: Introduzido um modelo de arquitetura de duas camadas
  - Camada de dados: base JSON-RPC 2.0 com gestão do ciclo de vida e primitivas
  - Camada de transporte: STDIO (local) e Streamable HTTP com SSE (remoto) mecanismos de transporte
- **Estrutura de segurança**: Princípios de segurança abrangentes, incluindo consentimento explícito do utilizador, proteção da privacidade dos dados, segurança da execução de ferramentas e segurança da camada de transporte
- **Padrões de comunicação**: Mensagens do protocolo atualizadas para apresentar os fluxos de inicialização, descoberta, execução e notificação
- **Exemplos de código**: Exemplos multilingues atualizados (.NET, Java, Python, JavaScript) para refletir os padrões atuais do SDK MCP

#### Segurança (02-Security/) - Revisão abrangente da segurança  
- **Alinhamento com as normas**: Alinhamento total com os requisitos de segurança da especificação MCP 2025-06-18
- **Evolução da autenticação**: Documentada a evolução de servidores OAuth personalizados para delegação a fornecedores de identidade externos (Microsoft Entra ID)
- **Análise de ameaças específicas de IA**: Cobertura ampliada dos vetores modernos de ataque a IA
  - Cenários detalhados de ataques de injeção de comandos, com exemplos do mundo real
  - Mecanismos de envenenamento de ferramentas e padrões de ataque de «rug pull»
  - Envenenamento da janela de contexto e ataques de confusão do modelo
- **Soluções de segurança de IA da Microsoft**: Cobertura abrangente do ecossistema de segurança da Microsoft
  - AI Prompt Shields com técnicas avançadas de deteção, realce e delimitadores
  - Padrões de integração do Azure Content Safety
  - GitHub Advanced Security para proteção da cadeia de fornecimento
- **Mitigação avançada de ameaças**: Controlos de segurança detalhados para
  - sequestro de sessões, com cenários de ataque específicos do MCP e requisitos criptográficos para IDs de sessão
  - problemas de agente confuso em cenários de proxy MCP, com requisitos explícitos de consentimento
  - vulnerabilidades de passagem direta de tokens, com controlos de validação obrigatórios
- **Segurança da cadeia de fornecimento**: Cobertura ampliada da cadeia de fornecimento de IA, incluindo modelos de base, serviços de embeddings, fornecedores de contexto e APIs de terceiros
- **Segurança fundamental**: Integração melhorada com padrões de segurança empresarial, incluindo arquitetura de confiança zero e o ecossistema de segurança da Microsoft
- **Organização dos recursos**: Ligações abrangentes para recursos categorizadas por tipo (Documentação oficial, normas, investigação, soluções Microsoft, guias de implementação)

### Melhorias da qualidade da documentação
- **Objetivos de aprendizagem estruturados**: Objetivos de aprendizagem melhorados com resultados específicos e exequíveis 
- **Referências cruzadas**: Adicionadas ligações entre tópicos relacionados de segurança e conceitos fundamentais
- **Informação atualizada**: Todas as referências a datas e ligações para especificações atualizadas de acordo com as normas atuais
- **Orientações de implementação**: Adicionadas orientações de implementação específicas e exequíveis ao longo de ambas as secções

## 16 de julho de 2025

### Melhorias no README e na navegação
- Navegação do currículo no README.md totalmente reformulada
- Substituídas as `<details>` tags por um formato mais acessível baseado em tabelas
- Criadas opções de disposição alternativas na nova pasta «alternative_layouts»
- Adicionados exemplos de navegação em cartões, separadores e acordeões
- Secção da estrutura do repositório atualizada para incluir todos os ficheiros mais recentes
- Secção «Como utilizar este currículo» melhorada com recomendações claras
- Ligações para a especificação MCP atualizadas para apontarem para os URLs corretos
- Adicionada a secção Engenharia de Contexto (5.14) à estrutura do currículo

### Atualizações do guia de estudo
- Guia de estudo totalmente revisto para corresponder à estrutura atual do repositório
- Adicionadas novas secções sobre clientes e ferramentas MCP e servidores MCP populares
- Mapa visual do currículo atualizado para representar corretamente todos os tópicos
- Descrições dos tópicos avançados melhoradas para abranger todas as áreas especializadas
- Secção de estudos de caso atualizada para refletir os exemplos existentes
- Adicionado este registo de alterações abrangente

### Contributos da comunidade (06-CommunityContributions/)
- Adicionadas informações detalhadas sobre servidores MCP para geração de imagens
- Adicionada uma secção abrangente sobre a utilização do Claude no VSCode
- Adicionadas instruções de configuração e utilização do cliente de terminal Cline
- Secção de clientes MCP atualizada para incluir todas as opções populares de cliente
- Exemplos de contributos melhorados com amostras de código mais precisas

### Tópicos avançados (05-AdvancedTopics/)
- Pastas de tópicos especializados organizadas com nomenclatura consistente
- Adicionados materiais e exemplos de engenharia de contexto
- Adicionada documentação de integração de agentes do Foundry
- Documentação de integração de segurança do Entra ID melhorada

## 11 de junho de 2025

### Criação inicial
- Lançada a primeira versão do currículo MCP para principiantes
- Criada a estrutura básica para as 10 secções principais
- Implementado o Mapa Visual do Currículo para navegação
- Adicionados projetos de exemplo iniciais em várias linguagens de programação

### Introdução (03-GettingStarted/)
- Criados os primeiros exemplos de implementação de servidores
- Adicionadas orientações para o desenvolvimento de clientes
- Incluídas instruções para a integração de clientes LLM
- Adicionada documentação sobre a integração com o VS Code
- Implementados exemplos de Server-Sent Events (SSE) para servidores

### Conceitos fundamentais (01-CoreConcepts/)
- Adicionada uma explicação detalhada da arquitetura cliente-servidor
- Criada documentação sobre os principais componentes do protocolo
- Documentados os padrões de mensagens no MCP

## 23 de maio de 2025

### Estrutura do repositório
- Inicializado o repositório com uma estrutura básica de pastas
- Criados ficheiros README para cada secção principal
- Configurada a infraestrutura de tradução
- Adicionados ficheiros de imagem e diagramas

### Documentação
- Criado o README.md inicial com uma visão geral do currículo
- Adicionado CODE_OF_CONDUCT.md e SECURITY.md
- Configurado o SUPPORT.md com orientações para obter ajuda
- Criada a estrutura preliminar do guia de estudo

## 15 de abril de 2025

### Planeamento e estrutura
- Planeamento inicial do currículo MCP para principiantes
- Definidos os objetivos de aprendizagem e o público-alvo
- Delineada a estrutura do currículo em 10 secções
- Desenvolvida a estrutura conceptual para exemplos e estudos de caso
- Criados exemplos de protótipo iniciais para conceitos-chave

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->