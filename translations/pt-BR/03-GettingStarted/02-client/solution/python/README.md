# Cliente MCP para Python

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um cliente que inicia e se comunica com um servidor MCP local.

## O que você vai aprender

Descubra os recursos do servidor, leia um recurso e chame uma ferramenta.

## Pré-requisitos

Use o CPython **3.13.17** e **mcp==2.3.0**.

## Configurar e executar

Neste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

No macOS ou Linux, ative com `source .venv/bin/activate`.
O cliente inicia `server.py` via stdio com `sys.executable`, descobre
o servidor, lista ferramentas e recursos, lê `greeting://World`e chama
`add(1, 7)`. O resultado da ferramenta é `{"result": 8}`.
Stdio significa que os processos trocam mensagens por meio da entrada e saída padrão;
`sys.executable` identifica o interpretador Python que executa o cliente.

## O que você aprende

`Client(..., mode="2026-07-28")` impede o fallback automático para um
handshake (uma troca inicial de negociação de protocolo). O modo fixado armazena em cache um
resultado sintético de descoberta: um valor gerado
localmente, em vez de recebido do servidor. Como resultado,
`session.discover()` pode retornar sem contatar o servidor. O cliente
usa explicitamente `send_discover("2026-07-28")`, valida `DiscoverResult`e
adota o resultado retornado para solicitações subsequentes.
Objetos de resultado tipados expõem `.tools`, `.resources`, e `.resource_templates`;
eles não são listas simples.

Na raiz do repositório, execute os
[testes compartilhados do Python](../../../tests/python/README.md).
Eles também executam o cliente a partir de um diretório de trabalho diferente.

Para um exercício opcional de consulta local de código, consulte
[consulta de código via stdio](./code-lookup/README.md). Ele explora a diferença
entre selecionar uma pasta, as permissões do processo e a exposição de dados do modelo.

Padrão de origem: [transportes oficiais do cliente do SDK](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Solução de problemas

Se o cliente não conseguir importar `mcp`, ative o ambiente em que você instalou
os requisitos. Se a descoberta falhar, verifique a saída de erro e confirme que os
arquivos do cliente e do servidor estão presentes neste diretório da solução.

## Verifique sua compreensão

Por que este cliente envia uma solicitação explícita de descoberta? Só o modo fixado pode
retornar um resultado sintético armazenado em cache em vez de contatar o servidor.

## Resumo

O cliente inicia um servidor, descobre seus recursos e chama uma ferramenta.

## Próximos passos

Continue com a [lição sobre cliente LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->