# Criar um agente alojado com o Foundry Toolbox

**Opcional — requer cloud.** Esta lição não faz parte do percurso gratuito para principiantes.

**Etapa 5 · Avançado · Opcional.** **Estimativa de tempo:** 60–90 minutos,
sem contar com o aprovisionamento na cloud. **Pré-requisito:**
[O que é o Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(lição 3.16) e
[Integrar MCP com agentes do Foundry](../mcp-foundry-agent-integration/README.md)
(lição 5.13).

> [!WARNING]
> **Requer recursos (pagos do Azure).** Precisa de uma subscrição do Azure, de um projeto do
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> com um toolbox e de um modelo implementado. Estes recursos podem ter custos
> enquanto existirem. Ignore esta lição se estiver a seguir o percurso gratuito
> para principiantes; nada do que se segue no curso depende dela. Quando terminar, siga
> [Limpar os recursos quando terminar](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nota sobre o endpoint alojado:** Esse alvo aplica-se ao código local e às
ferramentas deste curso, não ao serviço alojado da Microsoft. Esta lição não atesta qual a revisão MCP que o endpoint alojado do Foundry Toolbox utiliza, e o curso não
testou esse endpoint em relação a
O código de exemplo aqui chama o toolbox `2026-07-28`através das bibliotecas de agentes da Microsoft, pelo que não apresenta uma versão do protocolo.
Antes de depender de qualquer
comportamento, consulte a `2026-07-28` documentação do Foundry Toolbox
[e execute o](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
script de listagem da lição 3.16
[, que apresenta a versão negociada pelo toolbox. Acompanhe o progresso em](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
O que vai aprender
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## No final desta lição, será capaz de:

Executar em Python ou .NET um agente alojado que obtém as ferramentas de um toolbox do Foundry.

- Demonstrar que
  não impede, por si só, uma chamada a uma ferramenta e
- adicionar uma verificação de aprovação do lado do chamador que pergunta primeiro ao utilizador. `require_approval=always` Fixar um agente a uma versão específica de um toolbox e explicar como funciona a promoção.
  Explicar quando ativar a pesquisa de ferramentas para um toolbox grande.
- Descrever como um toolbox inicia sessão numa ferramenta a jusante em nome de um utilizador.
- Toolkit, Toolbox e bridge são coisas diferentes
- O Foundry Toolkit

## é uma extensão do VS Code que pode gerar código inicial para um

**toolbox.** O Foundry Toolbox
é o endpoint MCP gerido utilizado nesta lição. O **MCP bridge** da
**lição 5.13** é [um padrão do curso em que o seu próprio código passa ferramentas MCP a um agente. Consulte a](../mcp-foundry-agent-integration/README.md) tabela comparativa
e as entradas do glossário para
[Foundry Toolkit](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
Foundry Toolbox
[e](../../00-Introduction/glossary.md#foundry-toolkit),
[MCP bridge](../../00-Introduction/glossary.md#foundry-toolbox) Como se integra o exemplo
[Cada exemplo tem dois programas:](../../00-Introduction/glossary.md#mcp-bridge).

## Um

agente alojado

- que disponibiliza o protocolo Responses em **. Liga-se ao seu toolbox por MCP com um token do Microsoft Entra e permite que o modelo escolha ferramentas.** Um pequeno
  `http://localhost:8088`chamador
  que envia uma pergunta ao agente. Quando o agente pretende executar uma ferramenta que requer aprovação, o chamador apresenta o nome e os argumentos da ferramenta e pergunta-lhe
- antes de executar seja o que for. **Alternativa textual** faz uma pergunta ao chamador e este envia-a ao agente alojado. O agente apresenta as ferramentas do toolbox. Quando o modelo escolhe uma ferramenta que requer aprovação, o agente devolve um pedido de aprovação em vez de a
  executar. O chamador apresenta-lhe o nome e os argumentos da ferramenta e pede
  O chamador envia a sua resposta na mesma conversa. O agente só chama a ferramenta se tiver aprovado; caso contrário, responde sem a ferramenta. `y/N` Idioma

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*Agente alojado:* Chamador
Verificação de aprovação
Python
.NET `y`.
As instruções de configuração e execução estão no
README de Python

| e no | README de .NET | A aprovação é da responsabilidade do seu código | Num toolbox, pode marcar uma ferramenta como |
| --- | --- | --- | --- |
| Configurar | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| numa ferramenta | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Essa definição é [metadados](python/README.md) O endpoint MCP do toolbox não bloqueia
[a execução dessa ferramenta, pelo que um agente ainda pode chamá-la sem que ninguém seja consultado. Uma frase no pedido de sistema, como «pergunte sempre primeiro», também não impõe essa regra. O código que executa o agente tem de parar, perguntar ao utilizador e retomar apenas após uma resposta afirmativa. Consulte](dotnet/README.md).

## Impor a aprovação de ferramentas

As estruturas de agentes ajudam, mas não são a verificação: `require_approval=always`
([Em Python, require_approval lê os](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
metadados **da ferramenta quando não define**. e transforma uma chamada a essa ferramenta num **Em .NET,**
`tools/call` envolve as
ferramentas para que gerem um
pedido de aprovação em vez de serem executadas.
Ambas apenas
[criam](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

o pedido. Ainda é necessário mostrá-lo a alguém e enviar uma resposta. Nestes exemplos, isso cabe ao chamador, e a decisão é tomada por uma pequena função que pode testar:

- Só aprova quando escreve `FoundryToolbox` ou `require_approval` Rejeita
  qualquer outra coisa, incluindo uma linha vazia. `approval_mode`Rejeita
  `mcp_approval_request`.
- quando não há ninguém a quem perguntar, `AddFoundryToolboxes` por exemplo, quando a entrada é redirecionada ou o programa é executado em CI `always` Rejeita
  um pedido que não recebeu, ou um pedido sem nome de ferramenta ou com argumentos que não sejam um objeto JSON.

Envia a resposta como um **com o** correspondente, na mesma conversa
Python
, versão abreviada; a versão completa também apresenta o motivo da rejeição

- .NET `y` segue as mesmas regras em `yes`.
- Não desative o armazenamento de respostas **O agente alojado mantém cada pedido de aprovação pendente para poder associar-lhe a sua resposta. Se o chamador enviar** , o anfitrião Python não guarda esse estado, e a sua
- não pode ser associada. Os exemplos nunca definem **O Learn recomenda a utilização de** a menos que o seu ambiente de execução consiga parar, recolher uma resposta e retomar. Estes exemplos conseguem fazê-lo, razão pela qual mantêm (. Compare isto com os outros materiais do curso sobre aprovação:
  As orientações sobre aprovação em).
- Adicionar um LLM ao seu cliente **A aprovação tipada em** lição 5.13
  A aprovação é da responsabilidade do seu agente
- na lição 3.16. `mcp_approval_response` O
  `approval_request_id`módulo de segurança (`previous_response_id`).

Fixar uma versão do toolbox (`approval.py`Cada alteração a um toolbox cria uma nova):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

versão imutável (`ApprovalGate.cs`) Gerir versões do toolbox `ApprovalGate.Decide`.

> [!IMPORTANT]
> **A primeira versão torna-se a versão.** do toolbox. As versões posteriores não
> chegam aos agentes até
> `"store": false`promover uma para predefinida
> `mcp_approval_response` Um toolbox tem dois endpoints `store`.

Obter o endpoint MCP do toolbox `require_approval: never` Função
Endpoint
`always`Comportamento

- Consumidor [Disponibiliza sempre a versão](../../03-GettingStarted/03-llm-client/README.md).
- atual`yes` Programador [Disponibiliza exatamente essa versão](../mcp-foundry-agent-integration/README.md).
- [Escolha a opção mais adequada](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  Seguir a versão predefinida
- o endpoint do consumidor [. A promoção de uma nova versão altera](../../02-Security/README.md).

## as ferramentas do seu agente sem uma nova implementação. Ambos os exemplos fazem-no por predefinição.

Fixar uma versão **o endpoint do programador**
([. O agente mantém as mesmas ferramentas até alterar a configuração. Utilize esta opção para testar uma versão antes de a promover ou para implementar alterações num agente de cada vez.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
No exemplo em Python, fixe uma versão definindo `default_version`como
endpoint do programador; tem prioridade sobre
[. O exemplo em .NET](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

utiliza
([com um nome de toolbox, que estabelece ligação ao endpoint do consumidor e segue a versão predefinida.](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Encontrar ferramentas num toolbox grande | Quando um toolbox contém muitas ferramentas, enviar todas as respetivas descrições ao modelo desperdiça contexto e aumenta a probabilidade de escolhas erradas. | A pesquisa de ferramentas |
| --- | --- | --- |
| resolve este problema. Adicione | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | ao toolbox ou selecione `default_version` |
| Pesquisa | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | de ferramentas |

no Foundry Toolkit. Em seguida,
([oculta as ferramentas do toolbox e](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **devolve duas ferramentas auxiliares** (Como funciona a pesquisa de ferramentas)recebe uma
  consulta em linguagem natural
- **e uma** (quantidade opcional)predefinida de 5, máximo de 10
  e devolve as definições das ferramentas mais relevantes, classificadas com BM25.
  executa uma ferramenta descoberta pelo nome.

O Learn sugere a pesquisa de ferramentas quando um toolbox tem mais de 10–15 ferramentas. Para facilitar a localização das ferramentas importantes, defina `TOOLBOX_ENDPOINT` ou
numa ferramenta `TOOLBOX_NAME`Ajustar a descoberta de ferramentas
A aprovação continua a aplicar-se: a verificação do chamador apresenta o nome da ferramenta `AddFoundryToolboxes` real
e os

## argumentos

no pedido de aprovação, por isso leia-os atentamente antes de aprovar um pedido. Os exemplos não precisam de alterações de código para utilizar a pesquisa de ferramentas.
Iniciar sessão em nome do utilizador
[O seu agente inicia sempre sessão no toolbox com a sua própria identidade Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
a sua credencial `{"type": "toolbox_search"}` de programador quando o executa localmente **. Algumas ferramentas a jusante também precisam de
saber** qual `tools/list` o utilizador
que está a fazer o pedido, por exemplo, para ler apenas os e-mails ou ficheiros desse utilizador. Configure esta funcionalidade na
([ligação do projeto](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` da ferramenta, não no código do agente `query` Configurar a delegação de utilizadores do Microsoft Entra `limit`
  (Escolha um tipo de autenticação para a ligação) Escolher um tipo de autenticação
  Tipo de autenticação
- `call_tool` Quem atua

Notas
O Foundry ou a identidade do agente, em nome do utilizador `pin` Utiliza o contexto do utilizador do pedido recebido pelo agente `additional_search_text` Pré-visualização
([A identidade do agente, em nome do utilizador](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

Requer o **esquema do endpoint** O utilizador inicia sessão na ferramenta durante a conversa
O utilizador conclui um consentimento OAuth separado
`call_tool` Alternativa textual

## o utilizador inicia sessão na aplicação cliente, que envia o pedido ao agente alojado. O agente chama o toolbox com o seu próprio token e o ID da chamada do pedido. O toolbox procura a ligação da ferramenta, obtém um token delegado para esse utilizador e chama a ferramenta a jusante. A ferramenta devolve apenas os dados que esse utilizador pode ver.

Tenha em conta estas regras: (As integrações com agentes alojados passam o ID da chamada do pedido ao toolbox por
si)no cabeçalho
. Nunca o codifique diretamente nem reutilize um **de outro pedido.** As ferramentas OpenAPI não suportam a transferência da identidade OAuth
nem mesmo num toolbox. Utilize autenticação anónima, baseada em chave ou com identidade gerida. **Teste com dois utilizadores diferentes e confirme que cada um vê apenas os seus próprios dados.**, Não registe tokens nem ligações de consentimento.
Para conhecer os conceitos, consulte ([Opções de delegação de utilizadores](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

e
([Ligar o agente ao toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Funcionalidades em pré-visualização | Estas funcionalidades do toolbox estão em | Pré-visualização |
| --- | --- | --- |
| `UserEntraToken` | . Podem sofrer alterações e talvez não | estejam disponíveis em todas as regiões: |
| `AgentOnBehalfOfUser` (**Idioma**) | Agente alojado | Chamador `AgentBlueprint` Verificação de aprovação |
| `OAuth2` | Python | .NET |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*As instruções de configuração e execução estão no:* README de Python
e no
README de .NET
A aprovação é da responsabilidade do seu código
Num toolbox, pode marcar uma ferramenta como

Configurar

- numa ferramenta
  Essa definição é (metadados `x-agent-foundry-call-id` O endpoint MCP do toolbox não bloqueia)a execução dessa ferramenta, pelo que um agente ainda pode chamá-la sem que ninguém seja consultado. Uma frase no pedido de sistema, como «pergunte sempre primeiro», também não impõe essa regra. O código que executa o agente tem de parar, perguntar ao utilizador e retomar apenas após uma resposta afirmativa. Consulte
  Impor a aprovação de ferramentas
- [As estruturas de agentes ajudam, mas não são a verificação:](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  Em Python,
  lê os
- metadados
  da ferramenta quando não define

e transforma uma chamada a essa ferramenta num
[Em .NET,](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
envolve as
[ferramentas para que gerem um](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## pedido de aprovação em vez de serem executadas.

Ambas apenas **criam**. o pedido. Ainda é necessário mostrá-lo a alguém e enviar uma resposta. Nestes exemplos, isso cabe ao chamador, e a decisão é tomada por uma pequena função que pode testar:
Só aprova quando escreve

- **Competências** (**Pré-visualização**):
  [Competências](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Conectores geridos** (**Pré-visualização**): servidores MCP geridos, baseados em
  [namespaces de conectores](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Tarefas de longa duração** (**Pré-visualização**):
  [Operações de longa duração](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  O curso associa esta funcionalidade à especificação MCP `2025-11-25`. Este curso
  não a testou com `2026-07-28`; consulte
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** autenticação (**Pré-visualização**): consulte
  [Iniciar sessão em nome do utilizador](#sign-in-on-the-users-behalf).

Os exemplos não dependem de nenhuma funcionalidade em pré-visualização.

## Executar os exemplos

1. Crie ou reutilize uma toolbox com pelo menos uma ferramenta. Para ver a verificação de aprovação
   a funcionar, marque uma ferramenta `require_approval=always`. Siga
   [Obter o ponto final da toolbox](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   na lição 3.16.
2. Siga o [Python README](python/README.md) ou o
   [.NET README](dotnet/README.md) para configurar `.env`, iniciar o agente e executar
   o cliente.
3. Faça uma pergunta que exija a ferramenta de aprovação. Responda `n` primeiro e confirme que a
   ferramenta não é executada. Depois, pergunte novamente e responda `y`.
4. Execute os testes offline. Estes verificam as regras de aprovação sem o Azure.

## Outras linguagens

A Microsoft mantém integrações de toolbox para **Python e .NET** apenas, por isso esta
lição não inclui exemplos de TypeScript, Java ou Rust. Outra linguagem
precisaria de um cliente MCP Streamable HTTP simples, do seu próprio início de sessão Entra para
`https://ai.azure.com/.default`e da sua própria implementação do contrato de tempo de execução do agente alojado
contrato de tempo de execução
([Utilizar uma toolbox com um agente alojado](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Estão previstos exemplos para outras linguagens. Aguardam testes com a
especificação MCP `2026-07-28`; acompanhe o progresso em
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Limpar ao terminar

Elimine o que criou para deixar de pagar por isso. Utilize a
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 ou posterior com a `microsoft.foundry` extensão):

1. Pare o agente local (Ctrl+C) e elimine o seu `.env`
   ficheiro. Se executou o anfitrião Python, também pode eliminar a pasta de estado local
   (`~/.agentserver/state_stores`ou a pasta em `AGENTSERVER_STATE_ROOT`).
2. Elimine a toolbox. O respetivo ponto final deixará de funcionar:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Se a toolbox estiver declarada no seu `azure.yaml`, `azd deploy --all`
   volta a criá-la; remova-a também de `azure.yaml` também.
3. Elimine todas as ligações que criou apenas para esta lição:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Se `azd` criou o projeto Foundry para esta lição, execute `azd down` a partir de
   essa pasta. Esta ação elimina permanentemente o grupo de recursos do projeto e
   tudo o que contém, por isso não a execute num projeto partilhado. Se selecionou
   um **existente** , `azd down` mantém o projeto, o respetivo grupo de recursos
   e qualquer agente alojado que tenha implementado no local; elimine os que já não precisar
   separadamente (por exemplo, no portal Foundry).
5. Se criou um grupo de recursos apenas para esta lição, pode eliminá-lo
   no portal do Azure.

Consulte [Limpar recursos](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Resolução de problemas

| Sintoma | O que verificar |
| --- | --- |
| O agente termina com um erro de definição em falta | Copie `.env.example` para `.env` e preencha todos os valores. |
| Erro HTTP 401 ou 403 da toolbox | Inicie sessão novamente com `az login`, e verifique a sua função no projeto. Consulte [Autenticar o agente na toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| O agente inicia, mas não tem ferramentas | Verifique `TOOLBOX_NAME` e confirme que a versão predefinida tem ferramentas. Consulte [Resolver problemas da ligação](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Não aparece nenhum pedido de aprovação | A ferramenta não está marcada como `require_approval=always` na versão utilizada pelo agente. Verifique a versão ou fixe-a. |
| A resposta de aprovação é rejeitada | O cliente enviou a resposta numa nova conversa ou o armazenamento estava desativado. Envie-a com `previous_response_id` e não defina `store` como `false`. |
| O cliente nega sem perguntar | A entrada não é interativa ((redirecionada por pipe ou numa execução de CI)). Execute o cliente num terminal. |
| Qualquer outro problema | Consulte [a resolução de problemas da lição 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) e [Resolver problemas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Nunca inclua tokens em pedidos de suporte. |

## Teste os seus conhecimentos

1. Uma ferramenta está marcada como `require_approval=always`. O que impede uma chamada não aprovada?
   *O seu código: o cliente pergunta ao utilizador e só uma resposta afirmativa explícita aprova a chamada.
   O ponto final da toolbox não bloqueia a chamada.*
2. O seu cliente é executado em CI sem terminal. O que deve fazer a verificação de aprovação?
   *Negar a chamada.*
3. Criou a versão 3 de uma toolbox, mas os agentes continuam a utilizar a versão 2. Porquê?
   *A versão 3 não foi promovida a predefinida. Promova-a ou fixe os agentes no
   ponto final de desenvolvimento da versão 3.*
4. Quando deve ativar a pesquisa de ferramentas? *Quando uma toolbox tem muitas ferramentas (Saiba mais
   sugere mais de 10–15).*

## Resumo e próximo passo

Executou um agente alojado que obtém as ferramentas de uma toolbox do Foundry e
adicionou uma verificação de aprovação no seu próprio código, porque a toolbox não a impõe
`require_approval`. Também viu como fixar versões, pesquisar toolboxes grandes,
e iniciar sessão em nome de um utilizador. Não se esqueça de [limpar os recursos](#clean-up-when-you-finish),
e depois regressar à [vista geral dos Tópicos avançados](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->