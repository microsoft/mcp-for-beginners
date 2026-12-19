# Comparação entre competências, cartões do servidor e eventos

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Competências, cartões do servidor e eventos são extensões oficiais do MCP. As três estão
em **Beta**: "A utilização real é bem-vinda. As alterações incompatíveis são documentadas." Cada
uma pode ser facilmente confundida com algo que não é, e nenhuma delas dá autorização
para fazer seja o que for. Esta página explica o que cada uma normaliza, como funciona o respetivo fluxo
e o que não comprova.

Imagine um hotel. Uma competência é um procedimento impresso que a receção lhe entrega,
carimbado com o balcão que lho forneceu. Um cartão do servidor é a placa à
entrada. Um evento é uma chamada do balcão para o seu quarto quando chega uma encomenda. Deve
ler o procedimento antes de o seguir, confirmar a placa junto da pessoa ao
balcão e, ainda assim, decidir por si se quer descer para ir buscar a encomenda.

As extensões estão desativadas por predefinição. Um servidor anuncia uma extensão em
`server/discover`, e um cliente só a utiliza depois de a ativar e de ver esse
anúncio. O SDK de Python fixado por este laboratório, `mcp==2.3.0`, não tem suporte integrado
para nenhuma das três: uma pesquisa do código-fonte não encontra `skills/list`,
`skills/get`, `events/list`, `events/poll`nem `server-card`. É por isso que a
única parte executável desta página é a opção eletiva do cartão do servidor, que o laboratório
implementa manualmente.

## Resumo

