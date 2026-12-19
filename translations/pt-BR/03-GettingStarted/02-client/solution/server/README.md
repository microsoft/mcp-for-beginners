# Servidor de calculadora para o cliente .NET

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) com o C# oficial# SDK 2.4.1.

Crie o servidor de calculadora usado pelo cliente .NET.

## O que você vai aprender

Inicie um servidor stdio e conecte-o ao cliente complementar.

## Pré-requisitos

Use o [SDK do .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) e um clone completo do repositório.
Consulte a [primeira lição do cliente](../../README.md).

## Compilar e executar

Neste diretório:

```shell
dotnet build
dotnet run --no-build
```

O servidor aguarda solicitações stdio e registra mensagens em stderr. O SDK cuida da descoberta, dos metadados de protocolo por solicitação e dos envelopes de resultado. Sua `add` ferramenta aceita argumentos inteiros `a` e `b`; `a=2, b=4` retorna `Sum 6`.

O [cliente básico](../dotnet/README.md) inicia automaticamente o servidor compilado. Não deixe um processo do servidor separado em execução para usá-lo.

## Testar

Na raiz do repositório, siga [as instruções de teste do .NET](../../../tests/dotnet/README.md). A suíte usa um cliente rigoroso para descobrir o servidor, listar e chamar `2026-07-28` e verificar erros de versão não compatível `add`, sem um handshake de inicialização.

## Solução de problemas

Se o cliente não conseguir iniciar o servidor, execute `dotnet build` neste diretório
e confira se o SDK do .NET 10 está selecionado.

## Verifique o que você aprendeu

Você precisa de um processo de servidor separado para o cliente .NET? Não. O cliente
inicia automaticamente o servidor compilado.

## Resumo

O cliente complementar inicia este servidor compilado como um subprocesso.

## Próximos passos

Execute o [cliente básico do .NET](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->