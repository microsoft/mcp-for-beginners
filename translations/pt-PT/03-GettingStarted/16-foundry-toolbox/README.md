# O que é o Foundry Toolbox?

**Opcional – requer cloud.** Esta lição não faz parte do percurso gratuito para principiantes.

**Nível:** Intermédio; opcional. **Estimativa de planeamento:** 15 minutos para os
passos práticos se já tiver um toolbox, 30–45 minutos incluindo a
leitura. **Pré-requisito:** [Criar um cliente](../02-client/README.md),
[Inspecionar e depurar um servidor](../13-mcp-inspector/README.md), e
[Toolkit vs Toolbox vs bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Percurso opcional:** Depois de [Inspecionar e depurar um servidor](../13-mcp-inspector/README.md);
regresse ao [percurso de aprendizagem](../README.md#your-learning-path).

> [!WARNING]
> **Requer recursos pagos (do Azure).** Precisa de uma subscrição do Azure, de um projeto do
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> com um toolbox e de um modelo implementado. Estes recursos podem ter custos
> enquanto existirem. Ignore esta lição se estiver a seguir o percurso gratuito
> para principiantes; nada do que vem a seguir no curso depende dela.

<!-- Separate callouts. -->

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Ressalva sobre o endpoint alojado:** Esse alvo aplica-se ao código local e às
ferramentas deste curso, não ao serviço alojado da Microsoft. Esta lição não confirma qual a revisão MCP
utilizada pelo endpoint Foundry Toolbox alojado, e o curso não
testou esse endpoint com a `2026-07-28`. Antes de confiar em qualquer `2026-07-28`
comportamento, consulte a
[documentação do Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
e a versão do protocolo que o seu cliente negoceia; o
[script do Passo 3](#step-3-list-tools-with-python) apresenta-a. Acompanhe o progresso em
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Limpar os recursos quando terminar

Esta lição apenas lê dados de um toolbox, por isso não cria recursos. Se
criou um toolbox ou projeto apenas para esta lição, elimine-o depois para
deixar de pagar por ele:

1. Limpe o token de acesso da shell (consulte o [Passo 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` no PowerShell ou `unset TOKEN` no bash.
2. Elimine o toolbox com a
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` 1.25 ou posterior com a `microsoft.foundry` extensão), ou elimine-o
   no separador Toolboxes do Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Depois de eliminar um toolbox, o respetivo endpoint deixa de funcionar.
3. Se criou um grupo de recursos apenas para esta lição, elimine o grupo de recursos
   no portal do Azure ou execute `azd down` na pasta do projeto que
   o criou. `azd down` elimina permanentemente tudo o que estiver nesse grupo de recursos,
   por isso não o execute num projeto partilhado ou existente. Consulte
   [Limpar os recursos](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## O que vai aprender

No final desta lição, será capaz de:

- Explicar o que é um toolbox do Foundry e que tipos de ferramentas pode agrupar.
- Descrever como os agentes se ligam a um toolbox.
- Iniciar sessão com o Microsoft Entra ID e listar as ferramentas de um toolbox com o MCP Inspector
  e com um cliente MCP em Python.
- Explicar por que motivo `require_approval=always` não impede, por si só, uma chamada a uma ferramenta.

## Toolkit, Toolbox e bridge são coisas diferentes

**Foundry Toolkit** é uma extensão do VS Code. **Foundry Toolbox** é um endpoint MCP gerido
num projeto do Foundry; é o tema desta lição. O
**MCP bridge** da [lição 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
é um padrão do curso em que o seu próprio código transmite ferramentas MCP a um agente. Consulte
a [tabela comparativa](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) e o
glossário [glossário](../../00-Introduction/glossary.md#foundry-toolbox).

## O que é um toolbox?

Um [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
é um conjunto selecionado de ferramentas que o Foundry disponibiliza através de **um único endpoint compatível com MCP
endpoint**. Cria-o uma vez num projeto do Foundry, e qualquer agente ou cliente MCP
com acesso pode descobrir e utilizar as respetivas ferramentas. As credenciais de cada ferramenta ficam
nas ligações do projeto, não no código do agente.

Cada alteração a um toolbox cria uma **versão**. imutável. A primeira versão
torna-se a `default_version`; as versões posteriores têm de ser promovidas antes de os agentes
as poderem ver.

### Tipos de ferramentas que um toolbox pode agrupar

De acordo com a [lista de ferramentas suportadas](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
, um toolbox pode combinar:

- [Servidores MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  incluindo [servidores MCP geridos, suportados por namespaces de conectores](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Pré-visualização**)
- [Ferramentas OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Agente a agente (A2A) ferramentas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Pesquisa na Web](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), interpretador de código, pesquisa de ficheiros e browser
  automatização, Fabric IQ, Work IQ e a ferramenta de lembretes
- [Pesquisa de ferramentas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  que adiciona `tool_search` e `call_tool` assistentes para toolboxes de grandes dimensões
- [Competências](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Pré-visualização**)

Algumas ferramentas de agente não podem ser incluídas num toolbox, incluindo
[chamadas de funções](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Nem todos os tipos de ferramentas estão disponíveis em todas as regiões ou com todos os modelos.

## Como um toolbox se liga a agentes

O toolbox é um servidor MCP acedido através de HTTP Streamable. Os clientes enviam um
token bearer do Microsoft Entra para o âmbito `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Descrição textual:* um agente ou cliente MCP envia pedidos MCP com um token
Entra para um único endpoint de toolbox. O toolbox encaminha cada chamada para o servidor
MCP, ferramenta OpenAPI, agente A2A ou ferramenta incorporada correspondente, utilizando as credenciais
armazenadas nas ligações do projeto.

Formas comuns de ligação:

- **Agentes alojados** com as integrações para
  [Python e .NET mantidas pela Microsoft](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (consulte [agentes alojados](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** com [Utilizar o Foundry Toolbox com o LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Qualquer cliente MCP**, como o MCP Inspector ou o cliente Python desta
  lição, para verificar que ferramentas um toolbox disponibiliza.

Um toolbox tem dois [padrões de endpoint](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Função | Endpoint | Utilização |
| --- | --- | --- |
| Consumidor | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Ligar agentes; disponibiliza sempre a `default_version` |
| Programador | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Testar uma versão específica antes de a promover |

`{project_endpoint}` tem o aspeto
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### A aprovação é da responsabilidade do agente

Um toolbox pode marcar uma ferramenta como `require_approval=always`. O endpoint **não
bloqueia** `tools/call` a chamada dessa ferramenta: um agente pode continuar a chamá-la sem que ninguém
seja consultado. O código do próprio agente tem de mostrar ao utilizador o nome da ferramenta e os
argumentos, aguardar uma confirmação e só depois efetuar a chamada. Uma instrução de sistema, por si só,
não impõe esta regra. Consulte
[Impor a aprovação de ferramentas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
as orientações de aprovação em [Adicionar um LLM ao cliente](../03-llm-client/README.md),
e a aprovação tipada da`yes` lição
[5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Listar ferramentas não as executa. Os exemplos desta lição apenas listam ferramentas.

## Antes de começar

Precisa de:

- Um projeto do Foundry existente que já tenha um toolbox. Para criar um, siga
  [Criar e gerir um toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  ou o [guia de início rápido do toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- A função **Foundry User** no projeto
  ([pré-requisitos](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- A [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  com sessão iniciada `az login` no inquilino que detém o projeto.
- Node.js 26.14.0 LTS para o MCP Inspector e Python 3.13 para o cliente Python.

### Obter o endpoint do toolbox

Utilize o endpoint de **consumidor** . Uma das opções:

- No VS Code, selecione **Foundry Toolkit** na barra de atividade. Em
  **Os meus recursos**, , expanda o projeto e, em seguida, **Ferramentas**. No separador **Toolboxes**
  , copie o valor da coluna **URL do endpoint** .
- Ou execute `azd ai toolbox show <toolbox-name>` e construa o URL com base no padrão de consumidor
  acima.

Guarde-o numa variável de ambiente. No PowerShell:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

No bash:

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Passo 1: Iniciar sessão e obter um token

O Inspector precisa de um token bearer. Obtenha um token Entra de curta duração para o Foundry e
guarde-o numa variável de ambiente. Nunca inclua um token no URL.

PowerShell:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash:

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Trate o token como uma palavra-passe. Não o apresente, partilhe nem submeta.
> Os tokens escritos na linha de comandos podem ficar no histórico da shell ou nas listas de
> processos; por isso, limpe a variável quando terminar (consulte
> [Limpar os recursos](#clean-up-when-you-finish)).

## Passo 2: Listar ferramentas com o MCP Inspector

Execute a CLI do Inspector fixada na versão indicada contra o toolbox. Envia `tools/list` e
apresenta o resultado.

PowerShell:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash:

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

Cada ferramenta no resultado tem um `name`, um `description`, uma `inputSchema`e
no caso das ferramentas do toolbox, um `_meta.tool_configuration.require_approval` valor. O
Inspector oculta os cabeçalhos confidenciais quando os apresenta. Para mais
opções do Inspector, consulte [Inspecionar e depurar um servidor](../13-mcp-inspector/README.md).

## Passo 3: Listar ferramentas com Python

O [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) script inicia sessão com
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
, que reutiliza a sua `az login` sessão. Liga-se ao toolbox, lista todas as
ferramentas e apresenta o nome, a definição de aprovação e a descrição de cada ferramenta. Nunca
chama uma ferramenta nem apresenta o token.

Na pasta `16-foundry-toolbox/python` :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

O script lê `TOOLBOX_ENDPOINT` a partir do ambiente. Em alternativa, pode copiar
`.env.example` para `.env` e colar aí o endpoint; `.env` é ignorado pelo
Git. Se a variável não estiver definida, o script termina antes de iniciar sessão.

A parte principal do script envia o token num cabeçalho e solicita a lista de ferramentas:

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` permite que o cliente recorra ao handshake de ligação anterior quando
um servidor precisa dele. O script apresenta a versão do protocolo que o cliente
negociou realmente, para que possa ver qual foi utilizada pelo seu toolbox.

Exemplo de saída (apenas ilustrativo; os nomes, a versão e as descrições das suas ferramentas
serão diferentes):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Se `send_email` fosse utilizado por um agente, o código do agente teria de pedir ao
utilizador autorização antes de o chamar.

## Outras linguagens

A Microsoft mantém integrações do toolbox apenas para **Python e .NET** , por isso esta
lição não inclui exemplos em TypeScript, Java ou Rust. Para chamar um toolbox a partir de
outra linguagem, utilizaria um cliente MCP Streamable HTTP simples, obteria o seu próprio
token Entra para `https://ai.azure.com/.default`e implementaria por si o contrato de execução do agente alojado
contrato de execução
([Utilizar um toolbox com um agente alojado](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Estão previstos exemplos para outras linguagens assim que for possível apresentá-los sem
código de início de sessão personalizado.

## Resolução de problemas

| Sintoma | O que verificar |
| --- | --- |
| HTTP 401 | O token expirou ou utilizou o âmbito errado. Obtenha um token novo para `https://ai.azure.com/.default`. |
| HTTP 403 | Há duas verificações de acesso: a sua identidade ao chamar o toolbox e o toolbox ao chamar cada ferramenta a jusante. Verifique primeiro o projeto, a versão e a sua função; consulte [Autenticação do Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Nenhuma ferramenta ou menos ferramentas do que o esperado | Verifique o nome do toolbox e se a versão predefinida contém as ferramentas. No caso de ferramentas MCP, A2A ou OpenAPI, verifique as respetivas ligações e permissões. As ferramentas incorporadas ainda podem estar a ser aprovisionadas; aguarde alguns segundos e tente novamente. |
| As ferramentas da nova versão não aparecem | O endpoint do consumidor só disponibiliza a versão predefinida. [Promova a versão](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), ou teste-a com o endpoint de desenvolvimento. |
| Mais alguma coisa | Siga [Resolver problemas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) e [Diagnosticar falhas de deteção](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Nunca inclua tokens nos pedidos de suporte. |

## Verifique o que aprendeu

1. Qual é o endpoint MCP gerido: Foundry Toolkit ou Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit é a extensão do VS Code.*
2. Uma ferramenta está marcada como `require_approval=always`. A caixa de ferramentas recusará uma
   `tools/call` que ninguém aprovou? *Não. O código do seu agente tem de pedir ao utilizador
   primeiro.*
3. Porquê utilizar o endpoint do consumidor nos agentes? *Serve sempre, por predefinição, a
   versão, para que possa promover uma nova versão sem alterar o código do agente.*

## Resumo e próximo passo

Uma caixa de ferramentas Foundry reúne vários tipos de ferramentas num único endpoint MCP, com início de sessão através do
Microsoft Entra ID. Enumerou as respetivas ferramentas com o Inspector e o Python
sem executar nenhuma delas. Não se esqueça de [limpar](#clean-up-when-you-finish),
e depois voltar ao [percurso de aprendizagem](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->