| | Competências | Cartões do servidor | Eventos |
| --- | --- | --- | --- |
| **Extensão** | `io.modelcontextprotocol/skills` | Cartão MCP do servidor, tipo de conteúdo `application/mcp-server-card+json` | `io.modelcontextprotocol/events` |
| **Estado** | Beta, destino ainda não indicado | Beta, destino ainda não indicado | Beta, destino ainda não indicado |
| **Identificação como Beta na página geral das extensões desde** | 2026-10-29 (a especificação também passou para `specification/beta/` esse dia) | 2026-10-29 | 2026-11-20 (a especificação foi adicionada como Beta em 2026-11-19) |
| **SEP** | [SEP-2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640), Final. Aberta em 2026-04-23, integrada em 2026-09-13. | [SEP-2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127), Final. Aberta em 2026-01-21, integrada em 2026-10-06. | [SEP-3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415), Final. Aberta em 2026-10-05, integrada em 2026-11-19. |
| **O que normaliza** | Disponibilização de competências de agente através de MCP: `skills/list`, `skills/get`, opcional `resources/directory/read`, e uma entrada de competência com frontmatter, além de um manifesto de resumos dos ficheiros. Os ficheiros são lidos com `resources/read`. | Um documento JSON que descreve a identidade e os detalhes de ligação de um servidor antes de estabelecer a ligação, encontrado através de um catálogo de IA em `/.well-known/ai-catalog.json` | Subscrição de eventos provenientes de sistemas a montante com argumentos: `events/list`, seguido de consulta (`events/poll`), envio (`events/stream`)ou webhook (`events/subscribe`) com entrega e cursor retomáveis |
| **Quem o disponibiliza** | Um servidor MCP ligado, através da sua ligação MCP | O operador do servidor, numa origem HTTP. Um catálogo pode apontar para cartões noutros domínios. | Um servidor MCP ligado que faz a ponte para um sistema a montante, como correio ou incidentes |
| **Quando o lê** | Depois de `server/discover` anunciar a extensão, quando o anfitrião cria a lista de competências ou o modelo ou utilizador seleciona uma competência | Antes de estabelecer ligação a um servidor HTTP remoto, por exemplo, para configurar a ligação | Depois de `server/discover` anunciar a extensão, quando subscreve e sempre que chega um evento |
| **O que não comprova** | Que a competência seja segura ou tenha sido escrita por quem pensa. Os resumos comprovam que o ficheiro corresponde à entrada, não que qualquer um deles seja de confiança. O nome de uma competência não implica autoria nem aprovação. | Nada de autoritativo. Os clientes NÃO DEVEM tratar o conteúdo dos cartões como autoritativo para decisões de segurança ou controlo de acesso. O suporte da extensão pode variar consoante o utilizador. Um cartão não indica ferramentas. | Que a carga útil seja verdadeira ou segura. As cargas úteis não são fiáveis, tal como os resultados das ferramentas. A receção de um evento nunca autoriza o agente a agir. |
| **Não é o mesmo que** | Competências de fornecedores, como as [competências nos agentes Microsoft Foundry (em pré-visualização)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills), que cria e controla versões dentro desse produto. Competências do sistema de ficheiros local, que os anfitriões NÃO DEVEM permitir que uma competência servida por MCP imite. Uma ferramenta, que é executada no servidor em vez de dar instruções ao modelo. | Um registo `server.json`, para o qual um publicador submete entradas ao MCP Registry num espaço de nomes autenticado. `server/discover`, que é dinâmico e específico de cada ligação. Um catálogo por utilizador das ferramentas que pode chamar. | `notifications/tools/list_changed` e o resto da família `list_changed` , que apenas indicam que uma lista foi alterada e não incluem argumentos, carga útil ou cursor. `notifications/resources/updated`. Tarefas, que acompanham uma operação iniciada pelo próprio cliente. |
| **Suporte neste laboratório `mcp==2.3.0`** | Nenhum | Nenhum. Este laboratório obtém e valida cartões com o seu próprio código. | Nenhum |
| **Neste laboratório** | Comparado aqui, não executado | A opção [eletiva Beta](README.md#elective-check-a-server-card-against-serverdiscover) | Comparado aqui, não executado |

Para ver lado a lado a entrada do registo, o cartão do servidor, `server/discover`e `tools/list`
as competências, consulte
[Quatro formas de conhecer um servidor](README.md#four-ways-to-learn-about-a-server).

## Descoberta de competências vinculada à origem

A identidade de uma competência é o par formado pelo rótulo que o anfitrião atribui ao servidor que a disponibilizou
e pelo URI da competência. Dois servidores podem disponibilizar ambos
`skill://refunds/SKILL.md`, sendo, nesse caso, duas competências sem qualquer relação entre si.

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
   `server/discover`. Os clientes chamam `skills/list` e `skills/get` apenas depois de
   verem essa declaração.
2. `skills/list` devolve o frontmatter de cada competência e um manifesto completo dos
   respetivos ficheiros, com resumos SHA-256 e tamanhos. Quando o anfitrião só tem um URI,
   `skills/get` devolve essa única entrada. Um URI desconhecido devolve `-32602`.
3. Quando o anfitrião lê um ficheiro listado, TEM DE verificar o tamanho e o resumo e
   NÃO DEVE utilizar conteúdo que não corresponda. TEM DE comparar também o
   `SKILL.md` frontmatter com a entrada.
4. Os anfitriões TÊM DE identificar o conteúdo da competência com o servidor de origem no momento em que
   é incluído no contexto do modelo e TÊM DE identificar os servidores através de um rótulo atribuído pelo anfitrião,
   não através de `serverInfo.name`.
5. Se um anfitrião guardar uma aprovação, TEM DE a associar a todos os `uri` e
   `digest` na entrada. Um conjunto diferente significa que a aprovação foi revogada, e
   o anfitrião TEM DE voltar a perguntar antes de carregar ou executar.

A descoberta não é autorização. Os anfitriões TÊM DE tratar o conteúdo das competências como entrada não fiável
e NÃO DEVEM atribuir-lhe mais autoridade do que a outro contexto. A execução de código do lado do anfitrião
e o campo `allowed-tools` exigem aprovação explícita para cada competência. A
especificação permite que os anfitriões condicionem o próprio carregamento à aprovação; a prática deste laboratório é
fazê-lo e voltar a perguntar sempre que o manifesto for alterado.

A opção [eletiva de competências](README.md#elective-compare-a-trusted-skill-with-a-changed-one)
testa cada passo numerado com base em instantâneos registados em
`SkillsElectiveTests` em
[`test_discover_vs_trust.py`](../../../../06-CommunityContributions/discover-vs-trust/solution/python/test_discover_vs_trust.py).
Este laboratório não tem um servidor `skills/list` ativo.

## Obtenção pública de cartões do servidor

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

1. Os clientes que fazem descoberta ao nível do domínio DEVEM tentar
   `/.well-known/ai-catalog.json`.
2. Uma entrada de cartão do servidor tem um `identifier`, um `type` de
   `application/mcp-server-card+json`e exatamente um de `url` ou `data`.
3. Um cliente DEVE enviar `Accept: application/mcp-server-card+json` quando
   recebe o cartão. Um servidor PODE alojar o respetivo cartão em
   `<streamable-http-url>/server-card`.
4. Em produção, os cartões alojados TÊM DE utilizar HTTPS. HTTP destina-se apenas ao desenvolvimento local,
   razão pela qual a opção eletiva se limita a `127.0.0.1`.
5. Os clientes DEVEM verificar as declarações de um cartão face à ligação ativa e
   dar preferência aos valores em tempo de execução quando forem diferentes. Os clientes NÃO DEVEM tratar o conteúdo dos cartões
   como autoritativo para decisões de segurança ou controlo de acesso.

A descoberta não é autorização. Um cartão é uma descrição pública e antecipada. Não
enumera ferramentas, não é específico de cada utilizador e o suporte da extensão é
negociado em `server/discover`.

## Entrega de eventos a montante

Esta sequência mostra a entrega por consulta. O envio e o webhook entregam a mesma
estrutura de ocorrência.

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

1. Um cliente NÃO DEVE enviar pedidos `events/*` a um servidor que não tenha
   anunciado a extensão.
2. `events/list` descreve cada tipo de evento. O cliente subscreve com um nome
   e argumentos, e um cursor `null` significa «começar a partir de agora».
3. Cada ocorrência é `{eventId, name, timestamp, data, cursor}`. O cliente
   guarda o cursor e retoma a partir dele.
4. `truncated: true` significa que alguns eventos podem ter sido ignorados. Os clientes DEVEM tratar
   a situação como uma lacuna e guardar o novo cursor.
5. As cargas úteis TÊM DE ser tratadas com a mesma cautela que os resultados das ferramentas, e
   os clientes DEVEM sanitizá-las ou isolá-las antes de as disponibilizarem a um modelo.

A descoberta não é autorização. A receção de um evento não autoriza o agente a
agir. As chamadas subsequentes a ferramentas seguem o processo normal de autorização MCP e, num
anfitrião como o deste laboratório, passam pela mesma etapa de aprovação de ferramentas.

> [!NOTE]
> Estes três fluxos estão em Beta e são opcionais. Não precisa deles para concluir o
> laboratório. Consulte a [página geral das extensões](https://modelcontextprotocol.io/extensions/overview)
> para confirmar o estado atual antes de se basear em qualquer uma delas.

## Proveniência das fontes

Estados e datas dos estados:

- [Página geral das extensões](https://modelcontextprotocol.io/extensions/overview),
  a fonte de cada estado e da descrição de Beta. O respetivo histórico
  `modelcontextprotocol/modelcontextprotocol` regista as identificações:
  `84d845729393f79b3fd3d392aa17cb86f5b6f95c` (2026-10-29, Competências e Cartões do
  servidor) e `bbc31f8ded5762eae4df115b93942f5e71c8b3a7` (2026-11-20, Eventos).
- `modelcontextprotocol/ext-skills@ff224337b01f0c9b18b81dcf99eefe66e9a52b5c`,
  «Passar a especificação de Competências para a versão/beta/ (SEP-3392)",
  2026-10-29.
- `modelcontextprotocol/ext-events@24727f38a180b1bde5df1c6eae580ea0a0b703ee`,
  «Adicionar a especificação da extensão Eventos como Beta», 2026-11-19.
- As datas dos pedidos de alteração SEP provêm do GitHub:
  [#2640](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2640),
  [#2127](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/2127),
  e [#3415](https://github.com/modelcontextprotocol/modelcontextprotocol/pull/3415).

Fluxos e regras:

- Competências:
  [página geral](https://modelcontextprotocol.io/extensions/skills/overview) e
  `modelcontextprotocol/ext-skills@c040fe23ec084fbb540390f994a50c8c75e72f7b:specification/beta/skills.mdx`
  (negociação de capacidades L35-67, URIs de competências L196-205, integridade L476-512,
  considerações de segurança L921-958).
- Cartões do servidor:
  [SEP-2127](https://modelcontextprotocol.io/seps/2127-mcp-server-cards) e
  `modelcontextprotocol/ext-server-card@28db12c9b4a379489d46e49bf1bd4a991f05c9b7:docs/discovery.md`
  (URI well-known L20-31, entradas do catálogo L33-43, fluxo do cliente L102-126,
  consistência L146-179, localização alojada L181-200, segurança do transporte
  L287-290).
- Eventos:
  [página geral](https://modelcontextprotocol.io/extensions/events/overview) e
  `modelcontextprotocol/ext-events@c77b84395eff0ae32f53b0516c2214fe276ed050:specification/beta/events/events.mdx`
  (introdução L11-17, alternativa L78, cursor de consulta L281, lacunas L689,
  cargas úteis não fiáveis L823-831, autorização L837-843).
- Competências de fornecedores:
  [Utilizar competências com agentes Microsoft Foundry (em pré-visualização)](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/skills).
  Não está VERIFICADO se essa funcionalidade pode consumir competências disponibilizadas por MCP.
- Suporte do SDK: uma pesquisa do pacote `mcp==2.3.0` instalado pelos nomes dos métodos
  e identificadores de extensão acima não devolveu resultados.

Regressar ao [laboratório](README.md) ou às [contribuições da comunidade](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->