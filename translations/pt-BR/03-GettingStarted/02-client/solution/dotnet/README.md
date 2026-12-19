# .NET: cliente da calculadora

Esta lição tem como alvo a [especificação do MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) com o C# SDK 2.4.1.

Execute um cliente que inicia um servidor local de calculadora em .NET.

## O que você vai aprender

Descubra o servidor e chame a ferramenta de adição dele por stdio.

## Pré-requisitos

Use o [SDK do .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15).
Use um clone completo do repositório e execute os comandos a partir deste diretório.
Consulte a [primeira lição sobre clientes](../../README.md).

O cliente fixa `McpClientOptions.ProtocolVersion` em `2026-07-28`, o que impede o fallback para um handshake legado. O SDK descobre o servidor e envia metadados de versão e recursos em cada solicitação.

## -1- Compile o servidor

O cliente inicia o servidor compilado a partir do diretório irmão
[servidor](../server/README.md) ; portanto, compile-o primeiro:

```bash
cd ../server
dotnet build
cd ../dotnet
```

## -2- Instale as dependências

```bash
dotnet restore
```

## -3- Execute o exemplo

```bash
dotnet run
```

O cliente lista a ferramenta `add` e informa `Result: Sum 4`. As mensagens de log do servidor
também podem aparecer em stderr.

## Teste automatizado

A partir de um clone completo do repositório, siga [as instruções de teste do .NET](../../../tests/dotnet/README.md). O conjunto de testes executa este cliente e verifica `Result: Sum 4` além das respostas de protocolo do servidor.

## Solução de problemas

Se o cliente não conseguir iniciar o servidor, compile o projeto irmão `server` conforme
mostrado acima e verifique a versão do SDK. Em seguida, execute o cliente a partir deste diretório.

## Verifique seu entendimento

Por que compilar o servidor primeiro? Este cliente inicia o assembly compilado do servidor.

## Resumo

O cliente inicia o servidor, descobre a ferramenta dele e a chama.

## O que vem a seguir

Continue com a lição sobre o [cliente de LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->