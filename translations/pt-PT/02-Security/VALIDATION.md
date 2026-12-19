# Evidências da migração do Módulo 02

Observado em **3 de dezembro de 2026 (UTC)**. Este relatório abrange as lições em inglês do
Módulo 02 e `samples/cimd-dcr-auth`, não todo o currículo.
A migração baseia-se na atualização de dependências separada em
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Não integra, modifica nem substitui esse pedido de pull.

## Alvo e proveniência

- Protocolo: [MCP `2026-07-28`][spec], a revisão estável oficial mais recente
  observada na data de validação.
- Runtime: Node.js **26.14.0**, npm **11.21.3**.
- SDK oficial de TypeScript: server/client/core **2.4.0**, Adaptador Node
  **2.1.2**, Adaptador Express **2.0.2**.
- Inspector: **2.17.0**, compilado a partir do código-fonte da versão oficial no commit
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  A CLI compilada `--version` devolve `2.17.0`.

A amostra segue declarações verificadas do SDK e estas fontes upstream:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([fábrica moderna de disponibilização][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([registo de primitivos e desafios de âmbito][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([orquestração OAuth e associação do emissor][oauth]).

Estas são referências ao código-fonte, não afirmações de que o exemplo do curso foi copiado
de um exemplo upstream. Os testes do curso são código de integração original.

## Resultados dos comandos nativos

Execute a partir de `02-Security/samples/cimd-dcr-auth` com o runtime acima:

```text
npm ci --no-audit --no-fund
npm run build
npm test
npm run test:inspector
npm audit --json
```

| Verificação | Resultado observado |
| --- | --- |
| Instalação limpa a partir do ficheiro de lock | Aprovado |
| Compilação TypeScript estrita | Aprovado |
| Testes nativos | 21 aprovados, incluindo os 12 testes originais |
| Integração real com a CLI do Inspector | 1 aprovado: listar ferramentas, chamar ambas |
| Auditoria npm nativa anterior | Código de saída 0; zero problemas encontrados |
| Atualização final da auditoria | NÃO VERIFICADO: HTTP 429; falha TLS direta com o registo |

`test:inspector` requer `INSPECTOR_CLI` para indicar a CLI 2.17.0 instalada ou
o ponto de entrada da CLI 2.17.0 compilada a partir do código-fonte. Executa esse ficheiro com o mesmo executável do Node
Não instala o Inspector globalmente nem
utiliza credenciais OAuth guardadas por alguém.

O artefacto npm do Inspector não foi validado: o registo configurado
não disponibilizou o artefacto 2.17.0 durante a preparação da auditoria. A execução bem-sucedida
aqui constitui evidência da **compilação a partir do código-fonte**, , não prova
que `npx` resolva essa versão em todos os registos.

A atualização final dos avisos de segurança junto do registo configurado devolveu HTTP
`429 Too Many Requests`. Um pedido separado a `registry.npmjs.org` falhou
o handshake TLS; a verificação TLS não foi desativada. Uma
auditoria anterior bem-sucedida não encontrou problemas, mas nenhuma das atualizações falhadas constitui uma auditoria sem problemas.

## O que os testes exercitam

O servidor de recursos utiliza a mesma fábrica da aplicação e o mesmo verificador JWT nos
testes e no arranque normal. Não existe um desvio à autenticação em produção.
O emissor isolado existe apenas em `test/` e gera novas chaves de assinatura
para cada fixture.

- HTTP real `server/discover`, `tools/list`, e ambas as `tools/call`
  operações; metadados modernos dos pedidos e cabeçalhos espelhados.
- `resultType: "complete"`, descoberta privada/sugestões de cache na lista, versão
  não suportada `-32022`, rejeição da inicialização legada e `405` para
  operações GET ao estilo de sessão/DELETE.
- Verificação JWT, autorização em falta e malformada, expiração, emissor,
  audiência, identidade do cliente, âmbitos, Host e comportamento de Origin.
- `403 insufficient_scope` com um desafio de âmbito descobrível antes de
  `greet` ser executado; `registration-info` continua disponível para chamadores verificados.
- Troca de código de autorização S256 do SDK oficial com indicadores de recursos.
  O emissor de teste associa o código ao desafio, ao URI de redirecionamento do cliente,
  e ao recurso, e depois emite um JWT real aceite pelo servidor de recursos.
- Verificações do emissor RFC 9207 antes da troca, comparação exata do emissor e
  registo indexado pelo emissor ao selecionar outro servidor de autorização.
- Pedido DCR/compatibilidade da resposta, identificador CIMD/formato do documento e
  preservação das falhas do serviço como erros, em vez de êxito
  de autenticação ou alternativa de token de utilizador inválido.

Esta amostra não anuncia recursos, prompts, subscrições, identificadores de estado da aplicação nem interações
MRTR. Os respetivos requisitos de segurança
são explicados nas lições, não apresentados como cobertura de testes implementada.

## Limites da documentação e da cobertura

As seis lições de segurança em inglês e o README da amostra identificam a revisão
alvo e as atuais fontes de segurança da autorização/. As correções dos links de referência
fornecidos estão incluídas. As traduções e as imagens traduzidas não foram alteradas;
o fluxo de tradução tem de as regenerar a partir destas fontes em inglês.

Fontes de tradução, relativamente a `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

O lint Markdown padrão com âmbito definido continua **a falhar** devido a problemas de formatação existentes:
659 ocorrências, contra 666 na linha de base de segurança inalterada, nos
sete documentos originais. Uma comparação separada, excluindo o comprimento das linhas,
encontra 272 ocorrências, contra 278. A migração não afirma que o lint esteja limpo
nem suprime regras de lint aplicáveis a todo o repositório.

A auditoria de links Markdown com âmbito definido resolveu os 37 links para ficheiros locais e verificou
as novas âncoras do modelo de pedido. Dos 77 URLs externos distintos, 75 responderam
com sucesso. A página ISO 27001 devolveu HTTP 403 e o artigo da Microsoft
Tech Community sobre API Management ligado devolveu HTTP 400; ambos são
**não verificados**, , não confirmados como quebrados nem contabilizados silenciosamente como aprovados.
Links HTML em bruto, URLs dentro de blocos de código e âncoras não relacionadas não
fizeram parte desta verificação.

Os testes OAuth simulam o consentimento e os redirecionamentos com um emissor de loopback.
Não são um teste real de fornecedor de identidade/teste de browser. A alojagem CIMD por HTTPS público
e a obtenção, o consentimento real do utilizador, as definições do painel do fornecedor,
a política de tokens de atualização, a implementação na cloud e os controlos de SSRF/saída de rede
continuam por **verificar**. . Utilize um fornecedor de autorização mantido
e aplique as [orientações atuais de autorização][auth] e as [orientações de segurança][security]
antes de implementar.

A auditoria de dependências é um resultado pontual do gestor de pacotes, não uma
aprovação de segurança, uma resolução dos alertas do GitHub nem uma auditoria do comportamento de todas as
ferramentas. Os registos de alertas em bruto e os dados privados da auditoria não estão incluídos
neste relatório público.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28/
[auth]: https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[security]: https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[factory]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/createMcpHandler.ts
[primitives]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/server/src/server/mcp.ts
[oauth]: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/packages/client/src/client/auth.ts

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->