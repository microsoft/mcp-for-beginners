# Tarefas em Python

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ative a `io.modelcontextprotocol/tasks` extensão, salve um identificador de tarefa,
reinicie e consulte o mesmo identificador até obter o resultado. Leia primeiro a
[visão geral da lição](../../README.md) primeiro.

## Pré-requisitos e configuração

Use Python 3.13.17. Neste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

No macOS// Linux, ative com `source .venv/bin/activate` em vez disso.
A única versão fixada é MCP SDK 2.3.0. O SQLite vem com o Python.

## Arquivos

| Arquivo | O que faz |
| --- | --- |
| `server.py` | O servidor de relatórios. `TasksExtension` oferece o contrato Tasks na rede e armazena tarefas no SQLite. |
| `client.py` | Os modelos Tasks, `TaskClient`, `TasksClientExtension`, e uma demonstração via stdio que reinicia no meio da tarefa. |
| `wire_trace.py` | Executa o servidor por HTTP Streamable em memória com dois clientes de demonstração e registra o tráfego de rede. |
| `fixtures/wire-trace-2026-07-28.json` | O registro de tráfego de rede incluído no repositório. |
| `test_tasks.py` | 21 testes, um para cada comportamento da [lição](../../README.md#verify-the-behavior). |

## Executar

```powershell
python -W error client.py
```

O cliente inicia `server.py` três vezes via stdio. Cada processo do servidor
compartilha um único arquivo SQLite, então o terceiro processo pode retomar uma tarefa que o segundo
criou. O cliente imprime um relatório JSON. Compare-o com a
[saída esperada](../../README.md#run-the-lab).

O cliente exclui seu diretório de estado (`.task-state`) ao sair. Para manter
`tasks.db` e `handle.json` para poder inspecioná-los, execute
`python -W error client.py --keep-state`.

## Verificar o registro de tráfego de rede

```powershell
python -W error wire_trace.py --check
```

Espere uma linha que comece com `Checked 8 exchanges` e termine com
`every request sent 2026-07-28.` A verificação também confirma que cada
`tasks/*` solicitação incluiu o ID da tarefa no `Mcp-Name` cabeçalho.

O fixture registra o próprio nome e a versão do cliente do SDK. Depois de atualizar
o SDK, gere-o novamente com `python -W error wire_trace.py` e revise o
diff antes de fazer o commit.

## Verificar

```powershell
python -W error -m unittest -v test_tasks
```

Espere 21 testes aprovados. A maioria é executada em um servidor HTTP Streamable em memória
com um relógio falso, então nada fica aguardando e nenhuma porta é usada. O
teste de reinicialização fecha um servidor e cliente e, em seguida, abre um novo servidor e cliente
no mesmo arquivo SQLite. O teste do cliente documentado executa `client.py` como um
subprocesso.

Você também pode executar os mesmos testes com pytest:

```powershell
python -m pytest -q -p no:cacheprovider
```

Espere `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->