# Cliente de calculadora .NET

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) com o SDK oficial C# SDK 2.4.1.

Execute um cliente que inicia um servidor de calculadora .NET local.

## O que vai aprender

Descobrir o servidor e chamar a ferramenta de adição através de stdio.

## Pré-requisitos

Utilize o [SDK do .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Utilize um clone completo do repositório e execute os comandos a partir deste diretório.
Consulte a [primeira lição sobre clientes](../../README.md).

O cliente fixa `McpClientOptions.ProtocolVersion` em `2026-07-28`, o que impede a utilização de um handshake legado como alternativa. O SDK descobre o servidor e envia metadados de versão e capacidades com cada pedido.

## -1- Compilar o servidor

O cliente inicia o servidor compilado a partir do
[projeto do servidor](../server/README.md) , que está no diretório irmão; por isso, compile-o primeiro:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- Instalar as dependências

```bash
dotnet restore
```

## -3- Executar o exemplo

```bash
dotnet run
```

O cliente apresenta a `add` ferramenta e apresenta `Result: Sum 4`. As mensagens de registo do servidor
também podem surgir em stderr.

## Teste automatizado

A partir de um clone completo do repositório, siga [as instruções para testar o .NET](../../../tests/dotnet/README.md). O conjunto de testes executa este cliente e verifica `Result: Sum 4` além das respostas de protocolo do servidor.

## Resolução de problemas

Se o cliente não conseguir iniciar o servidor, compile o `server` projeto tal como
indicado acima e verifique a versão do SDK. Em seguida, execute o cliente a partir deste diretório.

## Verifique o que aprendeu

Por que razão é necessário compilar primeiro o servidor? Este cliente inicia o assembly compilado do servidor.

## Resumo

O cliente inicia o servidor, descobre a respetiva ferramenta e chama-a.

## O que se segue

Continue com a [lição sobre clientes LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->