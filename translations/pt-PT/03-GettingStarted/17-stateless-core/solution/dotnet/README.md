# Núcleo sem estado com .NET

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Aprenda a descoberta real, os metadados por pedido, os identificadores explícitos e a gestão entre réplicas da
autorização. Leia a [lição e o aviso sobre identidade exclusivamente local](../../README.md)
antes de executar o modo HTTP.

## Pré-requisitos e configuração

Utilize o SDK .NET 10.0.404 e o Python 3.13.17 para o executor de testes da biblioteca padrão.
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

Espere `Discovered 2026-07-28`, ambos os nomes das ferramentas e um resultado que contenha `guide`.
O cliente fixa a revisão e realiza a descoberta real sem recurso a uma alternativa legada.

Para HTTP, mantenha este servidor em execução:

```powershell
dotnet run --no-build -- --http
```

Noutro terminal:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Espere um resultado JSON que contenha `guide`. Os testes verificam que a criação e a
continuação utilizam réplicas diferentes. Pare o servidor com Ctrl+C.

## Verificar

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Espere cinco testes aprovados e duas ferramentas listadas. Os testes iniciam e terminam os seus
próprios servidores. A proveniência da API e os limites das evidências encontram-se na [lição](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->