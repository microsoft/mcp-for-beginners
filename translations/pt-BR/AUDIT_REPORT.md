# Auditoria de validação do currículo MCP

> **Linha de base histórica, 2 de dezembro de 2026:** Este relatório parcial preserva os
> instantâneos originais da auditoria e os resultados de amostras; não é um relatório do status atual da migração
> nem uma autorização de segurança. Consulte o
> [relatório de correção](./REMEDIATION_REPORT.md) para mudanças posteriores, cobertura de
> verificação atual e bloqueios restantes. Esse relatório complementar está sendo
> entregue separadamente na [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> cujo link relativo exige que essa PR seja integrada.
>
> **Correção, 3 de dezembro de 2026:** A inspeção da auditoria coordenadora do
> estado real de cada registro constatou que ambas as exportações de 185 registros continham
> **184 alertas abertos** (21 críticos, 45 altos, 96 médios, 22 baixos) e um alerta médio
> já corrigido em 23 de outubro, antes desta auditoria. Uma consulta paginada independente
> confirmou esses estados. O banner de envio com contagem de 184 estava
> correto; 185 registros retornados não significavam 185 alertas abertos. Nenhum encerramento em produção
> é creditado aos patches propostos. As contagens originais abaixo são mantidas
> como dados históricos, não como totais corrigidos do estado atual; consulte o
> [relatório de correção](./REMEDIATION_REPORT.md) para a reconciliação final.
> Alertas do Dependabot dispensados
> alertas de code scanning abertos e avisos do repositório retornaram
> zero; essas contagens não comprovam a cobertura dos scanners. O secret scanning
> retornou HTTP 404, e as configurações de segurança retornaram HTTP 403/404, portanto esses
> permanecem **NÃO VERIFICADOS**. Patches em PRs abertos não são encerramentos de alertas em produção.

## Resumo executivo

**Status: parcial; não é uma autorização de segurança.** Esta auditoria partiu de
`main` em `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` em 2 de dezembro de
2026. Traduções geradas e imagens traduzidas foram excluídas.
As descrições das correções referem-se às solicitações de pull preparadas, não a mudanças já
incorporadas a `main`.

A especificação atual ainda é **2026-07-28**. Vários exemplos testados
usam essa revisão; oito servidores JavaScript/TypeScript testados ainda negociam
2025-11-25. Esses são exemplos de compatibilidade legada, não implementações do protocolo atual.
implementações.

Ambos os instantâneos paginados do GitHub contêm **185 alertas abertos do Dependabot**.
Nenhum alerta foi dispensado, nenhuma solicitação de pull foi integrada e nenhum segredo foi
rotacionado. O secret scanning estava inacessível; uma resposta vazia de alertas de code scanning
não comprova que o CodeQL cobre o repositório.

| Severidade | Ativos antes | Ativos depois | Recém-saídos do intervalo original localmente | Já corrigidos na branch principal auditada | Ainda afetados ou não atualizados localmente |
|---|---:|---:|---:|---:|---:|
| Críticos | 21 | 21 | 4 | 2 | 15 |
| Altos | 45 | 45 | 36 | 0 | 9 |
| Médios | 97 | 97 | 89 | 1 | 7 |
| Baixos | 22 | 22 | 20 | 0 | 2 |
| Total | 185 | 185 | 149 | 3 | 33 |

Essas são **contagens de instâncias de alertas**, não vulnerabilidades únicas. Comparações locais de
intervalos não equivalem a resoluções no GitHub, a uma nova verificação abrangente de avisos
nem à comprovação de explorabilidade. As contagens do GitHub permanecem inalteradas até que
os mantenedores integrem as mudanças aplicáveis e o GitHub recalcule os alertas.

O relatório complementar restrito contém o Registro de alertas com 185 linhas, as comparações de versões originais
e finais, identificadores de avisos, grupos de correções, bloqueios individuais e o inventário completo. As exportações brutas autenticadas dos alertas e os
candidatos redigidos da verificação de segredos
foram deliberadamente **não incluídos neste
repositório público**, de acordo com o [SECURITY.md](./SECURITY.md).
O relatório complementar e as evidências dos comandos são mantidos com a sessão de auditoria.

## Linha de base

As fontes oficiais foram verificadas em **2026-12-02 UTC**. A versão de um pacote não é uma versão do
protocolo, e um anúncio de lançamento não comprova que uma amostra seja compilada.

| Componente | Versão estável mais recente observada | Fonte e qualificação |
|---|---|---|
| Especificação do MCP | 2026-07-28 | [Especificação](https://modelcontextprotocol.io/specification), [lançamento](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [registro de alterações](https://modelcontextprotocol.io/specification/2026-07-28/changelog). O histórico completo e paginado de lançamentos não continha lançamento ou RC mais recente; 2026-07-28-RC precede a versão final. |
| Python `mcp` | 2.3.0 | [Lançamento oficial](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 ou posterior. |
| SDK modular de TypeScript | 2.4.0 | [Lançamento oficial](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core e server-legacy são pacotes separados. O lançamento do adaptador Node é 2.1.2. |
| SDK monolítico de TypeScript `@modelcontextprotocol/sdk` | 1.32.2 | [Lançamento oficial](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Não instale um SDK monolítico inexistente na versão 2.4.0. |
| C# `ModelContextProtocol` | 2.4.0 | [Lançamento oficial](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). A execução em tempo de execução permanece não verificada aqui. |
| SDK Java | 2.2.0 | [Lançamento oficial](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Lançamento oficial](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). O Spring AI e o SDK Java subjacente têm números de versão diferentes. |
| Rust `rmcp` | 3.12.1 | [Lançamento oficial](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Não encontrado | Nenhum manifesto de dependências Go rastreado foi encontrado nos módulos em inglês auditados. |
| MCP Inspector | Lançamento 2.17.0 | [Lançamento oficial](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). O espelho npm configurado informou 2.16.0; a paridade de publicação e a execução do Inspector 2.17.0 estão **NÃO VERIFICADAS**. |
| Autorização | 2026-07-28 | [Requisitos oficiais de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Melhores práticas de segurança | 2026-07-28 | [Orientações oficiais de segurança](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Registro de alertas

O registro restrito tem uma linha para cada alerta ativo, incluindo fonte,
número, GHSA/CVE, severidade e pontuação CVSS fornecida, pacote, ecossistema, manifesto,
módulo, intervalo afetado, versão corrigida, relação e escopo da dependência,
PR do Dependabot, idade em dias UTC, versões de linha de base, versões finais e disposição.
Os campos ausentes são identificados como **NÃO VERIFICADOS**, e não são inferidos.

A exportação inclui todas as páginas de alertas abertos e dispensados do Dependabot, alertas abertos de
code scanning e avisos do repositório. Os dois instantâneos retornaram:

| Fonte | Resultado observado |
|---|---|
| Alertas abertos do Dependabot | 185: 179 npm, 2 pip, 4 Rust |
| Alertas dispensados do Dependabot | 0 |
| Alertas abertos de code scanning | 0; ativação do scanner e cobertura de linguagens não verificadas |
| Alertas abertos de secret scanning | **NÃO VERIFICADO: HTTP 404**, desativado ou inacessível |
| Avisos de segurança do repositório | 0 |
| PRs abertos do Dependabot | 0; não há PRs do Dependabot para revisar ou integrar |

Três alertas ativos estão desatualizados em relação aos `main` arquivos de lock auditados. O
apêndice restrito registra as evidências exatas e recomenda um recálculo antes de
considerar um `inaccurate` descarte. Eles não são contabilizados como resultado dessas correções.
Os outros grupos não resolvidos têm uma função responsável identificada, um bloqueio explícito e
uma mitigação provisória; o repositório não atribuiu nenhum responsável individual.

### Solicitações de pull preparadas

| Escopo | Solicitação de pull | Instâncias de alertas originais recém-corrigidas | Limitações |
|---|---|---:|---|
| Módulo 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Todos os 12 testes de autenticação passam; isso não equivale a uma declaração de auditoria npm sem problemas. |
| Módulo 03 npm e calculadoras | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Dois comandos de teste provisórios falham; a instalação limpa do basic-host está bloqueada; a migração do SDK legado está incompleta. |
| Locks dos laboratórios do Módulo 10 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Duas entradas órfãs de lock já corrigidas também foram removidas; ações externas do Git/desktop não foram executadas. |

Foi usada a resolução nativa do gerenciador de pacotes. Os valores de integridade SHA512 existentes
foram mantidos para artefatos npm inalterados. Os arquivos de lock do Python preservam os URLs e hashes originais
dos artefatos públicos; os grafos de dependências correspondem à `uv`
regeneração nativa. Nenhum URL de registro específico de espelho foi introduzido intencionalmente.
O Módulo 04 não teve alteração líquida de dependências: a tentativa de atualização não resolveu
os alertas restantes.

## Inventário

O inventário estático contém **77 raízes candidatas de amostras de/laboratório** e **46
manifestos de dependências** nos módulos 00 a 12. Algumas raízes são aulas abrangentes
ou laboratórios de código incorporado; isso não significa que existam 77 aplicações executáveis
independentemente nem que todos os trechos delimitados tenham sido enumerados exaustivamente.

<!-- audit:inventory-summary -->

| Tipo detectado | Raízes candidatas |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/trechos incorporados | 16 |
| Notebook | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

O inventário restrito fornece os campos solicitados para cada raiz: módulo, caminho,
linguagem, ambiente de execução declarado, declaração do SDK MCP e versão resolvida, quando
disponível, versões do protocolo mencionadas e observadas, sinais de transporte, status da
revisão de autenticação, detecção de testes, status da revisão das etapas de execução no README/e contagens de alertas por severidade. Correspondências de palavras-chave
não comprovam, explicitamente, comportamento correto de autorização
ou transporte.

### Fixações de versão e decisões de compatibilidade

- Os pacotes modulares atuais de TypeScript na amostra de autenticação resolvem para o SDK 2.4.0;
  os intervalos do manifesto são compatíveis com essa linha estável.
- Os exemplos testados com SDK monolítico 1.x continuam legados. Mantenha os rótulos até que
  as importações, APIs, manifestos, clientes e verificações de protocolo migrem em conjunto; uma
  compilação TypeScript bem-sucedida, por si só, não é suficiente.
- O limite de versão do Python do estudo de caso `<2` protege a compatibilidade do Chainlit com o/Semantic Kernel
  Uma resolução nova com restrições foi aprovada `pip-audit`. Remover
  o limite sem testar a integração é **NÃO VERIFICADO**.
- As declarações de `rmcp` Rust 2.1.0 estão defasadas em relação à versão estável 3.12.1. Os exemplos Java que usam Spring
  AI 2.0.2 estão defasados em relação à versão 2.1.0. A compatibilidade e a correção com essas restrições
  exigem as toolchains ausentes; nenhuma atualização principal não testada foi aplicada.
- As declarações de# C na versão 2.4.0 correspondem à linha de base observada do SDK, mas a restauração de pacotes,
  as compilações, os testes e a execução do protocolo permanecem **NÃO VERIFICADOS**.
- As dependências do Inspector incluem componentes antigos e versões pré-lançamento do SDK. A
  discrepância do espelho impede afirmar que a versão mais recente do Inspector foi instalada.

O apêndice restrito inclui o índice de fixações por linha de origem e as decisões.
Menções em texto corrido não são automaticamente tratadas como limites de dependência impostos.

## Conformidade com a especificação

Os status abaixo se aplicam às **evidências citadas**, e não a todas as ocorrências no
repositório. Documentação correta não é o mesmo que conformidade em tempo de execução.

<!-- audit:conformance -->

| Requisito | Avaliação | Arquivo/evidência de linha | Qualificação |
|---|---|---|---|
| Núcleo sem estado e metadados de solicitação | Correto no guia; o código legado permanece | `01-CoreConcepts/mcp-2026-07-28.md:73` | Sete verificações modernas de descoberta em Python foram aprovadas; oito destinos JS/TS testados ainda usam o handshake legado. |
| Erros de descoberta e de versão | Correto no guia e no subconjunto moderno testado | `01-CoreConcepts/mcp-2026-07-28.md:73` | Sete destinos rejeitaram uma versão não compatível com -32022. |
| Cabeçalhos de roteamento e GET removido/retomada | Correto no guia; outras amostras HTTP NÃO VERIFICADAS | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Os testes HTTP de autenticação passam; não há afirmação de conformidade HTTP em todo o repositório. |
| Solicitações e respostas de entrada MRTR | Exemplo incorreto corrigido | `01-CoreConcepts/mcp-2026-07-28.md:106` | O exemplo agora usa o método/params e um esquema de objeto; InputRequiredResult validado em relação aos tipos do MCP 2.3.0. |
| resultType obrigatório | Explicação ausente adicionada; subconjunto testado correto | `01-CoreConcepts/mcp-2026-07-28.md:135` | Todas as respostas modernas bem-sucedidas observadas nos testes smoke incluem complete. |
| Ping removido e logging/setLevel | Explicação ausente adicionada | `01-CoreConcepts/mcp-2026-07-28.md:151` | O nível de log por solicitação está documentado; a ausência desses métodos não foi testada exaustivamente. |
| Tarefas e extensões | Correto no guia; rótulos do guia de estudos corrigidos | `01-CoreConcepts/mcp-2026-07-28.md:170` | As integrações experimentais de Tasks não foram totalmente executadas. |
| Campos de cache e listas determinísticas | Explicação incompleta corrigida; subconjunto testado observado | `01-CoreConcepts/mcp-2026-07-28.md:144` | Respostas modernas cacheáveis de testes smoke foram inspecionadas; listas repetidas de ferramentas mantiveram a ordem em cada processo. |
| Erro de recurso ausente -32602 | Correto no guia; cobertura do erro em tempo de execução NÃO VERIFICADA | `01-CoreConcepts/mcp-2026-07-28.md:225` | Não se afirma que o ramo de recurso ausente de todos os servidores tenha sido exercitado. |
| 3.14 Amostragem | Aviso de descontinuação e substituição corretos | `03-GettingStarted/14-sampling/README.md:4` | As chamadas de substituição com suporte do provedor são UNVERIFIED sem credenciais. |
| 5.4 Raízes | Aviso de descontinuação e substituição corretos | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | As raízes não são explicitamente um mecanismo de controle de acesso. |
| 5.6 Amostragem | Aviso de descontinuação e substituição corretos | `05-AdvancedTopics/mcp-sampling/README.md:4` | Ajuste/exemplos de provedores não executados exaustivamente. |
| Identificadores explícitos entre chamadas | Correto no guia; esclarecimento sobre autorização adicionado | `01-CoreConcepts/mcp-2026-07-28.md:93` | Vinculação ao chamador, autorização por operação, expiração e revogação documentadas. |
| Host/cliente/servidor/terminologia de modelo | Correto nas definições principais amostradas; revisão global UNVERIFIED | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Um host cria componentes de cliente; a intenção do modelo, por si só, não constitui uma implementação de transporte MCP. |

<!-- /audit:conformance -->

Sete alvos Python aceitaram a descoberta em 2026-07-28 e rejeitaram uma
versão `-32022`; oito alvos JavaScript/TypeScript negociaram o
equivalente em vez disso. As `tools/list` solicitações tiveram ordenação estável dentro de
cada processo testado. Isso não comprova a ordenação entre instâncias nem todos os
cenários do conjunto de testes de conformidade.

## Resultados de amostra

**PASS** abaixo significa que a verificação indicada foi aprovada, não que todos os cenários
ponta a ponta solicitados foram aprovados. **FIXED** identifica um defeito reproduzido e corrigido
. **FAIL** significa que uma verificação executada falhou. **BLOCKED** significa que a cobertura necessária
está incompleta. A matriz completa por raiz vem a seguir.

<!-- audit:sample-results -->

| Raiz | Verificações executadas | Status | Ressalva |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | PASS na compilação npm | BLOCKED | Verificações de compilação e/instalação aprovadas; a cobertura completa de/integração das amostras continua incompleta |
| `03-GettingStarted/01-first-server/solution/dotnet` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/01-first-server/solution/java` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/01-first-server/solution/python` | stdio PASS (2026-07-28) | BLOCKED | Teste rápido de stdio aprovado; não é uma validação completa de/nuvem/HTTP do README |
| `03-GettingStarted/01-first-server/solution/rust` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/01-first-server/solution/typescript` | PASS na compilação npm; stdio PASS (2025-11-25) | BLOCKED | Teste rápido de stdio aprovado; não é uma validação completa de/nuvem/HTTP do README |
| `03-GettingStarted/02-client` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/02-client/solution/dotnet` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/02-client/solution/java` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/02-client/solution/python` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/02-client/solution/rust` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/02-client/solution/server` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/02-client/solution/typescript` | PASS na compilação npm; stdio PASS (2025-11-25) | BLOCKED | Teste rápido de stdio aprovado; não é uma validação completa de/nuvem/HTTP do README |
| `03-GettingStarted/03-llm-client/solution/dotnet` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/03-llm-client/solution/java` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/03-llm-client/solution/python` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/03-llm-client/solution/rust` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/03-llm-client/solution/typescript` | PASS na compilação npm; stdio PASS (2025-11-25) | BLOCKED | Teste rápido de stdio aprovado; não é uma validação completa de/nuvem/HTTP do README |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio PASS (2026-07-28) | BLOCKED | Teste rápido de stdio aprovado; não é uma validação completa de/nuvem/HTTP do README |
| `03-GettingStarted/05-stdio-server/solution/typescript` | PASS na compilação npm; stdio PASS (2025-11-25) | BLOCKED | Teste rápido de stdio aprovado; não é uma validação completa de/nuvem/HTTP do README |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/06-http-streaming/solution/python` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/10-advanced/code/python` | stdio PASS (2026-07-28) | BLOCKED | Teste rápido de stdio aprovado; não é uma validação completa de/nuvem/HTTP do README |
| `03-GettingStarted/10-advanced/code/typescript` | FAIL na compilação npm | FAIL | Compilação aprovada; o teste declarado é um marcador provisório que falha |
| `03-GettingStarted/11-simple-auth/code/basic/python` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | PASS na compilação npm | BLOCKED | Verificações de compilação e/instalação aprovadas; a cobertura completa de/integração das amostras continua incompleta |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | PASS na compilação npm | BLOCKED | Verificações de compilação e/instalação aprovadas; a cobertura completa de/integração das amostras continua incompleta |
| `03-GettingStarted/11-simple-auth/solution/python` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/11-simple-auth/solution/typescript` | PASS na compilação npm | BLOCKED | Verificações de compilação e/instalação aprovadas; a cobertura completa de/integração das amostras continua incompleta |
| `03-GettingStarted/14-sampling/code/python` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/14-sampling/solution/python` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | FAIL na compilação npm | FAIL | Compilação aprovada; o teste declarado é um marcador provisório que falha |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | FAIL na compilação npm | BLOCKED | Instalação limpa impedida pela indisponibilidade do artefato necessário no espelho |
| `03-GettingStarted/samples/csharp/src` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/samples/java/calculator` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/samples/javascript` | PASS na compilação npm; stdio PASS (2025-11-25) | FIXED | Falha reproduzida no protocolo stdout corrigida; testes de regressão de aritmética e divisão por zero aprovados |
| `03-GettingStarted/samples/python` | stdio PASS (2026-07-28); 2 testes pytest e verificações diretas de/funções do protocolo PASS | PASS | Verificações de stdio da calculadora aprovadas; não é uma certificação geral de conformidade |
| `03-GettingStarted/samples/rust` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `03-GettingStarted/samples/typescript` | PASS na compilação npm; stdio PASS (2025-11-25) | FIXED | Falha reproduzida no protocolo stdout corrigida; testes de regressão de aritmética e divisão por zero aprovados |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `04-PracticalImplementation/samples/java/containerapp` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `04-PracticalImplementation/samples/javascript` | PASS na compilação npm; stdio PASS (2025-11-25) | BLOCKED | Teste rápido de stdio aprovado; não é uma validação completa de/nuvem/HTTP do README |
| `04-PracticalImplementation/samples/python` | stdio PASS (2026-07-28) | BLOCKED | Teste rápido de stdio aprovado; não é uma validação completa de/nuvem/HTTP do README |
| `04-PracticalImplementation/samples/typescript` | PASS na compilação npm; stdio PASS (2025-11-25) | BLOCKED | Teste rápido de stdio aprovado; não é uma validação completa de/nuvem/HTTP do README |
| `05-AdvancedTopics` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `05-AdvancedTopics/mcp-oauth2-demo` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `05-AdvancedTopics/web-search-mcp` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `08-BestPractices/reliability-sidecars/python` | 6 casos de teste unittest PASS | PASS | Exercício de confiabilidade local documentado testado; nenhuma integração com serviço hospedado é alegada |
| `09-CaseStudy/docs-mcp/solution/python` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio PASS (2026-07-28) | BLOCKED | Teste rápido de stdio aprovado; não é uma validação completa de/nuvem/HTTP do README |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | PASS na compilação npm | BLOCKED | Verificações de compilação e/instalação aprovadas; a cobertura completa de/integração das amostras continua incompleta |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOCKED (2026-07-28) | BLOCKED | Descoberta/teste simulado de clima aprovado; ferramentas externas do Git e do VS Code não foram acionadas deliberadamente |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | PASS na compilação npm | BLOCKED | Verificações de compilação e/instalação aprovadas; a cobertura completa de/integração das amostras continua incompleta |
| `11-MCPServerHandsOnLabs/00-Introduction` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `11-MCPServerHandsOnLabs/01-Architecture` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `11-MCPServerHandsOnLabs/02-Security` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `11-MCPServerHandsOnLabs/03-Setup` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `11-MCPServerHandsOnLabs/04-Database` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | tempo de execução UNVERIFIED; somente inventário estático | BLOCKED | Configuração limpa somente com README, chamadas de ferramentas em tempo de execução/ou integrações necessárias não foram totalmente exercitadas |
| `11-MCPServerHandsOnLabs/06-Tools` | runtime NÃO VERIFICADO; apenas inventário estático | BLOQUEADO | Configuração limpa exigida somente pelo README, chamadas de ferramentas/de runtime ou integrações não exercitadas por completo |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | runtime NÃO VERIFICADO; apenas inventário estático | BLOQUEADO | Configuração limpa exigida somente pelo README, chamadas de ferramentas/de runtime ou integrações não exercitadas por completo |
| `11-MCPServerHandsOnLabs/08-Testing` | runtime NÃO VERIFICADO; apenas inventário estático | BLOQUEADO | Configuração limpa exigida somente pelo README, chamadas de ferramentas/de runtime ou integrações não exercitadas por completo |
| `11-MCPServerHandsOnLabs/09-VS-Code` | runtime NÃO VERIFICADO; apenas inventário estático | BLOQUEADO | Configuração limpa exigida somente pelo README, chamadas de ferramentas/de runtime ou integrações não exercitadas por completo |
| `11-MCPServerHandsOnLabs/10-Deployment` | runtime NÃO VERIFICADO; apenas inventário estático | BLOQUEADO | Configuração limpa exigida somente pelo README, chamadas de ferramentas/de runtime ou integrações não exercitadas por completo |
| `11-MCPServerHandsOnLabs/11-Monitoring` | runtime NÃO VERIFICADO; apenas inventário estático | BLOQUEADO | Configuração limpa exigida somente pelo README, chamadas de ferramentas/de runtime ou integrações não exercitadas por completo |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | runtime NÃO VERIFICADO; apenas inventário estático | BLOQUEADO | Configuração limpa exigida somente pelo README, chamadas de ferramentas/de runtime ou integrações não exercitadas por completo |

<!-- /audit:sample-results -->

### Comandos e resultados observados

| Verificação | Comandos | Evidências observadas |
|---|---|---|
| Verificações dos projetos npm | Em cada um dos 17 projetos: `npm ci --ignore-scripts --no-audit --no-fund`, compilação declarada, testes declarados quando existentes | 14 conjuntos de comandos aprovados, 3 reprovados. A maioria dos projetos não tem testes. Os scripts de ciclo de vida foram desativados intencionalmente; portanto, isso não corresponde à execução literal de todos os procedimentos de configuração do README. |
| Regressão da calculadora | JavaScript `npm test`; TypeScript `npm test` compila e depois executa o teste compartilhado | Ambos foram aprovados. Antes da correção, o texto de inicialização em stdout fazia a análise JSON falhar. As quatro ferramentas aritméticas e a divisão por zero são verificadas. |
| Autenticação em TypeScript | `npm run build` e `npm test` | Compilação e 12 testes aprovados. O login por provedor de autorização externo não foi exercitado. |
| Calculadora em Python | `python -m pytest -q`; existente `test_calculator.py` | Dois testes pytest e verificações diretas de funções do protocolo/aprovados. |
| Serviço auxiliar de confiabilidade | `python -m unittest discover` no diretório de exemplo | Seis testes aprovados, incluindo casos de falha,/reinicialização/e concorrência. |
| Teste rápido do protocolo Stdio | Local da sessão `smoke-stdio.py` inicia cada servidor e envia JSON-RPC | 14 APROVADOS, 1 BLOQUEADO. A descoberta ou inicialização legada, a listagem repetida de ferramentas, chamadas seguras de ferramentas revisadas, recursos expostos/modelos e prompts foram exercitados. Os campos modernos obrigatórios `resultType` e de cache foram inspecionados. |
| Sintaxe de Python | Analisar todos os arquivos Python em inglês rastreados com `ast.parse` | 39 arquivos analisados. Isso não comprova a correção em runtime. |
| Restauração do lock do laboratório | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Ambos os locks canônicos finais foram restaurados; 38 pacotes cada. As verificações rápidas usaram exatamente esses ambientes de laboratório. |

Os projetos avançados de TypeScript e MCP Apps my-app compilam, mas seus scripts
de teste declarados são placeholders que falham. O basic-host não consegue concluir uma instalação
limpa porque o espelho configurado retorna 404 para um artefato obrigatório.
Não omita essas falhas silenciosamente nem afirme que os exemplos foram totalmente testados.

Node 24.23.0 e Python 3.13.14 foram usados em ferramentas de auditoria isoladas. O host
tinha um runtime .NET, mas não o SDK .NET, e não tinha toolchain Java/Maven nem Rust/Cargo.
Essas compilações, testes, verificadores nativos e verificações de protocolo ao vivo estão **NÃO VERIFICADOS**.
Nenhuma alteração global de runtime foi feita na máquina compartilhada.

Código dependente da nuvem, descontinuação de modelos,/disponibilidade da implantação, configuração do Azure,
fluxos OAuth de provedores ao vivo, isolamento de RLS do banco de dados, interação com VS Code
e comportamento HTTP fora dos testes de autenticação continuam **NÃO VERIFICADOS**.
Nenhuma credencial foi fornecida. Não se deve presumir que aliases de implantação sejam
IDs canônicos de modelo. Nem todos os trechos do README foram compilados ou comparados com
sua implementação, e testes rápidos ausentes não foram adicionados a todos os laboratórios.

## Constatações de segurança

### Revisão de conteúdo

O [guia de segurança de origem](./02-Security/mcp-security-best-practices.md)
já aborda validação do público do token, ausência de repasse, identificadores vinculados ao chamador,
privilégio mínimo, limites de entrada, alterações nas definições de ferramentas e consentimento do proxy.
O [exemplo de autenticação](./02-Security/samples/cimd-dcr-auth/README.md) distingue
a validação do servidor de recursos das responsabilidades do servidor/de autorização,
dá preferência ao CIMD, documenta PKCE e controles SSRF e tem testes de JWT e
escopos exercitados. Essas observações não constituem uma revisão completa de todos os trechos de segurança.

<!-- audit:security-coverage -->

| Tópico | Avaliação | Arquivo/evidência de linha |
|---|---|---|
| OAuth 2.1 / PKCE | Presente na configuração de autenticação; fluxo de provedor ao vivo NÃO VERIFICADO | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Metadados de recursos protegidos e indicadores de recursos | Presentes nas orientações de autenticação; interoperabilidade entre provedores NÃO VERIFICADA | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Validação do público / sem repasse | Presentes; testes de JWT/e escopos aprovados no exemplo de autenticação | `02-Security/mcp-security-best-practices.md:42` |
| Validação de emissor RFC 9207 | Regra condicional para emissor ausente corrigida; fluxo do navegador do cliente NÃO VERIFICADO | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMD preferencial / DCR obsoleto | Presente; classificação do mecanismo testada | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Deputado confuso | Presente; implementação completa do proxy NÃO VERIFICADA | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Documentada como responsabilidade do servidor de autorização; abrangência da implementação NÃO VERIFICADA | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Sequestro de sessão e identificador | Presente para identificadores; todas as sessões legadas mantidas NÃO VERIFICADAS | `02-Security/mcp-security-best-practices.md:56` |
| Injeção de prompt, envenenamento e rug pulls | Limites/controles para alterações de metadados presentes; eficácia NÃO VERIFICADA | `02-Security/mcp-security-best-practices.md:76` |
| Privilégio mínimo e validação de entrada | Presentes; não comprova que todos os exemplos incorporados os imponham | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origem / Rebinding de DNS | NÃO VERIFICADO em todos os exemplos HTTP | `03-GettingStarted/11-simple-auth/README.md:235` |
| Tratamento de segredos e tokens/registro de PII | Cobertura parcial do scanner; histórico e todos os caminhos de registro NÃO VERIFICADOS | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID e RLS do banco de dados | Texto selecionado inspecionado; isolamento de locatários e fluxo de identidade ao vivo NÃO VERIFICADOS | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

O texto didático corrigido explica a rejeição condicional quando o emissor está ausente,`iss` a
integridade do estado MRTR e a autorização em cada operação com identificador.
Os exemplos incorporados grandes de banco de dados, OAuth avançado, Entra ID e outros
ainda precisam de execução em runtime e revisão semântica linha por linha. Não se afirma que
todo tratamento de autorização, shell, SQL, caminhos de arquivo, Origin, registro de tokens ou PII
seja seguro.

### Cobertura da revisão de código

O auxiliar de revisão de segurança disponível neste ambiente aceitava apenas arquivos alterados
e recusou a revisão da linha de base quando o diff inicial estava vazio. Portanto,
a resposta para diff vazio não é **uma** avaliação de vulnerabilidades da linha de base.
Nenhuma nova vulnerabilidade de código-fonte da linha de base, confirmada de forma independente, é afirmada aqui.

| # | Gravidade | Arquivo | Linhas | Vulnerabilidade | Confiança |
|---|----------|------|-------|---------------|------------|

Uma tabela vazia registra **uma revisão incompleta da linha de base,**, não risco zero no repositório.
Os alertas de dependência conhecidos estão totalmente enumerados no Registro restrito de alertas.
Constatações potencialmente sensíveis no código-fonte devem seguir o MSRC, não issues públicas.

### Scanners de dependências e segredos

| Scanner | Resultado | Limites da cobertura |
|---|---|---|
| `npm audit --package-lock-only --json` | Tentativa para todos os 17 manifestos npm; amplamente bloqueada por HTTP 429 no serviço de auditoria configurado | Uma auditoria posterior bem-sucedida do projeto de autenticação ainda informa um aviso conhecido não resolvido. O acesso direto ao registro falhou por TLS. A falha não significa ausência de vulnerabilidades; a cobertura de novos avisos continua não verificada. |
| `pip-audit` | Nenhuma vulnerabilidade conhecida nas resoluções dos manifestos Python/dos cinco revisados | Ambiente da calculadora, requirements avançados, requirements restritos do estudo de caso e ambos os ambientes exatos e congelados do laboratório. A versão inicialmente desatualizada do pip das ferramentas foi atualizada no ambiente isolado e auditada novamente. São novas resoluções ou verificações exatas do ambiente, conforme identificado, não uma varredura de todos os locks históricos. |
| Varredura nativa do NuGet | **NÃO VERIFICADO** | `dotnet list package --vulnerable --include-transitive` requer o SDK ausente. |
| OWASP dependency-check | **NÃO VERIFICADO** | Java/Ferramentas Maven ausentes. |
| `cargo audit` | **NÃO VERIFICADO** | Rust/Ferramentas Cargo ausentes. Quatro alertas de Rust continuam documentados. |
| `govulncheck` | Não aplicável | Nenhum manifesto Go detectado. |
| Gitleaks 8.30.1 | Três possíveis achados redigidos na árvore de trabalho | A triagem privada identificou uma substituição de shell que não é segredo e dois JWTs de documentação expirados. A validade das assinaturas e a aceitação atual desses tokens continuam não verificadas; nenhum foi confirmado como credencial ativa. Traduções geradas, dependências e compilações foram excluídas. O histórico do Git não foi examinado. |

Nenhum novo aviso de aplicação confirmado foi identificado além do registro ativo
pelas varreduras complementares concluídas. A incompletude das varreduras nativas significa que isso não é
prova de que o GitHub encontrou todos os problemas. Se um possível achado for uma credencial real, considere-a comprometida:
o responsável deve rotacioná-la imediatamente e decidir sobre a reescrita
do histórico. Não copie valores de tokens para issues, PRs ou este relatório.

### Configurações de segurança do repositório

As configurações foram apenas inspecionadas; nenhuma foi alterada.

| Configuração | Observação | Ação recomendada |
|---|---|---|
| Alertas do Dependabot | Acesso de leitura funcional a 185 alertas ativos; endpoint de configurações HTTP 404 | Um administrador deve confirmar as configurações e permitir o recálculo após os merges. |
| Atualizações de segurança | **NÃO VERIFICADO: HTTP 404** | É necessária verificação do administrador; a ausência de PRs abertos do Dependabot não prova que as atualizações estejam desativadas. |
| Atualizações de versão | Nenhum `.github/dependabot.yml` ou `.yaml` rastreado foi encontrado | Adicione cobertura para todos os diretórios de manifestos e ecossistemas após a revisão dos mantenedores. |
| Configuração padrão do CodeQL/linguagens | **NÃO VERIFICADO: HTTP 403**, autorização de administrador necessária; nenhum workflow do CodeQL rastreado foi encontrado | Confirme a configuração real e a cobertura para as linguagens presentes. |
| Verificação de segredos/proteção contra envio | **NÃO VERIFICADO**: endpoint de alertas 404, configurações de segurança do repositório ausentes da resposta | O administrador deve distinguir recursos desativados de acesso insuficiente. |
| Relato privado de vulnerabilidades | A API retornou explicitamente `enabled: false` | Confirme a política com os mantenedores; o MSRC é o canal de relato documentado. Não habilite um canal de relato concorrente sem aprovação. |

## Problemas na documentação

O verificador de links analisou **158 arquivos Markdown em inglês**, encontrando **599 ocorrências de links locais
e** 601 destinos externos únicos **antes do novo relatório.** Ele encontrou 583 caminhos locais existentes e 16 ocorrências de caminhos ausentes. Dos links externos,
530 estavam acessíveis, 34 retornaram HTTP 404
410 candidatos foram confirmados com GET,/27 respostas HTTP não verificadas, 9 falhas de rede e 1 exemplo ignorado
de URL local./Um 404 que dependa de autenticação ou contexto pode não indicar que o recurso foi desativado.
Origem

<!-- audit:links -->

| Destino | Constatação | Caminho ausente |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | 4 ocorrências (Caminho ausente) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | 2 ocorrências (Caminho ausente) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | 2 ocorrências (Caminho ausente) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | 4 ocorrências (Caminho ausente) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | 2 ocorrências (Caminho ausente) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | 2 ocorrências (GET retornou 404; substituto NÃO VERIFICADO) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET retornou 404; substituto NÃO VERIFICADO |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET retornou 404; substituto NÃO VERIFICADO |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET retornou 404; substituto NÃO VERIFICADO |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET retornou 404; substituto NÃO VERIFICADO |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET retornou 404; substituto NÃO VERIFICADO |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET retornou 404; substituto NÃO VERIFICADO |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET retornou 404; substituto NÃO VERIFICADO |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET retornou 404; substituto NÃO VERIFICADO |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET retornou 404; substituto NÃO VERIFICADO |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET retornou 404; substituto NÃO VERIFICADO |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET retornou 404; substituto NÃO VERIFICADO |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET retornou 404; substituto NÃO VERIFICADO |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET retornou 404; substituto NÃO VERIFICADO |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET retornou 404; substituto NÃO VERIFICADO |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; substituição NÃO VERIFICADA |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; substituição NÃO VERIFICADA |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; substituição NÃO VERIFICADA |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; substituição NÃO VERIFICADA |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; substituição NÃO VERIFICADA |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; substituição NÃO VERIFICADA |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; substituição NÃO VERIFICADA |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; substituição NÃO VERIFICADA |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; substituição NÃO VERIFICADA |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; substituição NÃO VERIFICADA |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; substituição NÃO VERIFICADA |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; substituição NÃO VERIFICADA |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; substituição NÃO VERIFICADA |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; substituição NÃO VERIFICADA |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; substituição NÃO VERIFICADA |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; substituição NÃO VERIFICADA |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; substituição NÃO VERIFICADA |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; substituição NÃO VERIFICADA |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; substituição NÃO VERIFICADA |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; substituição NÃO VERIFICADA |

<!-- /audit:links -->

Links HTML brutos, âncoras de títulos, URLs geradas dinamicamente e URLs dentro de
exemplos delimitados por fences não foram verificados exaustivamente. As evidências restritas mantêm
todos os mapeamentos de URLs/de origem. Nenhuma URL substituta foi inventada apenas para silenciar uma
verificação.

O README raiz e o guia de estudos agora apontam para esta auditoria e distinguem
exemplos legados da disponibilidade atual do SDK. O changelog registra essas correções.
Os READMEs das duas calculadoras documentam o protocolo legado real, os testes e os
requisitos de stderr. Outros trechos de código e a tabela completa do currículo não
foram reconciliados exaustivamente com todas as dependências alteradas.

PR #1279 eleva para Node.js 20 os requisitos mínimos dos READMEs em TypeScript do servidor inicial, do cliente e do cliente LLM,
em conformidade com o adaptador Hono fixado, em vez de prometer compatibilidade com Node.js 18.
Todos os intervalos de versões do mecanismo Node definidos nos arquivos de lock desses projetos
aceitam 20.0.0; esta é uma verificação de metadados, não uma execução no Node.js 20.

## Remediação prioritária

| Prioridade | Ação | Módulo responsável/papel | Esforço |
|---|---|---|---|
| Crítica | Revisar e mesclar os três PRs com escopo definido; em seguida, consultar os alertas novamente. Não presumir o encerramento automático. | Responsáveis pelos módulos 02, 03 e 10 | M |
| Crítica | Resolver os grupos de avisos restantes e validar todos os caminhos afetados; os bloqueadores estão no registro restrito. | Responsáveis pelos módulos 03, 04 e 10 e pelo exemplo Rust | G |
| Alta | Fazer a triagem privada dos possíveis segredos e dos alertas inacessíveis de verificação de segredos; só fazer a rotação se uma credencial real for identificada. | Responsável pela segurança do repositório, responsáveis pelas credenciais | M |
| Alta | Concluir a revisão básica de segurança do código-fonte, as verificações nativas dos ecossistemas, as verificações HTTP, as verificações de/banco de dados em nuvem e as instalações limpas apenas com base nos READMEs. | Responsáveis por todos os exemplos | G |
| Alta | Migrar os exemplos de SDK legados com testes de regressão no nível do protocolo; manter os rótulos explícitos de legado até a verificação. | Módulos 03, 04, 09 e 10 | G |
| Média | Substituir os testes provisórios que falham e adicionar os testes de fumaça ausentes; concluir as evidências de execução por exemplo. | Módulo 03 e laboratórios restantes | G |
| Média | Reconciliar três alertas obsoletos com os grafos de dependências da branch padrão antes de qualquer exclusão justificada. | Administrador de segurança do repositório | P |
| Média | Confirmar as configurações de segurança e adicionar cobertura para atualizações de versão sob revisão dos responsáveis. | Administradores do repositório | M |
| Baixa | Corrigir links locais confirmadamente quebrados e verificar substituições para candidatos a 404 externos. | Módulos 02 a 12 e navegação raiz | M |
| Baixa | Regenerar as traduções após a mesclagem das alterações aprovadas no texto-fonte em inglês. | Responsáveis pela automação de tradução | P |

## Decisões humanas

- Designar responsáveis pelos grupos de alertas não resolvidos e pela execução incompleta dos exemplos;
  os papéis de responsáveis neste relatório não são designações nominais.
- Decidir se as lições legadas serão mantidas ou se haverá investimento em migrações de SDK totalmente validadas.
- Restaurar o acesso aos artefatos corrigidos indisponíveis ou escolher substituições compatíveis após uma análise de compatibilidade. Não contornar as verificações de certificados.
  Não contornar as verificações de certificados.
- Decidir sobre a exclusão de alertas somente após inspecionar as evidências restritas de aplicabilidade;
  nenhuma exclusão foi feita aqui.
- Se algum possível segredo for legítimo, rotacioná-lo e decidir se o histórico precisa
  ser reescrito. Não foi tentada nenhuma rotação de credenciais nem operação destrutiva no histórico.
- Solicitar que um administrador verifique as configurações inacessíveis do scanner e decida se
  a desativação dos relatórios privados é intencional segundo a política do MSRC.
- Disponibilizar ambientes de teste aprovados para/banco de dados em nuvem e credenciais por meio de
  canais seguros para as validações ativas restantes.

## Evidências e conclusão

A sessão de auditoria mantém exportações de alertas anteriores e posteriores, com registro de data e hora, erros da API,/metadados oficiais de versões, inventário e JSON de fixação, logs de comandos npm,
resultados, resultados exatos das verificações de solicitação stdio, resultados de links e um
`pip-audit` relatório do Gitleaks com dados redigidos. O documento complementar restrito faz referência a esses artefatos
sem incluir credenciais ou registros de segurança brutos autenticados no repositório.
sem incluir credenciais ou registros de segurança brutos autenticados no repositório.

**Atualizado conforme a especificação MCP mais recente: parcialmente. Todos os exemplos funcionam:
não estabelecido. Seguro: não estabelecido.** A base está atualizada e
defeitos específicos de ensino e das calculadoras foram corrigidos, mas oito servidores observados
ainda usam um protocolo legado e uma parte substancial da cobertura de execução e/segurança
não foi verificada. A última consulta ao vivo ainda mostra **185 alertas abertos do Dependabot:
21 críticos, 45 altos, 97 médios e 22 baixos**. Três PRs recém-retiram localmente 149 instâncias de alertas originais dos intervalos de versões reportados;
três outros alertas ativos já estavam resolvidos na main auditada, e 33 continuam afetados ou não remediados
localmente. A quantidade de alertas de verificação de segredos é desconhecida, não zero.
A quantidade de alertas de verificação de segredos é desconhecida, não zero.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->