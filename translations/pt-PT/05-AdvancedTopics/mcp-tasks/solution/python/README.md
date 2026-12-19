# Tarefas em Python

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Opte pela utilização de `io.modelcontextprotocol/tasks` como extensão, guarde um identificador de tarefa,
reinicie e consulte o mesmo identificador até obter o resultado. Leia primeiro a
[visão geral da lição](../../README.md) primeiro.

## Pré-requisitos e configuração

Utilize Python 3.13.17. Neste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

No macOS/e Linux, ative com `source .venv/bin/activate` em vez disso.
A única versão fixada é MCP SDK 2.3.0. O SQLite vem incluído no Python.

## Ficheiros

| Ficheiro | Função |
| --- | --- |
| `server.py` | O servidor de relatórios. `TasksExtension` fornece o contrato Tasks do protocolo e armazena tarefas no SQLite. |
| `client.py` | Os modelos Tasks, `TaskClient`, `TasksClientExtension`, e uma demonstração stdio que reinicia a meio de uma tarefa. |
| `wire_trace.py` | Executa o servidor através de Streamable HTTP em memória, com dois clientes de demonstração, e regista o protocolo. |
| `fixtures/wire-trace-2026-07-28.json` | O registo de protocolo incluído no repositório. |
| `test_tasks.py` | 21 testes, um por comportamento na [lição](../../README.md#verify-the-behavior). |

## Executar

```powershell
python -W error client.py
```

O cliente inicia `server.py` três vezes através de stdio. Cada processo do servidor
partilha um único ficheiro SQLite, pelo que o terceiro processo pode retomar uma tarefa que o segundo
criou. O cliente apresenta um relatório JSON. Compare-o com o
[resultado esperado](../../README.md#run-the-lab).

O cliente elimina o seu diretório de estado (`.task-state`) ao sair. Para manter
`tasks.db` e `handle.json` para os poder inspecionar, execute
`python -W error client.py --keep-state`.

## Verificar o registo do protocolo

```powershell
python -W error wire_trace.py --check
```

Espere uma linha que comece por `Checked 8 exchanges` e termine com
`every request sent 2026-07-28.` A verificação também confirma que cada
`tasks/*` pedido inclui o respetivo ID de tarefa no `Mcp-Name` cabeçalho.

O ficheiro de teste regista o nome e a versão do cliente do próprio SDK. Depois de atualizar
o SDK, regenere-o com `python -W error wire_trace.py` e reveja o
diff antes de o submeter.

## Verificar

```powershell
python -W error -m unittest -v test_tasks
```

Espere 21 testes aprovados. A maioria é executada contra um servidor Streamable HTTP em memória
com um relógio falso, por isso nada fica à espera nem escuta numa porta. O
teste de reinício fecha um servidor e um cliente e, em seguida, abre um novo servidor e cliente
no mesmo ficheiro SQLite. O teste do cliente documentado executa `client.py` como um
subprocesso.

Também pode executar os mesmos testes com pytest:

```powershell
python -m pytest -q -p no:cacheprovider
```

Espere `21 passed, 6 subtests passed`.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->