# Servidor stdio Python de baixo nível

Esta lição tem como alvo [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Explore um servidor que processa solicitações de ferramentas MCP por meio da entrada e saída padrão.
O host inicia o servidor como um subprocesso e troca mensagens JSON-RPC
(solicitações e respostas estruturadas) por esses fluxos.

## O que você vai aprender

Use manipuladores de baixo nível para listar ferramentas e validar chamadas.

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
O servidor aguarda na stdin. Conecte um host MCP moderno usando o
executável Python deste ambiente e o caminho absoluto para `server.py`.
Mantenha a saída de diagnóstico no stderr: o stdout contém apenas JSON-RPC.
O servidor registra os nomes e números fornecidos no stderr. Use valores de exemplo não sensíveis
e revise os logs antes de compartilhá-los.

## O que você vai aprender

O manipulador de baixo nível `Server` recebe `on_list_tools` e `on_call_tool` manipuladores,
não decoradores legados. Ele expõe `add`, `multiply`, `get_greeting`, e
`get_server_info`. Diferentemente de `MCPServer`, o manipulador de baixo nível precisa validar
os argumentos; este exemplo valida cada chamada em relação ao esquema JSON anunciado.
O esquema descreve os nomes e tipos de argumentos esperados.
Argumentos inválidos e ferramentas desconhecidas geram resultados de erro explícitos.
Por exemplo, chamar `add` com `{"a": 5, "b": 3}` retorna o texto `8`.

Execute os [testes Python compartilhados](../../../tests/python/README.md) na raiz do
repositório. Eles descobrem o subprocesso real, chamam todas as ferramentas e
verificam os metadados modernos do resultado e os erros de versão não suportada.

Padrão de código: [guia oficial do servidor de baixo nível](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Teste o servidor

Depois de instalar os requisitos de teste compartilhados, execute isto a partir da raiz do
repositório, no mesmo ambiente Python:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

Os testes selecionados devem passar. Eles iniciam o próprio subprocesso do servidor, então
pare o servidor no primeiro terminal quando terminar.

## Solução de problemas

Se as importações falharem, ative o ambiente que contém o exemplo e os requisitos de
teste. Se a descoberta expirar no Windows, tente definir
`PYTHONUNBUFFERED=1` no terminal de teste antes de executar o comando novamente.
No PowerShell, defina-o com `$env:PYTHONUNBUFFERED = "1"`.

## Verifique sua compreensão

O que esse manipulador de baixo nível deve fazer com os argumentos da ferramenta? Validá-los em relação ao
esquema anunciado antes de executar a ferramenta.

## Resumo

O servidor valida as entradas das ferramentas e troca mensagens MCP por stdio.

## Próximos passos

Continue com [HTTP com streaming](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->