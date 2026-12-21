# Primeiro servidor .NET

Esta lição tem como alvo a [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) com o C oficial# SDK 2.4.1.

Execute um servidor .NET local que disponibiliza uma ferramenta de adição.

## O que você vai aprender

Iniciar o servidor usando stdio e inspecionar sua ferramenta.

## Pré-requisitos

Use o [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Para o Inspector 2.18.0, instale o [Node.js 26.14.0 LTS](https://nodejs.org/).
Execute os comandos abaixo neste diretório.
Consulte a [lição do primeiro servidor](../../README.md).

O SDK cuida de `server/discover`, dos metadados de versão e de recursos por solicitação, e dos campos `resultType` . O teste automatizado fixa a versão do protocolo para impedir que ela volte silenciosamente para um handshake mais antigo.

## -1- Instale as dependências

```bash
dotnet restore
```

## -2- Execute o exemplo

```bash
dotnet run
```

O servidor usa o transporte stdio: aguarda um cliente em stdin e escreve as mensagens de log em stderr. Pressione `Ctrl+C` para pará-lo.

## -3- Teste o exemplo

O Inspector inicia sua própria cópia do servidor, então não é necessário manter em execução aquele iniciado na etapa 2. Execute o seguinte comando:

Primeiro compile e, em seguida, inicie o servidor compilado para que a restauração dos pacotes ou a saída da compilação não interfira no protocolo:

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Isso deve iniciar um servidor Web com uma interface visual que permite testar o exemplo.

Depois que o servidor estiver conectado, tente listar as ferramentas e executar `add`, com os argumentos 2 e 4, você deverá ver `Sum 6` no resultado.

### Testes no modo CLI

Você pode iniciá-lo diretamente no modo CLI executando o seguinte comando:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

A lista deve incluir `add` e seus argumentos inteiros `a` e `b`. As
respostas completas incluem campos do protocolo, como `resultType`, `ttlMs`e
`cacheScope`. Os logs do servidor também podem aparecer em stderr.

> [!NOTE]
> O método C# é chamado `Add`, mas o MCP C# SDK publica os nomes das ferramentas em snake_case, então a ferramenta é chamada `add`.

Para invocar uma ferramenta, digite:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

O resultado da ferramenta deve conter `Sum 3`.

> [!TIP]
> Saiba mais sobre o [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Teste automatizado do protocolo

Em um clone completo do repositório, siga [as instruções de teste do .NET](../../../tests/dotnet/README.md). Elas compilam este servidor e verificam a descoberta, a listagem de ferramentas, `add`e a rejeição de uma versão de protocolo sem suporte.

Se o registro npm não tiver a versão fixada do Inspector, as instruções de
teste vinculadas explicam como compilá-lo a partir do código-fonte. Mantenha
`--protocol-era modern` para evitar o padrão legado da CLI.

## Solução de problemas

Se o Inspector não conseguir iniciar o servidor, verifique se `dotnet build` foi concluído e se
a DLL compilada existe no caminho indicado acima.

## Verifique sua compreensão

Por que compilar antes de iniciar o Inspector? Iniciar o servidor compilado evita
inserir a saída da compilação no fluxo do protocolo stdio.

## Resumo

O Inspector inicia o servidor e chama sua ferramenta de adição por stdio.

## Próximos passos

Continue com [seu primeiro cliente](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->