# Testar as amostras do .NET localmente

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Ela usa o SDK oficial de C# SDK 2.4.1.

## O que você vai aprender

Use esta referência opcional e intermediária junto com
[Testes e depuração](../../08-testing/README.md).
Ela faz parte da estimativa de 45 a 90 minutos da lição, sem incluir a configuração.
Você vai compilar as amostras, executar uma verificação local nos cinco servidores e distinguir um
resultado de ferramenta de um teste com um modelo ativo.

## Pré-requisitos

Conclua a lição [Primeiro servidor do .NET](../../01-first-server/solution/dotnet/README.md).
Para relembrar clientes, ferramentas e transportes, consulte
[Conceitos básicos](../../../01-CoreConcepts/README.md).
Use um clone completo do repositório, o PowerShell 7 e o
[SDK do .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0)
(runtime 10.0.15). Apenas o runtime não consegue compilar as amostras.

Se o SDK não estiver em `PATH`, defina `DOTNET_HOST_PATH` como `dotnet`
executável e `DOTNET_ROOT` como o diretório de instalação.

## Como funciona a verificação

Um *teste de fumaça* verifica algumas operações essenciais de ponta a ponta. Este inicia
os assemblies Debug compilados (DLLs), descobre os recursos de cada servidor e
chama suas ferramentas. Um substituto local responde à solicitação do modelo; não são necessárias credenciais
de nuvem.

## Compilar e executar

### Etapa 1: compilar as amostras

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

### Etapa 2: executar o teste de fumaça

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

Se o PowerShell não encontrar um SDK, execute `& $dotnet --list-sdks` e procure por
`10.0.404`. Se uma DLL estiver ausente, repita a etapa 1 na raiz do repositório:
o executor procura por `bin/Debug/net10.0`, não por uma compilação Release.

## O que os testes cobrem

O cliente solicita `2026-07-28` sem recorrer a uma versão anterior.
Ele usa `server/discover` para descobrir o que cada servidor aceita, `tools/list`
para listar suas ferramentas e `tools/call` para invocar cada uma. Os testes também verificam
tipos de resultado, informações de cache, ordenação reproduzível e o erro de versão
não compatível (`-32022`). As solicitações HTTP contêm suas próprias informações de roteamento;
elas não precisam de um handshake de inicialização legado nem de um cabeçalho de sessão.

Os testes unitários de aritmética verificam a calculadora diretamente, incluindo números primos
e divisão por zero. O cliente básico deve imprimir `Result: Sum 4`. Para o
cliente de modelo, o substituto solicita uma chamada para `add`; sem aprovação interativa,
o cliente rejeita a chamada antes de enviá-la ao servidor MCP.

O executor também compila o `02-client/client_example_csharp.cs`
real em um projeto temporário e o executa com o servidor stdio real.

Três verificações de contrato definem o comportamento do SDK que uma atualização de versão poderia alterar.
Cada uma executa um servidor e um cliente no mesmo processo e lê o JSON transmitido:

- **Versão do protocolo.** Um cliente com `McpClientOptions.ProtocolVersion` definido como
  `2026-07-28` envia essa versão em cada solicitação no campo `_meta`. Com um servidor
  que aceita apenas `2025-11-25`, ele falha em vez de recorrer a
  `initialize`.
- **Saída estruturada anulável.** Um `null` membro exigido pelo esquema de saída da ferramenta
  é gravado como `null`, e um resultado escalar `null` é
  aceito. Um esquema que não permite `null` rejeita esse resultado.
- **Conteúdo anotado.** O conteúdo `annotations` (de público-alvo e prioridade) e
  de link para recurso `icons` é preservado na ida e volta. Um papel de público-alvo desconhecido é rejeitado.

As verificações de valores anuláveis e de anotações falham no# SDK 2.4.0 do C, que descartava membros
obrigatórios `null` e retornava `-32603` para conteúdo anotado. A versão
2.4.1 corrigiu ambos os problemas.

Esses servidores anunciam ferramentas, não recursos nem prompts. A suíte não
verifica chamadas reais na nuvem, Docker, implantação, editores interativos nem publicação
nativa ahead-of-time (compilação de um executável independente).
Não são necessárias credenciais nem serviços pagos.

## Verificações com a CLI do Inspector

Para inspecionar um resultado individual por conta própria, use o Node.js 26.14.0 LTS e o
[Inspector 2.18.0](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0).
Esta etapa opcional é independente dos testes do SDK.

Passe `--protocol-era modern` para testar o protocolo desta lição. Inicie uma
DLL compilada em vez de `dotnet run` para que a saída da compilação não apareça
na conexão. Se o registro não tiver a versão fixada do Inspector,
use a versão correspondente do código-fonte em vez de uma versão mais antiga.

Siga o [guia de compilação do código-fonte do Inspector](../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md)
até a verificação da versão. Nessa sessão do PowerShell, `$inspector` contém
o caminho absoluto do arquivo da CLI compilada. Volte à raiz deste repositório,
depois liste as ferramentas do primeiro servidor e chame `add`:

```powershell
$dotnet = if ($env:DOTNET_HOST_PATH) { $env:DOTNET_HOST_PATH } else { "dotnet" }
$assembly = "03-GettingStarted\01-first-server\solution\dotnet\bin\Debug\net10.0\dotnet.dll"
$cli = @($inspector, $dotnet, $assembly)
$options = @("--protocol-era", "modern", "--connect-timeout", "15000",
    "--format", "json")
node @cli --method tools/list @options
node @cli --method tools/call --tool-name add --tool-arg a=2 b=4 @options
```

A listagem contém `add`; a chamada retorna texto `Sum 6`. Para HTTP, inicie primeiro a
amostra HTTP e substitua os argumentos do executável e da DLL por
`http://127.0.0.1:3001/mcp --transport http`. Use o nome de ferramenta `add_numbers`;
o texto do resultado é `6`. A saída JSON da CLI envolve os dados da ferramenta em `result`.
Esses comandos não verificam a interface interativa do Inspector.

## Verificação de dependências nativas

Para verificar os projetos e os pacotes dos quais eles dependem, use a mesma
sessão do PowerShell da etapa 1:

```powershell
foreach ($project in $projects) {
    & $dotnet list $project package --vulnerable --include-transitive
    if ($LASTEXITCODE -ne 0) { throw "NuGet scan failed: $project" }
}
```

Leia também a saída do scanner, não apenas o código de saída. Um comando bem-sucedido ainda pode
relatar pacotes vulneráveis; uma fonte de avisos indisponível não significa que a
verificação esteja limpa.

## Verifique sua compreensão

Por que a chamada simulada do modelo não executa a ferramenta? O teste é executado sem
aprovação interativa, então o cliente rejeita a chamada proposta.

## Resumo e próxima etapa

As verificações locais conectam um cliente real às amostras sem chamar um modelo
ativo. Volte para [Testes e depuração](../../08-testing/README.md) para
escolher uma verificação para seu próprio servidor.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->