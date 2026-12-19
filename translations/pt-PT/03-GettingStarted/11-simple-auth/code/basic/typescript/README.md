# Autenticação bearer local

Esta lição tem como referência a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um servidor local protegido por uma credencial bearer.

## O que vai aprender

Envie um token didático com um pedido e observe a rejeição de um token inválido.

## Pré-requisitos

Utilize Node.js 26.14.0 LTS. Esta é uma credencial didática local, não um servidor OAuth de
autorização nem uma arquitetura de autenticação de produção.
As implementações remotas exigem HTTPS e o fluxo de autorização da especificação.
Consulte primeiro a [lição sobre autenticação](../../../README.md) antes.

## Configurar e executar

A partir deste diretório, instale as dependências e compile o exemplo:

```sh
npm ci
npm run build
```

No PowerShell, gere um token didático aleatório e inicie o servidor:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Copie o token apresentado e mantenha-o privado; não o submeta no controlo de versões nem partilhe a saída do terminal.
Num segundo terminal do PowerShell neste diretório, defina
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` e execute
`npm run client`.
O cliente com versões fixadas descobre o servidor e chama `get-current-time`.
A saída lista essa ferramenta e inclui a hora UTC atual; a hora varia.
O servidor fica à escuta apenas em `127.0.0.1:8000`, verifica Host e Origin e valida
a credencial bearer em cada pedido. Não cria uma sessão MCP.

Altere o valor da variável de ambiente do cliente para verificar `401 Unauthorized`. A ausência de
credenciais e credenciais sem o `Bearer` prefixo também são rejeitadas.

## Conceitos

Uma credencial bearer concede acesso a quem a apresentar. Mantenha-a privada.
Este exemplo compara um token local; não emite nem valida tokens OAuth.

## Resolução de problemas

Se o cliente não conseguir ligar-se, verifique se o servidor continua em execução, se ambos os
terminais utilizam o mesmo token e se a porta 8000 não está ocupada por outro processo.

## Verifique a sua compreensão

O token didático é uma implementação OAuth de produção? Não. Este exemplo
utiliza uma credencial bearer local e não implementa um servidor de autorização.

## Resumo

O cliente envia um token didático local com cada pedido ao servidor.

## Próximos passos

Continue com a [solução de autenticação](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->