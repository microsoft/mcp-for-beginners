# Entrada de várias rondas com .NET

Esta lição visa a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprenda `InputRequiredException`, estado protegido com limite temporal e um manipulador de elicitação do SDK
que solicita uma decisão real ao utilizador. Leia os
[limites de identidade e de repetição](../../README.md#protect-continuation-state).

## Pré-requisitos e configuração

Utilize o .NET SDK 10.0.404 e Python 3.13.17 para executar o executor de testes da biblioteca padrão.
Neste diretório:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` e `ModelContextProtocol.AspNetCore` estão fixados na versão
2.4.1, com destino a `net10.0`. A versão mínima suportada do SDK é 2.0.0; este exemplo utiliza
o destino mais recente do repositório. A compilação trata os avisos como erros.

## Executar

```powershell
dotnet run --no-build -- --client
```

Espere `input_required: original request has ended`. Introduza `brief` quando
for solicitado e, em seguida, espere ver `complete: brief note about MCP`Repita com `decline`
ou `cancel`; não deverá surgir qualquer nota. O SDK reproduz o estado e só tenta novamente depois de o
manipulador devolver a decisão do utilizador.

Para HTTP, mantenha este servidor em execução:

```powershell
dotnet run --no-build -- --http
```

Noutro terminal:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

A interação é a mesma. Pare o servidor com Ctrl+C.

## Verificar

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Espere cinco testes aprovados e a ferramenta `preview_note` ferramenta. Os testes iniciam e param
os seus próprios servidores. O Inspector verifica a deteção; os testes do cliente do SDK exercitam
a viagem de ida e volta completa. Consulte [fontes da API e evidências](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->