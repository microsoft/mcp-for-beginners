# Política de gateway em Python

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um gateway de políticas, um servidor MCP e um stub de provedor em loopback e, em seguida,
observe um cliente host espelhar cabeçalhos, elevar escopos, transportar um rastreamento e repetir uma
gravação perdida com segurança. Leia a [visão geral da lição](../../README.md) primeiro.

## Pré-requisitos e configuração

Use Python 3.13.17. Neste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

No macOS/Linux, ative com `source .venv/bin/activate` em vez disso.
A única versão fixada é MCP SDK 2.3.0. O laboratório também importa `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`, e `opentelemetry-api`, que
essa versão do SDK instala.

## Executar

```powershell
python -W error client.py
```

O cliente inicia o provedor, o servidor MCP e o gateway em portas
loopback livres, executa uma demonstração e imprime cinco linhas JSON. Compare-as
com a [saída esperada](../../README.md#run-the-lab).

Para manter a pilha em execução para que você possa enviar suas próprias solicitações, execute
`python gateway.py --port 8765`. Ele imprime a URL do gateway e o emissor do laboratório,
e executa até você pressionar Ctrl+C. Em outro terminal neste diretório, gere um
token de laboratório para esse gateway:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Envie-o como `Authorization: Bearer <token>` com os cabeçalhos de roteamento que a
lição descreve. O gateway rejeita qualquer solicitação que tenha um `Origin` cabeçalho,
então use um cliente que não seja de navegador, como `curl`.

## Arquivos

| Arquivo | Conteúdo |
| --- | --- |
| `gateway.py` | O gateway de políticas, o `running_stack()` auxiliar e a falha de resposta descartada. |
| `server.py` | `MCPServer` com `get_forecast` e `book_slot`, o idempotente `BookingStore`e `ProviderStub`. |
| `client.py` | `HostClient`: espelhamento de cabeçalhos, elevação limitada de escopo, contexto de rastreamento e novas tentativas seguras. |
| `tokens.py` | O emissor do laboratório: tokens HS256, hierarquia de escopos, consentimento e troca de código com `iss`. |
| `tracing.py` | W3C `traceparent` análise, filtragem de baggage e um registro de spans em memória. |
| `test_gateway.py` | 44 testes agrupados por critério. |

## Verificação

```powershell
python -W error -m unittest -v test_gateway
```

Espere 44 testes aprovados. Eles são executados offline e se vinculam apenas a `127.0.0.1` em
portas efêmeras. `python -m pytest -q` executa os mesmos testes.

| Classe de teste | Critério |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, e a versão do protocolo correspondem ao corpo; `tools/list` sem `Mcp-Name` passa. |
| `McpParamTests` | Uma `Region` anotação válida, anotações inválidas e incompatibilidades de cabeçalho/e corpo. |
| `AuthorizationTests` | Falhas de emissor, público, expiração e assinatura (401) são separadas das falhas de escopo (403); cabeçalhos nunca autorizam. |
| `StepUpTests` | Desafio, consentimento, união de escopos, uma nova tentativa, recusa, novas tentativas limitadas e RFC 9207 `iss`. |
| `TraceTests` | Mesmo ID de rastreamento e links de pai propagados pelo provedor, mantendo `tracestate`, bagagem sensível descartada. |
| `DroppedResponseTests` | Um novo ID de solicitação com a mesma chave de operação cria uma reserva. |
| `DemoTests` | `client.py` imprime a saída documentada na lição. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->