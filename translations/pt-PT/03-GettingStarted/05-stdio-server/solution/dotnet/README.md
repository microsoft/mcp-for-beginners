# Servidor MCP stdio — solução .NET

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) com o C# SDK 2.4.1.

## Descrição geral

Esta solução comunica através da entrada e saída padrão, em vez de abrir um listener HTTP. O SDK implementa a descoberta, os metadados de versão e capacidades por pedido e os `resultType` campos.

## O que vai aprender

Iniciar um servidor stdio e inspecionar as respetivas quatro ferramentas.

## Pré-requisitos

- [SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15)
- [Node.js 26.14.0 LTS](https://nodejs.org/) para o Inspector 2.18.0
- Conhecimentos básicos de injeção de dependências do .NET
- Consulte a [lição sobre stdio](../../README.md).

## Instruções de configuração

Execute estes comandos a partir deste diretório.

### Passo 1: Restaurar as dependências

```bash
dotnet restore
```

### Passo 2: Compilar o projeto

```bash
dotnet build
```

## Executar o servidor

O servidor stdio funciona de forma diferente do antigo servidor baseado em HTTP. Em vez de iniciar um servidor Web, comunica através de stdin/stdout:

```bash
dotnet run
```

**Importante**: O servidor parecerá ficar bloqueado — isto é normal! Está à espera de mensagens JSON-RPC provenientes de stdin.
O servidor regista os nomes e números fornecidos em stderr. Utilize
exemplos não confidenciais e reveja os registos antes de os partilhar.

## Testar o servidor

Para verificações automatizadas, siga [as instruções de teste do .NET](../../../tests/dotnet/README.md) a partir de uma cópia completa do repositório. Estas fixam a versão do protocolo `2026-07-28` e testam a descoberta e as quatro ferramentas.

### Método 1: Utilizar o MCP Inspector (Recomendado)

```powershell
npx @modelcontextprotocol/inspector@2.18.0 dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll
```

Isto irá:
1. Iniciar o servidor como um subprocesso
2. Abrir uma interface Web para testes
3. Permitir-lhe testar interativamente todas as ferramentas do servidor

### Método 2: Testes diretamente na linha de comandos

Listar as ferramentas sem abrir a interface interativa:

```powershell
npx @modelcontextprotocol/inspector@2.18.0 --cli dotnet .\bin\Debug\net10.0\mcp-stdio-server.dll --method tools/list --protocol-era modern
```

Se o seu registo npm não contiver a versão fixada do Inspector, as
[instruções de teste do .NET](../../../tests/dotnet/README.md) explicam como
o compilar a partir do código-fonte. Mantenha `--protocol-era modern` para evitar o valor predefinido legado da CLI
.

### Ferramentas disponíveis

O servidor disponibiliza as seguintes ferramentas:

- **add_numbers(a, b)**: Somar dois números
- **multiply_numbers(a, b)**: Multiplicar dois números
- **get_greeting(name)**: Gerar uma saudação personalizada
- **get_server_info()**: Obter informações sobre o servidor

Os métodos C# são chamados `AddNumbers`, `MultiplyNumbers`, entre outros; o SDK MCP C# publica-os em snake_case, por isso utilize estes nomes ao chamar as ferramentas.

### Testar com o Claude Desktop

Para utilizar este servidor com o Claude Desktop, adicione esta configuração ao seu `claude_desktop_config.json`:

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

Compile primeiro e utilize o caminho absoluto para o DLL compilado, porque o Claude
Desktop não inicia o servidor a partir desta pasta. Isto também mantém os ficheiros de saída da compilação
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

Esta aplicação de consola utiliza `Host.CreateApplicationBuilder()` e `WithStdioServerTransport()`. Para um serviço de rede, utilize o exemplo separado de [HTTP Streamable](../../../06-http-streaming/solution/dotnet/README.md), que utiliza ASP.NET Core e `app.MapMcp()`.

**Nota sobre funcionalidades legadas:** HTTP+SSE está obsoleto. HTTP Streamable continua a ser suportado; não é o mesmo transporte que a abordagem HTTP+SSE obsoleta.

## Funcionalidades de desenvolvimento

- **Injeção de dependências**: Suporte completo para DI nos serviços e no registo
- **Registo estruturado**: Registo adequado em stderr utilizando `ILogger<T>`
- **Atributos de ferramentas**: Definição simples de ferramentas utilizando `[McpServerTool]` atributos
- **Suporte assíncrono**: Todas as ferramentas suportam operações assíncronas
- **Tratamento de erros**: Tratamento de erros e registo robustos

## Sugestões de desenvolvimento

- Utilize `ILogger` para registo (nunca escreva diretamente em stdout)
- Compile com `dotnet build` antes de testar
- Teste com o Inspector para depuração visual
- Todos os registos são enviados para stderr: `Program.cs` define `LogToStandardErrorThreshold = LogLevel.Trace` no registador da consola, cujo destino predefinido é stdout
- O servidor trata corretamente os sinais de encerramento

Esta solução demonstra o transporte stdio utilizando .NET e a especificação MCP
atual.

## Resolução de problemas

Se o Inspector não conseguir iniciar o servidor, verifique se `dotnet build` foi concluído e se
o DLL compilado existe no caminho indicado acima.

## Verifique a sua compreensão

Porque devem os registos do servidor ser enviados para stderr? O stdout transporta as mensagens MCP para o cliente.

## Resumo

O servidor trata chamadas de ferramentas através de stdio sem abrir uma porta HTTP.

## O que se segue

Continue com [HTTP Streamable](../../../06-http-streaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->