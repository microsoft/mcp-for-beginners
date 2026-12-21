# Criar um agente hospedado com o Foundry Toolbox

**Opcional — requer nuvem.** Esta aula não faz parte da trilha gratuita para iniciantes.

**Etapa 5 · Avançado · Opcional.** **Estimativa de planejamento:** 60–90 minutos,
sem contar o provisionamento na nuvem. **Pré-requisito:**
[O que é o Foundry Toolbox?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(aula 3.16) e
[Integrar MCP a agentes do Foundry](../mcp-foundry-agent-integration/README.md)
(aula 5.13).

> [!WARNING]
> **Requer recursos pagos (do Azure).** Você precisa de uma assinatura do Azure, um
> [projeto do Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> com um toolbox e um modelo implantado. Esses recursos podem gerar custos
> enquanto existirem. Pule esta aula se estiver seguindo a trilha gratuita para
> iniciantes; nada mais adiante no curso depende dela. Ao terminar, siga as instruções de
> [Limpar tudo ao terminar](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Esta aula tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ressalva sobre o endpoint hospedado:** Esse alvo se aplica ao código local e às
ferramentas deste curso, não ao serviço hospedado da Microsoft. Esta aula não atesta qual
revisão do MCP é usada pelo endpoint hospedado do Foundry Toolbox, e o curso não
testou esse endpoint com `2026-07-28`. Os exemplos aqui chamam o toolbox
por meio das bibliotecas de agente da Microsoft, então não exibem uma versão do protocolo.
Antes de confiar em qualquer `2026-07-28` comportamento, consulte a
[documentação do Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
e execute o
[script de listagem da aula 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
que exibe a versão negociada pelo seu toolbox. Acompanhe o progresso em
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## O que você vai aprender

Ao final desta aula, você poderá:

- Executar um agente hospedado em Python ou .NET que obtém suas ferramentas de um Foundry
  toolbox.
- Mostrar que `require_approval=always` não impede uma chamada de ferramenta por si só e
  adicionar uma verificação de aprovação no lado do chamador que pergunta primeiro ao usuário.
- Fixar um agente em uma versão do toolbox e explicar como funciona a promoção.
- Explicar quando ativar a busca de ferramentas para um toolbox grande.
- Descrever como um toolbox se autentica em uma ferramenta downstream em nome de um usuário.

## Toolkit, Toolbox e bridge são coisas diferentes

**Foundry Toolkit** é uma extensão do VS Code que pode gerar código inicial para um
toolbox. **Foundry Toolbox** é o endpoint MCP gerenciado usado nesta aula. A
**ponte MCP** da [aula 5.13](../mcp-foundry-agent-integration/README.md) é
um padrão do curso em que seu próprio código passa ferramentas MCP para um agente. Consulte a
[tabela comparativa](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
e as entradas do glossário para
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) e
[ponte MCP](../../00-Introduction/glossary.md#mcp-bridge).

## Como o exemplo funciona

Cada exemplo tem dois programas:

- Um **agente hospedado** que disponibiliza o protocolo Responses em
  `http://localhost:8088`. Ele se conecta ao seu toolbox via MCP com um
  token do Microsoft Entra e permite que o modelo escolha ferramentas.
- Um pequeno **chamador** que envia uma pergunta ao agente. Quando o agente quer
  executar uma ferramenta que exige aprovação, o chamador exibe o nome da ferramenta e os
  argumentos e pergunta a você `y/N` antes de qualquer execução.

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

*Descrição textual:* você faz uma pergunta ao chamador, e ele a envia para
o agente hospedado. O agente lista as ferramentas do toolbox. Quando o modelo escolhe uma
ferramenta que exige aprovação, o agente retorna uma solicitação de aprovação em vez de
chamá-la. O chamador exibe o nome da ferramenta e os argumentos e pergunta se você aprova. `y`.
Ele envia sua resposta de volta na mesma conversa. O agente chama a ferramenta
somente se você aprovar; caso contrário, responde sem usar a ferramenta.

| Linguagem | Agente hospedado | Chamador | Verificação de aprovação |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

As instruções de configuração e execução estão no [README do Python](python/README.md) e no
[README do .NET](dotnet/README.md).

## A aprovação é responsabilidade do seu código

Em um toolbox, você pode marcar uma ferramenta como `require_approval=always`
([Configurar require_approval em uma ferramenta](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Essa configuração é **metadado**. O endpoint MCP do toolbox **não bloqueia chamadas**
`tools/call` para essa ferramenta, então um agente ainda pode chamá-la sem que ninguém seja
consultado. Uma frase no prompt do sistema, como "sempre pergunte primeiro", também não
impõe essa regra. O código que executa o agente precisa pausar, perguntar ao
usuário e continuar somente após uma resposta afirmativa. Consulte
[Impor aprovação de ferramentas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

As estruturas de agentes ajudam, mas não são elas que fazem a verificação:

- Em Python, `FoundryToolbox` lê os `require_approval` metadados
  da ferramenta quando você não define `approval_mode`, e transforma uma chamada a essa ferramenta em uma
  `mcp_approval_request`.
- Em .NET, `AddFoundryToolboxes` encapsula `always` ferramentas para que elas produzam uma
  solicitação de aprovação em vez de serem executadas.

Ambas apenas **criam** a solicitação. Ainda é preciso mostrá-la a alguém
e enviar uma resposta. Nestes exemplos, isso é feito pelo chamador, e a decisão
é tomada por uma pequena função que você pode testar:

- Ela aprova somente quando você digita `y` ou `yes`.
- Ela **nega** qualquer outra coisa, inclusive uma linha vazia.
- Ela **nega** quando não há ninguém a quem perguntar (por exemplo, quando a entrada é redirecionada ou o
  programa está sendo executado no CI).
- Ela **nega** uma solicitação que não recebeu ou que não tem nome de ferramenta, ou cujos
  argumentos não são um objeto JSON.
- Ela envia a resposta como um `mcp_approval_response` com o
  `approval_request_id`correspondente, na mesma conversa (`previous_response_id`).

Python (`approval.py`, versão resumida; a versão completa também exibe o motivo da recusa):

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

.NET (`ApprovalGate.cs`) segue as mesmas regras em `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Não desative o armazenamento de respostas.** O agente hospedado mantém cada solicitação de
> aprovação pendente para poder associar sua resposta a ela. Se o chamador enviar
> `"store": false`, o host Python não salva esse estado, e sua
> `mcp_approval_response` não pode ser associada. Os exemplos nunca definem `store`.

O Learn recomenda usar `require_approval: never` a menos que seu ambiente de execução possa pausar,
coletar uma resposta e continuar. Estes exemplos podem fazer isso, por isso mantêm
`always`. Compare com os outros materiais do curso sobre aprovação:

- As orientações de aprovação em [Adicionar um LLM ao seu cliente](../../03-GettingStarted/03-llm-client/README.md).
- A aprovação tipada em`yes` a [aula 5.13](../mcp-foundry-agent-integration/README.md).
- [A aprovação é responsabilidade do seu agente](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  na aula 3.16.
- O [módulo de segurança](../../02-Security/README.md).

## Fixar uma versão do toolbox

Cada alteração em um toolbox cria uma nova **versão**
([Gerenciar versões do toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
A primeira versão se torna a `default_version`do toolbox. As versões posteriores não
chegam aos agentes até que você
[promova uma como padrão](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Um toolbox tem dois endpoints
([Obter o endpoint MCP do toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Função | Endpoint | Comportamento |
| --- | --- | --- |
| Consumidor | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Sempre disponibiliza a versão `default_version` |
| Desenvolvedor | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Disponibiliza exatamente essa versão |

Escolha a opção adequada
([Escolha o endpoint do toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Seguir a versão padrão** (endpoint do consumidor). Promover uma nova versão altera
  as ferramentas do seu agente sem uma nova implantação. Por padrão, os dois exemplos fazem isso.
- **Fixar uma versão** (endpoint do desenvolvedor). Seu agente mantém as mesmas ferramentas
  até que você altere a configuração. Use essa opção para testar uma versão antes de
  promovê-la ou para distribuir alterações a um agente por vez.

No exemplo em Python, fixe uma versão definindo `TOOLBOX_ENDPOINT` como
o endpoint do desenvolvedor; ele tem prioridade sobre `TOOLBOX_NAME`. O exemplo em .NET
usa `AddFoundryToolboxes` com o nome de um toolbox, que se conecta ao endpoint do consumidor
e segue a versão padrão.

## Encontrar ferramentas em um toolbox grande

Quando um toolbox contém muitas ferramentas, enviar todas as descrições delas ao modelo
desperdiça contexto e aumenta a probabilidade de escolhas erradas.
[A busca de ferramentas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
resolve isso. Adicione `{"type": "toolbox_search"}` ao toolbox ou selecione **Busca de
ferramentas** no Foundry Toolkit. Então, `tools/list` oculta as ferramentas do toolbox e
retorna duas ferramentas auxiliares
([Como funciona a busca de ferramentas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` recebe uma consulta em linguagem natural `query` e um parâmetro `limit`
  (padrão 5, máximo 10) e retorna as definições das ferramentas que melhor correspondem,
  classificadas com BM25.
- `call_tool` executa uma ferramenta descoberta pelo nome.

O Learn recomenda a busca de ferramentas quando um toolbox tem mais de 10 a 15 ferramentas. Para manter
ferramentas importantes fáceis de encontrar, defina `pin` ou `additional_search_text` em uma ferramenta
([Ajustar a descoberta de ferramentas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

A aprovação ainda se aplica: a verificação do chamador vê o nome da ferramenta **real** e os
argumentos reais na solicitação de aprovação; portanto, leia-os com atenção antes de aprovar uma
`call_tool` solicitação. Os exemplos não precisam de alterações no código para usar a busca de ferramentas.

## Autenticar-se em nome do usuário

Seu agente sempre se autentica no toolbox com sua própria identidade Entra (sua
credencial de desenvolvedor ao executar localmente). Algumas ferramentas downstream também precisam
saber **qual usuário** está fazendo a solicitação, por exemplo, para ler somente os emails ou
arquivos desse usuário. Você configura isso na **conexão do projeto**, da ferramenta,
não no código ([Configurar a delegação de usuário do Microsoft Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Escolha um tipo de autenticação para a conexão
([Escolher um tipo de autenticação](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Tipo de autenticação | Quem age | Observações |
| --- | --- | --- |
| `UserEntraToken` | O Foundry ou a identidade do agente, em nome do usuário | Usa o contexto do usuário da solicitação recebida pelo agente |
| `AgentOnBehalfOfUser` (**Versão prévia**) | A identidade do agente, em nome do usuário | Requer o esquema de `AgentBlueprint` endpoint |
| `OAuth2` | O usuário entra na ferramenta durante a conversa | O usuário conclui uma autorização OAuth separada |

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

*Descrição textual:* o usuário entra no aplicativo cliente, que envia a solicitação
ao agente hospedado. O agente chama o toolbox com seu próprio token e
o ID da chamada da solicitação. O toolbox consulta a conexão da ferramenta, obtém um
token delegado para esse usuário e chama a ferramenta downstream. A ferramenta retorna
somente os dados que esse usuário pode ver.

Tenha estas regras em mente:

- As integrações do agente hospedado passam o ID da chamada da solicitação para o toolbox por
  você (no `x-agent-foundry-call-id` cabeçalho). Nunca o defina manualmente nem reutilize um
  de outra solicitação.
- [As ferramentas OpenAPI não oferecem suporte à propagação da identidade OAuth](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  nem mesmo em um toolbox. Use autenticação anônima, baseada em chave ou de identidade gerenciada
  para elas.
- Teste com dois usuários diferentes e confirme que cada um vê somente os próprios dados.
  Não registre tokens nem links de autorização.

Para saber mais sobre os conceitos, consulte
[Opções de delegação de usuário](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
e
[Conectar o agente ao toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Recursos em versão prévia

Estes recursos do toolbox estão em **versão prévia**. Eles podem mudar e talvez não
estejam disponíveis em todas as regiões:

- **Habilidades** (**Prévia**):
  [Habilidades](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Conectores gerenciados** (**Prévia**): servidores MCP gerenciados fornecidos por
  [namespaces de conectores](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Tarefas de longa duração** (**Prévia**):
  [Operações de longa duração](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  O Learn vincula esse recurso à especificação MCP `2025-11-25`. Este curso
  não o testou com `2026-07-28`; consulte
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** autenticação (**Prévia**): consulte
  [Entrar em nome do usuário](#sign-in-on-the-users-behalf).

Os exemplos não dependem de nenhum recurso em versão prévia.

## Executar os exemplos

1. Crie ou reutilize uma toolbox com pelo menos uma ferramenta. Para ver a verificação de aprovação
   funcionar, marque uma ferramenta `require_approval=always`. Siga
   [Obter o endpoint da toolbox](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   na lição 3.16.
2. Siga o [README do Python](python/README.md) ou o
   [README do .NET](dotnet/README.md) para configurar `.env`, iniciar o agente e executar
   o chamador.
3. Faça uma pergunta que exija a ferramenta de aprovação. Responda `n` primeiro e confirme que a
   ferramenta não é executada. Em seguida, pergunte novamente e responda `y`.
4. Execute os testes offline. Eles verificam as regras de aprovação sem o Azure.

## Outros idiomas

A Microsoft mantém integrações de toolbox para **Python e .NET** apenas, então esta
lição não inclui exemplos em TypeScript, Java ou Rust. Outro idioma
precisaria de um cliente MCP Streamable HTTP simples, sua própria autenticação Entra para
`https://ai.azure.com/.default`, e sua própria implementação do contrato de
runtime do agente hospedado
([Use uma toolbox com um agente hospedado](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Exemplos para outras linguagens estão planejados. Eles aguardam testes com a
especificação MCP `2026-07-28`; acompanhe o progresso em
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Limpar ao terminar

Exclua o que você criou para parar de pagar por isso. Use a
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 ou posterior com a `microsoft.foundry` extensão):

1. Pare o agente local (Ctrl+C) e exclua seu `.env`
   arquivo. Se você executou o host Python, também pode excluir a pasta de estado local dele
   (`~/.agentserver/state_stores`, ou a pasta em `AGENTSERVER_STATE_ROOT`).
2. Exclua a toolbox. O endpoint dela deixará de funcionar depois disso:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Se a toolbox estiver declarada no seu `azure.yaml`, `azd deploy --all`
   a recria; remova-a também de `azure.yaml` também.
3. Exclua todas as conexões criadas apenas para esta lição:

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Se `azd` criou o projeto Foundry para esta lição, execute `azd down` a partir de
   essa pasta. Isso exclui permanentemente o grupo de recursos do projeto e
   tudo nele, portanto não execute isso em um projeto compartilhado. Se você selecionou
   um **existente** projeto, `azd down` mantém o projeto, seu grupo de recursos
   e qualquer agente hospedado implantado nele; exclua os que não precisar mais
   separadamente (por exemplo, no portal Foundry).
5. Se você criou um grupo de recursos apenas para esta lição, pode excluí-lo no
   portal do Azure.

Consulte [Limpar recursos](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Solução de problemas

| Sintoma | O que verificar |
| --- | --- |
| O agente é encerrado com um erro de configuração ausente | Copie `.env.example` para `.env` e preencha todos os valores. |
| HTTP 401 ou 403 da toolbox | Entre novamente com `az login`, e verifique sua função no projeto. Consulte [Autenticar o agente na toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| O agente inicia, mas não tem ferramentas | Verifique `TOOLBOX_NAME` e se a versão padrão tem ferramentas. Consulte [Solucionar problemas da conexão](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Nenhuma solicitação de aprovação aparece | A ferramenta não está marcada como `require_approval=always` na versão usada pelo agente. Verifique a versão ou fixe-a. |
| A resposta de aprovação é rejeitada | O chamador enviou a resposta em uma nova conversa ou o armazenamento estava desativado. Envie-a com `previous_response_id` e não defina `store` como `false`. |
| O chamador nega sem perguntar | A entrada não é interativa (canalizada ou CI). Execute o chamador em um terminal. |
| Qualquer outra coisa | Consulte [a solução de problemas da lição 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) e [Solucionar problemas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). Nunca inclua tokens em solicitações de suporte. |

## Verifique sua compreensão

1. Uma ferramenta está marcada como `require_approval=always`. O que impede uma chamada não aprovada?
   *Seu código: o chamador pergunta ao usuário e somente um "sim" explícito aprova.
   O endpoint da toolbox não bloqueia a chamada.*
2. Seu chamador é executado em CI sem terminal. O que a verificação de aprovação deve fazer?
   *Negar a chamada.*
3. Você criou a versão 3 de uma toolbox, mas os agentes ainda usam a versão 2. Por quê?
   *A versão 3 não foi promovida para padrão. Promova-a ou fixe os agentes no
   endpoint de desenvolvedor da versão 3.*
4. Quando você deve ativar a pesquisa de ferramentas? *Quando uma toolbox tem muitas ferramentas (Learn
   sugere mais de 10 a 15).*

## Resumo e próxima etapa

Você executou um agente hospedado que obtém suas ferramentas de uma toolbox do Foundry e
adicionou uma verificação de aprovação em seu próprio código porque a toolbox não a impõe
`require_approval`. Você também viu como fixar versões, pesquisar toolboxes grandes,
e entrar em nome de um usuário. Lembre-se de [limpar](#clean-up-when-you-finish),
e depois voltar à [visão geral de Tópicos avançados](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->