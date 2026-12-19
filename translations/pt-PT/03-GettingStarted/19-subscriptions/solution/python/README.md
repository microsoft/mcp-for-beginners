# Subscrições em Python

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Oiça as alterações ao quadro, volte a obter os dados em cada evento e recupere quando o servidor
fecha o fluxo. Leia primeiro a [visão geral da lição](../../README.md) .

## Pré-requisitos e configuração

Utilize Python 3.13.17. Neste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

No macOS/Linux, ative com `source .venv/bin/activate` em vez disso.
A única versão fixada é a 2.3.0 do SDK MCP.

## Executar

```powershell
python -W error client.py
```

O cliente é iniciado `server.py` por stdio, percorre um ciclo de vida de subscrição
e apresenta um relatório JSON. Compare-o com o
[resultado esperado](../../README.md#run-the-lab).

## Verificar

```powershell
python -W error -m unittest -v test_subscriptions
```

Espere 14 testes aprovados. A maioria liga-se diretamente a um servidor em processo.
O teste de perda de transporte, em vez disso, executa o despachante JSON-RPC do SDK sobre fluxos
em memória, fecha a saída do servidor sem um resultado de conclusão e abre uma
nova ligação. Verifica `SubscriptionLost`, a retoma da escuta, um novo instantâneo
após uma alteração não recebida, a ausência de repetição de eventos e a entrega de novos eventos.
Os testes de repetição encaminham o servidor através de `recording_relay` a partir de
`wire_recorder.py`, descartam a primeira `add_task` resposta e repetem a tentativa com e sem
uma `operation_key`. O teste do cliente documentado executa o cliente stdio como um
subprocesso com `--record`e depois verifica o registo da execução.

## Registar um rastreio da comunicação

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Para registar qualquer servidor stdio, em qualquer linguagem, coloque o gravador à frente do respetivo
comando: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Consulte [Distinguir o fluxo de escuta do fluxo de chamadas](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->