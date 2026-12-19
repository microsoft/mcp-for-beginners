# Núcleo sem estado em Python

Esta lição tem como foco a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprenda sobre descoberta, metadados por chamada, identificadores explícitos e a abordagem entre réplicas para
autorização. Leia a [lição e o aviso sobre identidade restrita ao ambiente local](../../README.md)
antes de executar o modo HTTP.

## Pré-requisitos e configuração

Use Python 3.13.17. Neste diretório, crie e ative um ambiente virtual,
depois instale as versões fixadas exatas:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

No macOS/Linux, ative com `source .venv/bin/activate` em vez disso.
As versões fixadas são MCP SDK 2.3.0, Uvicorn 0.54.0 e httpx2 2.17.0.
O suporte mínimo do SDK é 2.0.0; 2.3.0 é a versão-alvo do repositório.

## Execute

```powershell
python -W error client.py
```

Espere a descoberta de `2026-07-28`a rejeição da incompatibilidade deliberada da
versão (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`e
`Documents: guide`Ambas as chamadas STDIO informam a réplica `stdio`.

Para HTTP, mantenha este servidor em execução:

```powershell
python -W error server.py --http
```

Em outro terminal, com o mesmo ambiente:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Espere réplicas diferentes para criação e continuação, além de `Documents: guide`.
Pare o servidor com Ctrl+C.

O gateway encaminha os blocos da resposta imediatamente, incluindo confirmações de
assinatura. Somente `subscriptions/listen` não tem tempo limite de leitura; as chamadas comuns
mantêm um tempo limite de cinco segundos para o upstream. Ele fecha a resposta do upstream
quando o fluxo downstream termina. Consulte a [lição 3.19](../../../19-subscriptions/README.md)
para eventos de alteração e novas listagens; o catálogo deste conjunto não muda.
A versão explícita do servidor fornece os metadados de identidade de resposta
recomendados. Essa identidade nunca substitui a credencial didática.

## Verifique

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Espere cinco testes aprovados e duas ferramentas listadas. Os testes iniciam e encerram seus
próprios servidores. A proveniência da API e os limites das evidências estão na [lição](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->