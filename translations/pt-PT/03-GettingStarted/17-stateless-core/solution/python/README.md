# Núcleo sem estado em Python

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprenda a descoberta, os metadados por chamada, os identificadores explícitos e a
autorização entre réplicas. Leia a [lição e o aviso de que a identidade é apenas local](../../README.md)
antes de executar o modo HTTP.

## Pré-requisitos e configuração

Utilize Python 3.13.17. Neste diretório, crie e ative um ambiente virtual,
e, em seguida, instale as versões exatas:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

No macOS//Linux, ative com `source .venv/bin/activate` em vez disso.
As versões fixadas são MCP SDK 2.3.0, Uvicorn 0.54.0 e httpx2 2.17.0.
A versão mínima suportada pelo SDK é 2.0.0; 2.3.0 é a versão-alvo do repositório.

## Execute

```powershell
python -W error client.py
```

Espere a descoberta de `2026-07-28`, a rejeição da
versão deliberadamente não suportada (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`, e
`Documents: guide`. Ambas as chamadas STDIO indicam a réplica `stdio`.

Para HTTP, mantenha este servidor em execução:

```powershell
python -W error server.py --http
```

Noutro terminal, com o mesmo ambiente:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Espere réplicas diferentes para a criação e a continuação, além de `Documents: guide`.
Pare o servidor com Ctrl+C.

O gateway encaminha imediatamente os blocos da resposta, incluindo os avisos de
confirmação da subscrição. Apenas `subscriptions/listen` não tem tempo limite de leitura; as chamadas
normais mantêm um tempo limite de cinco segundos para o upstream. Fecha a resposta do upstream
quando o fluxo downstream termina. Consulte a [lição 3.19](../../../19-subscriptions/README.md)
para eventos de alteração e nova subscrição; o catálogo deste conjunto não se altera.
A versão explícita do servidor fornece a identidade da resposta através dos
metadados recomendados. Essa identidade nunca substitui a credencial de demonstração.

## Verificar

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Espere cinco testes aprovados e duas ferramentas listadas. Os testes iniciam e param os seus
próprios servidores. A proveniência da API e os limites das evidências são apresentados na [lição](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->