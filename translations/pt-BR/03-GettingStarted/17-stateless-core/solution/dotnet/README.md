# Núcleo sem estado com .NET

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprenda sobre descoberta real, metadados por solicitação, handles explícitos e autorização entre
réplicas. Leia a [lição e o aviso de identidade válida apenas localmente](../../README.md)
antes de executar no modo HTTP.

## Pré-requisitos e configuração

Use o .NET SDK 10.0.404 e o Python 3.13.17 para o executor de testes da biblioteca padrão.
Neste diretório:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` e `ModelContextProtocol.AspNetCore` estão fixados em
2.4.1, com destino a `net10.0`. O limite mínimo de suporte do SDK é 2.0.0; este exemplo usa
o destino mais recente do repositório. A compilação trata avisos como erros.

## Execute

```powershell
dotnet run --no-build -- --client
```

Espere `Discovered 2026-07-28`, os dois nomes de ferramentas e um resultado contendo `guide`.
O cliente fixa a revisão e realiza descoberta real sem fallback legado.

Para HTTP, mantenha este servidor em execução:

```powershell
dotnet run --no-build -- --http
```

Em outro terminal:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Espere um resultado JSON contendo `guide`. Os testes verificam se a criação e
a continuação usam réplicas diferentes. Pare o servidor com Ctrl+C.

## Verifique

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Espere cinco testes aprovados e duas ferramentas listadas. Os testes iniciam e param seus
próprios servidores. A procedência da API e os limites das evidências estão na [lição](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->