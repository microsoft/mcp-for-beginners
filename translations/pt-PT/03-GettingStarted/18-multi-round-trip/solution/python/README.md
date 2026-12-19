# Entrada com várias rondas de ida e volta em Python

Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprenda a devolver `input_required`, proteger o estado, obter uma decisão do utilizador e
tentar novamente com um eco exato do estado. Leia os
[limites de identidade e reprodução da lição](../../README.md#protect-continuation-state).

## Pré-requisitos e configuração

Utilize Python 3.13.17. Neste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

no macOS/Linux, ative com `source .venv/bin/activate` em vez disso.
As versões fixadas são MCP SDK 2.3.0, Uvicorn 0.54.0 e httpx2 2.17.0.
O limite mínimo de suporte do SDK é 2.0.0; este exemplo utiliza o alvo mais recente do repositório.

## Execute

```powershell
python -W error client.py
```

Espere `input_required: original request has ended`. Escreva `brief` quando
solicitado e, em seguida, espere `complete: brief note about MCP`. Repita com `decline`
ou `cancel`; não espere nenhuma nota. O cliente nunca fornece consentimento automaticamente.

Para HTTP, mantenha este servidor em execução:

```powershell
python -W error server.py --http
```

Noutro terminal, com o mesmo ambiente:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

A interação é a mesma. Pare o servidor com Ctrl+C.

## Executar o laboratório no modo URL

`url_server.py` disponibiliza `demo_forecast`, que recolhe uma chave API fictícia na
sua própria página de loopback. `url_client.py` mostra o URL exato e pergunta antes de abrir um navegador, nunca obtém o URL por si próprio e tenta novamente a chamada original
para obter o resultado. Leia primeiro o
percurso guiado da lição
[primeiro.](../../README.md#ask-in-the-browser-without-exposing-credentials)
Escreva

```powershell
python -W error url_client.py
```

, inicie sessão na página como `open`, introduza uma chave como `local-process`e, em seguida, prima Enter no terminal. Espere
`demo-key-12345`Escreva
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
em vez disso para ver `decline` Adicione
`error: decline: the demo service isn't connected, so no forecast was fetched`.
para imprimir o URL em vez de abrir um navegador. `--no-browser` Para HTTP, mantenha

em execução e, em seguida, execute: `python -W error url_server.py --http` Inicie sessão na página como

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

, a identidade que este cliente envia. `local-alice`Ambos os clientes rejeitam um

que não reconheçam, em vez de o tratarem `resultType` como concluído; consulte
Verifique resultType antes de agir
[Verificar](../../README.md#check-resulttype-before-you-act).

## Espere cinco testes de protocolo aprovados,

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

com `Ran 27 tests` para o modo URL `OK` e
testes, e a `resultType` ferramenta. Os testes iniciam e param `preview_note` os seus próprios servidores e aguardam que cada servidor HTTP responda antes de começarem.
O Inspector verifica a descoberta; os testes do cliente SDK exercitam a ida e volta completa.
Consulte
Fontes da API e evidências [Fontes da API e evidências](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->