# Servidor de calculadora para o cliente .NET

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) com o C oficial# SDK 2.4.1.

Crie o servidor de calculadora utilizado pelo cliente .NET.

## O que vai aprender

Iniciar um servidor stdio e ligá-lo ao cliente complementar.

## Pré-requisitos

Utilize o [SDK .NET 10 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15) e um clone integral do repositório.
Consulte a [primeira lição sobre o cliente](../../README.md).

## Compilar e executar

A partir deste diretório:

```shell
dotnet build
dotnet run --no-build
```

O servidor aguarda pedidos stdio e regista mensagens em stderr. O SDK trata da descoberta, dos metadados do protocolo por pedido e dos envelopes de resultados. A ferramenta `add` aceita argumentos inteiros `a` e `b`; `a=2, b=4` devolve `Sum 6`.

O [cliente básico](../dotnet/README.md) inicia automaticamente o servidor compilado. Não deixe um processo de servidor separado em execução para o utilizar.

## Testar

A partir da raiz do repositório, siga [as instruções de teste do .NET](../../../tests/dotnet/README.md). O conjunto de testes utiliza um cliente rigoroso `2026-07-28` para descobrir o servidor, listar e chamar `add`, e verificar erros de versão não suportada sem um handshake de inicialização.

## Resolução de problemas

Se o cliente não conseguir iniciar o servidor, execute `dotnet build` neste diretório
e confirme que está selecionado o SDK .NET 10.

## Verifique o que aprendeu

É necessário um processo de servidor separado para o cliente .NET? Não. O cliente
inicia automaticamente o servidor compilado.

## Resumo

O cliente complementar inicia este servidor compilado como um subprocesso.

## O que se segue

Execute o [cliente .NET básico](../dotnet/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->