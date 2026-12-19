# Handlers de ferramentas de baixo nível

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um servidor local com um registo de ferramentas tipado e handlers de pedidos de baixo nível.

## O que vai aprender

Listar ferramentas e validar os respetivos argumentos antes de invocar um handler.

## Pré-requisitos

Utilize Node.js 26.14.0 LTS e o SDK modular 2.4.0. Este exemplo mantém um
registo de ferramentas tipado e instala handlers de métodos de string de baixo nível para `tools/list`
e `tools/call` até `McpServer.server`. O Zod valida os argumentos antes de
os callbacks serem executados; o SDK acrescenta o envelope moderno de pedidos e respostas.
Consulte a [lição avançada sobre servidores](../../README.md) primeiro.

## Instalar, compilar e executar

Neste diretório:

```sh
npm ci
npm run build
npm start
```

O servidor escreve os diagnósticos de arranque em stderr e aguarda JSON-RPC em
stdin. A ausência de saída em stdout não significa uma falha. Pare-o com **Ctrl+C**.

## Testar

```sh
npm test
```

O teste compila o exemplo, verifica os callbacks aritméticos e os esquemas JSON,
e chama ambas as ferramentas através do cliente oficial do SDK fixado na versão `2026-07-28`.

Com o Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

A lista contém `add` e `subtract`, cada uma exigindo valores numéricos `a` e `b`.
A chamada devolve um resultado de texto que contém a resposta do callback `3`.
O resultado da ferramenta também inclui os argumentos fornecidos; utilize valores não sensíveis
ao experimentar o exemplo.

Utilize `--tool-name add2` para experimentar uma ferramenta desconhecida, ou `--tool-arg a=1 c=2`
para omitir argumentos obrigatórios `b`. O Inspector pode rejeitar nomes desconhecidos antes do encaminhamento;
uma chamada direta chega ao resultado do servidor `isError: true` devolvido. Argumentos inválidos
devolvem um erro da ferramenta com o diagnóstico do Zod, não um resultado aritmético bem-sucedido.
A chamada devolve um resultado de texto que contém a resposta do callback

Consulte a [suite de protocolo partilhada](../../../tests/javascript/README.md) para
verificações do protocolo em bruto e a alternativa do Inspector baseada na fonte oficial quando um registo
não contém a versão fixada.

## Resolução de problemas

Se um comando não encontrar um ficheiro compilado ou pacote, execute `npm ci` e
`npm run build` neste diretório antes de tentar novamente.

## Verifique a sua compreensão

O que acontece quando um chamador omite um argumento obrigatório? O validador comunica
um erro da ferramenta em vez de devolver um resultado aritmético.

## Resumo

O registo descreve as ferramentas e valida os respetivos argumentos antes do encaminhamento.

## O que se segue

Regresse à [lição avançada sobre servidores](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->