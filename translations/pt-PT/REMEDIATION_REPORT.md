<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Relatório de remediação do currículo MCP

## Conclusão e âmbito

**Estado atualizado em 3 de dezembro de 2026, com base em `main` em
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** Os PR de migração descritos abaixo
(#1277 a #1302) e os PR do percurso para principiantes (#1318 a #1332) foram
integrados em `main`; não havia outros PR abertos quando este estado foi verificado. Os
exemplos de primeira parte têm como alvo MCP `2026-07-28`, com provas de execução nativa offline para os
âmbitos abaixo. Isto **não é uma autorização de segurança nem uma certificação de todos os
SDK, implementação, integração externa ou excerto de documentação**.

A auditoria original começou em `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`. A
revisão combinada da validação de origem é
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. As provas por módulo abaixo foram
registadas com base nessas revisões anteriores à integração e são **históricas**; ; as provas alojadas
atuais encontram-se em [CI, cobertura de atualizações e
reprodução](#ci-update-coverage-and-reproduction). Este relatório substitui as
alegações sobre o estado da migração constantes da [auditoria histórica](AUDIT_REPORT.md); não
reescreve os resultados originais dessa auditoria.

Os módulos **00 a 12** estão abrangidos. Os elementos gerados `translations/` e
`translated_images/` não foram editados nem contabilizados como programas de primeira parte.
As exportações de segurança autenticadas em bruto, o registo completo de alertas, as provas de segurança da origem
e os registos detalhados de comandos continuam nos artefactos de sessão restritos, não neste
repositório público.

## Referência oficial

As versões oficiais/das especificações foram verificadas em 2–3 de dezembro de 2026. O
histórico completo de versões da especificação não continha nenhuma revisão estável mais recente nem
nenhuma RC mais recente. A versão anterior `2026-07-28-RC` não é a revisão final.

| Componente                            | Alvo observado                                          | Provas oficiais                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, final                                      | [Especificação][spec], [versão][spec-release], [registo de alterações][spec-changelog]                |
| SDK Python                           | `mcp==2.3.0`                                             | [Versão][python-release]                                                                  |
| SDK TypeScript                       | cliente modular/servidor/núcleo `2.4.0`; adaptador Node `2.1.2` | [Versão][typescript-release]                                                              |
| Pacote TypeScript monolítico legado | `@modelcontextprotocol/sdk` versão `1.32.2`             | [Versão][legacy-typescript-release]; não é um SDK monolítico `2.4.0`                         |
| SDK# C#                               | `ModelContextProtocol` `2.4.0`                           | [Versão][csharp-release]                                                                  |
| SDK Java / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| SDK Rust                             | `rmcp` `3.12.1`                                          | [Versão][rust-release]                                                                    |
| Go                                   | Não aplicável                                           | Não há código Go acompanhado nem `go.mod` abrangido                                                  |
| MCP Inspector                        | Versão oficial da origem `2.17.0`                         | [Versão][inspector-release]; execução da origem, não uma instalação bem-sucedida do artefacto npm |
| Segurança / autorização             | Revisão `2026-07-28`                                    | [Orientações de segurança][security-spec], [autorização][authorization-spec]                    |

As cadeias de ferramentas testadas foram Node `26.14.0`, CPython `3.13.17`, SDK .NET `10.0.404` /
runtime `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`e Rust `1.100.1`.
Estas são **versões testadas**, e não provas de que todos os runtimes mínimos declarados
funcionam. As ferramentas e os ambientes foram isolados; não foram alterados runtimes globais, credenciais,
definições de segurança nem validação de certificados.

## Instantâneo histórico dos alertas de segurança e aplicabilidade local

> **Instantâneo histórico, não o estado atual dos alertas.** Tudo o que consta nesta secção
> foi recolhido em 3 de dezembro de 2026, aproximadamente entre as 02:00 e as 02:32 UTC, antes de os
> PR de migração serem integrados. O estado atual dos alertas não foi consultado novamente para este
> relatório e não é aqui afirmado. As alterações integradas não demonstram que qualquer
> alerta do GitHub esteja fechado. Um responsável pela manutenção autorizado deve consultar o separador Segurança
> e voltar a executar as consultas paginadas (consulte [trabalho
> pendente para o operador](#documentation-and-remaining-operator-work)).

A recolha final paginada através da API, em **3 de dezembro de 2026, aproximadamente às 02:00
UTC**, devolveu inicialmente os mesmos **185 IDs de registo** que a recolha original. Foram recolhidas todas as páginas. É importante notar que o endpoint consultado com
incluía
`state=open` um registo já marcado como corrigido em 23 de outubro **An**. uma consulta repetida independente confirmou esta discrepância. A contagem dos estados reais dos
registos deu
184 alertas abertos **e não 185. A exportação histórica é mantida**, sem eliminar silenciosamente o registo corrigido. Uma consulta final às
02:32 UTC **devolveu**
182 registos abertos, além do registo já corrigido **As consultas**. individuais diretas à API confirmaram que os outros dois registos críticos desatualizados na referência passaram a corrigidos
às 02:28 UTC. Nenhum encerramento é atribuído aos PR de migração, que ainda não tinham sido
integrados nessa altura.
Gravidade

| Anteriormente abertos  | Abertos no final | Novas ocorrências localmente fora do intervalo original | Corrigidos durante a auditoria, desatualizados na referência | Ainda dentro do intervalo original localmente | Crítico |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Alto  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Médio      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Baixo    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Total       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Estas são** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

contagens de instâncias de alertas **e não de avisos únicos nem de percursos de exploração comprovados**, A reconciliação comparou o intervalo indicado para cada aviso com os ficheiros de bloqueio de integração
originais
e confirmados:

- **75** instâncias mantêm pacotes fora dos respetivos intervalos originais.
- **98** instâncias têm pacotes ausentes das árvores de dependências regeneradas.
- **9** instâncias dizem respeito a manifestos removidos de dependências incluídas obsoletas.
- **registos inicialmente abertos** já estavam limpos na referência e foram
  marcados como corrigidos pelo GitHub durante o instantâneo.
- **registo corrigido adicional** também já estava limpo na referência.

A ausência não é um resultado de teste: as provas dos programas de substituição são registadas
separadamente. Uma comparação local de intervalos não equivale a uma nova análise de todos os avisos, à desativação de um alerta
nem ao encerramento pelo GitHub. As contagens das faixas de notificações concordaram com os respetivos
estados realmente abertos, e não com as contagens de linhas devolvidas sem filtragem.

| Origem ou definição                  | Resultado observado ((instantâneo))                   | Ação pendente                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Alertas Dependabot abertos / dispensados        | `182` / `0`; foi devolvido mais um registo corrigido | Voltar a executar a consulta paginada e verificar os estados agora que os PR foram integrados                  |
| Alertas de análise de código abertos          | `0`                                          | Não deduzir a configuração completa do analisador a partir de uma lista vazia                            |
| Avisos do repositório              | `0`                                          | Não prova a ausência de defeitos não divulgados                                               |
| Alertas de deteção de segredos             | **NÃO VERIFICADO**, HTTP `404`                   | O administrador tem de distinguir entre acesso indisponível e análise desativada                  |
| PR abertos criados pelo Dependabot       | `0`                                          | Os PR de remediação foram preparados manualmente, não são PR de bots                                   |
| Configuração predefinida do CodeQL | **NÃO VERIFICADO**, HTTP `403`                   | O administrador tem de inspecionar as definições efetivas                                             |
| Atualizações de segurança / definições de alertas | **NÃO VERIFICADO**, HTTP `404`                   | Não foram alteradas definições                                                                  |
| Comunicação privada                  | A API devolveu `enabled: false`                | Seguir [SECURITY.md](SECURITY.md) e o MSRC; não ativar uma alternativa sem aprovação |

O **registo privado de alertas com 185 linhas** mantém todos os 182 registos que estavam abertos no momento do
instantâneo e os três registos corrigidos desatualizados na referência. Inclui a origem/ID,
GHSA/CVE, CVSS, pacote/ecossistema, manifesto e linhas de referência, amostra, intervalo
afetado, primeira versão corrigida, relação de dependência, estado do PR de bot, antiguidade em UTC,
versões de referência/e atuais, estado no GitHub, grupo de correção e disposição. Os dados em falta da API são explicitamente
marcados como **NÃO VERIFICADO**. As três entradas corrigidas desatualizadas na referência não são
atribuídas a estas alterações e não foram dispensadas. Não é atribuído a este trabalho qualquer encerramento em tempo real.
Grupos de remediação de dependências

### Todos os oito PR abaixo foram integrados em

a 3 de dezembro de 2026. `main` Âmbito

| Novas instâncias tratadas do âmbito original                     | PR de segurança | Migração atual     | Módulo 02 |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Módulo 03, incluindo Rust                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Módulo 04 |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Módulo 10                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| A migração completa do Módulo 04                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

substitui a atualização mínima de dependências (#1301) legada
; ambos foram integrados. As contagens de instâncias são a reconciliação do intervalo original (#1282)registada no instantâneo acima e não constituem uma contagem atual de alertas.
Registo de migração e execução nativa

## Todos os PR nesta tabela foram integrados em

a 3 de dezembro de 2026 `main` (. As)provas foram registadas na origem de cada PR anterior à integração, não em
; a execução `main`alojada posterior em
é descrita em `main` CI, cobertura de atualizações e [reprodução
PASSA](#ci-update-coverage-and-reproduction). **significa que a verificação local indicada passou na origem registada. Os mocks de fornecedores exercitam a integração do SDK,** sem provar o acesso real ao fornecedor. As suites partilhadas e as verificações sobrepostas do
Inspector
nativo não devem ser somadas como contagens independentes de aplicações.
Módulo/Ação e provas
PR integrado

| Limite explícito | Anfitrião corrigido                                                                                                                                                                                                                   | cliente       | funções do modelo, descoberta, MRTR, federação e alegações de controlo de dados; quatro referências locais e verificação de Markdown com âmbito limitado passaram                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Três diagramas revistos na origem, não renderizados/Substituição de APIs fabricadas e obsoletas para quatro linguagens; compilação C/e Java, Python                                                                                           | [#1293][pr1293] | e carregamento de JS                                                                                  |
| 01     | verificação de sintaxe aprovada; 36 trocas limitadas por ligação real; verificações finais do esquema JSON/Exemplos em linha testados separadamente; conformidade integral com os testes a montante não certificada#/Lições atuais de segurança OAuth/e exemplo protegido com SDK oficial; instalação npm limpa/compilação, 21 testes e lista separada do Inspector protegido                                                                                | [#1302][pr1302] | duas chamadas                                                    |
| 02     | Browser/fornecedor/CIMD/integração na cloud e atualização final dos avisos continuam por verificar                                                                                      | [#1284][pr1284] | As 14 raízes npm são restauradas; 13 compilações, além da sintaxe JS, seis suites direcionadas e 14 verificações centrais do protocolo; sete compilações .NET/teste de fumo partilhado; seis raízes Java/19 testes; seis grupos nativos Rust; 46 verificações Python/Ocorreu um tempo limite ao iniciar um processo filho Python; a repetição completa, sem alterações, passou; modelos em tempo real                                          |
| 03     | identidade/editor/implementação por verificar                              | [#1289][pr1289] | JS/quatro testes de protocolo reais em TS; Python/cinco testes de paginação e ambos os clientes documentados; teste de fumo HTTP autónomo .NET e gerido por Aspire; três testes Java e verificação limpa; oito operações do Inspector/Os dados de conclusão são explicitamente simulados; implementação na cloud e atualização final da auditoria npm por verificar |
| 04     | Substituição de canais secundários legados por fluxos atuais explícitos, chamadas geridas pelo fornecedor e exemplos executáveis; 31 verificações Python, quatro testes Java, verificações offline do notebook e cinco operações do Inspector/Azure em direto/Foundry                                | [#1301][pr1301] | pesquisa                              |
| 05     | intermediários                                      | [#1285][pr1285] | qualidade e análise NVD por verificar/Substituição de APIs de contribuição inventadas da biblioteca padrão/por um servidor CSV real e limitado; seis testes, cliente documentado e chamada de listagem e filtragem do Inspector aprovados/Sem acesso a URL/ou ficheiros; publicação e outras plataformas por verificar                                                             |
| 06     | O módulo 02 corrigiu/as funções do modelo/e as alegações de controlo de dados                                                                                   | [#1296][pr1296] | ;/.                                                                 |
| 07     | APIs não suportadas substituídas/estatísticas/alegações de conformidade por três cenários sintéticos fundamentados no código-fonte; nove testes, cliente e lista do Inspector/chamada com perda decimal aprovada                                                                  | [#1298][pr1298] | Sem validade clínica nem EHR ativo/financeira/alegação do fornecedor; suporte para revisão do servidor externo não verificado                          |
| 08     | Pseudocódigo incompleto substituído pela pesquisa atual de documentos e fluxo de trabalho do cliente; sete testes novos, seis testes mantidos do SQLite sidecar e lista do Inspector/chamada de pesquisa aprovada                                                               | [#1297][pr1297] | O sidecar é um auxiliar Python normal, não um endpoint MCP                                                                     |
| 09     | Chainlit removido/Semantic Kernel `mcp<2` bloqueador; stdio local atual/HTTP predefinido e CLI limitada de planos de estudo; 11 verificações unittest, compilação e comandos documentados aprovados                                                           | [#1286][pr1286] | O endpoint público Learn rejeitou a descoberta moderna; a interoperabilidade legada explícita opcional é separada                        |
| 10     | Laboratórios do SDK atual unificados e árvores obsoletas do Inspector incluídas removidas; 17 testes em ambientes pip com hash bloqueado e uv congelado; listeners reais, Chromium, Git temporário e lançamento do editor capturado; CLI e prova da GUI real do Inspector | [#1290][pr1290] | Inferência em tempo real, Toolkit autenticado/UI do Copilot, clone externo e GUI real do editor não verificados                             |
| 11     | Uma única base de dados canónica adicionada/aplicação RAG para as 13 lições; 39 testes aprovados, uma omissão por falta de base de dados ativa; teste de regressão da descoberta real e verificações das ferramentas do Inspector                                                                                 | [#1283][pr1283] | PostgreSQL ativo/RLS, identidade, embeddings, implementação e carga não verificados                                                     |
| 12     | Configuração das ferramentas e compatibilidade corrigidas/fronteiras de segurança; destinos locais e externos aprovados; verificações existentes da calculadora e das funcionalidades modernas em bruto aprovadas                                                                                   | [#1288][pr1288] | UI da aplicação atual/OAuth/passos na cloud não executados                                                                                 |

O inventário atual restrito complementa as 77 raízes candidatas originais
com novos conjuntos de testes partilhados e exemplos substitutos. Regista
as dependências declaradas separadamente dos ambientes de execução testados e do comportamento
observado na comunicação. Lições documentais, raízes agregadas, notebooks, auxiliares, clientes e
pacotes de lançamento removidos não são apresentados como servidores executados de forma independente.
As declarações e os ficheiros de bloqueio do SDK atual são mantidos para permitir a reprodução face
às provas nativas registadas, não como garantias permanentes de compatibilidade. A
antiga `mcp<2` restrição predefinida do Módulo 09 foi removida. Nenhuma declaração mantida
impede uma correção dos intervalos de alertas originais; essa conclusão não substitui
a falta de novas análises de avisos. O inventário privado de decisões sobre versões fixadas
distingue as declarações reais do SDK dos resultados de pesquisas abrangentes por nomes ou
propriedades de projetos.

## Alterações ao protocolo e às orientações de segurança

| Requisito             | Implementado ou exercitado                                                                                                             | Limite                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Núcleo sem estado          | Descoberta real; pedido `_meta`, identidade do servidor, resultados completos; sem handshake legado/cabeçalho de sessão nos percursos modernos testados        | Não é um conjunto exaustivo de testes de conformidade do SDK a montante                                                            |
| Transporte               | Clientes nativos stdio e Streamable HTTP/servidores; encaminhamento HTTP moderno/verificações dos resultados                                                  | Os proxies de produção, o browser, a implementação e as políticas de origem exigem validação específica do ambiente              |
| MRTR                    | Resolução real de entradas controlada pelo cliente/integração com o fornecedor, respostas tipadas e estado protegido nas amostras aplicáveis                 | A integridade não implica consumo único nem idempotência dos efeitos; a repetição exata autorizada pode repetir um efeito |
| Provas da descoberta      | Os clientes Python enviam explicitamente pedidos de descoberta e validam `DiscoverResult`, antes de a adotarem                                                   | O modo forçado `discover()` por si só pode devolver dados sintéticos em cache e não constitui prova no protocolo                       |
| Comportamento da/cache de resultados   | As verificações em bruto abrangem `resultType`, campos de cache, identidade do servidor, listagem determinística e entradas inválidas/em conjuntos de testes identificados       | A normalização do Inspector não constitui prova para todos os campos em bruto                                                 |
| Paginação              | Catálogo imutável de 12 recursos, páginas de quatro elementos, validação do cursor, entradas legíveis e/erros de cursor inválido e obsoleto                  | Não se afirma que exista semântica de instantâneo de produção para vários escritores                                                      |
| Funcionalidades obsoletas     | Amostragem/Raízes/Distinções de registo, substituições atuais, subscrições opcionais/identificação do progresso e da extensão Tasks                | Não se afirma que todas as extensões opcionais tenham sido implementadas ou exercitadas                                            |
| OAuth e autorização | Responsabilidades do servidor de recursos versus do cliente/fornecedor, audiência/emissor/verificações de âmbito, sem transmissão direta de tokens, CIMD/PKCE/orientações sobre SSRF | A integração interativa com o emissor e os controlos de produção para vários inquilinos não foram verificados                              |
| Confiança e efeitos secundários  | Autorização vinculada ao chamador, entradas limitadas, privilégio mínimo, conteúdo de ferramentas não fiável e orientações de reconciliação                      | Não se afirma genericamente que os identificadores, as anotações ou os filtros de conteúdo imponham a autorização                         |

Uma pesquisa de padrões obsoletos no código-fonte acompanhado produziu **19** correspondências, classificadas em vez de
removidas indiscriminadamente: quatro chamadas válidas ao construtor C# stdio, seis asserções de que os cabeçalhos
de sessão estão ausentes, uma asserção incorporada sobre o método de amostragem MRTR, uma inicialização do
gerador de chaves RSA e sete utilizações/nos testes da classe do SDK. Estas não estabelecem comportamento legado no protocolo. `ClientSession`
As comparações históricas,
os modos explícitos de compatibilidade externa, os aliases da CLI e as explicações
sobre funcionalidades obsoletas continuam intencionalmente identificados como tal.

Uma análise estática independente e direcionada das fronteiras de confiança alteradas
comunicou **que não havia novas vulnerabilidades de código-fonte de elevada confiança no âmbito
analisado**. Não se tratou de uma avaliação abrangente da linha de base, do tempo de execução, das dependências, da implementação ou da segurança formal. As provas restritas mantêm as limitações dos casos extremos do SDK; nenhuma
constatação sensível foi publicada como aviso de segurança público.
Provas e lacunas da análise

## Provas e lacunas da análise

| Verificação                           | Provas atuais                                                                                                              | Qualificação                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Intervalos dos alertas originais do GitHub    | Todos os 185 IDs originais reconciliados no instantâneo de 3 de dezembro: 182 abertos e três corrigidos, já desatualizados na linha de base; 182 limpos localmente       | Histórico, não o estado atual dos alertas; não abrange novos avisos nem se contabiliza como resolução ativa decorrente deste trabalho         |
| Auditorias npm                      | Várias auditorias delimitadas foram aprovadas; várias atualizações finais devolveram HTTP `429`; falhas TLS diretas no endpoint preservadas            | **NÃO VERIFICADO** nos casos de falha; os grafos anteriores, apenas de segurança, não são resultados de auditoria da migração moderna             |
| NuGet                           | Doze análises de projetos não comunicaram vulnerabilidades conhecidas nas verificações dos projetos compilados                                           | Não prova a segurança de todas as aplicações                                                                        |
| Cargo                           | Seis auditorias nativas aprovadas após a correção; avisos informativos de manutenção mantidos                                       | As correspondências de avisos e as contagens de instâncias de alertas do GitHub são medidas diferentes                                     |
| Java dependency-check           | Base de dados NVD/Acesso à API incompleto                                                                                            | **NÃO VERIFICADO**, não é uma análise limpa                                                                             |
| Python                          | Provas de auditorias nativas anteriores mantidas; novos ambientes fixados restaurados e aprovados `pip check`                                  | A consistência das dependências não equivale a uma análise de vulnerabilidades; os resultados anteriores não certificam todos os ambientes finais |
| Compilação opcional do código-fonte do Inspector | Substituições explícitas do Módulo 10: as auditorias da raiz, da web e do iniciador devolveram zero; a atualização independente do subprojeto CLI falhou `429`/TLS | A versão do código-fonte, a publicação npm, a CLI, a GUI e a auditoria da árvore completa são afirmações distintas                           |
| CodeQL                          | As verificações de PR do Módulo 03 aprovaram cinco análises de linguagens; a [`main` execução em `5fea3b7`][main-codeql] aprovou as seis (adiciona ações)   | As execuções observadas não provam a configuração de todo o repositório; as definições de configuração predefinida são **NÃO VERIFICADAS**       |
| Segredos                         | A análise final, com redação, da árvore de trabalho encontrou um JWT de laboratório inalterado e expirado; nenhuma credencial ativa confirmada; API inacessível         | Não se trata de uma verificação de validade de credenciais ativas nem de uma análise completa do histórico; não houve rotação nem reescrita do histórico                      |

As verificações da CLI do Inspector usaram o commit oficial do código-fonte
`2069a1a4d8c777360621f4c90c04017012bd5fae`. A execução da versão `2.17.0` foi
determinada a partir desse código-fonte. Não foi possível confirmar a paridade com a publicação npm.
O Módulo 10 documenta substituições restritas e reproduzíveis para ferramentas opcionais, bem como provas
separadas da GUI; esses resultados não certificam a árvore CLI sem alterações usada noutros locais.

## CI, cobertura de atualizações e reprodução

[O PR #1281][pr1281] adicionou validação nativa filtrada por caminhos, descoberta de manifestos,
dependências entre conjuntos de testes partilhados e cobertura do Dependabot. Foi integrado em
`main`.

### Provas atuais alojadas em `main`

Em `main` commit `5fea3b7f8d0919dd089a52c916daa0c89d44602c`, que inclui todos os PRs
de migração e de iniciação:

- A [execução de validação de amostra][main-ci] (evento push; [fluxo de trabalho
  definição](.github/workflows/samples-ci.yml)) **foi bem-sucedido: 29 de 29 tarefas
  aprovadas**. Estas incluem a tarefa de seleção mais **28 unidades de execução nativas**
  (6 Cargo, 8 Maven, 3 npm, 2 NuGet e 9 pip). Nenhuma foi ignorada.
- A execução do [CodeQL][main-codeql] aprovou os **seis** trabalhos de análise: Rust,
  Actions, Python, JavaScript,/TypeScript, Java,/Kotlin e C#. O GitHub indicou
  o evento como `dynamic`; a configuração efetiva de configuração predefinida continua
  **NÃO VERIFICADA** (consulte [a tabela de definições](#historical-security-alert-snapshot-and-local-applicability)).
- Uma nova execução local no mesmo commit aprovou **50** regressões de infraestrutura
  (o instantâneo anterior registara 49). O relatório de seleção completo
  voltou a detetar **71** entradas de diretório de/ecossistemas, abrangendo **99** ficheiros de manifesto e de bloqueio
  acompanhados, **28** unidades executáveis e **43** membros abrangidos
  por um conjunto de testes partilhado.

Os PRs posteriores de iniciação são, na sua maioria, documentação, mas quatro deles
(#1323, #1325, #1329 e #1332) também alteraram notebooks, código ou testes, e o
PR #1332 alterou o registo de amostras. Essas alterações são posteriores às provas do
rastreador do módulo anteriores à integração; a execução alojada bem-sucedida em `main` abrange-as.
Essa execução não demonstra acesso ativo ao fornecedor, comportamento de ferramentas gráficas ou
de tecnologias de apoio, privacidade dos ficheiros de tokens no Windows, nem todos os
exemplos de documentação incorporados.
Os Módulos 00, 01 e 12 não têm unidades de execução alojadas; as respetivas provas são as
verificações locais e incorporadas anteriores registadas acima, não a matriz alojada.

### Provas históricas anteriores à integração

No instantâneo integrado anterior do código-fonte (`a76d99d1…`):

- **77** as classificações explícitas das candidaturas à auditoria original foram mantidas.
- **71** entradas de diretório de/ecossistemas detetadas abrangem **99** ficheiros de manifesto
  e de bloqueio acompanhados.
- **28** unidades de execução nativas abrangem-se a si próprias e os **43** membros de conjuntos de testes
  partilhados; nenhuma dessas 71 entradas é descartada silenciosamente.
- **49** regressões de infraestrutura aprovadas, incluindo a cobertura real do YAML do Dependabot,
  a paginação de clientes/independentes,/o encaminhamento do auxiliar
  e os caminhos de soluções acompanhados.
- O inventário estático regenerado encontrou **72** declarações de dependências e
  ficheiros Python **96** analisados. A análise sintática não é execução de programas.

As contagens usam denominadores diferentes e explícitos. Um conjunto de testes partilhado não é repetido
para cada projeto de produção. Nem todos os exemplos Markdown incorporados são executados pelo
fluxo de trabalho; as provas separadas de quatro linguagens do Módulo 01 não devem ser
apresentadas como cobertura da matriz alojada.

Os vetores exatos de argumentos de instalação/compilação/e teste por unidade são mantidos no
[registo de amostras](../../.github/samples.json) e explicados na
[documentação do executor](.github/scripts/README.md). Comandos em falta, saídas diferentes de zero
e ausência de testes detetados causam falha, em vez de serem ignorados.

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

O comando acima cria um relatório de seleção local; não submeta registos gerados
nem exportações autenticadas. A compilação sintática de Python não é uma compilação de pacote,
e um seletor bem-sucedido não significa que a matriz da aplicação tenha sido aprovada.

A [primeira execução de integração][initial-ci] falhou devido a um caminho de solução incorreto do Módulo 04
e à ausência dos manifestos anteriores 08 e/10 do Módulo. Estes últimos foram fornecidos
pelas respetivas migrações. Uma segunda execução confirmou o defeito no caminho da solução. Foi
corrigido no PR #1281, com uma regressão que falha antes da correção. A
segunda execução aprovou os outros 28 trabalhos, incluindo as substituições 08 e/10 do Módulo.
A [execução corrigida com o código-fonte combinado][final-ci] validou a revisão anterior à integração
`a76d99d1…`: **SUCESSO, 29 de 29 trabalhos aprovados**. Estes incluíram a tarefa de descoberta
e de infraestrutura, mais todas as **28 unidades de execução nativas**. Nenhuma tarefa ficou
pendente, cancelada, reprovada ou ignorada quando o resultado final foi consultado. As omissões
documentadas de casos de teste, como o caso da base de dados ativa, continuam a aplicar-se; tarefas
bem-sucedidas não demonstram cobertura de integrações ativas nem de todos os exemplos de documentação incorporados.

### Histórico de integração

Os PRs dos módulos foram preparados como sequências nativas e PRs independentes e, em seguida, integrados
em `main` 3 de dezembro de 2026. A antiga ordem de revisão é mantida para
referência:

- Sequência nativa **1287**: [#1278][pr1278] e depois [#1284][pr1284].
- Sequência nativa **1299**: [#1279][pr1279], [#1289][pr1289], e depois [#1301][pr1301];
  O conjunto .NET do Módulo 04 utiliza o auxiliar do Módulo 03.
- Sequência nativa **1300**: [#1277][pr1277] e depois [#1290][pr1290].
- Os restantes PRs dos módulos eram independentes. As atualizações do documento histórico da raiz
  estão em [#1280][pr1280]; este relatório e a infraestrutura de CI estão em
  [#1281][pr1281].

Base da sequência/ordem/fila de commits/as salvaguardas foram verificadas antes do registo e as pós-condições exatas foram
verificadas posteriormente. O registo da sequência **não** integrou, por si só, os
PRs, ativou a integração automática, dispensou alertas, rebaseou ramos de outros responsáveis nem alterou
definições. As fusões subsequentes estão registadas no histórico dos PR.

## Documentação e trabalho operacional restante

As referências locais originalmente confirmadas como inexistentes e os destinos desativados foram
corrigidos ou removidos através dos PR dos respetivos módulos. As ligações de substituição foram
verificadas, não presumidas. Os destinos condicionais com acesso restrito/continuam
explicitamente por verificar. Os resultados da análise limitada não significam que todo o repositório esteja limpo: os problemas de formatação mantidos, nomeadamente as linhas longas nos Módulos 01
não permitem afirmar que está limpo: mantêm-se problemas de formatação, nomeadamente linhas longas nos Módulos 01/02/04 e
algum material avançado, divulgados nos PR individuais. Uma verificação completa das ligações Markdown antes da fusão resolveu
818 referências locais **em** documentos **174
Dos**. 449 destinos externos **foram bem-sucedidos; oito continuam**, **441** por verificar devido a respostas condicionais
de acesso negado, tempos limite de rede ou duas/páginas de navegação social do GitHub que devolveram HTTP 404 a utilizadores anónimos. As âncoras, o HTML bruto,
os URLs de tempo de execução e o comportamento da interface com sessão iniciada não foram certificados. Uma verificação local independente
dos documentos em inglês nesta atualização
fora de (e `translations/` detetou
`translated_images/`) 1 520 referências locais a ficheiros **em** 175 documentos **e nenhum destino realmente inexistente; o único item assinalado é um falso positivo de bloco de código**
em
. Foi utilizado um método de `03-GettingStarted/10-advanced/README.md`contagem diferente dos valores históricos acima, pelo que os dois conjuntos não são
comparáveis; também não foram verificadas novamente as ligações externas, que continuam
POR VERIFICAR **no estado após a fusão.**
Cada fonte Markdown em inglês alterada tem de ser novamente traduzida após revisão. Cada

PR de módulo e de percurso para principiantes indica os caminhos exatos das fontes; o PR restrito
final
fornece a união para os PR de migração. Esta `retranslation-paths.json` atualização também altera
e `README.md`, `changelog.md` Não edite manualmente as traduções geradas. Em `REMEDIATION_REPORT.md`.
commit `main` , nenhum commit `5fea3b7`alterou
desde 2 de dezembro de 2026, pelo que as cópias traduzidas estão desatualizadas em relação `translations/` às alterações em inglês já fundidas. Apenas
está sob controlo de versões em `samples-ci.yml` ; o fluxo de trabalho de tradução que
`.github/workflows/`faz referência a `AGENTS.md` não está presente nesta cópia de trabalho. Os responsáveis pela manutenção têm de confirmar o processo mantido do
Co-op Translator
em vez de presumirem que a regeneração foi executada.

As ações restantes requerem um responsável pela manutenção autorizado ou um ambiente aprovado:

1. Agora que os PR foram fundidos, volte a executar todas as exportações paginadas de alertas e novas
   análises de avisos nativas, e compare os resultados com o instantâneo histórico acima.
   Não considere os alertas resolvidos só porque os patches foram fundidos. Reconcilie os três
   registos desatualizados da linha de base antes de os descartar.
2. Confirme a análise de segredos, a proteção contra submissões, as definições de atualizações de segurança e
   a cobertura efetiva do CodeQL. Siga as orientações da MSRC para comunicar informações sensíveis.
3. Conclua as verificações em produção do emissor/PKCE/CIMD, base de dados/RLS, modelo, proxy/na nuvem, interface e
   implementação, utilizando recursos e credenciais aprovados. Não considere mocks
   ou ambientes de teste em loopback como equivalentes a essas integrações.
4. Analise as limitações dos SDK a montante e as evidências bloqueadas do scanner, e verifique o
   conjunto completo de testes de conformidade antes de afirmar conformidade total.
5. Volte a gerar as traduções através do processo mantido e confirme que este
   foi executado, uma vez que as alterações em inglês já fundidas ainda não estão refletidas.

**Em suma:** as alterações da migração e do percurso para principiantes foram fundidas em
`main`. Em `5fea3b7`, a validação alojada do Sample (29 de 29 tarefas) e as
(seis de seis análises) do CodeQL foram bem-sucedidas, os exemplos pedagógicos de primeira parte têm substitutos atuais
que funcionam offline e as lacunas restantes estão documentadas. O estado atual
do separador Segurança não foi consultado novamente para este relatório: os 182 alertas abertos
no instantâneo histórico são anteriores às fusões e não constituem uma contagem atual.
A certificação completa da implementação, do scanner e dos protocolos **não está comprovada**.

[spec]: https://modelcontextprotocol.io/specification/2026-07-28
[spec-release]:
  https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28
[spec-changelog]:
  https://modelcontextprotocol.io/specification/2026-07-28/changelog
[python-release]:
  https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0
[typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0
[legacy-typescript-release]:
  https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2
[csharp-release]:
  https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0
[java-release]:
  https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0
[spring-release]:
  https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0
[rust-release]:
  https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1
[inspector-release]:
  https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0
[security-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices
[authorization-spec]:
  https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization
[initial-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47016674150
[final-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47019905957
[main-ci]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840
[main-codeql]:
  https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357
[pr1277]: https://github.com/microsoft/mcp-for-beginners/pull/1277
[pr1278]: https://github.com/microsoft/mcp-for-beginners/pull/1278
[pr1279]: https://github.com/microsoft/mcp-for-beginners/pull/1279
[pr1280]: https://github.com/microsoft/mcp-for-beginners/pull/1280
[pr1281]: https://github.com/microsoft/mcp-for-beginners/pull/1281
[pr1282]: https://github.com/microsoft/mcp-for-beginners/pull/1282
[pr1283]: https://github.com/microsoft/mcp-for-beginners/pull/1283
[pr1284]: https://github.com/microsoft/mcp-for-beginners/pull/1284
[pr1285]: https://github.com/microsoft/mcp-for-beginners/pull/1285
[pr1286]: https://github.com/microsoft/mcp-for-beginners/pull/1286
[pr1288]: https://github.com/microsoft/mcp-for-beginners/pull/1288
[pr1289]: https://github.com/microsoft/mcp-for-beginners/pull/1289
[pr1290]: https://github.com/microsoft/mcp-for-beginners/pull/1290
[pr1293]: https://github.com/microsoft/mcp-for-beginners/pull/1293
[pr1296]: https://github.com/microsoft/mcp-for-beginners/pull/1296
[pr1297]: https://github.com/microsoft/mcp-for-beginners/pull/1297
[pr1298]: https://github.com/microsoft/mcp-for-beginners/pull/1298
[pr1301]: https://github.com/microsoft/mcp-for-beginners/pull/1301
[pr1302]: https://github.com/microsoft/mcp-for-beginners/pull/1302

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->