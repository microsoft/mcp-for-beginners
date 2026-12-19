# Autorização JWT local

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um servidor local que verifica um token de aprendizagem assinado e o respetivo âmbito.

## O que vai aprender

Gere um token, chame uma ferramenta protegida e explore um âmbito rejeitado.

## Pré-requisitos

Use Node.js 26.14.0 LTS. Este exercício local de HS256 ensina a validação de tokens e
as verificações de âmbito, não OAuth de produção. Não o exponha publicamente nem reutilize os seus
tokens de aprendizagem.
Consulte primeiro a [lição de autenticação](../../README.md) em primeiro lugar.

## Configurar e executar

Neste diretório, instale as dependências e compile:

```sh
npm ci
npm run build
```

Gere um segredo de assinatura no PowerShell e, em seguida, um token de curta duração:

```powershell
$env:JWT_SECRET = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
npm run generate
npm start
```

O gerador guarda o token no ficheiro ignorado `.env.token` sem
o imprimir nem alterar `.env`. A geração de outro token substitui `.env.token`.
Não partilhe o token nem submeta o ficheiro ao controlo de versões. Restrinja o acesso ao ficheiro através das permissões do seu sistema operativo.
O token expira após uma hora.
Em sistemas POSIX, o gerador define permissões apenas para o proprietário antes de escrever,
incluindo ao substituir um ficheiro existente. No Windows, configure a ACL do ficheiro
por si; os bits de modo POSIX não fornecem proteção ACL do Windows.
Num segundo terminal neste diretório, execute `npm run client`. O cliente lê
este token e fixa `2026-07-28`;
o servidor verifica HS256, a expiração, o emissor, a audiência, o utilizador e o `User.Read` âmbito
em cada pedido. Defina o mesmo `JWT_SECRET` ao reiniciar o servidor.

O servidor associa-se a `127.0.0.1:8000/mcp`, rejeita valores não fidedignos de Host/Origin,
e não mantém transportes de sessão. `process-files` recebe a sua lista de ficheiros
explicitamente, em vez de persistir estado oculto por sessão. O cliente
indica `Files processed: 3`: o exemplo conta os nomes fornecidos; não
lê esses ficheiros. Em `src/server.ts`, altere o âmbito obrigatório de `User.Read`
para `User.Write`, recompile e reinicie para observar um `403`. Restaure o
âmbito original e recompile quando terminar.

## Conceitos

Um token Web JSON (JWT) contém declarações como o emissor e a audiência.
HS256 assina o token com um segredo partilhado; um âmbito identifica uma permissão.
Este exercício local não é um servidor de autorização OAuth.

## Resolução de problemas

Se o cliente ou o script de verificação do token indicar `Run npm run generate first`,
execute `npm run generate` neste diretório para criar `.env.token`e tente novamente.

Se o cliente receber `401`, gere um novo token com o mesmo `JWT_SECRET`
utilizado pelo servidor em execução. Verifique se o servidor está em execução se a ligação
for recusada.

## Executar os testes de regressão

Execute `npm test` neste diretório para os testes de regressão da geração de tokens e dos ficheiros de tokens.
O conjunto partilhado de testes de validação JavaScript também executa estes testes.
O teste de permissões POSIX é ignorado no Windows e não valida as ACLs do Windows.

## Verifique a sua compreensão

Uma assinatura válida, por si só, concede acesso? Não. Este servidor também verifica
as declarações do token e o âmbito obrigatório.

## Resumo

O servidor verifica a assinatura, as declarações e o âmbito obrigatório de um token.

## O que se segue

Continue para [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->