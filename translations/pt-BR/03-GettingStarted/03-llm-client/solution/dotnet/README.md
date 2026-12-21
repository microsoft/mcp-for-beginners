# Execute este exemplo

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) com o SDK C# oficial# SDK 2.4.1.

Execute um cliente .NET que conecta um modelo a um servidor de calculadora local.

## O que você aprenderá

Converta ferramentas MCP em definições de ferramentas para o modelo e execute uma ferramenta selecionada.

## Pré-requisitos

> [!NOTE]
> Implante um modelo ativo, como `gpt-5.1` no Microsoft Foundry e configure
> o endpoint, a chave de API e o nome da implantação.
>
> ```bash
> # zsh/bash
> export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
> export AZURE_OPENAI_API_KEY="<api-key>"
> export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
> ```
>
> ```powershell
> # PowerShell
> $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
> $env:AZURE_OPENAI_API_KEY = "<api-key>"
> $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
> ```

Use o [SDK do .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Use um clone completo do repositório e execute os comandos neste diretório. As solicitações ao provedor
podem gerar cobranças. O prompt de aritmética fixa e as definições de ferramentas
são enviados ao provedor do modelo; use exemplos não confidenciais se fizer alterações.
Os argumentos das chamadas de ferramentas são exibidos; revise a saída antes de compartilhá-la.

O cliente MCP fixa a versão do protocolo `2026-07-28` para que a descoberta e os metadados de cada solicitação não recorram silenciosamente a um handshake legado. O cliente OpenAI chama o modelo diretamente; este exemplo não usa amostragem MCP iniciada pelo servidor.

## Compilar o servidor

O cliente inicia o servidor .NET compilado de `02-client/solution/server`, portanto compile-o primeiro:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Instalar bibliotecas

```sh
dotnet restore
```

Isso instala o cliente OpenAI .NET e o SDK do Model Context Protocol.

## Executar

```sh
dotnet run
```

Com um modelo que seleciona a ferramenta `add` , revise o nome e os argumentos e
digite `y` para aprovar. Uma recusa ou entrada não interativa resulta em falha segura. A saída
pode ser semelhante à seguinte; a escolha e a resposta do modelo podem variar.

```text
Setting up stdio transport
Listing tools
Connected to server with tools: add
Tool description: Adds two numbers
Tool parameters: {"type":"object","properties":{"a":{"type":"integer"},"b":{"type":"integer"}},"required":["a","b"]}
Tool definition: OpenAI.Chat.ChatTool
MCP Tools def: 0: OpenAI.Chat.ChatTool
Approve tool call {"tool":"add","arguments":{"a":2,"b":4}}? [y/N] y
Sum 6
```

O cliente lista as ferramentas do servidor, fornece suas definições ao modelo
e exibe o resultado quando o modelo seleciona uma ferramenta. Este exemplo não envia
o resultado da ferramenta de volta ao modelo para outra resposta.

## Testar sem credenciais de nuvem

Em um clone completo do repositório, siga [as instruções de teste do .NET](../../../tests/dotnet/README.md). O conjunto de testes inicia um endpoint local simulado de modelo, verifica a definição de ferramenta gerada e confirma que uma chamada de ferramenta não interativa é rejeitada. Ele não faz chamadas à nuvem e não requer credenciais.

A execução ao vivo do Microsoft Foundry requer credenciais e uma implantação ativa.
O mock não valida a autorização na nuvem nem a disponibilidade do modelo.

## Solução de problemas

Se o cliente não conseguir iniciar o servidor, verifique se `dotnet build` foi concluído
no diretório do servidor. Em caso de erros do provedor, confira o endpoint, o nome da implantação
e a chave de API no mesmo terminal; não compartilhe a chave.

## Verifique sua compreensão

O mock offline verifica o acesso à sua implantação na nuvem? Não. Ele testa o
cliente e o servidor MCP sem fazer uma solicitação à nuvem.

## Resumo

O cliente fornece as definições das ferramentas MCP ao modelo e chama o servidor.

## Próximos passos

Continue com [usando um servidor no VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->