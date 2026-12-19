# Compare Skills, Server Cards e Events

> Esta lição tem como alvo [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Skills, Server Cards e Events são extensões oficiais do MCP. As três estão
em **Beta**: "O uso real é bem-vindo. Mudanças incompatíveis são documentadas." Cada uma
pode ser facilmente confundida com algo que não é, e nenhuma delas dá permissão
para fazer qualquer coisa. Esta página explica o que cada uma padroniza, como seu fluxo
funciona e o que ela não comprova.

Imagine um hotel. Uma Skill é um procedimento impresso que a recepção entrega
a você, com um carimbo indicando qual recepção o forneceu. Um Server Card é a placa lá
fora. Um Event é a recepção ligando para o seu quarto quando chega uma encomenda. Você
leria o procedimento antes de segui-lo, conferiria se a placa corresponde à pessoa na
recepção e ainda decidiria por conta própria se desceria para buscar a encomenda.

As extensões ficam desativadas por padrão. Um servidor anuncia uma extensão em
`server/discover`, e um cliente só a usa depois de habilitá-la e ver esse
anúncio. O SDK do Python fixado por este laboratório, `mcp==2.3.0`, não tem suporte integrado
a nenhuma das três: uma busca em seu código-fonte não encontra `skills/list`,
`skills/get`, `events/list`, `events/poll`, nem `server-card`. Por isso, a
única parte executável desta página é a opção de Server Card, que o laboratório
implementa manualmente.

## Em resumo

| | Skills | Server Cards | Events |
| --- | --- | --- | --- |
| **Extensão** | `io.modelcontextprotocol/skills` | MCP Server Card, tipo de mídia `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Estágio** | Beta, destino ainda não informado | Beta, destino ainda não informado | Beta, destino ainda não informado |
| **Rótulo Beta na visão geral das extensões desde** | 2026-10-29 (a especificação também passou para `specification/beta/` esse dia) | 2026-10-29 | 2026-11-20 (a especificação foi adicionada como Beta em 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), Final. Aberto em 2026-04-23, mesclado em 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), Final. Aberto em 2026-01-21, mesclado em 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), Final. Aberto em 2026-10-05, mesclado em 2026-11-19. |
| **O que padroniza** | Disponibilizar Agent Skills por MCP: `skills/list`, `skills/get`, opcional `resources/directory/read`, e uma entrada de skill com frontmatter e um manifesto de hashes dos arquivos. Os arquivos são lidos com `resources/read`. | Um documento JSON que descreve a identidade e os detalhes de conexão de um servidor antes de você se conectar, encontrado por meio de um AI Catalog em `/.well-known/ai-catalog.json` | Inscrever-se em eventos do sistema upstream com argumentos: `events/list`, depois sondagem (`events/poll`), envio push (`events/stream`)ou webhook (`events/subscribe`) com um cursor retomável |
| **Quem fornece** | Um servidor MCP conectado, pela sua conexão MCP | O operador do servidor, em uma origem HTTP. Um catálogo pode apontar para cards em outros domínios. | Um servidor MCP conectado que faz a ponte com um sistema upstream, como e-mail ou incidentes |
| **Quando você lê** | Depois que `server/discover` anuncia a extensão, quando o host cria a lista de skills ou o modelo ou usuário seleciona uma skill | Antes de você se conectar a um servidor HTTP remoto, por exemplo, para configurar a conexão | Depois que `server/discover` anuncia a extensão, quando você se inscreve e cada vez que um evento chega |
| **O que não comprova** | Que a skill é segura ou foi escrita por quem você imagina. Os hashes comprovam que o arquivo corresponde à entrada, não que algum dos dois seja confiável. O nome de uma skill não indica autoria nem endosso. | Nada que tenha autoridade. Os clientes NÃO DEVEM tratar o conteúdo do card como autoritativo para decisões de segurança ou controle de acesso. O suporte à extensão pode variar por usuário. Um card não lista ferramentas. | Que o payload seja verdadeiro ou seguro. Payloads não são confiáveis, assim como os resultados de ferramentas. Receber um evento nunca autoriza o agente a agir. |
| **Não é a mesma coisa que** | Skills de fornecedores, como as [skills nos agentes do Microsoft Foundry (em versão prévia)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), que você cria e versiona dentro desse produto. Skills do sistema de arquivos local, que os hosts NÃO DEVEM permitir que uma skill servida por MCP imite. Uma ferramenta, que é executada no servidor em vez de instruir o modelo. | Um registro `server.json`, ao qual um publicador envia a skill para o MCP Registry usando um namespace autenticado. `server/discover`, que é dinâmico e específico de cada conexão. Um catálogo por usuário das ferramentas que você tem permissão para chamar. | `notifications/tools/list_changed` e o restante da família `list_changed` , que apenas informam que uma lista mudou e não carregam argumentos, payload ou cursor. `notifications/resources/updated`. Tasks, que acompanham uma operação iniciada pelo próprio cliente. |
| **Suporte neste `mcp==2.3.0`** | Nenhum | Nenhum. Este laboratório busca e valida cards com código próprio. | Nenhum |
| **Neste laboratório** | Comparado aqui, não executado | A [opção Beta](README.md#elective-check-a-server-card-against-serverdiscover) | Comparado aqui, não executado |

Para ver lado a lado a listagem do registro, o Server Card, `server/discover`e `tools/list`
acesse
[Quatro maneiras de conhecer um servidor](README.md#four-ways-to-learn-about-a-server).

## Descoberta de Skills vinculada à origem

A identidade de uma skill é o par formado pelo rótulo que o host atribui ao servidor que a forneceu
e pelo URI da skill. Dois servidores podem fornecer
`skill://refunds/SKILL.md`, e elas são duas skills sem relação entre si.

```mermaid
sequenceDiagram
    participant User
    participant Host
    participant Server as Server labeled docs-server
    Host->>Server: server/discover
    Server-->>Host: capabilities: resources + io.modelcontextprotocol/skills
    Host->>Server: skills/list
    Server-->>Host: entries: uri, frontmatter, resources[uri, digest, size]
    Host->>User: Show skill, its origin, and its content on request
    User-->>Host: Approve this skill (bound to every uri and digest)
    Host->>Server: resources/read skill://pdf-processing/SKILL.md
    Server-->>Host: SKILL.md bytes
    Host->>Host: Verify size, digest, and frontmatter, then tag with origin
    Note over Host,Server: Later, skills/list or skills/get shows a different resources set
    Host->>User: Prior approval is revoked. Ask again before loading.
```

1. O servidor declara `resources` e `io.modelcontextprotocol/skills` em
   `server/discover`. Os clientes chamam `skills/list` e `skills/get` somente depois que
   veem essa declaração.
2. `skills/list` retorna o frontmatter de cada skill e um manifesto completo
   de seus arquivos, com hashes SHA-256 e tamanhos. Quando o host tem apenas um URI,
   `skills/get` retorna essa única entrada. Um URI desconhecido retorna `-32602`.
3. Quando o host lê um arquivo listado, DEVE verificar o tamanho e o hash, e
   NÃO DEVE usar conteúdo que não corresponda. Também DEVE comparar o
   `SKILL.md` frontmatter com a entrada.
4. Os hosts DEVEM marcar o conteúdo da skill com o servidor de origem no momento em que ele
   entra no contexto do modelo e DEVEM identificar servidores por um rótulo atribuído pelo host,
   não por `serverInfo.name`.
5. Se um host persistir uma aprovação, DEVE vinculá-la a cada `uri` e
   `digest` da entrada. Um conjunto diferente significa que a aprovação foi revogada, e
   o host DEVE perguntar novamente antes de carregar ou executar.

Descoberta não é permissão. Os hosts DEVEM tratar o conteúdo das skills como entrada não confiável
e NÃO DEVEM tratá-lo como tendo mais autoridade do que outro contexto. A execução de código no host
e o campo `allowed-tools` exigem aprovação explícita por skill. A
especificação permite que os hosts exijam aprovação antes do próprio carregamento; a prática deste laboratório é
fazer isso e perguntar novamente sempre que o manifesto mudar.

A [opção Skills](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
testa cada etapa numerada com snapshots registrados em
`SkillsElectiveTests` em
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
Não há um servidor `skills/list` ativo neste laboratório.

## Busca pública de Server Cards

```mermaid
sequenceDiagram
    participant Client
    participant Origin as Operator origin
    participant Server as MCP server
    Client->>Origin: GET /.well-known/ai-catalog.json
    Origin-->>Client: AI Catalog (application/ai-catalog+json)
    Client->>Client: Pick entries of type application/mcp-server-card+json
    Client->>Origin: GET card url, Accept: application/mcp-server-card+json
    Origin-->>Client: Server Card
    Client->>Client: Validate against the pinned card schema
    Client->>Server: Connect, then server/discover
    Server-->>Client: serverInfo, supportedVersions, capabilities
    Client->>Client: Compare. Where they disagree, prefer server/discover.
    Note over Client,Server: The card grants nothing. Tools still go through host approval.
```

1. Clientes que fazem descoberta no nível do domínio DEVEM tentar
   `/.well-known/ai-catalog.json`.
2. Uma entrada de Server Card tem um `identifier`, um `type` de
   `application/mcp-server-card+json`, e exatamente um entre `url` ou `data`.
3. Um cliente DEVE enviar `Accept: application/mcp-server-card+json` quando
   receber o card. Um servidor PODE hospedar seu card em
   `<streamable-http-url>/server-card`.
4. Em produção, os cards hospedados DEVEM usar HTTPS. HTTP serve apenas para desenvolvimento local,
   por isso a opção permanece em `127.0.0.1`.
5. Os clientes DEVEM verificar as declarações de um card em relação à conexão ativa e
   preferir os valores de execução quando houver divergência. Os clientes NÃO DEVEM tratar o conteúdo do card
   como autoritativo para decisões de segurança ou controle de acesso.

Descoberta não é permissão. Um card é uma descrição pública e antecipada. Ele
não enumera ferramentas, não é específico de cada usuário e o suporte à extensão é
negociado em `server/discover`.

## Entrega de Upstream Events

Esta sequência mostra a entrega por sondagem. Push e webhook entregam o mesmo
formato de ocorrência.

```mermaid
sequenceDiagram
    participant Agent as Agent runtime
    participant Client
    participant Server
    Client->>Server: server/discover
    Server-->>Client: capabilities: io.modelcontextprotocol/events
    Client->>Server: events/list
    Server-->>Client: name, inputSchema, payloadSchema, delivery
    Client->>Server: events/poll {name, arguments, cursor: null}
    Server-->>Client: {events: [], cursor, nextPollMs}
    Client->>Server: events/poll {name, arguments, cursor}
    Server-->>Client: {events: [eventId, name, timestamp, data, cursor], cursor}
    Client->>Client: Persist cursor, deduplicate by eventId
    Client->>Agent: Hand over the payload as untrusted data
    Note over Agent,Server: Any follow-up tool call goes through normal authorization
    Client->>Server: After a restart, events/poll with the stored cursor
    Server-->>Client: If it can't resume there, {events: [], cursor: fresh, truncated: true}
```

1. Um cliente NÃO DEVE enviar solicitações `events/*` a um servidor que não tenha
   anunciado a extensão.
2. `events/list` descreve cada tipo de evento. O cliente se inscreve usando um nome
   e argumentos, e um cursor `null` significa “começar a partir de agora”.
3. Cada ocorrência é `{eventId, name, timestamp, data, cursor}`. O cliente
   armazena o cursor e retoma a partir dele.
4. `truncated: true` significa que alguns eventos podem ter sido ignorados. Os clientes DEVEM tratar
   isso como uma lacuna e persistir o novo cursor.
5. Os payloads DEVEM ser tratados com o mesmo cuidado que os resultados de ferramentas, e
   os clientes DEVEM sanitizá-los ou colocá-los em uma sandbox antes que cheguem a um modelo.

Descoberta não é permissão. Receber um evento não autoriza o agente a
agir. As chamadas de ferramentas subsequentes passam pela autorização normal do MCP e, em um
host como o deste laboratório, pela mesma etapa de aprovação de ferramentas.

> [!NOTE]
> Esses três fluxos estão em Beta e são opcionais. Você não precisa deles para concluir o
> laboratório. Consulte a [visão geral das extensões](https://modelcontextprotocol.io/extensions/overview)
> para conferir o estágio atual antes de desenvolver algo com base em qualquer uma delas.

## Procedência das fontes

Estágios e datas dos estágios:

- [Visão geral das extensões](https://modelcontextprotocol.io/extensions/overview),
  a fonte de cada rótulo de estágio e da descrição de Beta. O histórico em
  `modelcontextprotocol/modelcontextprotocol` mostra os rótulos:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Skills e Server
  Cards) e `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Events).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  "Move the Skills specification to specification/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  "Add Events extension specification at Beta", 2026-11-19.
- As datas das solicitações de pull do SEP vêm do GitHub:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  e [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Fluxos e regras:

- Skills:
  [visão geral](https://modelcontextprotocol.io/extensions/skills/overview) e
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (negociação de capacidades L35-67, URIs de skills L196-205, integridade L476-512,
  considerações de segurança L921-958).
- Server Cards:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) e
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (URI well-known L20-31, entradas de catálogo L33-43, fluxo do cliente L102-126,
  consistência L146-179, localização hospedada L181-200, segurança de transporte
  L287-290).
- Events:
  [visão geral](https://modelcontextprotocol.io/extensions/events/overview) e
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (introdução L11-17, fallback L78, cursor de sondagem L281, lacunas L689,
  payloads não confiáveis L823-831, autorização L837-843).
- Skills de fornecedores:
  [Use skills with Microsoft Foundry agents (preview)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  Se esse recurso pode consumir skills servidas por MCP é NÃO VERIFICADO.
- Suporte do SDK: uma busca no pacote `mcp==2.3.0` instalado pelos nomes de métodos
  e identificadores de extensão acima não encontrou correspondências.

Voltar para o [laboratório](README.md) ou para [Contribuições da comunidade](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->