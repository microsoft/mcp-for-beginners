# Aprenda sobre claims JWT assinadas em TypeScript

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este exercício local assina e verifica um JSON Web Token (JWT) utilizando um
segredo didático. Não inicia um servidor MCP nem implementa OAuth. Não utilize
o segredo nem os tokens gerados para autenticação real.

## O que vai aprender

Assinar um JWT e inspecionar as claims devolvidas pela verificação.

## Pré-requisitos

Utilize Node.js 26.14.0 LTS e consulte primeiro a
[lição sobre autenticação](../../../README.md) primeiro. Neste diretório,
instale as dependências bloqueadas:

```sh
npm ci
```

## Executar código

```sh
npm run build
```

```sh
npm start
```

O resultado contém um token gerado e as claims descodificadas. As horas de emissão e de expiração
variam. Se a verificação falhar, consulte o erro apresentado pelo programa; não
partilhe credenciais ou tokens reais ao pedir ajuda.

## Conceitos

Um JWT contém claims, como um sujeito e uma data de expiração. A sua assinatura ajuda a detetar
alterações a essas claims; assinar um token não implementa o início de sessão OAuth.

## Verifique a sua compreensão

Deveria utilizar o segredo fixo deste laboratório para autenticação real? Não. É
apenas um valor didático.

## Resumo

O exemplo assina e verifica um token didático com um segredo partilhado.

## O que se segue

Explore a [solução local de autorização JWT](../../../solution/typescript/README.md),
que utiliza um segredo gerado e verifica o âmbito de autorização.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->