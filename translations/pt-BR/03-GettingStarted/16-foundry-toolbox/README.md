# O que é o Foundry Toolbox?

**Opcional – requer nuvem.** Esta lição está fora da trilha gratuita para iniciantes.

**Nível:** Intermediário; opcional. **Estimativa de planejamento:** 15 minutos para as
etapas práticas, se você já tiver um toolbox; 30–45 minutos incluindo a
leitura. **Pré-requisito:** [Criar um cliente](../02-client/README.md),
[Inspecionar e depurar um servidor](../13-mcp-inspector/README.md)e
[Toolkit vs Toolbox vs bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Caminho opcional:** Depois de [Inspecionar e depurar um servidor](../13-mcp-inspector/README.md);
e depois retorne [ao caminho de aprendizado](../README.md#your-learning-path).

> [!WARNING]
> **Requer Azure (recursos pagos).** Você precisa de uma assinatura do Azure, de um projeto do
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> com um toolbox e um modelo implantado. Esses recursos podem gerar custos
> enquanto existirem. Pule esta lição se estiver seguindo a trilha gratuita
> para iniciantes; nada posterior no curso depende dela.

<!-- Separate callouts. -->

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Observação sobre o endpoint hospedado:** Esse alvo se aplica ao código local e às
ferramentas deste curso, não ao serviço hospedado da Microsoft. Esta lição não atesta qual revisão do MCP o endpoint Foundry Toolbox hospedado usa, e o curso não
testou esse endpoint em relação à
revisão `2026-07-28`. Antes de confiar em qualquer `2026-07-28`
comportamento, consulte a
[documentação do Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
e a versão do protocolo que seu cliente realmente negocia; o
[script da Etapa 3](#step-3-list-tools-with-python) a exibe. Acompanhe o progresso em
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Limpar ao terminar

Esta lição apenas lê dados de um toolbox, portanto não cria recursos. Se você
criou um toolbox ou projeto especificamente para esta lição, exclua-o depois para
parar de pagar por ele:

1. Limpe o token de acesso do seu shell (consulte [Etapa 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` no PowerShell ou `unset TOKEN` no bash.
2. Exclua o toolbox com a
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` versão 1.25 ou posterior com a `microsoft.foundry` extensão)ou exclua-o
   na guia Toolboxes do Foundry Toolkit:

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Depois que você excluir um toolbox, o endpoint dele deixará de funcionar.
3. Se você criou um grupo de recursos apenas para esta lição, exclua o grupo de recursos
   no portal do Azure ou execute `azd down` na pasta do projeto que
   o criou. `azd down` exclui permanentemente tudo nesse grupo de recursos,
   portanto, não execute esse comando em um projeto compartilhado ou existente. Consulte
   [Limpar recursos](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## O que você vai aprender

Ao final desta lição, você poderá:

- Explicar o que é um toolbox do Foundry e quais tipos de ferramentas ele pode agrupar.
- Descrever como os agentes se conectam a um toolbox.
- Entrar com o Microsoft Entra ID e listar as ferramentas de um toolbox com o MCP Inspector
  e com um cliente MCP para Python.
- Explicar por que `require_approval=always` não interrompe uma chamada de ferramenta por conta própria.

## Toolkit, Toolbox e bridge são coisas diferentes

**Foundry Toolkit** é uma extensão do VS Code. **Foundry Toolbox** é um endpoint MCP gerenciado
em um projeto do Foundry; é disso que trata esta lição. O
**MCP bridge** da [lição 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
é um padrão do curso em que seu próprio código passa ferramentas MCP para um agente. Consulte
a [tabela comparativa](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) e o
glossário [do](../../00-Introduction/glossary.md#foundry-toolbox).

## O que é um toolbox?

Um [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
é um conjunto selecionado de ferramentas que o Foundry expõe por meio de **um único endpoint compatível com MCP
endpoint**. Você o cria uma vez em um projeto do Foundry, e qualquer agente ou cliente MCP
com acesso pode descobrir e usar as ferramentas. As credenciais de cada ferramenta ficam
nas conexões do projeto, não no código do seu agente.

Cada alteração em um toolbox cria uma **versão**. imutável. A primeira versão
torna-se a `default_version`versão padrão; as versões posteriores precisam ser promovidas para que os agentes
possam vê-las.

### Tipos de ferramentas que um toolbox pode agrupar

De acordo com a [lista de ferramentas compatíveis](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
um toolbox pode combinar:

- [servidores MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  incluindo [servidores MCP gerenciados com tecnologia de namespaces de conectores](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Versão prévia**)
- [ferramentas OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [ferramentas de agente para agente (A2A) ferramentas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Pesquisa na Web](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), interpretador de código, pesquisa de arquivos e navegador
  automação, Fabric IQ, Work IQ e a ferramenta de lembretes
- [Pesquisa de ferramentas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  que adiciona `tool_search` e `call_tool` auxiliares para toolboxes grandes
- [Habilidades](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Versão prévia**)

Algumas ferramentas de agente não podem ser incluídas em um toolbox, como
[chamada de funções](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Nem todo tipo de ferramenta está disponível em todas as regiões ou com todos os modelos.

## Como um toolbox se conecta aos agentes

O toolbox é um servidor MCP acessado por HTTP Streamable. Os chamadores enviam um
token bearer do Microsoft Entra para o escopo `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Descrição textual alternativa:* um agente ou cliente MCP envia solicitações MCP com um token do Entra
para um endpoint do toolbox. O toolbox encaminha cada chamada ao servidor MCP, à ferramenta OpenAPI, ao agente A2A ou à ferramenta interna correspondente, usando as credenciais
armazenadas nas conexões do projeto.
As formas mais comuns de se conectar:

Agentes hospedados:

- **Agentes hospedados** com as integrações mantidas pela Microsoft para
  [Python e .NET](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (consulte [agentes hospedados](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** com [Usar o Foundry Toolbox com LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Qualquer cliente MCP**, como o MCP Inspector ou o cliente Python desta
  lição, para verificar quais ferramentas um toolbox expõe.

Um toolbox tem dois [padrões de endpoint](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Função | Endpoint | Use para |
| --- | --- | --- |
| Consumidor | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Conectar agentes; sempre atende à `default_version` |
| Desenvolvedor | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Testar uma versão específica antes de promovê-la |

`{project_endpoint}` tem o formato
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### A aprovação é responsabilidade do seu agente

Um toolbox pode marcar uma ferramenta como `require_approval=always`. O endpoint **não
bloqueia chamadas** `tools/call` à ferramenta: um agente ainda pode chamá-la sem que ninguém
seja consultado. O código do próprio agente deve mostrar ao usuário o nome da ferramenta e os
argumentos, aguardar uma confirmação e só então fazer a chamada. Um prompt de sistema, por si só,
não impõe isso. Consulte
[Impor a aprovação de ferramentas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
as orientações sobre aprovação em [Adicionar um LLM ao seu cliente](../03-llm-client/README.md),
e a aprovação tipada da`yes` lição 5.13
[A listagem de ferramentas não as executa. Os exemplos desta lição apenas listam ferramentas.](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Antes de começar

## Você precisa de:

Um projeto existente do Foundry que já tenha um toolbox. Para criar um, siga

- Criar e gerenciar um toolbox
  [ou o](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  guia de início rápido do toolbox [A](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- função Foundry User **no projeto** pré-requisitos
  ([A](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- CLI do Azure [com sessão iniciada](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  no locatário que possui o projeto. `az login` Node.js 26.14.0 LTS para o MCP Inspector e Python 3.13 para o cliente Python.
- Obter o endpoint do toolbox

### Use o endpoint de

consumidor **. Uma das opções:** No VS Code, selecione

- Foundry Toolkit **na Barra de Atividades. Em** Meus Recursos
  **, expanda seu projeto e, em seguida,**, Ferramentas **Na guia**. Toolboxes **, copie o valor da coluna**
  URL do endpoint **.** Ou execute
- e monte a URL a partir do `azd ai toolbox show <toolbox-name>` padrão de consumidor acima.
  Armazene-o em uma variável de ambiente. No PowerShell:

No bash:

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

Etapa 1: entrar e obter um token

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## O Inspector precisa de um token bearer. Obtenha um token Entra de curta duração para o Foundry e

armazene-o em uma variável de ambiente. Nunca coloque um token na URL.
PowerShell:

bash:

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

Trate o token como uma senha. Não o exiba, compartilhe nem faça commit dele.

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Tokens digitados na linha de comando podem acabar no histórico do shell ou nas listas
> de processos; portanto, limpe a variável quando terminar
> consulte (Limpar
> [Etapa 2: listar ferramentas com o MCP Inspector](#clean-up-when-you-finish)).

## Execute a CLI fixada do Inspector no toolbox. Ela envia

e `tools/list` exibe o resultado.
PowerShell:

bash:

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

Cada ferramenta no resultado tem um

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

, um `name`, uma `description`e, `inputSchema`para ferramentas do toolbox, um
valor. O `_meta.tool_configuration.require_approval` Inspector oculta cabeçalhos confidenciais ao exibi-los. Para ver mais opções do Inspector,
consulte
Inspecionar e depurar um servidor [Etapa 3: listar ferramentas com Python](../13-mcp-inspector/README.md).

## O

script entra usando [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) , que reutiliza sua
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
sessão. Ele se conecta ao toolbox, lista todas as `az login` ferramentas e exibe o nome, a configuração de aprovação e a descrição de cada uma. Ele nunca
chama uma ferramenta nem exibe o token.
Na pasta

: `16-foundry-toolbox/python` O script lê

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

do ambiente. Você também pode copiar `TOOLBOX_ENDPOINT` para
`.env.example` e colar o endpoint ali; `.env` é ignorado pelo `.env` Git. Se a variável não estiver definida, o script será encerrado antes de iniciar a sessão.
O núcleo do script envia o token como cabeçalho e solicita as ferramentas:

permite que o cliente recorra ao handshake de conexão mais antigo quando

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

`mode="auto"` um servidor precisar dele. O script exibe a versão do protocolo que o cliente realmente
negociou, para que você possa ver qual versão seu toolbox usou.
Exemplo de saída

apenas ilustrativo; os nomes das ferramentas, a versão e as descrições (serão diferentes
Se):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

fosse usada por um agente, o código do agente precisaria pedir ao `send_email` usuário antes de chamá-la.
Outras linguagens

## A Microsoft mantém integrações do toolbox apenas para

Python e .NET **, então esta** lição não inclui exemplos em TypeScript, Java ou Rust. Para chamar um toolbox usando
outra linguagem, você usaria um cliente MCP Streamable HTTP comum, obteria seu próprio
token do Entra para
e implementaria por conta própria o contrato de execução do `https://ai.azure.com/.default`agente hospedado
.
([Usar um toolbox com um agente hospedado](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Exemplos para outras linguagens estão planejados para quando isso puder ser demonstrado sem
código de autenticação personalizado.

## Solução de problemas

| Sintoma | O que verificar |
| --- | --- |
| HTTP 401 | O token expirou ou usou o escopo errado. Obtenha um novo token para `https://ai.azure.com/.default`. |
| HTTP 403 | Há duas verificações de acesso: sua identidade ao chamar o toolbox e o toolbox ao chamar cada ferramenta downstream. Primeiro, verifique o projeto, a versão e sua função; consulte [Autenticação do Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Nenhuma ferramenta ou menos ferramentas do que o esperado | Verifique o nome do toolbox e se a versão padrão contém as ferramentas. Para ferramentas MCP, A2A ou OpenAPI, verifique as conexões e permissões. As ferramentas internas ainda podem estar sendo provisionadas; aguarde alguns segundos e tente novamente. |
| As ferramentas de uma nova versão não aparecem | O endpoint do consumidor disponibiliza apenas a versão padrão. [Promova a versão](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), ou teste-a com o endpoint do desenvolvedor. |
| Mais alguma coisa | Siga [Solucionar problemas](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) e [Diagnosticar falhas de descoberta](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). Nunca inclua tokens em solicitações de suporte. |

## Verifique seu entendimento

1. Qual é o endpoint MCP gerenciado: Foundry Toolkit ou Foundry Toolbox?
   *Foundry Toolbox. Foundry Toolkit é a extensão do VS Code.*
2. Uma ferramenta está marcada como `require_approval=always`. A toolbox recusará uma
   `tools/call` que ninguém aprovou? *Não. O código do seu agente precisa pedir ao usuário
   primeiro.*
3. Por que usar o endpoint do consumidor em agentes? *Ele sempre disponibiliza a versão padrão
   Assim, você pode promover uma nova versão sem alterar o código do agente.*

## Resumo e próxima etapa

O Foundry Toolbox reúne vários tipos de ferramentas por trás de um endpoint MCP autenticado
com o Microsoft Entra ID. Você listou as ferramentas com o Inspector e o Python
sem executar nenhuma delas. Lembre-se de [limpar](#clean-up-when-you-finish),
depois volte para [o caminho de aprendizagem](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->