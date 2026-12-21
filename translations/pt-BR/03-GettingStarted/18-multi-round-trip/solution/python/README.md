# Entrada de várias viagens de ida e volta em Python

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprenda a retornar `input_required`, proteger o estado, obter uma decisão do usuário e
tentar novamente com um eco exato do estado. Leia os
[limites de identidade e repetição da lição](../../README.md#protect-continuation-state).

## Pré-requisitos e configuração

Use Python 3.13.17. Neste diretório:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

No macOS/Linux, ative com `source .venv/bin/activate` em vez disso.
As versões fixadas são MCP SDK 2.3.0, Uvicorn 0.54.0 e httpx2 2.17.0.
A versão mínima compatível do SDK é 2.0.0; este exemplo usa a versão mais recente definida no repositório.

## Execute

```powershell
python -W error client.py
```

Espere `input_required: original request has ended`. Digite `brief` quando
solicitado e espere `complete: brief note about MCP`. Repita com `decline`
ou `cancel`; não espere nenhuma nota. O cliente nunca fornece consentimento automaticamente.

Para HTTP, mantenha este servidor em execução:

```powershell
python -W error server.py --http
```

Em outro terminal, com o mesmo ambiente:

```powershell
python -W error client.py --url http://127.0.0.1:8018/mcp
```

A interação é a mesma. Encerre o servidor com Ctrl+C.

## Execute o laboratório no modo URL

`url_server.py` expõe `demo_forecast`, que coleta uma chave de API fictícia em
sua própria página de loopback. `url_client.py` mostra a URL exata, pergunta antes de
abrir um navegador, nunca busca a URL por conta própria e repete a chamada original
para obter o resultado. Leia o
[guia passo a passo da lição](../../README.md#ask-in-the-browser-without-exposing-credentials)
primeiro.

```powershell
python -W error url_client.py
```

Digite `open`, entre na página como `local-process`, insira uma chave como
`demo-key-12345`e pressione Enter no terminal. Espere
`complete: Demo forecast for Seattle: mild and dry (made-up data). Your key stayed on the server.`
Digite `decline` em vez disso para ver
`error: decline: the demo service isn't connected, so no forecast was fetched`.
Adicione `--no-browser` para imprimir a URL em vez de abrir um navegador.

Para HTTP, mantenha `python -W error url_server.py --http` em execução e execute:

```powershell
python -W error url_client.py --url http://127.0.0.1:8118/mcp
```

Entre na página como `local-alice`, a identidade enviada por este cliente.

Ambos os clientes rejeitam um `resultType` que não reconhecem, em vez de tratá-lo
como concluído; consulte
[Verifique resultType antes de agir](../../README.md#check-resulttype-before-you-act).

## Verificação

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
python -W error -m unittest -v test_url_mode test_result_type
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
```

Espere cinco testes de protocolo aprovados, `Ran 27 tests` com `OK` para o modo URL
e `resultType` testes, e a `preview_note` ferramenta. Os testes iniciam e encerram
seus próprios servidores e aguardam cada servidor HTTP responder antes de começar.
O Inspector verifica a descoberta; os testes do cliente SDK exercitam toda a interação de ida e volta.
Consulte [fontes da API e evidências](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->