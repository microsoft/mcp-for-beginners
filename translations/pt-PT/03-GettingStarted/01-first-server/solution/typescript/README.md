# Executar este exemplo

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

## O que vai aprender

Iniciar um servidor e inspecionar a respetiva ferramenta, recurso e prompt.

## Pré-requisitos

Precisa do [Node.js](https://nodejs.org/) 26.14.0 LTS, que inclui `npm` e `npx`. Utilize uma versão LTS suportada.
Este exemplo acompanha [o seu primeiro servidor](../../README.md). Disponibiliza uma
ferramenta de adição, um recurso de saudação e um prompt para revisão de código. Execute os comandos
abaixo a partir deste diretório.

## Conceitos

Uma ferramenta executa uma ação, um recurso fornece dados e um prompt disponibiliza uma
mensagem reutilizável. O transporte stdio transmite mensagens MCP através da entrada e
saída padrão de um processo.

## -1- Instalar as dependências

```bash
npm ci
```

## -2- Compilar o exemplo

```bash
npm run build
```

Isto compila `src/index.ts` em `build/index.js`.

## -3- Executar o exemplo

```bash
npm start
```

O servidor utiliza o transporte stdio, por isso não apresenta qualquer saída e aguarda um cliente em stdin. Prima `Ctrl+C` para o parar.

## -4- Testar o exemplo

Não precisa de manter o servidor do passo 3 em execução: o Inspector inicia a sua própria cópia do servidor. Execute o seguinte comando:

```bash
npm run inspector
```

Isto deverá iniciar um servidor Web com uma interface visual que lhe permite testar o exemplo.

Depois de o servidor estar ligado:

- experimente listar as ferramentas e executar `add`, com os argumentos 2 e 4, deverá ver 6 no resultado.
- aceda a Recursos e Modelos de recursos e selecione `greeting`, introduza um nome e deverá ver uma saudação com o nome que forneceu.
- aceda a Prompts e selecione `review-code`, introduza algum código e deverá ver um prompt a pedir-lhe que o reveja.

### Testar no modo CLI

O Inspector que executou é uma aplicação Node.js. Também pode iniciá-lo no modo CLI executando o seguinte comando:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/list
```

Este comando lista as ferramentas do servidor. O resultado inclui uma `add` ferramenta com entradas numéricas
`a` e `b` como no exemplo seguinte; poderão ser apresentados metadados adicionais:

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

Para invocar uma ferramenta, escreva:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

O texto devolvido inclui `3`, semelhante ao seguinte; poderão ser apresentados metadados
adicionais:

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

Para ler o recurso de saudação, escreva:

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli node ./build/index.js --protocol-era modern --method resources/read --uri greeting://Alice
```

O conteúdo devolvido inclui uma saudação, semelhante à seguinte; os metadados adicionais
podem ser apresentados:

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

## Resolução de problemas

Se o seu registo npm não encontrar o Inspector 2.18.0, utilize as
[instruções para compilar a partir do código-fonte](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
para compilar a respetiva CLI. A CLI compilada a partir do código-fonte é independente da interface Web.

## Teste os seus conhecimentos

O Inspector precisa de manter o servidor do passo 3 em execução? Não. O Inspector
inicia o seu próprio servidor.

## Resumo

O servidor disponibiliza uma ferramenta, um modelo de recurso e um prompt através de stdio.

## A seguir

Continue com [o seu primeiro cliente](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->