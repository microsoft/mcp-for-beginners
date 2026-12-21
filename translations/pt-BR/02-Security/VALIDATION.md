# Evidências da migração do módulo 02

Observado em **3 de dezembro de 2026 (UTC)**. Este relatório abrange as aulas em inglês do
módulo 02 e `samples/cimd-dcr-auth`, não todo o currículo.
A migração se baseia na atualização de dependências separada em
[#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278).
Ela não mescla, modifica nem substitui essa pull request.

## Alvo e proveniência

- Protocolo: [MCP `2026-07-28`][spec], a revisão estável oficial mais recente
  observada na data de validação.
- Runtime: Node.js **26.14.0**, npm **11.21.3**.
- SDK oficial do TypeScript: server/client/core **2.4.0**, adaptador Node
  **2.1.2**, adaptador Express **2.0.2**.
- Inspector: **2.17.0**, compilado a partir do código-fonte oficial da versão no commit
  `2069a1a4d8c777360621f4c90c04017012bd5fae`.
  O CLI compilado `--version` retorna `2.17.0`.

A amostra segue as declarações verificadas do SDK e estas fontes upstream:

- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/createMcpHandler.ts`
  ([fábrica moderna de atendimento][factory]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/server/src/server/mcp.ts`
  ([registro de primitivos e desafios de escopo][primitives]).
- `modelcontextprotocol/typescript-sdk@v2.4.0:packages/client/src/client/auth.ts`
  ([orquestração OAuth e vinculação do emissor][oauth]).

Estas são referências de código-fonte, não afirmações de que a amostra do curso foi copiada
de uma amostra upstream. Os testes do curso são código de integração original.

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
| Instalação limpa a partir do lockfile | Aprovada |
| Build estrito do TypeScript | Aprovado |
| Testes nativos | 21 aprovados, incluindo os 12 testes originais |
| Integração real com o CLI do Inspector | 1 aprovado: listar ferramentas, chamar ambas as ferramentas |
| Auditoria npm nativa anterior | Código de saída 0; nenhum achado retornado |
| Atualização final da auditoria | NÃO VERIFICADA: HTTP 429; falha de TLS no registro direto |

`test:inspector` requer `INSPECTOR_CLI` para identificar o ponto de entrada do CLI 2.17.0 instalado ou compilado a partir do código-fonte. Ele executa esse arquivo com o mesmo executável do Node
usado pelo executor de testes. Não instala o Inspector globalmente nem
usa credenciais OAuth salvas de uma pessoa.
O artefato npm do Inspector não foi validado: o registro configurado

não disponibilizou o artefato 2.17.0 durante a preparação da auditoria. A execução
bem-sucedida aqui é uma evidência da
compilação a partir do código-fonte **oficial**, não uma prova
de que `npx` é possível resolver essa versão em todos os registros.

A atualização final dos avisos de segurança no registro configurado retornou HTTP
`429 Too Many Requests`. Uma solicitação separada para `registry.npmjs.org` falhou
no handshake TLS; a verificação de TLS não foi desativada. Uma auditoria
anterior bem-sucedida não encontrou nenhum achado, mas nenhuma das atualizações malsucedidas equivale a uma auditoria limpa.

## O que os testes exercitam

O servidor de recursos usa a mesma fábrica de aplicação e o mesmo verificador JWT nos
testes e na inicialização normal. Não há desvio de autenticação em produção.
O emissor isolado existe apenas em `test/` e gera novas chaves de assinatura
para cada fixture.

- HTTP real `server/discover`, `tools/list`, e ambas as `tools/call`
  operações; metadados modernos de solicitação e cabeçalhos espelhados.
- `resultType: "complete"`, descoberta privada/dicas de cache da lista, versões não
  suportadas `-32022`, rejeição da inicialização legada e `405` para
  operações GET no estilo de sessão/e DELETE.
- Verificação de JWT, autorização ausente e malformada, expiração, emissor, público, identidade do cliente, escopos e comportamento de Host e Origin.
  com um desafio de escopo detectável antes da
- `403 insufficient_scope` execução;
  `greet` permanece disponível para chamadores verificados. `registration-info` Troca de código de autorização S256 do SDK oficial com indicadores de recurso.
- O emissor de teste vincula o código ao desafio, ao cliente, ao URI de redirecionamento
  e ao recurso, depois emite um JWT real aceito pelo servidor de recursos.
  Verificações do emissor da RFC 9207 antes da troca, comparação exata de emissores e
- registro indexado pelo emissor ao selecionar outro servidor de autorização.
  Compatibilidade da solicitação
- DCR/com a resposta, formato do documento do identificador/CIMD e
  preservação de falhas do serviço como erros, em vez de
  sucesso de autenticação ou fallback para token de usuário inválido.

Esta amostra não anuncia recursos, prompts, assinaturas, identificadores de estado da aplicação nem interações MRTR.
Os requisitos de segurança desses itens são explicados nas aulas, não apresentados como cobertura de testes implementada.
Documentação e limites da cobertura

## Todas as seis aulas de segurança em inglês e o README da amostra identificam a revisão-alvo e as fontes atuais de autorização

e segurança. As correções dos links de referência fornecidos estão incluídas. As traduções e imagens traduzidas não foram alteradas;
o fluxo de tradução deve regenerá-las a partir destas fontes em inglês./Fontes de tradução, relativas a
O lint Markdown padrão com escopo definido continua
falhando

devido à formatação existente: `02-Security/`:

- `README.md`
- `mcp-best-practices.md`
- `mcp-security-best-practices.md`
- `mcp-security-controls.md`
- `azure-content-safety.md`
- `azure-content-safety-implementation.md`
- `samples/cimd-dcr-auth/README.md`
- `VALIDATION.md`

659 ocorrências, contra 666 na linha de base de segurança inalterada, nos **sete documentos originais. Uma comparação separada que exclui o tamanho das linhas** encontra 272 contra 278 ocorrências. A migração não afirma que o lint esteja limpo
nem suprime regras de lint de todo o repositório.
A auditoria de links Markdown com escopo definido resolveu todos os 37 links para arquivos locais e verificou
as novas âncoras do modelo de solicitação. Das 77 URLs externas distintas, 75 responderam
com sucesso. A página ISO 27001 retornou HTTP 403, e o artigo vinculado da Microsoft

Tech Community sobre API Management retornou HTTP 400; ambos são
não verificados
e não foram confirmados como indisponíveis nem contabilizados silenciosamente como aprovados.
Links HTML brutos, URLs dentro de blocos de código e âncoras não relacionadas não
**fizeram parte desta verificação.**, Os testes de OAuth simulam consentimento e redirecionamentos com um emissor de loopback.
Eles não são um teste de navegador com um provedor de identidade real. A hospedagem e a busca públicas de CIMD por HTTPS,
o consentimento real do usuário, as configurações do painel do provedor,

a política de tokens de atualização, a implantação na nuvem e os controles de saída contra SSRF em produção
permanecem/não verificados
Use um provedor de autorização mantido
e aplique as/orientações atuais de autorização
e **orientações de segurança**. antes de implantar.
A auditoria de dependências é um resultado pontual do gerenciador de pacotes, não uma [certificação de segurança, uma resolução de alertas do GitHub ou uma auditoria de todo][auth] o comportamento das ferramentas. Os registros brutos de alertas e os dados privados de auditoria não estão incluídos [neste relatório público.][security]
Este relatório público não inclui

A auditoria de dependências é um resultado pontual do gerenciador de pacotes, não uma
certificação de segurança, uma resolução de alertas do GitHub ou uma auditoria de todo
o comportamento das ferramentas. Os registros brutos de alertas e os dados privados de auditoria não estão incluídos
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
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->