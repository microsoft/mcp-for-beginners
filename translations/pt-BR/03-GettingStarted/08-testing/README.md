# Testes e depuração

Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermediário. **Estimativa de planejamento:** 45–90 minutos, sem incluir a configuração.
**Pré-requisito:** [Inspector](../13-mcp-inspector/README.md) e a etapa de segurança
descrita no [caminho de aprendizagem](../README.md#your-learning-path).

**Jornada:**
[Anterior: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Próximo: Implantação](../09-deployment/README.md).

Antes de começar a testar seu servidor MCP, é importante entender as ferramentas disponíveis e as práticas recomendadas para depuração. Testes eficazes garantem que seu servidor se comporte como esperado e ajudam você a identificar e resolver problemas rapidamente. A seção a seguir descreve abordagens recomendadas para validar sua implementação MCP.

## Visão geral

Esta lição aborda como escolher a abordagem de teste adequada e a ferramenta de teste mais eficaz.

O [gate upstream fixado](../../.github/conformance/README.md) agora exercita
ambas as funções: 37 cenários obrigatórios de servidor e 32 cenários obrigatórios de cliente do SDK Python
com controles negativos e evidências de protocolo preservadas. Uma
execução de servidor com baseline ainda relata as falhas conhecidas; ela não é uma
aprovação de conformidade limpa. O gate do cliente não tem baseline de falhas, e sua exceção documentada para mocks legados não constitui evidência de protocolo de julho.
A exceção documentada para mocks legados não constitui evidência de protocolo de julho.

## Objetivos de aprendizagem

Ao final desta lição, você será capaz de:

- Descrever várias abordagens de teste.
- Usar diferentes ferramentas para testar seu código com eficácia.


## Testando servidores MCP

O MCP fornece ferramentas para ajudar você a testar e depurar seus servidores:

- **MCP Inspector**: Uma ferramenta de linha de comando que pode ser executada tanto como CLI quanto como ferramenta visual.
- **Testes manuais**: Você pode usar uma ferramenta como curl para fazer solicitações da Web, mas qualquer ferramenta capaz de executar HTTP serve.
- **Testes de unidade**: É possível usar a estrutura de testes de sua preferência para testar os recursos do servidor e do cliente.

### Usando o MCP Inspector

O Inspector foi criado com Node.js. O `npx` comando pode baixar um pacote
quando ele ainda não estiver disponível localmente; o npm pode armazenar em cache o pacote baixado.

O [MCP Inspector](https://github.com/modelcontextprotocol/inspector) ajuda você a:

- **Descobrir os recursos do servidor**: Detectar automaticamente os recursos, as ferramentas e os prompts disponíveis
- **Testar a execução de ferramentas**: Experimentar diferentes parâmetros e ver as respostas em tempo real
- **Visualizar metadados do servidor**: Examinar informações, esquemas e configurações do servidor

Crie o [servidor inicial em TypeScript](../01-first-server/solution/typescript/README.md)
e execute o seguinte comando no diretório dele:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

O comando inicia o Inspector e o servidor local selecionado. Acesse o
link exibido para abrir a interface Web, selecione a era moderna do protocolo e
conecte-se para inspecionar as ferramentas, os recursos e os prompts do servidor.

A imagem a seguir mostra o Inspector 0.10.2 antes de conectar um servidor local;
a interface atual pode ser diferente.

![Versão anterior do Inspector mostrando um servidor Node stdio desconectado.](../../../../translated_images/pt-BR/connect.141db0b2bd05f096.webp)

Você também pode executar esta ferramenta no modo CLI; nesse caso, adicione o `--cli` atributo. Veja um exemplo de execução da ferramenta no modo "CLI", que lista todas as ferramentas do servidor:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Se o registro do npm não encontrar o Inspector 2.18.0, use as
[instruções para compilar a partir do código-fonte](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
como alternativa somente de CLI.

### Testes manuais

Além de executar a ferramenta Inspector para testar os recursos do servidor, outra abordagem semelhante é executar um cliente capaz de usar HTTP, como o curl, por exemplo.

As solicitações HTTP modernas são independentes. Não há handshake de inicialização nem
ID de sessão de protocolo. Inicie o [servidor TypeScript básico com autenticação](../11-simple-auth/code/basic/typescript/README.md)
em `http://127.0.0.1:8000/mcp`, definindo `MCP_TOKEN` como um segredo gerado localmente
nos dois terminais. O exemplo Bash a seguir usa curl; no PowerShell,
use `curl.exe` e a sintaxe correspondente para variáveis de ambiente.

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

Resultados de protocolo bem-sucedidos contêm `resultType: "complete"`. A descoberta e as listas
também incluem metadados de cache, como `ttlMs` e `cacheScope`. Os métodos de conveniência do Inspector e do SDK
podem normalizar esses campos e removê-los: inspecione as respostas brutas
ao validar o contrato de protocolo. Revisões sem suporte retornam o erro
`-32022`. Credenciais ausentes retornam HTTP 401; Hosts e Origins rejeitados
retornam 403. O exemplo não expõe um fluxo GET independente.

Use a [suíte de protocolo automatizada para JS/e TS](../tests/javascript/README.md) para
verificar esses contratos de forma reproduzível, sem credenciais de nuvem.

### Testes de unidade

Crie testes de unidade para suas ferramentas e recursos para garantir que funcionem como esperado. Veja um exemplo de código de teste.
Instale os [requisitos compartilhados para testes em Python](../tests/python/README.md),
salve este exemplo como `test_example.py`e execute-o no mesmo ambiente:

```sh
python -m pytest -q test_example.py
```

Uma execução bem-sucedida informa um teste.

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

O código anterior faz o seguinte:

- Usa a estrutura pytest, que permite criar testes como funções e usar instruções assert.
- Cria um servidor MCP com uma `add` ferramenta.
- Usa a `assert` instrução para verificar se determinadas condições são satisfeitas.

Para ver mais exemplos, consulte os [testes de métodos de lista do SDK Python](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

Com o arquivo acima, você pode testar seu próprio servidor para garantir que os recursos sejam criados conforme esperado.

Todos os principais SDKs têm seções de teste semelhantes, então você pode adaptá-las ao ambiente de execução escolhido.

### Três ferramentas, três perguntas

Um resultado positivo de uma ferramenta não responde à pergunta de outra:

| Evidência | Pergunta respondida | O que isso não comprova |
| --- | --- | --- |
| Uma chamada bem-sucedida no Inspector 2.18.0 | Este cliente consegue se conectar a este servidor e obter um resultado uma vez? | Qual revisão do protocolo foi executada ou como o servidor lida com entradas inválidas |
| Uma restauração de pacote | A versão fixada do SDK foi instalada? | Que o código usa a API moderna ou negocia `2026-07-28` |
| Um cenário de conformidade upstream aprovado | O servidor atende a um requisito específico da especificação? | Que suas ferramentas estejam corretas ou que os cenários que você não executou sejam aprovados |

Este repositório executa um gate de conformidade upstream fixado na CI. O
[guia do gate de conformidade](../../.github/conformance/README.md) especifica a
versão exata do pacote, o commit e os cenários, e inclui um servidor deliberadamente quebrado que deve fazer o job falhar. Use-o como modelo para sua própria CI: fixe a
suíte, registre quais cenários foram executados e mantenha um fixture negativo.
Mantenha um fixture negativo.

## Verifique sua compreensão

Por que testar um argumento de ferramenta inválido? Isso verifica se uma entrada inválida produz um
erro em vez de ser confundida com um resultado bem-sucedido.

## Resumo

Use o Inspector para exploração interativa, HTTP bruto para detalhes de protocolo e
testes automatizados para verificações reproduzíveis.

## Exemplos 

- [Calculadora em Java](../samples/java/calculator/README.md)
- [Calculadora em .NET](../samples/csharp/README.md)
- [Calculadora em JavaScript](../samples/javascript/README.md)
- [Calculadora em TypeScript](../samples/typescript/README.md)
- [Calculadora em Python](../samples/python/README.md)

## Recursos adicionais

- [SDK Python](https://github.com/modelcontextprotocol/python-sdk)

## O que vem a seguir

- Próximo: [Implantação](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->