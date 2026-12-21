# Laboratório de autenticação empresarial: solução em TypeScript

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta versão executa o contrato central do laboratório no próprio processo, com os mesmos emissores locais,
públicos-alvo e IDs de cliente da [solução em Python](../python/README.md). Ela
não precisa do SDK MCP, pois aborda a emissão e as verificações de tokens, e não um
transporte MCP. Cada execução gera suas próprias chaves de assinatura, então o repositório não contém
chaves.

## Pré-requisitos

- Node.js 26.14.0
- Nenhum recurso de nuvem, conta ou acesso à rede

## Como executar

Nesta pasta, execute:

```powershell
npm ci
npm run build
npm test
```

Esperado `tests 13`, `pass 13`, e `fail 0`. Para exibir o resumo de cada cenário, sem tokens, execute
Para imprimir o resumo sem tokens, execute `npm start`.

## O que os testes comprovam

Cada teste termina com uma auditoria, em `src/audit.ts`, que verifica cada token
emitido ou aceito e falha se algum fluxo ampliar o acesso. Um fluxo que precisa
ser interrompido também não retorna nenhum token nem resultado de ferramenta.

| Critério | Teste |
| --- | --- |
| Três públicos distintos na troca ID-JAG, e o servidor MCP rejeita um ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Um token de credenciais de cliente não tem sujeito de usuário e não pode chamar uma ferramenta delegada pelo usuário | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Um token com público incorreto é rejeitado, enquanto um controle com o público correto é aceito | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Fallback para delegação de usuário quando EMA não é anunciado | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Uma falha limpa quando EMA é obrigatório ou não há fallback | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| Uma incompatibilidade segundo a RFC 9207 `iss` interrompe o cliente antes de qualquer solicitação de token | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Um token de atualização recusado leva a uma nova autorização com os mesmos escopos | `handles a declined refresh token by re-authorizing with the same scopes` |
| Nenhuma `offline_access` solicitação quando o AS não a lista | `doesn't ask for offline_access when the AS doesn't list it` |
| Uma atualização nunca adiciona escopos | `never lets a refresh add scopes` |
| URLs de metadados com caminho na ordem SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| As credenciais são indexadas pelo emissor | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Delegação de usuário com PKCE, `resource`, e elevação de nível | `user delegation steps up to notes:write and acts for Alice` |

Se você remover a `iss` comparação de `checkAuthorizationResponse` em
`src/client.ts`, os dois testes da RFC 9207 falham.

## O que esta versão não reproduz

O laboratório em Python também aborda estes aspectos, que esta versão não inclui:

- Os provedores de autenticação do SDK MCP para Python com base nos fixtures
- Registro CIMD e DCR após a mudança de endereço do servidor, e DCR `application_type`
- As tabelas de violações de declarações ID-JAG e de políticas de grupos do IdP
- Um teste que envia cabeçalhos `Mcp-Method` ou `Mcp-Name` incompatíveis. O
  servidor de recursos os verifica, mas nenhum teste desta versão envia uma incompatibilidade.
- As verificações de consistência entre a transcrição e o README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->