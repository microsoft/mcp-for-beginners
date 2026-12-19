# Gateway de políticas em Python

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um gateway de políticas, um servidor MCP e um stub do fornecedor em loopback e, em seguida,
observe um cliente anfitrião espelhar cabeçalhos, elevar os âmbitos, transportar um trace e repetir em segurança uma
escrita cuja resposta se perdeu. Leia primeiro a [visão geral da lição](../../README.md) .

## Pré-requisitos e configuração

Utilize Python 3.13.17. Neste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

No macOS/Linux, ative com `source .venv/bin/activate` em vez disso.
A única versão fixada é a do MCP SDK 2.3.0. O laboratório também importa `mcp-types`, `httpx2`,
`uvicorn`, `starlette`, `pydantic`, `pyjwt`, e `opentelemetry-api`, que
são instalados por essa versão do SDK.

## Executar

```powershell
python -W error client.py
```

O cliente inicia o fornecedor, o servidor MCP e o gateway em portas de loopback disponíveis,
executa um percurso guiado e apresenta cinco linhas JSON. Compare-as
com o [resultado esperado](../../README.md#run-the-lab).

Para manter a pilha em execução e poder enviar os seus próprios pedidos, execute
`python gateway.py --port 8765`. Apresenta o URL do gateway e o emissor do laboratório,
e continua em execução até premir Ctrl+C. Noutro terminal, neste diretório, crie um
token de laboratório para esse gateway:

```powershell
python -c "import tokens; print(tokens.mint('alice', ['forecast:read'], audience='http://127.0.0.1:8765/mcp'))"
```

Envie-o como `Authorization: Bearer <token>` com os cabeçalhos de encaminhamento descritos na
lição. O gateway rejeita qualquer pedido que tenha um cabeçalho `Origin` ,
por isso utilize um cliente que não seja de navegador, como `curl`.

## Ficheiros

| Ficheiro | Conteúdo |
| --- | --- |
| `gateway.py` | O gateway de políticas, o `running_stack()` auxiliar e a falha de resposta perdida. |
| `server.py` | `MCPServer` com `get_forecast` e `book_slot`, o `BookingStore`e `ProviderStub`. |
| `client.py` | `HostClient`: espelhamento de cabeçalhos, elevação limitada de âmbitos, contexto de trace e novas tentativas seguras. |
| `tokens.py` | O emissor do laboratório: tokens HS256, hierarquia de âmbitos, consentimento e troca de códigos com `iss`. |
| `tracing.py` | W3C `traceparent` análise, filtragem de baggage e um registo de spans em memória. |
| `test_gateway.py` | 44 testes agrupados por critério. |

## Verificação

```powershell
python -W error -m unittest -v test_gateway
```

Espere 44 testes aprovados. São executados sem ligação à rede e associam-se apenas a `127.0.0.1` em
portas efémeras. `python -m pytest -q` executa os mesmos testes.

| Classe de teste | Critério |
| --- | --- |
| `RoutingHeaderTests` | `Mcp-Method`, `Mcp-Name`, e a versão do protocolo correspondem ao corpo; `tools/list` sem `Mcp-Name` passa. |
| `McpParamTests` | Uma `Region` anotação, anotações inválidas e incompatibilidades entre o cabeçalho/e o corpo. |
| `AuthorizationTests` | As falhas do emissor, do público-alvo, da expiração e da assinatura (401) são distintas das falhas de âmbito (403); os cabeçalhos nunca autorizam. |
| `StepUpTests` | Desafio, consentimento, união de âmbitos, uma tentativa, recusa, novas tentativas limitadas e RFC 9207 `iss`. |
| `TraceTests` | O mesmo ID de trace e as ligações parentais ao longo do fornecedor são mantidos `tracestate`, e os dados de baggage sensíveis são removidos. |
| `DroppedResponseTests` | Um novo ID de pedido com a mesma chave de operação cria uma reserva. |
| `DemoTests` | `client.py` apresenta o resultado documentado na lição. |

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->