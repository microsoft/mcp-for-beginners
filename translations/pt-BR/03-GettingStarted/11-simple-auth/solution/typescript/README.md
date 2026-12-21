# Autorização JWT local

Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um servidor local que verifica um token de ensino assinado e seu escopo.

## O que você vai aprender

Gere um token, chame uma ferramenta protegida e explore um escopo rejeitado.

## Pré-requisitos

Use Node.js 26.14.0 LTS. Este exercício local com HS256 ensina a validação de tokens e
verificações de escopo, não o OAuth de produção. Não o exponha publicamente nem reutilize seus
tokens de ensino.
Leia primeiro a [lição sobre autenticação](../../README.md) .

## Configure e execute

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

O gerador armazena o token no `.env.token` arquivo ignorado sem
imprimi-lo nem alterar `.env`. Gerar outro token substitui `.env.token`.
Não compartilhe o token nem faça commit do arquivo. Restrinja o acesso ao arquivo usando
as permissões do seu sistema operacional. O token expira após uma hora.
Em sistemas POSIX, o gerador define permissões exclusivas para o proprietário antes de gravar,
inclusive ao substituir um arquivo existente. No Windows, configure você mesmo a ACL do arquivo;
os bits de modo POSIX não oferecem proteção por ACL no Windows.
Em um segundo terminal neste diretório, execute `npm run client`. O cliente lê
este token e fixa `2026-07-28`;
o servidor verifica HS256, expiração, emissor, público, usuário e `User.Read` escopo
em cada solicitação. Defina o mesmo `JWT_SECRET` ao reiniciar o servidor.

O servidor escuta em `127.0.0.1:8000/mcp`, rejeita valores de Host/e Origin não confiáveis,
e não mantém transportes de sessão. `process-files` recebe explicitamente sua lista de
arquivos, em vez de persistir estado oculto por sessão. O cliente
informa `Files processed: 3`: o exemplo conta os nomes fornecidos; ele não
lê esses arquivos. Em `src/server.ts`altere o escopo obrigatório de `User.Read`
para `User.Write`, recompile e reinicie para observar um `403`. Restaure o
escopo original e recompile ao terminar.

## Conceitos

Um JSON Web Token (JWT) contém declarações, como o emissor e o público.
HS256 assina o token usando um segredo compartilhado; um escopo identifica uma permissão.
Este exercício local não é um servidor de autorização OAuth.

## Solução de problemas

Se o cliente ou o script de verificação do token informar `Run npm run generate first`,
execute `npm run generate` neste diretório para criar `.env.token`e tente novamente.

Se o cliente receber `401`, gere um novo token com o mesmo `JWT_SECRET`
usado pelo servidor em execução. Se a conexão for recusada, verifique se o servidor está em execução.
Se a conexão for recusada.

## Execute os testes de regressão

Execute `npm test` neste diretório para os testes de regressão de geração do token e do arquivo de token
. O conjunto compartilhado de testes de validação em JavaScript também executa esses testes.
O teste de permissões POSIX é ignorado no Windows e não valida ACLs do Windows.

## Verifique sua compreensão

Uma assinatura válida, por si só, concede acesso? Não. Este servidor também verifica
as declarações do token e o escopo obrigatório.

## Resumo

O servidor verifica a assinatura do token, suas declarações e o escopo obrigatório.

## Próximos passos

Continue para [OAuth](../../../../05-AdvancedTopics/mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->