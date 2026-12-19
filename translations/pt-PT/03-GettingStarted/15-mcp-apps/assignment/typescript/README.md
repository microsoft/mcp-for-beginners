# Exercício da aplicação Pedra-papel-tesoura

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este projeto inicial para stdio não é um conjunto de ficheiros para copiar para outro projeto.

## O que vai aprender

Expandir a apresentação do resultado de uma ferramenta numa MCP App.

## Pré-requisitos

Reveja a [lição sobre MCP Apps](../../README.md) e utilize Node.js 26.14.0 LTS
com um clone completo do repositório.

## Compilar e executar

A partir deste diretório:

```sh
cd my-app
npm ci
npm run build
```

A partir de `my-app`, configure um anfitrião moderno compatível com MCP Apps para iniciar o servidor
com `node --import tsx main.ts`, ou utilize o Inspector para o iniciar e chamar:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node --import tsx main.ts \
  --protocol-era modern --method tools/call --tool-name play-rps \
  --tool-arg choice=rock
```

O resultado indica uma vitória, uma derrota ou um empate; a escolha do servidor é aleatória.
O anfitrião ou o Inspector inicia o servidor através da entrada e saída padrão
(stdio), por isso, não inicie um `npm start` para essa ligação.

## Expandir a aplicação

A `play-rps` liga-se ao `ui://get-time/mcp-app.html` incorporado.
Expanda a apresentação do resultado em `src/mcp-app.ts`, e volte a compilar. Utilize o
[exemplo HTTP completo](../../code/typescript/README.md) para ligar o
anfitrião de navegador incluído, em vez de configurar um anfitrião de ambiente de trabalho com stdio.

## Resolução de problemas

Se não for possível carregar o recurso da interface de utilizador, volte a compilar a partir de `my-app` para gerar o respetivo HTML.
Se não conseguir instalar o Inspector a partir do seu registo, consulte a
[alternativa de compilação a partir do código-fonte](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md).

## Verifique se compreendeu

Este projeto inicial para stdio inclui o anfitrião de navegador? Não. Utilize o exemplo HTTP associado
e o respetivo anfitrião para testes no navegador.

## Resumo

O anfitrião apresenta um recurso de aplicação associado à `play-rps` ferramenta.

## O que se segue

Compare as suas alterações com o [exemplo HTTP completo](../../code/typescript/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->