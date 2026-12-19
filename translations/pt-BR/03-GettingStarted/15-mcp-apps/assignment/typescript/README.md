# Tarefa do app Pedra, papel e tesoura

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este é um projeto inicial para stdio, não um conjunto de arquivos para copiar para outro projeto.

## O que você vai aprender

Ampliar a apresentação do resultado de uma ferramenta em um app MCP.

## Pré-requisitos

Revise a [lição sobre MCP Apps](../../README.md) e use o Node.js 26.14.0 LTS
com um clone completo do repositório.

## Compilar e executar

Neste diretório:

```sh
cd my-app
npm ci
npm run build
```

A partir de `my-app`, configure um host moderno compatível com MCP Apps para iniciar o servidor
com `node --import tsx main.ts`, ou use o Inspector para iniciá-lo e fazer uma chamada:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

O resultado informa se houve vitória, derrota ou empate; a escolha do servidor é aleatória.
O host ou o Inspector inicia o servidor pela entrada e saída padrão
(stdio), então não execute um `npm start` separado para essa conexão.

## Amplie o app

A `play-rps` ferramenta vincula o `ui://get-time/mcp-app.html` recurso incluído.
Amplie a apresentação do resultado em `src/mcp-app.ts`, depois recompile. Use o
[exemplo HTTP completo](../../code/typescript/README.md) para conectar o
host de navegador incluído em vez de configurar um host desktop para stdio.

## Solução de problemas

Se o recurso da interface não carregar, recompile a partir de `my-app` para gerar o HTML.
Se o Inspector não conseguir instalar a partir do seu registro, consulte a
[alternativa de compilação a partir do código-fonte](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Verifique o que você aprendeu

Este projeto inicial para stdio inclui o host de navegador? Não. Use o exemplo HTTP
vinculado e o host dele para testar no navegador.

## Resumo

O host renderiza um recurso de app vinculado à `play-rps` ferramenta.

## Próximos passos

Compare suas alterações com o [exemplo HTTP completo](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->