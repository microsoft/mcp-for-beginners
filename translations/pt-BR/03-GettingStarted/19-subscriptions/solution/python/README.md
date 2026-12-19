# Assinaturas em Python

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Escute as alterações no quadro, busque os dados novamente a cada evento e se recupere depois que o servidor
fechar o fluxo. Leia primeiro a [visão geral da lição](../../README.md) .

## Pré-requisitos e configuração

Use Python 3.13.17. Neste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

No macOS/Linux, ative com `source .venv/bin/activate` em vez disso.
A única versão fixada é MCP SDK 2.3.0.

## Execute

```powershell
python -W error client.py
```

O cliente inicia `server.py` via stdio, percorre um ciclo de vida de assinatura
e imprime um relatório JSON. Compare-o com a
[saída esperada](../../README.md#run-the-lab).

## Verifique

```powershell
python -W error -m unittest -v test_subscriptions
```

Espere 14 testes aprovados. A maioria se conecta diretamente a um servidor em processo.
O teste de perda de transporte, por sua vez, executa o dispatcher JSON-RPC do SDK por fluxos em memória,
fecha a saída do servidor sem um resultado de conclusão e abre uma
nova conexão. Ele verifica `SubscriptionLost`, a retomada da escuta, um novo snapshot
após uma alteração não recebida, a ausência de reprodução de eventos e a entrega de novos eventos.
Os testes de repetição encaminham o servidor por `recording_relay` de
`wire_recorder.py`, descartam a primeira `add_task` resposta e repetem a tentativa com e sem
um `operation_key`. O teste do cliente documentado executa o cliente stdio como um
subprocesso com `--record`, e então verifica o rastreamento registrado.

## Registre um rastreamento da comunicação

```powershell
python -W error client.py --record trace.jsonl
python -W error wire_recorder.py --check trace.jsonl
```

Para registrar qualquer servidor stdio, em qualquer linguagem, coloque o gravador na frente do seu
comando: `python wire_recorder.py --out trace.jsonl -- <server command>`.
Veja [Diferencie o fluxo de escuta do fluxo de chamadas](../../README.md#tell-the-listen-stream-from-the-call-stream).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->