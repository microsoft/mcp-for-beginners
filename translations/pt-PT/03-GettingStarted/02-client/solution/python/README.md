# Cliente Python MCP

Esta lição tem como referência a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um cliente que inicia e comunica com um servidor MCP local.

## O que vai aprender

Descubra as capacidades do servidor, leia um recurso e invoque uma ferramenta.

## Pré-requisitos

Utilize CPython **3.13.17** e **mcp==2.3.0**.

## Configurar e executar

A partir deste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

No macOS ou Linux, ative com `source .venv/bin/activate`.
O cliente inicia `server.py` através de stdio com `sys.executable`, descobre
o servidor, lista ferramentas e recursos, lê `greeting://World`, e invoca
`add(1, 7)`. O resultado da ferramenta é `{"result": 8}`.
Stdio significa que os processos trocam mensagens através da entrada e saída padrão;
`sys.executable` identifica o interpretador Python que executa o cliente.

## O que vai aprender

`Client(..., mode="2026-07-28")` impede o recurso automático a um
handshake legado (uma troca inicial para negociar o protocolo). O modo fixo mantém em cache um
resultado sintético de descoberta: um valor gerado
localmente, em vez de recebido do servidor. Como resultado,
`session.discover()` pode devolver um resultado sem contactar o servidor. O cliente
utiliza explicitamente `send_discover("2026-07-28")`, valida `DiscoverResult`, e
adota o resultado devolvido para pedidos subsequentes.
Os objetos de resultado tipados expõem `.tools`, `.resources`, e `.resource_templates`;
não são listas simples.

A partir da raiz do repositório, execute os
[testes Python partilhados](../../../tests/python/README.md).
Também executam o cliente a partir de um diretório de trabalho diferente.

Para um exercício opcional de consulta de código local, consulte
[consulta de código através de stdio](./code-lookup/README.md). Explora a diferença
entre selecionar uma pasta, as permissões do processo e a exposição de dados ao modelo.

Padrão de origem: [transportes de cliente do SDK oficial](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Resolução de problemas

Se o cliente não conseguir importar `mcp`, ative o ambiente onde instalou
os requisitos. Se a descoberta falhar, verifique a saída de erro e confirme que os ficheiros do
cliente e do servidor estão presentes neste diretório da solução.

## Verifique o que aprendeu

Porque é que este cliente envia um pedido de descoberta explícito? Só o modo fixo pode
devolver um resultado sintético em cache em vez de contactar o servidor.

## Resumo

O cliente inicia um servidor, descobre as respetivas capacidades e invoca uma ferramenta.

## O que se segue

Continue com a lição sobre o [cliente LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->