# Aprenda sobre declarações JWT assinadas em TypeScript

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este exercício local assina e verifica um JSON Web Token (JWT) usando um
segredo didático. Ele não inicia um servidor MCP nem implementa OAuth. Não use
o segredo nem os tokens gerados para autenticação real.

## O que você vai aprender

Assinar um JWT e inspecionar as declarações retornadas pela verificação.

## Pré-requisitos

Use o Node.js 26.14.0 LTS e consulte a
[lição sobre autenticação](../../../README.md) primeiro. Neste diretório,
instale as dependências com versões fixadas:

```sh
npm ci
```

## Execute o código

```sh
npm run build
```

```sh
npm start
```

A saída contém um token gerado e as declarações decodificadas. Os horários de emissão e expiração
variam. Se a verificação falhar, confira o erro exibido pelo programa; não
compartilhe credenciais ou tokens reais ao pedir ajuda.

## Conceitos

Um JWT contém declarações, como um assunto e uma data de expiração. Sua assinatura ajuda a detectar
alterações nessas declarações; assinar um token não implementa o login OAuth.

## Teste sua compreensão

Você deve usar o segredo fixo deste laboratório para autenticação real? Não. Ele é
apenas um valor didático.

## Resumo

O exemplo assina e verifica um token didático com um segredo compartilhado.

## Próximos passos

Explore a [solução local de autorização JWT](../../../solution/typescript/README.md),
que usa um segredo gerado e verifica o escopo de autorização.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->