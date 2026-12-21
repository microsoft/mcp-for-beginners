<!-- markdownlint-configure-file { "MD013": { "tables": false } } -->

# Relatório de correções do currículo MCP

## Conclusão e escopo

**Status atualizado em 3 de dezembro de 2026, com base em `main` em
`5fea3b7f8d0919dd089a52c916daa0c89d44602c`.** Os PRs de migração descritos abaixo
(#1277 a #1302) e os PRs da jornada para iniciantes (#1318 a #1332) estão
mesclados em `main`; nenhum outro PR estava aberto quando este status foi verificado. Os
exemplos de primeira parte têm como alvo o MCP `2026-07-28`, com evidências de execução nativa offline para os
escopos abaixo. Isto **não é uma liberação de segurança nem uma certificação de cada
SDK, implantação, integração externa ou trecho de documentação**.

A auditoria original começou em `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b`. A
revisão combinada de validação de origem é
`a76d99d1aab0efa8b4cfeb7089c8808d2970fd81`. As evidências por módulo abaixo foram
registradas com base nessas revisões anteriores à mesclagem e são **históricas**; as evidências
hospedadas atuais estão em [CI, cobertura de atualizações e
reprodução](#ci-update-coverage-and-reproduction). Este relatório substitui as
alegações de status de migração da [auditoria histórica](AUDIT_REPORT.md); ele
não reescreve os resultados originais daquela auditoria.

Os módulos **00 a 12** estão cobertos. Os arquivos gerados `translations/` e
`translated_images/` não foram editados nem contabilizados como programas de primeira parte.
As exportações de segurança autenticadas brutas, o registro completo de alertas, as evidências de segurança da origem
e os logs detalhados de comandos continuam nos artefatos de sessão restritos, não
neste repositório público.

## Referência oficial

As fontes oficiais da especificação de lançamento/foram verificadas em 2 e 3 de dezembro de 2026. O
histórico completo de versões da especificação não continha nenhuma revisão estável mais recente nem
nenhuma RC mais recente. A versão anterior `2026-07-28-RC` não é a revisão final.

| Componente                            | Alvo observado                                          | Evidência oficial                                                                          |
| ------------------------------------ | -------------------------------------------------------- | ------------------------------------------------------------------------------------------ |
| MCP                                  | `2026-07-28`, final                                      | [Especificação][spec], [lançamento][spec-release], [registro de alterações][spec-changelog]                |
| SDK Python                           | `mcp==2.3.0`                                             | [Lançamento][python-release]                                                                  |
| SDK TypeScript                       | cliente modular/servidor/núcleo `2.4.0`; adaptador Node `2.1.2` | [Lançamento][typescript-release]                                                              |
| Pacote TypeScript monolítico legado | `@modelcontextprotocol/sdk` lançamento `1.32.2`             | [Lançamento][legacy-typescript-release]; não é um SDK monolítico `2.4.0`                         |
| SDK# C                               | `ModelContextProtocol` `2.4.0`                           | [Lançamento][csharp-release]                                                                  |
| SDK Java / Spring AI                 | `2.2.0` / `2.1.0`                                        | [Java][java-release], [Spring AI][spring-release]                                          |
| SDK Rust                             | `rmcp` `3.12.1`                                          | [Lançamento][rust-release]                                                                    |
| Go                                   | Não aplicável                                           | Nenhum código-fonte Go rastreado ou `go.mod` dentro do escopo                                                  |
| MCP Inspector                        | Lançamento oficial da origem `2.17.0`                         | [Lançamento][inspector-release]; execução da origem, não uma instalação bem-sucedida de artefato npm |
| Segurança / autorização             | Revisão `2026-07-28`                                    | [Orientações de segurança][security-spec], [autorização][authorization-spec]                    |

As cadeias de ferramentas testadas foram Node `26.14.0`, CPython `3.13.17`, .NET SDK `10.0.404` /
runtime `10.0.15`, Temurin `25.0.5.1+2`, Maven `3.9.16`e Rust `1.100.1`.
Estas são **versões testadas**, não evidências de que todos os runtimes mínimos declarados
funcionem. As ferramentas e os ambientes foram isolados; nenhum runtime global, credencial,
configuração de segurança ou validação de certificado foi alterado.

## Instantâneo histórico de alertas de segurança e aplicabilidade local

> **Instantâneo histórico, não o status atual dos alertas.** Tudo nesta seção
> foi coletado em 3 de dezembro de 2026, aproximadamente das 02:00 às 02:32 UTC, antes de os
> PRs de migração serem mesclados. O estado atual dos alertas não foi consultado novamente para este
> relatório e não é afirmado aqui. As alterações mescladas não comprovam que algum
> alerta do GitHub tenha sido fechado. Um mantenedor autorizado deve inspecionar a guia Security
> e executar novamente as consultas paginadas (consulte [trabalho restante do operador
> trabalho](#documentation-and-remaining-operator-work)).

A coleta final paginada da API em **3 de dezembro de 2026, aproximadamente às 02:00
UTC**, inicialmente retornou os mesmos **185 IDs de registro** da coleta original. Todas as páginas foram coletadas. É importante destacar que o endpoint consultado com
incluiu
`state=open` um registro já marcado como corrigido em 23 de outubro **An**. Uma
consulta repetida independente confirmou essa discrepância. A contagem dos estados reais dos registros
resultou em **184 alertas abertos**, não 185. A exportação histórica foi mantida
sem excluir silenciosamente o registro corrigido. Uma consulta final às **02:32 UTC**
retornou **182 registros abertos mais aquele registro já corrigido**. Leituras individuais diretas da
API confirmaram que os outros dois registros críticos desatualizados na referência foram corrigidos
às 02:28 UTC. Nenhum fechamento é atribuído aos PRs de migração, que ainda não haviam sido
mesclados naquele momento.

| Gravidade  | Abertos anteriormente | Abertos no final | Recém-fora do intervalo original localmente | Corrigidos durante a auditoria, já desatualizados na referência | Ainda dentro do intervalo original localmente |
| --------- | -----------: | ---------: | -----------------------------------: | --------------------------------: | ------------------------------: |
| Crítico  |           21 |         19 |                                   19 |                                 2 |                               0 |
| Alto      |           45 |         45 |                                   45 |                                 0 |                               0 |
| Médio    |           96 |         96 |                                   96 |                                 0 |                               0 |
| Baixo       |           22 |         22 |                                   22 |                                 0 |                               0 |
| **Total** |      **184** |    **182** |                              **182** |                             **2** |                           **0** |

Estes são **contagens de instâncias de alerta**, não de avisos únicos nem de caminhos de exploração comprovados
A reconciliação comparou o intervalo fornecido para cada aviso com os arquivos de bloqueio originais
e de integração confirmados:

- **75** instâncias têm pacotes retidos fora dos respectivos intervalos originais.
- **98** instâncias têm pacotes ausentes das árvores de dependências regeneradas.
- **9** instâncias dizem respeito a manifestos de dependências obsoletos removidos, incluídos no pacote.
- **2 registros inicialmente abertos** já estavam resolvidos na referência e foram
  marcados como corrigidos pelo GitHub durante o instantâneo.
- **1 registro corrigido adicional** também já estava resolvido na referência.

Ausência não é resultado de teste: as evidências dos programas substitutos estão registradas
separadamente. Uma comparação local de intervalos não é uma nova varredura de todos os avisos, uma dispensa de alerta
nem um fechamento no GitHub. As contagens exibidas no banner coincidiram com os respectivos
estados reais de abertura, não com as contagens de linhas retornadas sem filtragem.

| Origem ou configuração                  | Resultado observado ((instantâneo))                   | Ação restante                                                                          |
| ---------------------------------- | -------------------------------------------- | ----------------------------------------------------------------------------------------- |
| Alertas abertos do Dependabot / dispensados        | `182` / `0`; um registro corrigido extra foi retornado | Execute novamente a consulta paginada e inspecione os estados agora que os PRs foram mesclados                  |
| Alertas abertos da análise de código          | `0`                                          | Não deduza a configuração completa do analisador a partir de uma lista vazia                            |
| Avisos do repositório              | `0`                                          | Não prova a ausência de defeitos não divulgados                                               |
| Alertas de varredura de segredos             | **NÃO VERIFICADO**, HTTP `404`                   | O administrador deve distinguir acesso indisponível de varredura desativada                  |
| PRs abertos criados pelo Dependabot       | `0`                                          | Os PRs de correção foram preparados manualmente, não são PRs de bots                                   |
| Configuração padrão do CodeQL | **NÃO VERIFICADO**, HTTP `403`                   | O administrador deve inspecionar as configurações efetivas                                             |
| Atualizações de segurança / configurações de alertas | **NÃO VERIFICADO**, HTTP `404`                   | Nenhuma configuração foi alterada                                                                  |
| Denúncia privada                  | A API retornou `enabled: false`                | Siga [SECURITY.md](SECURITY.md) e a MSRC; não habilite uma alternativa sem aprovação |

O **registro privado de alertas com 185 linhas** mantém todos os 182 registros que estavam abertos no
instantâneo e os três registros corrigidos já desatualizados na referência. Ele inclui o/ID de origem,
GHSA,/CVE, CVSS, pacote,/ecossistema, manifesto e linhas da referência, amostra, intervalo afetado,
primeira versão corrigida, relação de dependência, status de PR de bot, idade em UTC, referência,
versões atuais, estado no GitHub, grupo de correção e disposição. Dados ausentes da API/são explicitamente marcados como
NÃO VERIFICADO **Os três registros desatualizados na referência não são**. creditados a estas alterações e não foram dispensados. Nenhum fechamento ativo é creditado a
este trabalho.
Grupos de correção de dependências

### Todos os oito PRs abaixo foram mesclados em

em 3 de dezembro de 2026. `main` Escopo

| Instâncias originais recém-abordadas                     | PR de segurança | Migração atual     | Módulo 02 |
| ------------------------- | ---------------------------------: | --------------- | ----------------- |
| Módulo 03, incluindo Rust                 |                                 14 | [#1278][pr1278] | [#1284][pr1284]   |
| Módulo 04 |                                156 | [#1279][pr1279] | [#1289][pr1289]   |
| Módulo 10                 |                                  3 | [#1282][pr1282] | [#1301][pr1301]   |
| A migração completa do Módulo 04                 |                                  9 | [#1277][pr1277] | [#1290][pr1290]   |

substitui a atualização mínima da dependência legada (#1301) ; ambos foram mesclados. As contagens de instâncias correspondem à reconciliação dos intervalos originais
registrada no instantâneo acima e não são uma contagem atual de alertas. (#1282)Rastreador de migração e execução nativa
Todos os PRs nesta tabela foram mesclados em

## 3 de dezembro de 2026

. As evidências locais `main` (foram registradas na origem de cada PR antes da mesclagem, não em); a execução hospedada posterior
em `main`é descrita em
CI, cobertura de atualizações e `main` reprodução [APROVADO
significa que a verificação indicada](#ci-update-coverage-and-reproduction). **foi aprovada localmente na origem registrada. Mocks de provedores exercitam a integração** com o SDK sem comprovar acesso ao provedor ativo. Suítes compartilhadas e verificações nativas sobrepostas
do
Inspector não devem ser somadas como contagens independentes de aplicações.
Módulo/Ação e evidências
PR mesclado

| Limite explícito | Host                                                                                                                                                                                                                   | cliente       | modelos de função, descoberta, MRTR, federação e alegações de controle de dados corrigidos; quatro referências locais e lint de Markdown no escopo aprovados                                                                                                             |
| ------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- | ----------------------------------------------------------------------------------------------------------------------------- |
| 00     | Três diagramas revisados na origem, não renderizados/Substituiu APIs inventadas e obsoletas de quatro linguagens; C/compilação Java,                                                                                           | [#1293][pr1293] | Python                                                                                  |
| 01     | carregamento de JS/verificação de sintaxe; 36 intercâmbios limitados por conexão real; verificações finais do esquema JSON#/Exemplos em linha testados separadamente; conformidade upstream completa não certificada/Lições atuais sobre segurança OAuth e exemplo protegido com SDK oficial; instalação npm limpa/compilação, 21 testes, lista separada do Inspector protegida                                                                                | [#1302][pr1302] | duas chamadas                                                    |
| 02     | Navegador/provedor/CIMD/integração em nuvem e atualização final dos avisos continuam sem verificação                                                                                      | [#1284][pr1284] | Todas as 14 raízes npm restauram; 13 compilações mais sintaxe JS, seis suítes focadas e 14 verificações centrais de protocolo; sete compilações .NET/teste compartilhado; seis raízes Java/19 testes; seis grupos nativos Rust; 46 verificações Python/Ocorreu um tempo limite na inicialização de um processo filho Python; a repetição completa sem alterações foi aprovada; modelos ativos                                          |
| 03     | identidade/editor/implantação não verificada                              | [#1289][pr1289] | JS/TS quatro testes reais de protocolo; Python/paginação cinco testes e ambos os clientes documentados; teste HTTP autônomo de .NET e gerenciado pelo Aspire; três testes Java e verificação limpa; oito operações do Inspector/Os dados de conclusão são explicitamente simulados; implantação em nuvem e atualização final da auditoria npm não verificadas |
| 04     | Substituiu canais secundários legados por fluxos atuais explícitos, chamadas de propriedade do provedor e exemplos executáveis; 31 verificações Python, quatro testes Java, verificações offline de notebook e cinco operações do Inspector/Azure ativo/Foundry                                | [#1301][pr1301] | busca                              |
| 05     | intermediários                                      | [#1285][pr1285] | qualidade e varredura NVD não verificadas/Substituiu APIs de contribuição inventadas da biblioteca padrão/por servidor CSV real e limitado; seis testes, cliente documentado e chamada de listagem do Inspector/com filtro aprovada/Sem acesso a URL                                                             |
| 06     | arquivo; publicação e outras plataformas não verificadas/Módulo 04/Ação e evidências                                                                                   | [#1296][pr1296] | PR mesclado/Limite explícito                                                                 |
| 07     | APIs sem suporte substituídas/alegações de conformidade estatística/por três cenários sintéticos fundamentados no código-fonte; nove testes, cliente e lista do Inspector/chamada sem perda decimal                                                                  | [#1298][pr1298] | Validade clínica ou EHR ativo não verificados/financeira/alegação de provedor; suporte a revisões de servidor externo não verificado                          |
| 08     | pseudocódigo incompleto substituído por busca de documentos atual e fluxo de trabalho do cliente; sete novos testes, seis testes mantidos do sidecar SQLite e lista do Inspector/chamada de busca aprovada                                                               | [#1297][pr1297] | O sidecar é um auxiliar comum de Python, não um endpoint MCP                                                                     |
| 09     | Chainlit/Semantic Kernel `mcp<2` bloqueador removido; stdio local atual/padrão HTTP e CLI de plano de estudos limitado; 11 verificações unittest, compilação e comandos documentados aprovados                                                           | [#1286][pr1286] | O endpoint público Learn rejeitou a descoberta moderna; a interoperabilidade legada explícita opcional é independente                        |
| 10     | Laboratórios do SDK atual unificados e árvores obsoletas do Inspector incluídas removidas; 17 testes em ambientes pip com hash bloqueado e uv congelado; listeners reais, Chromium, Git temporário e inicialização do editor capturada; CLI e comprovação da GUI real do Inspector | [#1290][pr1290] | Inferência ao vivo, Toolkit autenticado/interface do Copilot, clone externo e GUI real do editor não verificados                             |
| 11     | Um banco de dados canônico adicionado/aplicativo RAG para as 13 lições; 39 testes aprovados, um caso com banco de dados ativo ignorado; regressão de descoberta real e verificações das ferramentas do Inspector                                                                                 | [#1283][pr1283] | PostgreSQL ativo/RLS, identidade, embeddings, implantação e carga não verificados                                                     |
| 12     | Configuração de ferramentas e compatibilidade corrigidas/limites de segurança; destinos locais e externos aprovados; verificações existentes de calculadora e de protocolos modernos brutos aprovadas                                                                                   | [#1288][pr1288] | Interface atual do aplicativo/OAuth/etapas de nuvem não executadas                                                                                 |

O inventário atual restrito complementa as 77 raízes candidatas originais
com novas suítes compartilhadas e exemplos substitutos. Ele registra
as dependências declaradas separadamente dos ambientes de execução testados e do comportamento
observado no protocolo. Lições documentais, raízes agregadas, notebooks, auxiliares, clientes e
pacotes de inicialização removidos não são apresentados como servidores executados independentemente.
As declarações e os arquivos de lock do SDK atual são mantidos para permitir a reprodução em relação
às evidências nativas registradas, não como garantias permanentes de compatibilidade. A
antiga restrição do padrão do Módulo 09 `mcp<2` foi removida. Nenhuma declaração mantida
impede uma correção dos intervalos de alertas originais; essa conclusão não substitui
novas verificações de avisos bloqueadas. O inventário privado de decisões sobre pins
distingue declarações reais do SDK de resultados de buscas amplas por nomes ou
propriedades de projetos.

## Alterações no protocolo e nas orientações de segurança

| Requisito             | Implementado ou exercitado                                                                                                             | Limitação                                                                                                       |
| ----------------------- | ------------------------------------------------------------------------------------------------------------------------------------ | ----------------------------------------------------------------------------------------------------------- |
| Núcleo sem estado          | Descoberta real; solicitação `_meta`, identidade do servidor, resultados completos; sem handshake legado/cabeçalho de sessão nos caminhos modernos testados        | Não é uma suíte exaustiva de conformidade com o SDK upstream                                                            |
| Transporte               | Clientes nativos stdio e Streamable HTTP/servidores; roteamento HTTP moderno/verificações de resultado                                                  | Proxy de produção, navegador, implantação e políticas de origem exigem validação específica do ambiente              |
| MRTR                    | Resolução real de entrada controlada pelo cliente/integração de provedor, respostas tipadas e estado protegido nos exemplos aplicáveis                 | Integridade não significa consumo de uso único nem idempotência de efeitos; uma repetição exata autorizada pode repetir um efeito |
| Evidências de descoberta      | Clientes Python enviam explicitamente a descoberta, validam `DiscoverResult`, e então a adotam                                                   | O modo forçado `discover()` por si só pode retornar dados sintéticos em cache e não comprova o protocolo                       |
| Comportamento/do cache de resultados   | As verificações brutas abrangem `resultType`, campos de cache, identidade do servidor, listagem determinística e entradas inválidas/ausentes nas suítes nomeadas       | A normalização do Inspector não é evidência de todos os campos brutos                                                 |
| Paginação              | Catálogo imutável de 12 recursos, páginas de quatro itens, validação de cursor, entradas legíveis e erros de cursor/obsoleto ou inválido                  | Não há alegação de semântica de snapshot de produção com vários escritores                                                      |
| Recursos obsoletos     | Amostragem/Raízes/Distinções de registro, substituições atuais, assinaturas opcionais/progresso e identificação da extensão Tasks                | Não há alegação de que toda extensão opcional tenha sido implantada ou exercitada                                            |
| OAuth e autorização | Responsabilidades do servidor de recursos versus do provedor/cliente, público/emissor/verificações de escopo, sem repasse de token, CIMD/PKCE/orientações sobre SSRF | Integração interativa com o emissor e controles de produção para vários locatários não verificados                              |
| Confiança e efeitos colaterais  | Autorização vinculada ao solicitante, entradas limitadas, privilégio mínimo, conteúdo de ferramenta não confiável e orientações de reconciliação                      | Não há alegação genérica de que handles, anotações ou filtros de conteúdo imponham autorização                         |

Uma busca por padrões obsoletos no código-fonte rastreado encontrou **19** correspondências, classificadas em vez de
removidas indiscriminadamente: quatro chamadas válidas de construtor C# stdio, seis asserções de que
cabeçalhos de sessão estão ausentes, uma asserção do método de amostragem MRTR incorporada, uma inicialização de gerador de chave
RSA e sete usos/testes da classe do SDK `ClientSession`
Esses itens não estabelecem o comportamento do protocolo legado. Comparações históricas,
modos explícitos de compatibilidade externa, aliases de CLI e explicações sobre recursos obsoletos
continuam identificados intencionalmente.

Uma análise estática independente e direcionada dos limites de confiança de produção alterados
não encontrou **novas vulnerabilidades de código-fonte de alta confiança no escopo analisado
Essa análise não foi uma avaliação de segurança abrangente da linha de base, em tempo de execução, de dependências, implantação ou formal.**. As evidências restritas mantêm limitações de casos extremos do SDK; nenhuma
constatação sensível foi publicada como aviso público.
Evidências e lacunas dos scanners

## Verificação

| Evidências atuais                           | Ressalva                                                                                                              | Intervalos originais de alertas do GitHub                                                                                                |
| ------------------------------- | ----------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------ |
| Todos os 185 IDs originais reconciliados no snapshot de 3 de dezembro: 182 abertos e três corrigidos antes da linha de base; 182 recém-limpos localmente    | Histórico, não estado atual dos alertas; não representa cobertura de novos avisos nem encerramentos ativos creditados a este trabalho       | Auditorias npm         |
| Várias auditorias com escopo definido aprovadas; várias atualizações finais retornaram HTTP                      | ; falhas de TLS nos endpoints diretos foram preservadas `429`NÃO VERIFICADO            | **nos casos de falha; os grafos anteriores somente de segurança não são resultados de auditoria da migração moderna** NuGet             |
| Doze verificações de projetos não relataram vulnerabilidades conhecidas nas verificações de proprietários compilados                           | Não comprova toda a segurança do aplicativo                                           | Cargo                                                                        |
| Seis auditorias nativas aprovadas após a correção; avisos informativos de manutenção preservados                           | Correspondências de avisos e contagens de instâncias de alertas do GitHub são medidas diferentes                                       | Java dependency-check                                     |
| Banco de dados NVD           | Acesso à API incompleto/NÃO VERIFICADO                                                                                            | **não é uma verificação limpa**, Python                                                                             |
| Evidências anteriores de auditoria nativa mantidas; novos ambientes fixados restauram e passam                          | Consistência de dependências não é verificação de vulnerabilidades; resultados anteriores não certificam todos os ambientes finais `pip check`                                  | Compilação opcional do código-fonte do Inspector |
| Substituições explícitas do Módulo 10: auditorias da raiz, web e inicializador retornaram zero; atualização separada do subprojeto CLI falhou | TLS `429`/Versão do código-fonte, publicação npm, CLI, GUI e auditoria da árvore inteira são alegações distintas | CodeQL                           |
| As verificações de PR do Módulo 03 passaram por cinco análises de linguagem; a                          | execução em [`main` passou pelas seis `5fea3b7`][main-codeql] inclui Actions (As execuções observadas não comprovam a configuração de todo o repositório; as definições de configuração padrão são)   | NÃO VERIFICADAS **Segredos**       |
| A verificação final da árvore de trabalho, com dados redigidos, encontrou um JWT de laboratório expirado e inalterado; nenhuma credencial ativa confirmada; API inacessível                         | Não é uma verificação de validade de credenciais ativas nem do histórico completo; nenhuma rotação ou reescrita do histórico         | As verificações da CLI do Inspector usaram o commit oficial do código-fonte                      |

. A execução da versão
`2069a1a4d8c777360621f4c90c04017012bd5fae`foi `2.17.0` estabelecida a partir desse código-fonte. A correspondência com a publicação npm permaneceu indisponível.
O Módulo 10 documenta substituições opcionais restritas e reproduzíveis para ferramentas e comprovação separada da
GUI; esses resultados não certificam a árvore CLI original usada em outros locais.
CI, cobertura de atualizações e reprodução

## O PR

[adicionou validação nativa filtrada por caminho, descoberta de manifestos, #1281][pr1281] dependências de suítes compartilhadas e cobertura do Dependabot. Ele foi mesclado em
Evidências atuais hospedadas em
`main`.

### No `main`

commit `main` , que inclui todos os PRs `5fea3b7f8d0919dd089a52c916daa0c89d44602c`de migração e da jornada de iniciantes:
A

- execução de validação de exemplo [evento push; definição do][main-ci] (fluxo de trabalho [foi
  aprovada: 29 de 29 tarefas](.github/workflows/samples-ci.yml)) **passaram
  Isso inclui a tarefa de seleção mais**. 28 unidades de execução nativas **6 Cargo, 8 Maven, 3 npm, 2 NuGet e 9 pip**
  (. Nenhuma foi ignorada.)A execução do
- CodeQL [passou por todos os][main-codeql] seis **trabalhos de análise: Rust,** Actions, Python, JavaScript
  TypeScript, Java/Kotlin e C/. O GitHub informou#que o evento era
  ; a configuração efetiva de configuração padrão continua `dynamic`NÃO VERIFICADA
  **consulte** (a tabela de configurações [Uma nova execução local no mesmo commit aprovou](#historical-security-alert-snapshot-and-local-applicability)).
- regressões de infraestrutura **50** o snapshot anterior abaixo registrou 49
  (. O relatório de seleção completo novamente)descobriu
  entradas de diretório de **71** ecossistemas que abrangem/manifestos e arquivos de lock **99** rastreados,
  unidades executáveis e **28** membros abrangidos **43** por uma suíte compartilhada.
  Os PRs posteriores da jornada de iniciantes são, em sua maioria, documentação, mas quatro deles

1329 e
(#1323, #1325, #também alteraram notebooks, código ou testes, e o #1332) PR
1332 alterou o registro de exemplos. Essas alterações são posteriores às evidências do rastreador de módulos #anteriores à mesclagem; a execução hospedada bem-sucedida em
as abrange. `main` Essa execução não comprova o acesso a provedores ativos, o comportamento de ferramentas gráficas ou
de tecnologias assistivas, a privacidade de arquivos de token no Windows nem todos os exemplos
de documentação em linha.
Os Módulos 00, 01 e 12 não têm unidade de execução hospedada; suas evidências são as
verificações locais e em linha anteriores registradas acima, não a matriz hospedada.
Evidências históricas anteriores à mesclagem

### No snapshot integrado anterior do código-fonte

as classificações explícitas dos candidatos originais da auditoria foram mantidas. (`a76d99d1…`):

- **77** As entradas de diretório de
- **71** ecossistemas descobertas abrangem/manifestos rastreados **99** e arquivos de lock.
  As unidades de execução nativas abrangem a si mesmas e os
- **28** membros de suítes compartilhadas; nenhuma dessas 71 entradas foi descartada silenciosamente. **43** regressões de infraestrutura passaram, incluindo cobertura real de YAML do Dependabot,
  cliente independente
- **49** paginação
  roteamento do auxiliar e caminhos da solução/rastreados./O inventário estático regenerado encontrou
  declarações de dependências e
- arquivos Python **72** analisados. A análise sintática não é execução do programa.
  As contagens usam denominadores distintos e explícitos. Uma suíte compartilhada não é repetida **96** para cada projeto de produção. Nem todos os exemplos em linha do Markdown são executados pelo

fluxo de trabalho; as evidências separadas de quatro linguagens do Módulo 01 não devem ser
apresentadas como cobertura da matriz hospedada.
As matrizes exatas de argumentos de instalação
compilação

e teste por unidade são mantidas no/registro de exemplos/e explicadas na
[documentação do executor](../../.github/samples.json) . Comandos ausentes,
[códigos de saída diferentes de zero e descoberta de testes vazia falham, em vez de serem ignorados.](.github/scripts/README.md)O comando acima cria um relatório de seleção local; não faça commit de logs gerados
nem de exportações autenticadas. A compilação da sintaxe Python não é uma compilação de pacote,

```powershell
python -m unittest discover -s .github/scripts -p "test_*.py" -v
python .github/scripts/samples_ci.py --full --report sample-selection.json
python .github/scripts/samples_ci.py --run 03-GettingStarted/tests/python
```

e um seletor bem-sucedido não significa uma matriz de aplicativos bem-sucedida.
A
primeira execução de integração

falhou devido a um caminho incorreto da solução do Módulo 04 [e à ausência dos manifestos dos Módulos 08 e][initial-ci] 10. Estes últimos foram fornecidos por
suas migrações. Uma segunda execução confirmou o defeito no caminho da solução. Ele foi/corrigido no PR
1281, com uma regressão que falha antes da correção. A
segunda execução aprovou as outras 28 tarefas, incluindo as substituições dos Módulos 08 e #10.
A execução combinada corrigida do código-fonte/validou a revisão anterior à mesclagem
SUCESSO, 29 de 29 tarefas aprovadas [Estas incluíram a tarefa de descoberta][final-ci] e infraestrutura, além de todas as
`a76d99d1…`: **28 unidades de execução nativas**. Nenhuma tarefa estava
pendente, cancelada, reprovada ou ignorada quando o resultado final foi lido. Ainda se aplicam os **casos de teste documentados como ignorados, como o caso do banco de dados ativo; tarefas**. bem-sucedidas não comprovam cobertura de integração ativa nem todos os exemplos de documentação em linha.
Histórico de integração
Os PRs dos módulos foram preparados como pilhas nativas e PRs independentes e, em seguida, mesclados
em

### em 3 de dezembro de 2026. A antiga ordem de revisão é mantida como

referência:
Pilha nativa `main` e depois
Pilha nativa

- , e depois **1287**: [#1278][pr1278] A suíte .NET do Módulo 04 usa o auxiliar do Módulo 03. [#1284][pr1284].
- Pilha nativa **1299**: [#1279][pr1279], [#1289][pr1289]e depois [#1301][pr1301];
  Os PRs de módulos restantes eram independentes. As atualizações do documento histórico na raiz
- estão em **1300**: [#1277][pr1277] ; este relatório e a infraestrutura de CI estão em [#1290][pr1290].
- Os limites da pilha base
  e da ordem [#1280][pr1280]e da fila foram verificados antes do registro, e as pós-condições exatas foram verificadas depois. O registro da pilha não
  [#1281][pr1281].

mesclou/PRs por si só, não habilitou a mesclagem automática, não descartou alertas, não refez as ramificações de outros proprietários nem alterou/nada mais./Ordem
da fila **não** realizou a mesclagem dos
PRs, habilitou a mesclagem automática, descartou alertas, refez as ramificações de outros proprietários ou alterou
configurações. As mesclagens subsequentes estão registradas no histórico das PRs.

## Documentação e trabalho operacional restante

As referências locais originalmente confirmadas como ausentes e os destinos desativados foram
corrigidos ou removidos por meio das PRs dos respectivos módulos. Os links substitutos foram
verificados, não presumidos. Os destinos condicionais com restrição de acesso/permanecem
explicitamente não verificados. As evidências de lint com escopo limitado não significam que todo o repositório esteja limpo:
os problemas de formatação mantidos, sobretudo linhas longas nos Módulos 01/02/a 04 e
em alguns materiais avançados, são informados nas PRs individuais. Uma verificação completa
de links Markdown antes da mesclagem resolveu **818 referências locais** em **174
documentos**. Dos **449 destinos externos**, **441** retornaram sucesso; oito continuam
não verificados devido a respostas condicionais/negadas, tempos limite de rede ou duas
páginas de navegação social do GitHub que retornam HTTP 404 para usuários anônimos. Âncoras, HTML bruto,
URLs de execução e comportamento da interface para usuários autenticados não foram certificados. Uma verificação separada, somente local,
dos documentos em inglês nesta atualização (fora de `translations/` e
`translated_images/`) encontrou **1.520 referências a arquivos locais** em **175 documentos**
e nenhum destino realmente ausente; o único item sinalizado é um falso positivo de bloco de código
em `03-GettingStarted/10-advanced/README.md`. Foi usado um método de
contagem diferente dos números históricos acima, portanto os dois conjuntos não são
comparáveis. Além disso, os links externos não foram verificados novamente e continuam **NÃO VERIFICADOS**
no estado mesclado.

Toda fonte Markdown em inglês alterada precisa ser traduzida novamente após a revisão. Cada
PR de módulo e da jornada para iniciantes lista os caminhos exatos das fontes; o
documento final com acesso restrito `retranslation-paths.json` apresenta a união das PRs de migração. Esta
atualização também altera `README.md`, `changelog.md` e `REMEDIATION_REPORT.md`.
Não edite manualmente as traduções geradas. No `main` commit `5fea3b7`, nenhum commit
foi feito `translations/` desde 2 de dezembro de 2026, então as cópias traduzidas estão defasadas em relação
às alterações mescladas em inglês. Somente `samples-ci.yml` é rastreado em
`.github/workflows/`; o fluxo de trabalho de tradução que `AGENTS.md` faz referência a
não está presente neste checkout. Os mantenedores precisam confirmar o processo mantido do
Co-op Translator, em vez de presumir que a regeneração foi executada.

As ações restantes exigem um mantenedor autorizado ou um ambiente aprovado:

1. Agora que as PRs foram mescladas, execute novamente todas as exportações paginadas de alertas e novas
   análises nativas de avisos de segurança e compare-as com o instantâneo histórico acima.
   Não considere os patches mesclados como alertas encerrados. Reconcilie os três
   registros desatualizados em relação à linha de base antes de qualquer encerramento.
2. Confirme a verificação de segredos, a proteção contra envios, as configurações de atualizações de segurança e a
   cobertura efetiva do CodeQL. Siga as diretrizes da MSRC para relatos confidenciais.
3. Conclua as verificações em tempo real de emissor/PKCE/CIMD, banco de dados/RLS, modelo, nuvem/proxy e interface
   e implantação com recursos e credenciais aprovados. Não considere mocks
   ou fixtures de loopback como essas integrações.
4. Inspecione as limitações dos SDKs upstream e as evidências de scanner bloqueadas, e verifique o
   conjunto completo de testes de conformidade antes de declarar conformidade total.
5. Gere novamente as traduções pelo processo mantido e confirme que ele
   foi executado, pois as alterações mescladas em inglês ainda não estão refletidas.

**Em resumo:** as alterações da migração e da jornada para iniciantes foram mescladas em
`main`. No `5fea3b7`, a validação hospedada do Sample (29 de 29 trabalhos) e as
(seis de seis análises) do CodeQL foram concluídas com sucesso, os exemplos didáticos de primeira parte têm substituições
atuais que funcionam offline, e as lacunas restantes estão registradas. O estado atual
da aba Segurança não foi consultado novamente para este relatório: os 182 alertas abertos
no instantâneo histórico são anteriores às mesclagens e não representam uma contagem atual.
A certificação completa de implantação, scanner e protocolo **não está comprovada**.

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
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->