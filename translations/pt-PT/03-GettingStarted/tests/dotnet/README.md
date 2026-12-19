# Teste localmente os exemplos .NET

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utiliza o C oficial# SDK 2.4.1.

## O que vai aprender

Utilize esta referência opcional de nível intermédio com
[Testes e depuração](../../08-testing/README.md).
Faz parte da estimativa de 45–90 minutos dessa lição, sem contar a configuração.
Vai compilar os exemplos, executar uma verificação local nos cinco servidores e distinguir um
resultado de ferramenta de um teste de um modelo ativo.

## Pré-requisitos

Conclua o [primeiro servidor .NET](../../01-first-server/solution/dotnet/README.md).
Para rever clientes, ferramentas e transportes, consulte
[Conceitos fundamentais](../../../01-CoreConcepts/README.md).
Utilize um clone completo do repositório, PowerShell 7 e o
[SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(ambiente de execução 10.0.15). O ambiente de execução, por si só, não consegue compilar os exemplos.

Se o SDK não estiver em `PATH`, defina `DOTNET_HOST_PATH` para o respetivo `dotnet`
executável e `DOTNET_ROOT` para o respetivo diretório de instalação.

## Como funciona a verificação

Um *teste de fumo* verifica algumas operações essenciais de ponta a ponta. Este inicia
os assemblies Debug compilados (ficheiros DLL), descobre as funcionalidades de cada servidor e
invoca as respetivas ferramentas. Um substituto local responde ao pedido ao modelo; não são necessárias
credenciais na cloud.

## Compilar e executar

### Passo 1: Compilar os exemplos

Na raiz do repositório, execute este bloco do PowerShell:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$projects = @(
    "03-GettingStarted/01-first-server/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/02-client/solution/server/server.csproj",
    "03-GettingStarted/02-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/03-llm-client/solution/dotnet/dotnet.csproj",
    "03-GettingStarted/05-stdio-server/solution/dotnet/server.csproj",
    "03-GettingStarted/06-http-streaming/solution/dotnet/server.csproj",
    "03-GettingStarted/samples/csharp/src/calculator.csproj"
)
foreach ($project in $projects) {
    & $dotnet build $project --configuration Debug
    if ($LASTEXITCODE -ne 0) { throw "Build failed: $project" }
}
```

### Passo 2: Executar o teste de fumo

No mesmo terminal, execute:

```powershell
& $dotnet run --project 03-GettingStarted/tests/dotnet/SmokeTests.csproj
if ($LASTEXITCODE -ne 0) { throw "Smoke tests failed" }
```

As duas últimas linhas de uma execução bem-sucedida são:

```text
PASS clients: stdio Sum 4; unapproved model tool call rejected (no cloud request).
PASS Module 03: calculator units and five MCP servers, protocol 2026-07-28.
```

Se o PowerShell não conseguir encontrar um SDK, execute `& $dotnet --list-sdks` e procure
`10.0.404`. Se faltar uma DLL, volte a executar o passo 1 a partir da raiz do repositório:
o executor procura `bin/Debug/net10.0`, não uma compilação Release.

## O que os testes abrangem

O cliente pede `2026-07-28` sem recorrer a uma versão anterior.
Utiliza `server/discover` para saber o que cada servidor suporta, `tools/list`
para listar as respetivas ferramentas e `tools/call` para invocar cada uma. Os testes também verificam
tipos de resultado, informações de cache, ordenação reproduzível e o erro de versão
não suportada (`-32022`). Os pedidos HTTP incluem as respetivas informações de encaminhamento;
não precisam de um handshake de inicialização legado nem de um cabeçalho de sessão.

Os testes unitários de aritmética verificam diretamente a calculadora, incluindo números primos
e divisão por zero. O cliente básico tem de apresentar `Result: Sum 4`. Para o
cliente de modelo, o substituto pede para invocar `add`; sem aprovação interativa,
o cliente rejeita a chamada antes de a enviar ao servidor MCP.

O executor também compila o `02-client/client_example_csharp.cs`
real num projeto temporário e executa-o contra o servidor stdio real.

Três verificações de contrato fixam o comportamento do SDK que uma atualização de versão poderia alterar.
Cada uma executa um servidor e um cliente no mesmo processo e lê o JSON na rede:

- **Fixação do protocolo.** Um cliente com `McpClientOptions.ProtocolVersion` definido como
  `2026-07-28` envia essa versão em cada `_meta`pedido. Perante um servidor
  que só suporta `2025-11-25`, falha em vez de recorrer a
  `initialize`.
- **Saída estruturada anulável.** Um `null` membro que o esquema de saída da ferramenta
  exige é escrito como `null`, e um escalar `null` de resultado é
  aceite. Um esquema que não permita `null` rejeita-o.
- **Conteúdo anotado.** O conteúdo `annotations` (audiência e prioridade) e
  ligação a recurso `icons` são preservados numa ida e volta. Uma função de audiência desconhecida é rejeitada.

As verificações anulável e anotada falham no C# SDK 2.4.0, que descartou membros
obrigatórios `null` e devolveu `-32603` para conteúdo anotado. A versão
2.4.1 corrigiu ambos os problemas.

Estes servidores anunciam ferramentas, não recursos nem prompts. O conjunto de testes não
verifica chamadas reais à cloud, Docker, implementação, editores interativos nem publicação
nativa antecipada (criação de um executável autónomo).
Não são necessárias credenciais nem serviços pagos.

## Verificações do Inspector CLI

Para inspecionar individualmente um resultado, utilize Node.js 26.14.0 LTS e
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Este passo opcional é independente dos testes do SDK.

Passe `--protocol-era modern` para testar o protocolo desta lição. Inicie uma
DLL compilada em vez de `dotnet run` para que a saída da compilação não apareça
na ligação. Se o seu registo não tiver a versão fixada do Inspector,
utilize a versão de código-fonte correspondente em vez de uma versão mais antiga.

Siga o [guia de compilação a partir do código-fonte do Inspector](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
até à verificação da versão. Nessa sessão do PowerShell, `$inspector` contém
o caminho absoluto do ficheiro CLI compilado. Regresse à raiz deste repositório,
e, em seguida, liste as ferramentas do primeiro servidor e invoque `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

A lista contém `add`; a chamada devolve texto `Sum 6`. Para HTTP, inicie primeiro o exemplo
HTTP e substitua os argumentos do executável e da DLL por
`http://127.0.0.1:3001/mcp --transport http`. Utilize o nome de ferramenta `add_numbers`;
o texto do resultado é `6`. A saída JSON da CLI envolve os dados da ferramenta em `result`.
Estes comandos não verificam a interface interativa do Inspector.

## Análise de dependências nativas

Para verificar os projetos e os pacotes de que dependem, utilize a mesma
sessão do PowerShell do passo 1:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Leia a saída do analisador, bem como o respetivo código de saída. Um comando bem-sucedido pode
ainda indicar pacotes vulneráveis; uma origem de avisos de segurança indisponível não é uma
análise sem problemas.

## Verifique a sua compreensão

Porque é que a chamada simulada ao modelo não executa a ferramenta? O teste é executado sem
aprovação interativa, pelo que o cliente rejeita a chamada proposta.

## Resumo e passo seguinte

As verificações locais ligam um cliente real aos exemplos sem chamar um modelo
ativo. Regresse a [Testes e depuração](../../08-testing/README.md) para
escolher uma verificação para o seu próprio servidor.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->