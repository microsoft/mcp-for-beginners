# Entrada com múltiplas interações de ida e volta com .NET

Esta lição tem como alvo [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprenda `InputRequiredException`, estado protegido com limite de tempo e um SDK
manipulador de elicitação que solicita uma decisão real do usuário. Leia os
[limites de identidade e de repetição](../../README.md#protect-continuation-state).

## Pré-requisitos e configuração

Use o .NET SDK 10.0.404 e o Python 3.13.17 para o executor de testes da biblioteca padrão.
Neste diretório:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` e `ModelContextProtocol.AspNetCore` estão fixados em
2.4.1, tendo como alvo `net10.0`. O requisito mínimo de suporte do SDK é 2.0.0; este exemplo usa
o alvo mais recente do repositório. A compilação trata avisos como erros.

## Execute

```powershell
dotnet run --no-build -- --client
```

Espere `input_required: original request has ended`. Digite `brief` quando
quando solicitado, depois espere `complete: brief note about MCP`. Repita com `decline`
ou `cancel`; espere que nenhuma nota seja exibida. O SDK ecoa o estado e tenta novamente somente depois que o
manipulador retorna a decisão do usuário.

Para HTTP, mantenha este servidor em execução:

```powershell
dotnet run --no-build -- --http
```

Em outro terminal:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

A interação é a mesma. Pare o servidor com Ctrl+C.

## Verificar

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Espere cinco testes aprovados e a `preview_note` ferramenta. Os testes iniciam e encerram
seus próprios servidores. O Inspector verifica a descoberta; os testes do cliente SDK exercitam
a interação completa de ida e volta. Consulte [fontes da API e evidências](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->