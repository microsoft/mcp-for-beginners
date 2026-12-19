# Executar este exemplo

Esta lição é compatível com a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## O que você vai aprender

Iniciar um servidor e inspecionar sua ferramenta, seu recurso e seu prompt.

## Pré-requisitos

Você precisa do [Node.js](https://nodejs.org/) 26.14.0 LTS, que inclui `npm` e `npx`. Use uma versão LTS compatível.
Este exemplo acompanha [seu primeiro servidor](../../README.md). Ele oferece uma
ferramenta de adição, um recurso de saudação e um prompt de revisão de código. Execute os comandos
abaixo neste diretório.

## Conceitos

Uma ferramenta executa uma ação, um recurso fornece dados e um prompt oferece uma mensagem
reutilizável. O transporte stdio transmite mensagens MCP pela entrada e saída
padrão de um processo.

## -1- Instalar as dependências

```bash
npm ci
```

## -2- Compilar o exemplo

```bash
npm run build
```

Isso compila `src/index.ts` em `build/index.js`.

## -3- Executar o exemplo

```bash
npm start
```

O servidor usa o transporte stdio, então não exibe nada e aguarda um cliente na entrada padrão. Pressione `Ctrl+C` para interrompê-lo.

## -4- Testar o exemplo

Não é necessário manter em execução o servidor da etapa 3: o inspector inicia sua própria cópia do servidor. Execute o seguinte comando:

```bash
npm run inspector
```

Isso deve iniciar um servidor web com uma interface visual que permite testar o exemplo.

Depois que o servidor estiver conectado:

- tente listar as ferramentas e executar `add`, com os argumentos 2 e 4, você deverá ver 6 no resultado.
- acesse recursos e modelos de recursos e selecione `greeting`, digite um nome e você deverá ver uma saudação com o nome informado.
- acesse prompts e selecione `review-code`, digite um código e você deverá ver um prompt solicitando a revisão dele.

### Testar no modo CLI

O inspector que você executou é um aplicativo Node.js. Você também pode iniciá-lo no modo CLI executando o seguinte comando:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Isso lista as ferramentas do servidor. A saída inclui uma `add` ferramenta com entradas numéricas
`a` e `b` , semelhante ao exemplo a seguir; metadados adicionais podem aparecer:

```text
{
  "tools": [
    {
      "name": "add",
      "inputSchema": {
        "type": "object",
        "properties": {
          "a": {
            "type": "number"
          },
          "b": {
            "type": "number"
          }
        },
        "required": [
          "a",
          "b"
        ],
        "$schema": "https://json-schema.org/draft/2020-12/schema"
      }
    }
  ]
}
```

Para invocar uma ferramenta, digite:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

O texto retornado inclui `3`, semelhante ao exemplo a seguir; metadados adicionais
podem aparecer:

```text
{
  "content": [
    {
      "type": "text",
      "text": "3"
    }
  ]
}
```

Para ler o recurso de saudação, digite:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

O conteúdo retornado inclui uma saudação, semelhante ao exemplo a seguir; metadados
adicionais podem aparecer:

```text
{
  "contents": [
    {
      "uri": "greeting://Alice",
      "text": "Hello, Alice!"
    }
  ]
}
```

> [!TIP]
> Saiba mais sobre o [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

## Solução de problemas

Se o registro do npm não encontrar o Inspector 2.18.0, use as
[instruções para compilar a partir do código-fonte](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
para compilar a CLI. A CLI compilada a partir do código-fonte é separada da interface web.

## Verifique o que você aprendeu

O Inspector precisa que o servidor da etapa 3 continue em execução? Não. O Inspector
inicia seu próprio servidor.

## Resumo

O servidor expõe uma ferramenta, um modelo de recurso e um prompt por meio de stdio.

## Próximos passos

Continue com [seu primeiro cliente](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->