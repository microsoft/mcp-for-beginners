# Autenticação bearer local

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Execute um servidor local protegido por uma credencial bearer.

## O que você aprenderá

Envie um token de demonstração com uma solicitação e observe a rejeição de um token inválido.

## Pré-requisitos

Use o Node.js 26.14.0 LTS. Esta é uma credencial local para fins didáticos, não um servidor de
autorização OAuth nem um projeto de autenticação para produção. Implantações remotas
exigem HTTPS e o fluxo de autorização da especificação.
Revise primeiro a [lição de autenticação](../../../README.md) .

## Configuração e execução

Neste diretório, instale as dependências e compile o exemplo:

```sh
npm ci
npm run build
```

No PowerShell, gere um token aleatório para fins didáticos e inicie o servidor:

```powershell
$env:MCP_TOKEN = [Convert]::ToHexString([System.Security.Cryptography.RandomNumberGenerator]::GetBytes(32))
$env:MCP_TOKEN
npm start
```

Copie o token exibido e mantenha-o privado; não o inclua em commits nem compartilhe a saída do terminal.
Em um segundo terminal do PowerShell neste diretório, defina
`$env:MCP_TOKEN = "<the-token-from-the-first-terminal>"` e execute
`npm run client`.
O cliente com versão fixada descobre o servidor e chama `get-current-time`.
A saída lista essa ferramenta e inclui a hora UTC atual; a hora varia.
O servidor se associa apenas a `127.0.0.1:8000`, verifica Host e Origin e valida
a credencial bearer em cada solicitação. Ele não cria uma sessão MCP.

Altere o valor da variável de ambiente do cliente para verificar `401 Unauthorized`.
A ausência de `Bearer` também é rejeitada, assim como as credenciais sem o prefixo.

## Conceitos

Uma credencial bearer concede acesso a quem a apresentar. Mantenha-a privada.
Este exemplo compara um token local; não emite nem valida tokens OAuth.

## Solução de problemas

Se o cliente não conseguir se conectar, verifique se o servidor ainda está em execução, se os dois
terminais usam o mesmo token e se a porta 8000 não está ocupada por outro processo.

## Verifique sua compreensão

O token de demonstração é uma implementação OAuth para produção? Não. Este exemplo
usa uma credencial bearer local e não implementa um servidor de autorização.

## Resumo

O cliente envia um token local para fins didáticos em cada solicitação ao servidor.

## Próximos passos

Continue com a [solução de autenticação](../../../solution/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->