# Testar e depurar

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermédio. **Estimativa de planeamento:** 45–90 minutos, sem contar a configuração.
**Pré-requisito:** [Inspector](../13-mcp-inspector/README.md) e a etapa de segurança
descrita no [percurso de aprendizagem](../README.md#your-learning-path).

**Percurso:**
[Anterior: Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Seguinte: Implementação](../09-deployment/README.md).

Antes de começar a testar o seu servidor MCP, é importante compreender as ferramentas disponíveis e as melhores práticas de depuração. Testes eficazes garantem que o servidor se comporta como esperado e ajudam a identificar e resolver problemas rapidamente. A secção seguinte descreve as abordagens recomendadas para validar a sua implementação MCP.

## Descrição geral

Esta lição aborda como escolher a abordagem de teste adequada e a ferramenta de teste mais eficaz.

O [controlo upstream fixado](../../.github/conformance/README.md) testa agora
ambas as funções: 37 cenários obrigatórios do servidor e 32 cenários obrigatórios do cliente do Python SDK
cenários, com controlos negativos e provas de comunicação retidas. Um
trabalho de servidor com baseline continua a comunicar as falhas conhecidas; não é uma verificação de
conformidade sem falhas. O controlo do cliente não tem baseline de falhas, e a exceção documentada para
mock legado não constitui prova de comunicação de julho.

## Objetivos de aprendizagem

No final desta lição, será capaz de:

- Descrever várias abordagens de teste.
- Utilizar diferentes ferramentas para testar o seu código de forma eficaz.


## Testar servidores MCP

O MCP disponibiliza ferramentas para ajudar a testar e depurar os seus servidores:

- **MCP Inspector**: Uma ferramenta de linha de comandos que pode ser executada tanto como ferramenta CLI como ferramenta visual.
- **Testes manuais**: Pode utilizar uma ferramenta como o curl para fazer pedidos Web, mas qualquer ferramenta capaz de executar HTTP serve.
- **Testes unitários**: É possível utilizar a sua estrutura de testes preferida para testar as funcionalidades do servidor e do cliente.

### Utilizar o MCP Inspector

O Inspector foi desenvolvido com Node.js. O `npx` comando pode transferir um pacote
quando este ainda não estiver disponível localmente; o npm poderá colocar o pacote transferido em cache.

O [MCP Inspector](https://github.com/modelcontextprotocol/inspector) ajuda a:

- **Detetar capacidades do servidor**: Detetar automaticamente os recursos, as ferramentas e os prompts disponíveis
- **Testar a execução de ferramentas**: Experimentar diferentes parâmetros e ver as respostas em tempo real
- **Ver metadados do servidor**: Examinar informações, esquemas e configurações do servidor

Compile o [servidor TypeScript inicial](../01-first-server/solution/typescript/README.md)
e execute o seguinte comando no respetivo diretório:

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

O comando inicia o Inspector e o servidor local selecionado. Siga a
ligação apresentada para aceder à interface Web, selecione a era moderna do protocolo e
ligue-se para inspecionar as ferramentas, os recursos e os prompts do servidor.

A imagem seguinte mostra o Inspector 0.10.2 antes de ligar um servidor local;
a interface atual poderá ser diferente.

![Versão anterior do Inspector a mostrar um servidor Node stdio desligado.](../../../../translated_images/pt-PT/connect.141db0b2bd05f096.webp)

Também pode executar esta ferramenta no modo CLI; nesse caso, adicione o `--cli` atributo. Eis um exemplo de execução da ferramenta no modo «CLI», que apresenta todas as ferramentas do servidor:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Se o registo npm não encontrar o Inspector 2.18.0, utilize as
[instruções para compilar a partir do código-fonte](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
como alternativa apenas de CLI.

### Testes manuais

Além de executar a ferramenta Inspector para testar as capacidades do servidor, outra abordagem semelhante consiste em executar um cliente capaz de utilizar HTTP, como o curl, por exemplo.

Os pedidos HTTP modernos são independentes. Não existe handshake de inicialização nem
ID de sessão do protocolo. Inicie o [servidor TypeScript básico com autenticação](../11-simple-auth/code/basic/typescript/README.md)
em `http://127.0.0.1:8000/mcp`definindo `MCP_TOKEN` um segredo gerado localmente
em ambas as shells. O exemplo Bash seguinte utiliza curl; no PowerShell,
utilize `curl.exe` e a sintaxe correspondente para variáveis de ambiente.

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

Os resultados de comunicação bem-sucedidos contêm `resultType: "complete"`. A deteção e as listas
também incluem metadados de cache, como `ttlMs` e `cacheScope`. Os métodos de conveniência do Inspector e do SDK
podem normalizar estes campos e removê-los: inspecione as respostas em bruto
ao validar o contrato de comunicação. As revisões não suportadas devolvem o erro
`-32022`. A ausência de credenciais devolve HTTP 401; Hosts e Origins rejeitados
devolvem 403. O exemplo não disponibiliza um fluxo GET autónomo.

Utilize a [suite de protocolos automatizada para JS/e TS](../tests/javascript/README.md) para
verificar estes contratos de forma reproduzível, sem credenciais na cloud.

### Testes unitários

Crie testes unitários para as suas ferramentas e recursos, para garantir que funcionam como esperado. Eis um exemplo de código de teste.
Instale os [requisitos partilhados de teste do Python](../tests/python/README.md),
guarde este exemplo como `test_example.py`e execute-o no mesmo ambiente:

```sh
python -m pytest -q test_example.py
```

Uma execução bem-sucedida comunica que foi executado um teste.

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

- Utiliza a estrutura pytest, que permite criar testes como funções e utilizar instruções assert.
- Cria um servidor MCP com uma `add` ferramenta.
- Utiliza a instrução `assert` para verificar se determinadas condições são cumpridas.

Para ver mais exemplos, consulte os [testes dos métodos de listagem do Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

Com o ficheiro acima, pode testar o seu próprio servidor para garantir que as capacidades são criadas como esperado.

Todos os principais SDK têm secções de testes semelhantes, pelo que pode adaptá-las ao runtime escolhido.

### Três ferramentas, três perguntas

Um resultado positivo de uma ferramenta não responde à pergunta de outra ferramenta:

| Prova | Pergunta a que responde | O que não comprova |
| --- | --- | --- |
| Uma chamada bem-sucedida no Inspector 2.18.0 | Este cliente consegue aceder a este servidor e obter um resultado? | Que revisão do protocolo foi executada ou como o servidor trata entradas inválidas |
| Uma restauração de pacote | A versão fixada do SDK foi instalada? | Que o código utiliza a API moderna ou negoceia `2026-07-28` |
| Um cenário de conformidade upstream aprovado | O servidor cumpre um requisito específico da especificação? | Que as suas ferramentas estão corretas ou que os cenários que não executou são aprovados |

Este repositório executa um controlo de conformidade upstream fixado no CI. O
[guia do controlo de conformidade](../../.github/conformance/README.md) indica a versão exata do
pacote, o commit e os cenários, e inclui um servidor deliberadamente defeituoso
que tem de fazer com que o trabalho falhe. Utilize-o como modelo para o seu próprio CI: fixe a
suite, registe os cenários executados e mantenha uma fixture negativa.

## Verifique a sua compreensão

Por que motivo deve testar um argumento inválido de uma ferramenta? Isso verifica se uma entrada inválida produz um
erro em vez de ser confundida com um resultado bem-sucedido.

## Resumo

Utilize o Inspector para exploração interativa, HTTP em bruto para detalhes da comunicação e
testes automatizados para verificações reproduzíveis.

## Exemplos 

- [Calculadora Java](../samples/java/calculator/README.md)
- [Calculadora .NET](../samples/csharp/README.md)
- [Calculadora JavaScript](../samples/javascript/README.md)
- [Calculadora TypeScript](../samples/typescript/README.md)
- [Calculadora Python](../samples/python/README.md)

## Recursos adicionais

- [Python SDK](https://github.com/modelcontextprotocol/python-sdk)

## O que se segue

- Seguinte: [Implementação](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->