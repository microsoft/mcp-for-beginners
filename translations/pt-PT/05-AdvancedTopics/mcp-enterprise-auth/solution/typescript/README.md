# Laboratório de autenticação empresarial: solução TypeScript

> Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta adaptação executa o contrato principal do laboratório no próprio processo, com os mesmos emissores locais,
públicos e IDs de cliente que a [solução Python](../python/README.md). Não
necessita do SDK MCP, porque abrange a emissão e as verificações de tokens, em vez de um
transporte MCP. Cada execução gera as suas chaves de assinatura, pelo que o repositório não contém
chaves.

## Pré-requisitos

- Node.js 26.14.0
- Sem recursos na cloud, contas ou acesso à rede

## Executar

Nesta pasta, execute:

```powershell
npm ci
npm run build
npm test
```

Espere `tests 13`, `pass 13`e `fail 0`. Para imprimir o resumo de cada cenário sem tokens,
execute `npm start`.

## O que os testes demonstram

Cada teste termina com uma auditoria, em `src/audit.ts`que verifica cada token
emitido ou aceite e lança uma exceção se algum fluxo alargar o acesso. Um fluxo que tem de
parar também não tem resposta de token nem resultado de ferramenta.

| Critério | Teste |
| --- | --- |
| Três públicos distintos na troca ID-JAG, e o servidor MCP rejeita um ID-JAG | `EMA ID-JAG exchange has three distinct audiences and the MCP server rejects the ID-JAG` |
| Um token de credenciais de cliente não tem sujeito de utilizador e não pode chamar uma ferramenta delegada pelo utilizador | `a client credentials token carries no user subject and can't call a user-delegated tool` |
| Um token com público incorreto é rejeitado, com um controlo com público correto | `rejects a token for another resource, and a correctly signed token with the wrong aud` |
| Recurso à delegação do utilizador quando EMA não é anunciado | `falls back to standard user delegation when the AS doesn't advertise EMA` |
| Uma falha limpa quando EMA é obrigatório ou não há recurso alternativo | `fails cleanly, with no IdP or token request, when EMA is required or there's no fallback` |
| Uma `iss` incompatibilidade RFC 9207 impede o cliente de prosseguir antes de qualquer pedido de token | `rejects an iss mismatch before any token request`, `compares iss as an exact string and allows no iss only when the AS doesn't advertise it` |
| Um token de atualização recusado leva a uma nova autorização com os mesmos âmbitos | `handles a declined refresh token by re-authorizing with the same scopes` |
| Não é feito qualquer pedido de `offline_access` quando o AS não o anuncia | `doesn't ask for offline_access when the AS doesn't list it` |
| Uma atualização nunca acrescenta âmbitos | `never lets a refresh add scopes` |
| URLs de metadados com caminho na ordem SEP-2351 | `builds pathful metadata URLs in SEP-2351 order and tries them in that order` |
| As credenciais são indexadas pelo emissor | `keys credentials by issuer, so tenant 1 credentials never reach tenant 2` |
| Delegação do utilizador com PKCE, `resource`e autenticação reforçada | `user delegation steps up to notes:write and acts for Alice` |

Se remover a `iss` comparação de `checkAuthorizationResponse` em
`src/client.ts`, os dois testes RFC 9207 falham.

## O que esta adaptação não reproduz

O laboratório Python também abrange estes aspetos, que esta adaptação não inclui:

- Os fornecedores de autenticação do SDK MCP Python face aos fixtures
- O registo CIMD e DCR após a mudança do servidor, e DCR `application_type`
- As tabelas de violações de declarações ID-JAG e de políticas de grupos do IdP
- Um teste que envia cabeçalhos `Mcp-Method` ou `Mcp-Name` incompatíveis. O
  servidor de recursos verifica-os, mas nenhum teste nesta adaptação envia uma incompatibilidade.
- As verificações de consistência da transcrição e do README

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->