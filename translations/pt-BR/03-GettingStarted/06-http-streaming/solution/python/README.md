# Transmita o progresso do MCP por HTTP

Esta lição tem como alvo a [especificação do MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um servidor e cliente HTTP locais que informam o progresso durante uma chamada de ferramenta.

## O que você vai aprender

Receba notificações de progresso com escopo da solicitação por HTTP Streamable.
Essas notificações pertencem à solicitação da ferramenta que as acionou.

## Pré-requisitos

Use CPython **3.13.17** e **mcp==2.3.0**.

## Configurar e executar

Neste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

No macOS ou Linux, ative com `source .venv/bin/activate`.
Em um segundo terminal, usando o mesmo ambiente, execute `python client.py`.
O endpoint é `http://127.0.0.1:8000/mcp`.
Espere receber relatórios de progresso crescentes `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, seguidos
pelos nomes dos arquivos processados e pela mensagem `hello`.

## O que você aprende

`process_files` simula o trabalho; não lê arquivos do disco.
`ctx.report_progress` envia notificações como Server-Sent Events (SSE) na
resposta HTTP POST. Uma rota comum do FastAPI `/stream` não é uma implementação do MCP
e não é usada aqui. O antigo `welcome.html` não é servido por
este exemplo.

O servidor não mantém estado: cada solicitação traz seu próprio contexto de protocolo. Ele
se vincula apenas ao loopback (a máquina local) e valida os
cabeçalhos Host e Origin para limitar quais endereços e origens de navegador aceita.
O cliente usa descoberta moderna e metadados por solicitação. Ele não envia
`initialize`, não usa um cabeçalho de sessão nem abre um fluxo GET independente.
Não habilite `json_response=True` quando precisar de progresso transmitido em fluxo.
Esta lição local e sem autenticação não é uma implantação para a internet; continue para
a lição sobre autorização antes de expor um endpoint a outros usuários.

Execute os [testes compartilhados do Python](../../../tests/python/README.md) a partir da
raiz do repositório. Eles verificam o progresso HTTP real, os cabeçalhos de roteamento e erros de versão
e valores de Host rejeitados/Origin.

Padrões de código-fonte: [progresso do SDK](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
e [HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Solução de problemas

Se o cliente não conseguir se conectar, verifique se o servidor ainda está em execução no
primeiro terminal e se a porta 8000 não está em uso. Se as importações falharem,
ative o ambiente em que você instalou os requisitos.

## Teste sua compreensão

O `process_files` lê arquivos do disco? Não. Ele simula o trabalho e informa
o progresso para os nomes fornecidos.

## Resumo

O cliente recebe progresso com escopo da solicitação enquanto o servidor HTTP local está em execução.

## Próximos passos

Continue com [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->