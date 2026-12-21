# Execute este exemplo

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) com o C# SDK 2.4.1.

Execute um cliente .NET que liga um modelo a um servidor de calculadora local.

## O que irá aprender

Converta ferramentas MCP em definições de ferramentas para o modelo e execute uma ferramenta selecionada.

## Pré-requisitos

> [!NOTE]
> Implemente um modelo ativo, como `gpt-5.1` no Microsoft Foundry e configure
> o respetivo ponto final, chave de API e nome da implementação.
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

Utilize o [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Utilize uma clonagem completa do repositório e execute os comandos a partir deste diretório. As chamadas ao fornecedor
podem ter custos. O pedido de aritmética fixo e as definições das ferramentas
são enviados ao fornecedor do modelo; utilize exemplos sem dados confidenciais se os alterar.
Os argumentos das chamadas às ferramentas são apresentados, por isso reveja o resultado antes de o partilhar.

O cliente MCP fixa a versão do protocolo `2026-07-28` para que a descoberta e os metadados de cada pedido não recorram silenciosamente a um handshake legado. O cliente OpenAI chama o modelo diretamente; este exemplo não utiliza amostragem MCP iniciada pelo servidor.

## Compilar o servidor

O cliente inicia o servidor .NET compilado a partir de `02-client/solution/server`, por isso compile-o primeiro:

```sh
cd ../../../02-client/solution/server
dotnet build
cd ../../../03-llm-client/solution/dotnet
```

## Instalar as bibliotecas

```sh
dotnet restore
```

Isto instala o cliente OpenAI para .NET e o SDK do Model Context Protocol.

## Executar

```sh
dotnet run
```

Com um modelo que selecione a `add` ferramenta, reveja o respetivo nome e argumentos e
introduza `y` para aprovar. Uma recusa ou entrada não interativa resulta numa falha segura. O resultado
pode ser semelhante ao seguinte; a escolha e a resposta do modelo podem variar.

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

O cliente apresenta as ferramentas do servidor, fornece as respetivas definições ao modelo
e apresenta o resultado quando o modelo seleciona uma ferramenta. Este exemplo não envia
o resultado da ferramenta de volta ao modelo para obter outra resposta.

## Testar sem credenciais na nuvem

A partir de uma clonagem completa do repositório, siga [as instruções de teste do .NET](../../../tests/dotnet/README.md). O conjunto de testes inicia um ponto final local de modelo simulado, verifica a definição da ferramenta gerada e confirma que uma chamada à ferramenta não interativa é rejeitada. Não efetua chamadas à nuvem nem necessita de credenciais.

A execução em direto no Microsoft Foundry requer credenciais e uma implementação ativa.
O modelo simulado não valida a autorização na nuvem nem a disponibilidade do modelo.

## Resolução de problemas

Se o cliente não conseguir iniciar o servidor, verifique se a compilação `dotnet build` foi concluída no
diretório do servidor. Em caso de erros do fornecedor, verifique o ponto final, o nome da implementação
e a chave de API no mesmo terminal; não partilhe a chave.

## Verifique o que aprendeu

O modelo offline verifica o acesso à sua implementação na nuvem? Não. Testa o
cliente e o servidor MCP sem efetuar um pedido à nuvem.

## Resumo

O cliente fornece ao modelo as definições das ferramentas MCP e chama o servidor.

## O que se segue

Continue com [a utilização de um servidor no VS Code.](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->