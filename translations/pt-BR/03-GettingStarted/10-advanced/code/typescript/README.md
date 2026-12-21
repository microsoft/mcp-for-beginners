# Manipuladores de ferramentas de baixo nível

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um servidor local com um registro tipado de ferramentas e manipuladores de solicitações de baixo nível.

## O que você aprenderá

Liste ferramentas e valide seus argumentos antes de invocar um manipulador.

## Pré-requisitos

Use Node.js 26.14.0 LTS e o SDK modular 2.4.0. Este exemplo mantém um registro tipado de
ferramentas e instala manipuladores de baixo nível para métodos de string `tools/list`
e `tools/call` até `McpServer.server`. O Zod valida os argumentos antes de
os callbacks serem executados; o SDK adiciona o envelope moderno de solicitação e resposta.
Consulte a [lição avançada sobre servidores](../../README.md) primeiro.

## Instalar, compilar e executar

Neste diretório:

```sh
npm ci
npm run build
npm start
```

O servidor grava diagnósticos de inicialização em stderr e aguarda JSON-RPC em
stdin. A ausência de saída em stdout não significa falha. Interrompa-o com **Ctrl+C**.

## Testar

```sh
npm test
```

O teste compila o exemplo, verifica os callbacks aritméticos e os esquemas JSON,
e chama as duas ferramentas por meio do cliente oficial do SDK fixado na versão `2026-07-28`.

Com o Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

A lista contém `add` e `subtract`, cada uma exigindo valores numéricos `a` e `b`.
A chamada retorna um resultado de texto contendo a resposta do callback `3`.
O resultado da ferramenta também inclui os argumentos fornecidos; use valores não confidenciais
ao experimentar o exemplo.

Use `--tool-name add2` para testar uma ferramenta desconhecida ou `--tool-arg a=1 c=2`
para omitir os argumentos obrigatórios `b`. O Inspector pode rejeitar nomes desconhecidos antes do despacho;
uma chamada direta chega ao resultado do `isError: true` servidor. Argumentos inválidos
retornam um erro da ferramenta com o diagnóstico do Zod, e não um resultado
aritmético bem-sucedido.

Consulte a [suíte de protocolo compartilhada](../../../tests/javascript/README.md) para
verificações do protocolo bruto e a alternativa do Inspector baseada na fonte oficial quando o registro
não contém a versão fixada.

## Solução de problemas

Se um comando não encontrar um arquivo compilado ou pacote, execute `npm ci` e
`npm run build` neste diretório antes de tentar novamente.

## Verifique se você entendeu

O que acontece quando quem chama omite um argumento obrigatório? O validador informa
um erro da ferramenta em vez de retornar um resultado aritmético.

## Resumo

O registro descreve as ferramentas e valida seus argumentos antes do despacho.

## Próximos passos

Volte à [lição avançada sobre servidores](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->