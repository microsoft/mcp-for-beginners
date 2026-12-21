# Transmitir o progresso do MCP por HTTP

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um servidor e um cliente HTTP locais que reportam o progresso durante uma chamada de ferramenta.

## O que vai aprender

Receba notificações de progresso associadas ao pedido através de Streamable HTTP.
Estas notificações pertencem ao pedido da ferramenta que as desencadeou.

## Pré-requisitos

Utilize o CPython **3.13.17** e **mcp==2.3.0**.

## Configurar e executar

A partir deste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

No macOS ou Linux, ative com `source .venv/bin/activate`.
Num segundo terminal, utilizando o mesmo ambiente, execute `python client.py`.
O ponto de acesso é `http://127.0.0.1:8000/mcp`.
Espere receber relatórios de progresso crescentes `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, seguidos
pelos nomes dos ficheiros processados e pela mensagem `hello`.

## O que vai aprender

`process_files` simula trabalho; não lê ficheiros do disco.
`ctx.report_progress` envia notificações como Server-Sent Events (SSE) na
resposta HTTP POST. Uma rota FastAPI normal `/stream` não é uma implementação MCP
e não é utilizada aqui. O antigo `welcome.html` não é disponibilizado por
este exemplo.

O servidor não tem estado: cada pedido transporta o seu próprio contexto de protocolo. O
associa-se apenas ao endereço de loopback ((a máquina local)) e valida os cabeçalhos Host e Origin
para limitar os endereços e as origens do navegador que aceita.
O cliente utiliza descoberta moderna e metadados por pedido. Não envia
`initialize`, não utiliza um cabeçalho de sessão nem abre um fluxo GET autónomo.
Não ative `json_response=True` quando precisar de progresso transmitido em fluxo.
Esta lição local, sem autenticação, não se destina a uma implementação na Internet; consulte
a lição sobre autorização antes de expor um ponto de acesso a outros utilizadores.

Execute os [testes Python partilhados](../../../tests/python/README.md) a partir da
raiz do repositório. Verificam o progresso HTTP real, os cabeçalhos de encaminhamento e a versão com
erros e rejeições de Host/Origin.

Exemplos de código-fonte: [progresso do SDK](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
e [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Resolução de problemas

Se o cliente não conseguir estabelecer ligação, verifique se o servidor continua em execução no
primeiro terminal e se a porta 8000 já está a ser utilizada. Se as importações falharem,
ative o ambiente onde instalou os requisitos.

## Verifique o que aprendeu

O `process_files` lê ficheiros do disco? Não. Simula trabalho e comunica
o progresso relativo aos nomes fornecidos.

## Resumo

O cliente recebe progresso associado ao pedido enquanto o servidor HTTP local está em execução.

## A seguir

Continue com o [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->