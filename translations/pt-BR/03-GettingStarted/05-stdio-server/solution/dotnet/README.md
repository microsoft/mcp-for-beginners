# Servidor MCP stdio - solução .NET

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) com o C# SDK 2.4.1.

## Visão geral

Esta solução se comunica por meio da entrada e saída padrão, em vez de abrir um listener HTTP. O SDK implementa descoberta, metadados de versão e recursos por solicitação, além de `resultType` campos.

## O que você vai aprender

Iniciar um servidor stdio e inspecionar suas quatro ferramentas.

## Pré-requisitos

- [SDK do .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) para o Inspector 2.18.0
- Conhecimento básico de injeção de dependência do .NET
- Consulte a [lição sobre stdio](../../README.md).

## Instruções de configuração

Execute estes comandos neste diretório.

### Etapa 1: Restaurar as dependências

```bash
dotnet restore
```

### Etapa 2: Compilar o projeto

```bash
dotnet build
```

## Executar o servidor

O servidor stdio é executado de forma diferente do antigo servidor baseado em HTTP. Em vez de iniciar um servidor Web, ele se comunica por stdin/stdout:

```bash
dotnet run
```

**Importante**: O servidor parecerá travar — isso é normal! Ele está aguardando mensagens JSON-RPC em stdin.
O servidor registra os nomes e números fornecidos em stderr. Use
exemplos não confidenciais e revise os logs antes de compartilhá-los.

## Testar o servidor

Para verificações automatizadas, siga [as instruções de teste do .NET](../../../tests/dotnet/README.md) de um clone completo do repositório. Elas fixam a versão do protocolo `2026-07-28` e exercitam a descoberta e todas as quatro ferramentas.

### Método 1: Usando o MCP Inspector (Recomendado)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Isso vai:
1. Iniciar seu servidor como um subprocesso
2. Abrir uma interface Web para testes
3. Permitir que você teste interativamente todas as ferramentas do servidor

### Método 2: Teste direto pela linha de comando

Listar as ferramentas sem abrir a interface interativa:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Se o registro npm não contiver a versão fixada do Inspector, as
[instruções de teste do .NET](../../../tests/dotnet/README.md) explicam como
compilá-lo a partir do código-fonte. Mantenha `--protocol-era modern` para evitar o padrão legado da CLI
.

### Ferramentas disponíveis

O servidor fornece estas ferramentas:

- **add_numbers(a, b)**: Somar dois números
- **multiply_numbers(a, b)**: Multiplicar dois números
- **get_greeting(name)**: Gerar uma saudação personalizada
- **get_server_info()**: Obter informações sobre o servidor

Os métodos de C# são chamados `AddNumbers`, `MultiplyNumbers`, e assim por diante; o SDK MCP C# os publica em snake_casesnake_case; por isso, use esses nomes ao chamar as ferramentas.

### Testar com o Claude Desktop

Para usar este servidor com o Claude Desktop, adicione esta configuração ao seu `claude_desktop_config.json`:

```json
{
  "mcpServers": {
    "example-stdio-server": {
      "command": "dotnet",
      "args": ["/absolute/path/to/mcp-stdio-server.dll"]
    }
  }
}
```

Compile primeiro e use o caminho absoluto para a DLL compilada, pois o Claude
Desktop não inicia o servidor a partir desta pasta. Isso também mantém a saída da compilação
fora do fluxo do protocolo stdio.

## Estrutura do projeto

```text
dotnet/
├── Program.cs           # Main server setup and configuration
├── Tools.cs            # Tool implementations
├── server.csproj       # Project file with dependencies
├── server.sln         # Solution file
└── README.md          # This file
```

## Escolha do transporte

Esta aplicação de console usa `Host.CreateApplicationBuilder()` e `WithStdioServerTransport()`. Para um serviço de rede, use a amostra separada de [HTTP Streamable](../../../06-http-streaming/solution/dotnet/README.md), que usa ASP.NET Core e `app.MapMcp()`.

**Observação sobre legado:** HTTP+SSE foi descontinuado. HTTP Streamable continua sendo compatível; não é o mesmo transporte que a abordagem HTTP+SSE descontinuada.

## Recursos de desenvolvimento

- **Injeção de dependência**: Suporte completo a DI para serviços e registro em log
- **Registro estruturado**: Registro adequado em stderr usando `ILogger<T>`
- **Atributos de ferramenta**: Definição clara de ferramentas usando `[McpServerTool]` atributos
- **Suporte assíncrono**: Todas as ferramentas oferecem suporte a operações assíncronas
- **Tratamento de erros**: Tratamento de erros e registro em log sem interrupções

## Dicas de desenvolvimento

- Use `ILogger` para registrar logs (nunca grave diretamente em stdout)
- Compile com `dotnet build` antes de testar
- Teste com o Inspector para depuração visual
- Todo o registro em log vai para stderr: `Program.cs` define `LogToStandardErrorThreshold = LogLevel.Trace` no logger de console, cujo destino padrão é stdout
- O servidor trata os sinais de encerramento de forma adequada

Esta solução demonstra o transporte stdio usando .NET e a especificação MCP
atual.

## Solução de problemas

Se o Inspector não conseguir iniciar o servidor, verifique se a `dotnet build` compilação foi concluída e se
a DLL compilada existe no caminho indicado acima.

## Verifique sua compreensão

Por que os logs do servidor devem ir para stderr? Stdout transporta as mensagens MCP para o cliente.

## Resumo

O servidor trata chamadas de ferramentas por stdio sem abrir uma porta HTTP.

## Próximos passos

Continue com [HTTP Streamable](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->