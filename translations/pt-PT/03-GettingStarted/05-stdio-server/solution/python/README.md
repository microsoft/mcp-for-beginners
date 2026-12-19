# Servidor stdio Python de baixo nível

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Explore um servidor que processa pedidos de ferramentas MCP através da entrada e saída padrão.
O anfitrião inicia o servidor como um subprocesso e troca mensagens JSON-RPC
(pedidos e respostas estruturados) através desses fluxos.

## O que vai aprender

Utilize manipuladores de baixo nível para listar ferramentas e validar chamadas.

## Pré-requisitos

Utilize CPython **3.13.17** e **mcp==2.3.0**.

## Configurar e executar

A partir deste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

No macOS ou Linux, ative o ambiente com `source .venv/bin/activate`.
O servidor aguarda em stdin. Ligue um anfitrião MCP moderno utilizando o
executável Python deste ambiente e o caminho absoluto para `server.py`.
Mantenha o resultado de diagnóstico em stderr: stdout contém apenas JSON-RPC.
O servidor regista em stderr os nomes e números fornecidos. Utilize valores de
exemplo não sensíveis e reveja os registos antes de os partilhar.

## O que vai aprender

O `Server` recebe `on_list_tools` e `on_call_tool` manipuladores,
e não decoradores legados. Expõe `add`, `multiply`, `get_greeting`, e
`get_server_info`. Ao contrário de `MCPServer`argumentos; este exemplo valida
cada chamada de acordo com o respetivo esquema JSON anunciado.
O esquema descreve os nomes e tipos de argumentos esperados.
Os argumentos inválidos e as ferramentas desconhecidas produzem resultados de erro explícitos.
Por exemplo, chamar `add` com `{"a": 5, "b": 3}` devolve texto `8`.

Execute os [testes Python partilhados](../../../tests/python/README.md) a partir da
raiz do repositório. Estes detetam o subprocesso real, chamam todas as ferramentas e
verificam os metadados modernos dos resultados e os erros de versões não suportadas.

Padrão de código: [guia oficial de servidores de baixo nível](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Experimente o servidor

Depois de instalar os requisitos partilhados dos testes, execute isto a partir da
raiz do repositório, no mesmo ambiente Python:

```sh
python -m pytest -q 03-GettingStarted/tests/python/test_protocol.py -k 05-stdio-server
```

Os testes selecionados devem passar. Iniciam o seu próprio subprocesso do servidor, por isso
pare o servidor no primeiro terminal quando terminar.

## Resolução de problemas

Se as importações falharem, ative o ambiente que contém o exemplo e os
requisitos partilhados dos testes. Se a deteção exceder o tempo limite no Windows, experimente definir
`PYTHONUNBUFFERED=1` no terminal de testes antes de voltar a executar o comando.
No PowerShell, defina-o com `$env:PYTHONUNBUFFERED = "1"`.

## Verifique a sua compreensão

O que tem este manipulador de baixo nível de fazer com os argumentos das ferramentas? Validá-los de acordo com
o esquema anunciado antes de executar a ferramenta.

## Resumo

O servidor valida as entradas das ferramentas e troca mensagens MCP através de stdio.

## O que se segue

Continue com [HTTP Streamable](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->