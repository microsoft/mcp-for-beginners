# Auditoria de validação do currículo MCP

> **Referência histórica, 2 de dezembro de 2026:** Este relatório parcial preserva os
> instantâneos da auditoria original e os resultados das amostras; não é um relatório do estado atual da migração
> nem uma autorização de segurança. Consulte o
> [relatório de remediação](./REMEDIATION_REPORT.md) para ver as alterações posteriores, a cobertura de verificação atual
> e os bloqueios restantes. Esse relatório complementar está a ser
> entregue separadamente na [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> A respetiva ligação relativa só funcionará depois de essa PR ser integrada.
>
> **Correção, 3 de dezembro de 2026:** A inspeção do estado real de
> cada registo pela auditoria coordenadora concluiu que ambas as exportações de 185 registos continham
> **184 alertas abertos** (21 críticos, 45 altos, 96 médios, 22 baixos) e um alerta médio
> já corrigido a 23 de outubro, antes desta auditoria. Uma consulta paginada independente
> confirmou estes estados. O aviso de 184 alertas era
> correto; os 185 registos devolvidos não significavam 185 alertas abertos. Nenhum encerramento ativo
> é atribuído às correções propostas. As contagens originais abaixo são mantidas
> como dados históricos, não como totais corrigidos do estado atual; consulte o
> [relatório de remediação](./REMEDIATION_REPORT.md) para a reconciliação final.
> Os alertas do Dependabot descartados,
> os alertas abertos de análise de código e os avisos do repositório devolveram todos
> zero; estas contagens não comprovam a cobertura do scanner. A análise de segredos
> devolveu HTTP 404, e as definições de segurança devolveram HTTP 403/e 404, pelo que esses itens
> permanecem **NÃO VERIFICADOS**. As correções em PRs abertas não correspondem a encerramentos ativos de alertas.

## Resumo executivo

**Estado: parcial; não constitui uma autorização de segurança.** Esta auditoria partiu de
`main` em `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` a 2 de dezembro,
2026. As traduções geradas e as imagens traduzidas foram excluídas.
As descrições das correções referem-se aos pedidos de pull preparados, não a alterações já
integradas em `main`.

A especificação atual continua a ser **2026-07-28**. Vários exemplos testados
usam essa revisão; oito servidores JavaScript/TypeScript testados ainda negoceiam
2025-11-25. São exemplos de compatibilidade legada, não implementações do protocolo atual.
implementações.

Ambos os instantâneos paginados do GitHub contêm **185 alertas abertos do Dependabot**.
Não foram descartados alertas, integrados pedidos de pull nem rodado qualquer segredo.
Não foi possível aceder à análise de segredos; uma resposta vazia de alertas de análise de código
não comprova que o CodeQL cubra o repositório.

| Gravidade | Ativos antes | Ativos depois | Novos fora do intervalo original localmente | Já corrigidos na branch principal auditada | Ainda afetados ou não atualizados localmente |
|---|---:|---:|---:|---:|---:|
| Crítico | 21 | 21 | 4 | 2 | 15 |
| Alto | 45 | 45 | 36 | 0 | 9 |
| Médio | 97 | 97 | 89 | 1 | 7 |
| Baixo | 22 | 22 | 20 | 0 | 2 |
| Total | 185 | 185 | 149 | 3 | 33 |

Estes valores são **contagens de instâncias de alertas**, e não vulnerabilidades únicas. As comparações locais de
intervalos não equivalem a resoluções no GitHub, a uma nova análise abrangente de avisos
nem a provas de explorabilidade. As contagens do GitHub permanecem inalteradas até os
responsáveis integrarem as alterações aplicáveis e o GitHub recalcular os alertas.

O relatório complementar de acesso restrito contém o Registo de Alertas com 185 linhas, as comparações de versões
originais e finais, os identificadores dos avisos, os grupos de correções, os bloqueios individuais
e o inventário completo. As exportações autenticadas de alertas e os candidatos a segredos
com dados ocultados não são deliberadamente **incluídos neste
repositório público**, em conformidade com o [SECURITY.md](./SECURITY.md).
O relatório complementar e as evidências dos comandos são preservados com a sessão de auditoria.

## Referência

As fontes oficiais foram consultadas em **2026-12-02 UTC**. A versão de um pacote não é uma versão do
protocolo, e um anúncio de lançamento não prova que uma amostra seja compilada.

| Componente | Última versão estável observada | Fonte e qualificação |
|---|---|---|
| Especificação MCP | 2026-07-28 | [Especificação](https://modelcontextprotocol.io/specification), [versão](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [registo de alterações](https://modelcontextprotocol.io/specification/2026-07-28/changelog). O histórico completo e paginado de versões não continha nenhuma versão ou RC mais recente; 2026-07-28-RC antecede a versão final. |
| Python `mcp` | 2.3.0 | [Versão oficial](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 ou posterior. |
| SDK modular TypeScript | 2.4.0 | [Versão oficial](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core e server-legacy são pacotes separados. A versão do adaptador Node é 2.1.2. |
| SDK monolítico TypeScript `@modelcontextprotocol/sdk` | 1.32.2 | [Versão oficial](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). Não instale um SDK monolítico 2.4.0 inexistente. |
| C# `ModelContextProtocol` | 2.4.0 | [Versão oficial](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). A execução em tempo de execução continua por verificar neste contexto. |
| SDK Java | 2.2.0 | [Versão oficial](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Versão oficial](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). O Spring AI e o SDK Java subjacente têm números de versão diferentes. |
| Rust `rmcp` | 3.12.1 | [Versão oficial](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Não presente | Não foram encontrados manifestos de dependências Go monitorizados nos módulos ingleses auditados. |
| MCP Inspector | versão 2.17.0 | [Versão oficial](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). O espelho npm configurado indicou 2.16.0; a paridade da publicação e a execução do Inspector 2.17.0 são **NÃO VERIFICADAS**. |
| Autorização | 2026-07-28 | [Requisitos oficiais de autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Boas práticas de segurança | 2026-07-28 | [Orientações oficiais de segurança](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Registo de alertas

O registo de acesso restrito contém uma linha para cada alerta ativo, incluindo a origem,
número, GHSA/CVE, gravidade e pontuação CVSS fornecida, pacote, ecossistema, manifesto,
módulo, intervalo afetado, versão corrigida, relação e âmbito da dependência,
PR do Dependabot, antiguidade em dias UTC, versões de referência, versões finais e decisão.
Os campos em falta estão assinalados como **NÃO VERIFICADOS**, e não são inferidos.

A exportação inclui todas as páginas de alertas abertos e descartados do Dependabot, alertas abertos
de análise de código e avisos do repositório. Ambos os instantâneos devolveram:

| Origem | Resultado observado |
|---|---|
| Alertas abertos do Dependabot | 185: 179 npm, 2 pip, 4 Rust |
| Alertas descartados do Dependabot | 0 |
| Alertas abertos de análise de código | 0; ativação do scanner e cobertura de linguagens por verificar |
| Alertas abertos de análise de segredos | **NÃO VERIFICADO: HTTP 404**, desativada ou inacessível |
| Avisos de segurança abertos do repositório | 0 |
| PRs abertas do Dependabot | 0; não há PRs do Dependabot para rever ou integrar |

Três alertas ativos estão desatualizados em relação aos ficheiros de bloqueio `main` auditados. O
apêndice de acesso restrito regista evidências exatas e recomenda um recálculo antes de
considerar um `inaccurate` descarte. Não são contabilizados como corrigidos por estas alterações.
Os restantes grupos por resolver têm uma função responsável identificada, um bloqueio explícito e
uma mitigação provisória; o repositório não atribuiu qualquer responsável individual.

### Pedidos de pull preparados

| Âmbito | Pedido de pull | Instâncias de alertas originais recém-abordadas | Limitações |
|---|---|---:|---|
| Módulo 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Todos os 12 testes de autenticação passam; isto não equivale a afirmar que a auditoria do npm não encontrou problemas. |
| Módulo 03 npm e calculadoras | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Dois comandos de teste provisórios falham; a instalação limpa de basic-host está bloqueada; a migração do SDK legado está incompleta. |
| Ficheiros de bloqueio do laboratório do Módulo 10 | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Também foram removidas duas entradas órfãs de bloqueio já corrigidas; as ações externas do Git/desktop não foram executadas. |

Foi utilizada a resolução nativa do gestor de pacotes. Os valores de integridade SHA512 existentes
foram mantidos para os artefactos npm inalterados. Os ficheiros de bloqueio Python preservam os URLs e hashes
originais dos artefactos públicos; os respetivos grafos de dependências correspondem à `uv`
regeneração nativa. Não foram introduzidos intencionalmente URLs de registos específicos de espelhos.
O Módulo 04 não apresenta alterações líquidas de dependências: a atualização tentada não resolveu
os alertas restantes.

## Inventário

O inventário estático contém **77 raízes de amostras candidatas/de laboratórios** e **46
manifestos de dependências** nos módulos 00 a 12. Algumas raízes são aulas abrangentes
ou laboratórios com código incorporado; não se afirma que sejam 77 aplicações executáveis de forma independente
nem que se enumerem exaustivamente todos os excertos delimitados por blocos de código.

<!-- audit:inventory-summary -->

| Tipo detetado | Raízes candidatas |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/excertos incorporados | 16 |
| Notebook | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

O inventário de acesso restrito fornece os campos pedidos para cada raiz: módulo, caminho,
linguagem, versão de execução declarada, declaração do SDK MCP e versão resolvida, quando
disponível, versões do protocolo mencionadas e observadas, sinais de transporte, estado da
revisão de autenticação, deteção de testes, estado da revisão das instruções de execução do README/e contagens de alertas por gravidade. As correspondências de palavras-chave
não são consideradas prova de autorização ou comportamento de transporte corretos.
ou comportamento de transporte correto.

### Versões fixadas e decisões de compatibilidade

- Os pacotes TypeScript modulares atuais no exemplo de autenticação resolvem para o SDK 2.4.0;
  os intervalos do respetivo manifesto são compatíveis com essa versão estável.
- Os exemplos testados com o SDK monolítico 1.x continuam a ser legados. Mantenha as respetivas etiquetas até
  migrar em conjunto as importações, APIs, manifestos, clientes e verificações do protocolo; uma
  compilação TypeScript bem-sucedida, por si só, não é suficiente.
- O limite do Python do estudo de caso `<2` protege a compatibilidade do Chainlit/Semantic Kernel
  . Uma nova resolução com restrições foi bem-sucedida `pip-audit`. Remover
  o limite sem testar a integração é **NÃO VERIFICADO**.
- Rust `rmcp` As declarações 2.1.0 estão aquém da versão estável 3.12.1. Os exemplos Java que usam Spring
  AI 2.0.2 estão aquém da versão 2.1.0. A compatibilidade e a remediação com essas restrições
  exigem as cadeias de ferramentas em falta; não foi aplicada nenhuma atualização principal não testada.
- As declarações de# C na versão 2.4.0 correspondem à referência do SDK observada, mas o restauro dos pacotes, as
  compilações, os testes e a execução do protocolo continuam **NÃO VERIFICADOS**.
- As dependências do Inspector incluem componentes SDK mais antigos e versões preliminares. A
  discrepância do espelho impede afirmar que a versão mais recente do Inspector foi instalada.

O apêndice de acesso restrito inclui o índice de versões fixadas por linha de origem e as decisões.
As menções no texto não são automaticamente tratadas como limites de dependências obrigatórios.

## Conformidade com a especificação

Os estados abaixo aplicam-se às **evidências citadas**, e não a todas as ocorrências no
repositório. A documentação correta é distinta da conformidade em tempo de execução.

<!-- audit:conformance -->

| Requisito | Avaliação | Ficheiro/evidências de linhas | Qualificação |
|---|---|---|---|
| Núcleo sem estado e metadados do pedido | Correto no guia; o código legado mantém-se | `01-CoreConcepts/mcp-2026-07-28.md:73` | Sete verificações modernas de descoberta em Python passaram; oito alvos JS/TS testados continuam a utilizar a negociação legada. |
| Erros de descoberta e de versão | Correto no guia e no subconjunto moderno testado | `01-CoreConcepts/mcp-2026-07-28.md:73` | Sete alvos rejeitaram uma versão não suportada com -32022. |
| Cabeçalhos de encaminhamento e GET removido/possibilidade de retoma | Correto no guia; outros exemplos HTTP NÃO VERIFICADOS | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Os testes HTTP de autenticação passam; não há uma afirmação de conformidade HTTP para todo o repositório. |
| Pedidos e respostas de entrada MRTR | Exemplo incorreto corrigido | `01-CoreConcepts/mcp-2026-07-28.md:106` | O exemplo utiliza agora o método/params e um esquema de objeto; InputRequiredResult validado face aos tipos do MCP 2.3.0. |
| resultType obrigatório | Explicação em falta acrescentada; subconjunto testado correto | `01-CoreConcepts/mcp-2026-07-28.md:135` | Todas as respostas bem-sucedidas observadas nos testes modernos incluem complete. |
| Ping removido e/setLevel | Explicação em falta acrescentada | `01-CoreConcepts/mcp-2026-07-28.md:151` | O nível de registo por pedido está documentado; a ausência destes métodos não foi testada exaustivamente. |
| Tarefas e extensões | Correto no guia; etiquetas do guia de estudo corrigidas | `01-CoreConcepts/mcp-2026-07-28.md:170` | As integrações experimentais de Tasks não foram executadas na totalidade. |
| Campos de cache e listas determinísticas | Explicação incompleta corrigida; comportamento observado no subconjunto testado | `01-CoreConcepts/mcp-2026-07-28.md:144` | Foram inspecionadas respostas modernas de testes rápidos com cache; as listas de ferramentas repetidas mantiveram a ordem em cada processo. |
| Erro de recurso em falta -32602 | Correto no guia; cobertura de erros em tempo de execução NÃO VERIFICADA | `01-CoreConcepts/mcp-2026-07-28.md:225` | Não se afirma que tenha sido testado o ramo de recurso em falta de todos os servidores. |
| 3.14 Amostragem | Aviso de descontinuação e substituição corretos | `03-GettingStarted/14-sampling/README.md:4` | As chamadas de substituição suportadas pelo fornecedor não estão verificadas sem credenciais. |
| 5.4 Raízes | Aviso de descontinuação e substituição corretos | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | As raízes não são explicitamente um mecanismo de controlo de acesso. |
| 5.6 Amostragem | Aviso de descontinuação e substituição corretos | `05-AdvancedTopics/mcp-sampling/README.md:4` | Ajuste/os exemplos do fornecedor não foram executados exaustivamente. |
| Identificadores explícitos entre chamadas | Corretos no guia; esclarecimento sobre a autorização acrescentado | `01-CoreConcepts/mcp-2026-07-28.md:93` | A associação ao chamador, a autorização por operação, a expiração e a revogação estão documentadas. |
| Anfitrião/cliente/servidor/terminologia do modelo | Correta nas definições principais da amostra; revisão global não verificada | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Um anfitrião cria componentes de cliente; a intenção do modelo não constitui, por si só, uma implementação de transporte MCP. |

<!-- /audit:conformance -->

Sete destinos Python aceitaram a descoberta de 2026-07-28 e rejeitaram uma
versão não suportada com `-32022`; oito destinos JavaScript/TypeScript negociaram, em vez disso, a versão antiga
equivalente. Os pedidos repetidos `tools/list` mantiveram uma ordenação estável dentro de
cada processo testado. Isto não comprova a ordenação entre instâncias nem todos os
cenários do conjunto de testes de conformidade.

## Resultados da amostra

**PASSOU** abaixo significa que a verificação indicada foi aprovada, não que todos os cenários
ponta a ponta solicitados tenham sido aprovados. **CORRIGIDO** identifica um
defeito reproduzido e corrigido. **FALHOU** significa que uma verificação executada falhou. **BLOQUEADO** significa que a
cobertura está incompleta. Segue-se a matriz completa por raiz.

<!-- audit:sample-results -->

| Raiz | Verificações executadas | Estado | Qualificação |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | PASSOU no pacote npm | BLOQUEADO | As verificações de compilação/e instalação foram aprovadas; a cobertura completa da/integração da amostra continua incompleta |
| `03-GettingStarted/01-first-server/solution/dotnet` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/01-first-server/solution/java` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/01-first-server/solution/python` | PASSOU em stdio (2026-07-28) | BLOQUEADO | O teste rápido de stdio foi aprovado; não é uma validação completa do README/na nuvem/por HTTP |
| `03-GettingStarted/01-first-server/solution/rust` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/01-first-server/solution/typescript` | PASSOU no pacote npm; PASSOU em stdio (2025-11-25) | BLOQUEADO | O teste rápido de stdio foi aprovado; não é uma validação completa do README/na nuvem/por HTTP |
| `03-GettingStarted/02-client` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/02-client/solution/dotnet` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/02-client/solution/java` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/02-client/solution/python` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/02-client/solution/rust` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/02-client/solution/server` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/02-client/solution/typescript` | PASSOU no pacote npm; PASSOU em stdio (2025-11-25) | BLOQUEADO | O teste rápido de stdio foi aprovado; não é uma validação completa do README/na nuvem/por HTTP |
| `03-GettingStarted/03-llm-client/solution/dotnet` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/03-llm-client/solution/java` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/03-llm-client/solution/python` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/03-llm-client/solution/rust` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/03-llm-client/solution/typescript` | PASSOU no pacote npm; PASSOU em stdio (2025-11-25) | BLOQUEADO | O teste rápido de stdio foi aprovado; não é uma validação completa do README/na nuvem/por HTTP |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/05-stdio-server/solution/python` | PASSOU em stdio (2026-07-28) | BLOQUEADO | O teste rápido de stdio foi aprovado; não é uma validação completa do README/na nuvem/por HTTP |
| `03-GettingStarted/05-stdio-server/solution/typescript` | PASSOU no pacote npm; PASSOU em stdio (2025-11-25) | BLOQUEADO | O teste rápido de stdio foi aprovado; não é uma validação completa do README/na nuvem/por HTTP |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/06-http-streaming/solution/python` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/10-advanced/code/python` | PASSOU em stdio (2026-07-28) | BLOQUEADO | O teste rápido de stdio foi aprovado; não é uma validação completa do README/na nuvem/por HTTP |
| `03-GettingStarted/10-advanced/code/typescript` | FALHOU o pacote npm | FALHOU | A compilação foi aprovada; o teste declarado é um marcador de posição que falha |
| `03-GettingStarted/11-simple-auth/code/basic/python` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | PASSOU no pacote npm | BLOQUEADO | As verificações de compilação e/instalação foram aprovadas; a cobertura completa da/integração da amostra continua incompleta |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | PASSOU no pacote npm | BLOQUEADO | As verificações de compilação e/instalação foram aprovadas; a cobertura completa da/integração da amostra continua incompleta |
| `03-GettingStarted/11-simple-auth/solution/python` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/11-simple-auth/solution/typescript` | PASSOU no pacote npm | BLOQUEADO | As verificações de compilação e/instalação foram aprovadas; a cobertura completa da/integração da amostra continua incompleta |
| `03-GettingStarted/14-sampling/code/python` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/14-sampling/solution/python` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | FALHOU o pacote npm | FALHOU | A compilação foi aprovada; o teste declarado é um marcador de posição que falha |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | FALHOU o pacote npm | BLOQUEADO | A instalação limpa foi bloqueada pela indisponibilidade do artefacto necessário no espelho |
| `03-GettingStarted/samples/csharp/src` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/samples/java/calculator` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/samples/javascript` | PASSOU no pacote npm; PASSOU em stdio (2025-11-25) | CORRIGIDO | A falha reproduzida do protocolo em stdout foi corrigida; os testes de regressão de aritmética e divisão por zero foram aprovados |
| `03-GettingStarted/samples/python` | PASSOU em stdio (2026-07-28); 2 testes pytest e verificações diretas da/função de protocolo foram aprovados | PASSOU | As verificações de stdio da calculadora foram aprovadas; não constitui uma certificação geral de conformidade |
| `03-GettingStarted/samples/rust` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `03-GettingStarted/samples/typescript` | PASSOU no pacote npm; PASSOU em stdio (2025-11-25) | CORRIGIDO | A falha reproduzida do protocolo em stdout foi corrigida; os testes de regressão de aritmética e divisão por zero foram aprovados |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `04-PracticalImplementation/samples/java/containerapp` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `04-PracticalImplementation/samples/javascript` | PASSOU no pacote npm; PASSOU em stdio (2025-11-25) | BLOQUEADO | O teste rápido de stdio foi aprovado; não é uma validação completa do README/na nuvem/por HTTP |
| `04-PracticalImplementation/samples/python` | PASSOU em stdio (2026-07-28) | BLOQUEADO | O teste rápido de stdio foi aprovado; não é uma validação completa do README/na nuvem/por HTTP |
| `04-PracticalImplementation/samples/typescript` | PASSOU no pacote npm; PASSOU em stdio (2025-11-25) | BLOQUEADO | O teste rápido de stdio foi aprovado; não é uma validação completa do README/na nuvem/por HTTP |
| `05-AdvancedTopics` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `05-AdvancedTopics/mcp-oauth2-demo` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `05-AdvancedTopics/web-search-mcp` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `08-BestPractices/reliability-sidecars/python` | 6 casos unittest aprovados | PASSOU | Foi testado o exercício de fiabilidade local documentado; não se alega qualquer integração com serviços alojados |
| `09-CaseStudy/docs-mcp/solution/python` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | PASSOU em stdio (2026-07-28) | BLOQUEADO | O teste rápido de stdio foi aprovado; não é uma validação completa do README/na nuvem/por HTTP |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | PASSOU no pacote npm | BLOQUEADO | As verificações de compilação e/instalação foram aprovadas; a cobertura completa da/integração da amostra continua incompleta |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOQUEADO (2026-07-28) | BLOQUEADO | A descoberta e/o teste simulado de meteorologia foram aprovados; as ferramentas externas Git e VS Code não foram deliberadamente invocadas |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | PASSOU no pacote npm | BLOQUEADO | As verificações de compilação e/instalação foram aprovadas; a cobertura completa da/integração da amostra continua incompleta |
| `11-MCPServerHandsOnLabs/00-Introduction` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `11-MCPServerHandsOnLabs/01-Architecture` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `11-MCPServerHandsOnLabs/02-Security` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `11-MCPServerHandsOnLabs/03-Setup` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `11-MCPServerHandsOnLabs/04-Database` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | Execução não verificada; apenas inventário estático | BLOQUEADO | A configuração limpa apenas com o README, a execução,/as chamadas de ferramentas ou as integrações necessárias não foram totalmente testadas |
| `11-MCPServerHandsOnLabs/06-Tools` | Tempo de execução NÃO VERIFICADO; apenas inventário estático | BLOQUEADO | A configuração necessária, limpa e apenas com o README, chamadas de ferramentas em tempo de execução/ou integrações não foram totalmente testadas |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | Tempo de execução NÃO VERIFICADO; apenas inventário estático | BLOQUEADO | A configuração necessária, limpa e apenas com o README, chamadas de ferramentas em tempo de execução/ou integrações não foram totalmente testadas |
| `11-MCPServerHandsOnLabs/08-Testing` | Tempo de execução NÃO VERIFICADO; apenas inventário estático | BLOQUEADO | A configuração necessária, limpa e apenas com o README, chamadas de ferramentas em tempo de execução/ou integrações não foram totalmente testadas |
| `11-MCPServerHandsOnLabs/09-VS-Code` | Tempo de execução NÃO VERIFICADO; apenas inventário estático | BLOQUEADO | A configuração necessária, limpa e apenas com o README, chamadas de ferramentas em tempo de execução/ou integrações não foram totalmente testadas |
| `11-MCPServerHandsOnLabs/10-Deployment` | Tempo de execução NÃO VERIFICADO; apenas inventário estático | BLOQUEADO | A configuração necessária, limpa e apenas com o README, chamadas de ferramentas em tempo de execução/ou integrações não foram totalmente testadas |
| `11-MCPServerHandsOnLabs/11-Monitoring` | Tempo de execução NÃO VERIFICADO; apenas inventário estático | BLOQUEADO | A configuração necessária, limpa e apenas com o README, chamadas de ferramentas em tempo de execução/ou integrações não foram totalmente testadas |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | Tempo de execução NÃO VERIFICADO; apenas inventário estático | BLOQUEADO | A configuração necessária, limpa e apenas com o README, chamadas de ferramentas em tempo de execução/ou integrações não foram totalmente testadas |

<!-- /audit:sample-results -->

### Comandos e resultados observados

| Verificação | Comandos | Evidências observadas |
|---|---|---|
| Verificações dos projetos npm | Em cada um dos 17 projetos: `npm ci --ignore-scripts --no-audit --no-fund`, compilação declarada, testes declarados quando existentes | 14 conjuntos de comandos passaram, 3 falharam. A maioria dos projetos não tem testes. Os scripts do ciclo de vida foram deliberadamente desativados, pelo que isto não corresponde à execução literal de todos os procedimentos de configuração dos README. |
| Teste de regressão da calculadora | JavaScript `npm test`; TypeScript `npm test` compila e, em seguida, executa o teste partilhado | Ambos passaram. Antes da correção, o texto de arranque em stdout fazia a análise de JSON falhar. São verificadas as quatro ferramentas aritméticas e a divisão por zero. |
| Autenticação TypeScript | `npm run build` e `npm test` | A compilação e os 12 testes passaram. O início de sessão através de um fornecedor de autorização externo não foi testado. |
| Calculadora Python | `python -m pytest -q`; existentes `test_calculator.py` | Dois testes pytest e verificações diretas do protocolo e das/funções passaram. |
| Componente auxiliar de fiabilidade | `python -m unittest discover` no diretório de exemplo | Seis testes passaram, incluindo casos de falha,/reinício/e concorrência. |
| Teste rápido do protocolo stdio | De âmbito local à sessão `smoke-stdio.py` inicia cada servidor e envia JSON-RPC | 14 PASSARAM, 1 BLOQUEADO. Foram testados a deteção ou a inicialização legada, a listagem repetida de ferramentas, chamadas de ferramentas seguras e analisadas, recursos expostos,/modelos e prompts. Foram inspecionados os campos modernos `resultType` obrigatórios e de cache. |
| Sintaxe de Python | Analisar todos os ficheiros Python em inglês controlados pelo Git com `ast.parse` | 39 ficheiros analisados. Isto não comprova a correção em tempo de execução. |
| Restauro do bloqueio do laboratório | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Ambos os ficheiros de bloqueio canónicos finais foram restaurados; 38 pacotes cada. Os testes rápidos usaram exatamente estes ambientes de laboratório. |

Os projetos avançados TypeScript e my-app do MCP Apps compilam, mas os respetivos scripts
de teste declarados são marcadores de posição que falham. O basic-host não consegue concluir uma instalação
limpa porque o mirror configurado devolve 404 para um artefacto necessário.
Não omita silenciosamente estas falhas nem afirme que os exemplos foram totalmente testados.

Foram utilizados Node 24.23.0 e Python 3.13.14 em ferramentas de auditoria isoladas. O anfitrião
tinha um runtime .NET, mas não o SDK .NET, e não tinha Java/Maven nem Rust/Cargo.
Essas compilações, testes, analisadores nativos e verificações de protocolo em direto estão **NÃO VERIFICADOS**.
Não foram feitas alterações globais aos runtimes na máquina partilhada.

Código dependente da cloud, descontinuação de modelos/disponibilidade da implementação, configuração do Azure,
fluxos OAuth de fornecedores em direto, isolamento RLS da base de dados, interação com o VS Code
e comportamento HTTP fora dos testes de autenticação continuam **NÃO VERIFICADOS**.
Não foram fornecidas credenciais. Não se deve presumir que os aliases de implementação são
IDs canónicos de modelos. Nem todos os exemplos dos README foram compilados ou comparados com
a respetiva implementação, e não foram adicionados testes rápidos em falta a todos os laboratórios.

## Constatações de segurança

### Revisão de conteúdo

O [guia de segurança de origem](./02-Security/mcp-security-best-practices.md)
já abrange a validação do público-alvo dos tokens, a ausência de passthrough, identificadores associados ao chamador,
privilégios mínimos, limites de entrada, alterações às definições de ferramentas e consentimento do proxy.
O [exemplo de autenticação](./02-Security/samples/cimd-dcr-auth/README.md) distingue
a validação do servidor de recursos das responsabilidades do servidor de/autorização do cliente,
prefere CIMD, documenta PKCE e controlos SSRF, e tem testes JWT e de
âmbito executados. Estas observações não constituem uma revisão completa de todos os exemplos de segurança.

<!-- audit:security-coverage -->

| Tópico | Avaliação | Ficheiro/evidências de linhas |
|---|---|---|
| OAuth 2.1 / PKCE | Presente na configuração da autenticação; fluxo com fornecedor em direto NÃO VERIFICADO | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Metadados de recursos protegidos e indicadores de recursos | Presente nas orientações de autenticação; interoperabilidade entre fornecedores NÃO VERIFICADA | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Validação do público-alvo / ausência de passthrough | Presente; testes JWT/e de âmbito passam no exemplo de autenticação | `02-Security/mcp-security-best-practices.md:42` |
| Validação do emissor RFC 9207 | Regra condicional para emissor em falta corrigida; fluxo do navegador do cliente NÃO VERIFICADO | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMD preferido / DCR obsoleto | Presente; classificação do mecanismo testada | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Confused deputy | Presente; implementação completa do proxy NÃO VERIFICADA | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Documentado como responsabilidade do servidor de autorização; abrangência da implementação NÃO VERIFICADA | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Sequestro de sessões e identificadores | Presente para os identificadores; todas as sessões legadas mantidas NÃO VERIFICADAS | `02-Security/mcp-security-best-practices.md:56` |
| Injeção de prompts, envenenamento e alterações maliciosas | Limites/controlos para alterações de metadados presentes; eficácia NÃO VERIFICADA | `02-Security/mcp-security-best-practices.md:76` |
| Privilégios mínimos e validação de entradas | Presente; não prova que todos os exemplos incorporados os imponham | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origem / Rebinding de DNS | NÃO VERIFICADO em todos os exemplos HTTP | `03-GettingStarted/11-simple-auth/README.md:235` |
| Tratamento de segredos e tokens/registo de PII | Cobertura parcial do analisador; histórico e todos os caminhos de registo NÃO VERIFICADOS | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID e RLS da base de dados | Texto selecionado inspecionado; isolamento de inquilinos e fluxo de identidade em direto NÃO VERIFICADOS | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

O texto didático corrigido explica a rejeição condicional de emissor`iss` em falta,
o estado MRTR protegido contra alterações e a autorização em cada operação sobre identificadores.
A base de dados, o OAuth avançado, o Entra ID e outros exemplos incorporados de grandes dimensões
ainda precisam de testes em tempo de execução e de uma revisão semântica linha a linha. Não se afirma que
todo o tratamento de autorização, shell, SQL, caminhos de ficheiros, Origin, registo de tokens ou
PII seja seguro.

### Cobertura da revisão de código

O auxiliar de revisão de segurança disponível neste ambiente só aceitava ficheiros alterados
e recusou a revisão da linha de base quando o diff inicial estava vazio. Por conseguinte,
a resposta de diff vazio não constitui **uma** avaliação de vulnerabilidades da linha de base.
Não se afirma aqui a existência de qualquer nova vulnerabilidade de código-fonte da linha de base confirmada de forma independente.

| # | Gravidade | Ficheiro | Linhas | Vulnerabilidade | Confiança |
|---|----------|------|-------|---------------|------------|

Uma tabela vazia regista uma **revisão incompleta da linha de base,**, não a ausência de risco no repositório.
Os alertas de dependências conhecidos estão enumerados na íntegra no Registo de Alertas restrito.
As constatações potencialmente sensíveis sobre o código-fonte devem seguir o processo MSRC, não ser comunicadas através de problemas públicos.

### Analisadores de dependências e segredos

| Analisador | Resultado | Limites da cobertura |
|---|---|---|
| `npm audit --package-lock-only --json` | Tentativa em todos os 17 manifestos npm; amplamente bloqueada por HTTP 429 no serviço de auditoria configurado | Uma auditoria posterior bem-sucedida do projeto de autenticação ainda indica um aviso conhecido por resolver. O acesso direto ao registo falhou devido a TLS. Uma falha não significa zero vulnerabilidades; a cobertura de novos avisos permanece por verificar. |
| `pip-audit` | Sem vulnerabilidades conhecidas nas resoluções dos cinco manifestos/Python analisados | Ambiente da calculadora, requirements avançados, requisitos limitados do estudo de caso e ambos os ambientes de laboratório exatos e congelados. O pip inicialmente desatualizado das ferramentas foi atualizado dentro do ambiente isolado e novamente auditado. Estas são resoluções recentes ou verificações de ambientes exatos, conforme indicado, não uma análise de todos os ficheiros de bloqueio históricos. |
| Análise nativa do NuGet | **NÃO VERIFICADO** | `dotnet list package --vulnerable --include-transitive` requer o SDK em falta. |
| OWASP dependency-check | **NÃO VERIFICADO** | Java/Ferramentas Maven em falta. |
| `cargo audit` | **NÃO VERIFICADO** | Rust/Ferramentas Cargo em falta. Quatro alertas Rust continuam documentados. |
| `govulncheck` | Não aplicável | Não foram detetados manifestos Go. |
| Gitleaks 8.30.1 | Três candidatos redigidos na árvore de trabalho | A triagem privada identificou uma substituição de shell que não é um segredo e dois JWT de documentação expirados. A validade das assinaturas e a aceitação atual desses tokens continuam por verificar; nenhum foi confirmado como credencial ativa. Foram excluídos das análises as traduções geradas, as dependências e as compilações. O histórico do Git não foi analisado. |

As análises suplementares concluídas não confirmaram nenhum novo aviso de aplicação
para além dos que constam do registo ativo. As análises nativas incompletas significam que isto não constitui
prova de que o GitHub encontrou todos os problemas. Se um candidato for uma credencial real, considere-o
comprometido: o proprietário tem de o substituir imediatamente e decidir se reescreve
o histórico. Não copie valores de tokens para problemas, PR ou este relatório.

### Definições de segurança do repositório

As definições foram apenas inspecionadas; nenhuma foi alterada.

| Definição | Observação | Ação recomendada |
|---|---|---|
| Alertas do Dependabot | Acesso de leitura funcional a 185 alertas ativos; endpoint de definições HTTP 404 | Um administrador deve confirmar as definições e permitir o novo cálculo após a integração das alterações. |
| Atualizações de segurança | **NÃO VERIFICADO: HTTP 404** | É necessária a verificação do administrador; a ausência de PR do Dependabot em aberto não prova que as atualizações estejam desativadas. |
| Atualizações de versões | Não foi encontrado nenhum `.github/dependabot.yml` rastreado `.yaml` ou | Adicione cobertura para todos os diretórios de manifestos e ecossistemas após a revisão dos responsáveis pela manutenção. |
| Configuração predefinida do CodeQL/idiomas | **NÃO VERIFICADO: HTTP 403**, é necessária autorização de administrador; não foi encontrado nenhum fluxo de trabalho do CodeQL rastreado | Confirme a configuração efetiva e a cobertura das linguagens presentes. |
| Análise de segredos/proteção contra envio | **NÃO VERIFICADO**: endpoint de alertas 404, definições de segurança do repositório ausentes da resposta | O administrador tem de distinguir funcionalidades desativadas de acesso insuficiente. |
| Comunicação privada de vulnerabilidades | A API devolveu explicitamente `enabled: false` | Confirme a política com os responsáveis pela manutenção; o MSRC é o canal de comunicação documentado. Não ative um canal de comunicação concorrente sem aprovação. |

## Problemas na documentação

O verificador de ligações analisou **158 ficheiros Markdown em inglês**, e encontrou **599 ocorrências de ligações locais
e** 601 destinos externos únicos **antes do novo relatório.** O verificador encontrou
583 caminhos locais existentes e 16 ocorrências de caminhos em falta. Os resultados externos foram:
530 acessíveis, 34 respostas HTTP 404/410 candidatos confirmados com GET,
27 respostas HTTP não verificadas, 9 falhas de rede e 1 URL de exemplo local ignorado/Uma resposta 404 que dependa de autenticação ou contexto pode não indicar que o recurso foi retirado.
Origem

<!-- audit:links -->

| Destino | Constatação | Caminho em falta |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | 4 ocorrências (Caminho em falta) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | 2 ocorrências (Caminho em falta) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | 2 ocorrências (Caminho em falta) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | 4 ocorrências (Caminho em falta) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | 2 ocorrências (Caminho em falta) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | 2 ocorrências (GET devolveu 404; substituição NÃO VERIFICADA) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET devolveu 404; substituição NÃO VERIFICADA |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET devolveu 404; substituição NÃO VERIFICADA |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET devolveu 404; substituição NÃO VERIFICADA |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET devolveu 404; substituição NÃO VERIFICADA |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET devolveu 404; substituição NÃO VERIFICADA |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET devolveu 404; substituição NÃO VERIFICADA |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET devolveu 404; substituição NÃO VERIFICADA |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET devolveu 404; substituição NÃO VERIFICADA |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET devolveu 404; substituição NÃO VERIFICADA |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET devolveu 404; substituição NÃO VERIFICADA |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET devolveu 404; substituição NÃO VERIFICADA |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET devolveu 404; substituição NÃO VERIFICADA |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET devolveu 404; substituição NÃO VERIFICADA |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET devolveu 404; substituição NÃO VERIFICADA |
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

As ligações HTML brutas, as âncoras de títulos, os URLs gerados dinamicamente e os URLs incluídos em
exemplos delimitados por blocos de código não foram verificados exaustivamente. Os elementos de prova de acesso restrito mantêm
todos os mapeamentos de URL/de origem. Não foi adivinhado qualquer URL de substituição apenas para silenciar uma
verificação.

O README raiz e o guia de estudo ligam agora a esta auditoria e distinguem as amostras
legadas da disponibilidade atual do SDK. O registo de alterações documenta estas correções.
Os dois READMEs das calculadoras documentam o respetivo protocolo legado, os testes e os requisitos de
stderr. Os outros fragmentos de código e a tabela completa do currículo não foram
reconciliados exaustivamente com todas as dependências alteradas.

O PR #1279 aumenta os requisitos mínimos de Node.js nos READMEs do primeiro servidor, do cliente e do cliente LLM
para Node.js 20, de acordo com o adaptador Hono bloqueado, em vez de prometer compatibilidade com
Node.js 18. Todos os intervalos de versões do Node declarados nos projetos em causa
aceitam 20.0.0; trata-se de uma verificação de metadados, não de execução em Node.js 20.

## Remediação prioritária

| Prioridade | Ação | Módulo responsável/função | Esforço |
|---|---|---|---|
| Crítica | Rever e integrar os três PRs delimitados e, em seguida, consultar novamente os alertas; não presumir o encerramento automático | Responsáveis pelos módulos 02, 03 e 10 | M |
| Crítica | Resolver os grupos de avisos restantes e validar todos os percursos afetados; os bloqueios constam do registo de acesso restrito | Responsáveis pelos módulos 03, 04 e 10 e pela amostra Rust | L |
| Alta | Fazer a triagem privada dos possíveis segredos e dos alertas inacessíveis de deteção de segredos; rodar as credenciais apenas se for identificada uma credencial verdadeira | Responsável pela segurança do repositório, responsáveis pelas credenciais | M |
| Alta | Concluir a revisão de segurança do código-fonte de base, as análises dos ecossistemas nativos e as verificações HTTP e da/base de dados na cloud, bem como instalações limpas apenas com base nos READMEs | Todos os responsáveis pelas amostras | L |
| Alta | Migrar as amostras do SDK legado com testes de regressão ao nível do protocolo; manter os rótulos explícitos de legado até à verificação | Módulos 03, 04, 09 e 10 | L |
| Média | Substituir os testes de substituição que falham e adicionar testes smoke em falta; concluir a evidência de execução por amostra | Módulo 03 e laboratórios restantes | L |
| Média | Reconciliar três alertas desatualizados com os grafos de dependências do ramo predefinido antes de qualquer encerramento justificado | Administrador de segurança do repositório | S |
| Média | Confirmar as definições de segurança e adicionar cobertura para atualizações de versões, sob revisão dos responsáveis pela manutenção | Administradores do repositório | M |
| Baixa | Corrigir as ligações locais confirmadas e verificar substituições para os URLs externos candidatos a erro 404 | Módulos 02 a 12 e navegação raiz | M |
| Baixa | Regenerar as traduções após a integração das alterações aprovadas à fonte em inglês | Responsáveis pela automatização da tradução | S |

## Decisões humanas

- Atribuir responsáveis pelos grupos de alertas não resolvidos e pela execução incompleta das amostras
  ; as funções indicadas neste relatório não correspondem a pessoas específicas.
- Decidir se as lições legadas devem ser mantidas ou se se deve financiar migrações do SDK totalmente validadas.
- Restabelecer o acesso aos artefactos corrigidos indisponíveis ou escolher substituições suportadas
  após uma análise de compatibilidade. Não contornar as verificações de certificados.
- Decidir sobre o encerramento de alertas apenas após analisar as provas de aplicabilidade
  de acesso restrito; não foi encerrado nenhum alerta neste processo.
- Se algum possível segredo for genuíno, rodar a credencial e decidir se é necessário
  reescrever o histórico. Não foi tentada qualquer rotação de credenciais nem qualquer operação destrutiva sobre o histórico.
- Pedir a um administrador que verifique as definições inacessíveis do scanner e decida se
  a desativação dos relatórios privados é intencional ao abrigo da política MSRC.
- Disponibilizar ambientes de teste aprovados para a cloud e a/base de dados, bem como credenciais, através de
  canais seguros para as validações em tempo real restantes.

## Evidências e conclusão

A sessão de auditoria conserva exportações de alertas anteriores e posteriores, com registo temporal, erros da API,/metadados oficiais de versões, inventário e JSON de versões fixadas, registos de comandos npm,
resultados, resultados exatos das verificações de pedidos stdio, resultados das ligações e um relatório Gitleaks
`pip-audit` com dados ocultados,
sem incluir credenciais nem registos de segurança autenticados em bruto no repositório.
O relatório complementar de acesso restrito faz referência a estes artefactos

**Atualizado de acordo com a especificação MCP mais recente: parcialmente. O funcionamento de todas as amostras:
não foi demonstrado. A segurança não foi estabelecida.** A avaliação de base está atualizada e
foram corrigidos defeitos específicos nos materiais didáticos e nas calculadoras, mas oito
servidores observados continuam a usar um protocolo legado e uma parte substancial da cobertura de execução e/segurança
não está verificada. A última consulta em tempo real ainda apresenta **185 alertas Dependabot em aberto:
21 críticos, 45 elevados, 97 médios e 22 baixos**. Três PRs colocam agora localmente 149 instâncias de alertas originais
fora dos intervalos de versões indicados; três outros alertas em tempo real
já estavam resolvidos no ramo main auditado, e 33 continuam afetados ou sem remediação
localmente. O número de alertas de deteção de segredos é desconhecido, não zero.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->