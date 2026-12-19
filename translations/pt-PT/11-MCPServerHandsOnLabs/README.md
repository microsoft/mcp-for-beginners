# Laboratórios de bases de dados e recuperação MCP

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este percurso opcional e avançado dá continuidade ao módulo 10 e aplica conceitos MCP anteriores
a um cenário de retalho. Crie um servidor de análise de retalho só de leitura com PostgreSQL,
segurança ao nível da linha (RLS), e recuperação de produtos com Azure OpenAI no Microsoft
Foundry. Utilize **CPython 3.13.17**, **mcp 2.3.0**, e, opcionalmente,
**MCP Inspector 2.18.0**.
As [dependências fixadas](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) e a
[solução executável](./solution/README.md) fazem parte deste currículo.
A geração aumentada por recuperação (RAG) utiliza dados recuperados para fundamentar a
resposta. Um pedido de múltiplas rondas (MRTR) permite que um servidor peça ao cliente
dados em falta antes de concluir uma operação.

## Escolha o próximo laboratório

Estes 13 laboratórios utilizam uma aplicação partilhada; não são servidores separados. Reserve
45–90 minutos por laboratório, sem contar com a configuração, as transferências e o aprovisionamento na cloud.
Os primeiros laboratórios explicam a conceção; os posteriores assentam na configuração e no trabalho com a base de dados
já realizados. Os exercícios na cloud e no anfitrião são opcionais e requerem serviços adicionais.
Este exemplo didático não é uma certificação de produção.

| Lição | Foco | Fonte ou exercício |
| --- | --- | --- |
| [00 Introdução](./00-Introduction/README.md) | Vantagens do MCP, requisitos do retalho, arquitetura, padrões empresariais, tecnologias | Caso de negócio e limites de confiança |
| [01 Arquitetura](./01-Architecture/README.md) | Camadas, multilocação, agrupamento de ligações, duração dos recursos, erros e compromissos | `server.py`, `retail.py`, `schema.sql` |
| [02 Segurança](./02-Security/README.md) | RLS, identidade do Azure, autorização, auditoria, testes e resposta a ameaças | Verificações do principal, contexto local à transação, conceção atual da autorização HTTP |
| [03 Configuração](./03-Setup/README.md) | Ferramentas, aprovisionamento do Azure, contentores, conectividade, resolução de problemas, fluxo de trabalho | Comece pela configuração offline; serviços opcionais controlados pelo operador |
| [04 Base de dados](./04-Database/README.md) | Esquema de retalho, pgvector, RLS, dados sintéticos, desempenho, cópia de segurança e recuperação | `schema.sql`, `seed.sql`, verificação da base de dados real |
| [05 Servidor](./05-MCP-Server/README.md) | Servidor SDK, agrupamento de ligações, introspeção, execução de consultas, contexto, estado de funcionamento, testes locais | Oficial `MCPServer`, descoberta, composição stdio |
| [06 Ferramentas](./06-Tools/README.md) | Validação, consultas seguras, introspeção, análise, erros, otimização | Cinco ferramentas encaminhadas e seleção de loja MRTR |
| [07 Pesquisa](./07-Semantic-Search/README.md) | Incorporações, pgvector, pesquisa semântica/híbrida, otimização, recomendações | Adaptador do fornecedor, ingestão, classificação e ferramentas de recomendação |
| [08 Testes](./08-Testing/README.md) | Testes unitários/de integração, depuração, carga realista, monitorização, CI | Testes offline/do protocolo SDK e teste RLS em direto opcional |
| [09 VS Code](./09-VS-Code/README.md) | Definições do anfitrião, chat, depuração, pedidos, espaço de trabalho e vários servidores | Configuração stdio atual e argumentos de pedido explícitos |
| [10 Implementação](./10-Deployment/README.md) | Contentor multiestágio, Container Apps, rede, PostgreSQL HA, CI/CD, dimensionamento, monitorização | Contentor stdio e exercício de implementação remota com ativação condicionada; opcional [laboratório com duas réplicas](./10-Deployment/two-replicas/README.md) |
| [11 Monitorização](./11-Monitoring/README.md) | Application Insights, registos, métricas, alertas, dashboards, procedimentos operacionais | Telemetria local e exercícios opcionais de observabilidade na cloud |
| [12 Boas práticas](./12-Best-Practices/README.md) | Desempenho, reforço da segurança, dimensionamento, operações, custos, comunidade | Projeto final mensurável e critérios de aceitação para produção |

## Comece aqui

**Percurso anterior:** [módulo 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Se já tiver experiência equivalente na execução de um servidor e cliente MCP,
avance para esta etapa opcional. É útil ter familiaridade com Python, um terminal, SQL básico
e variáveis de ambiente.
Leia [a introdução](./00-Introduction/README.md), e depois siga os laboratórios
por ordem. Comece pelos [testes offline](./solution/README.md#run-without-external-services)
antes de aprovisionar o que quer que seja. São necessários o Python e as transferências de dependências;
o Azure, PostgreSQL, Docker e VS Code não são necessários para os testes offline.

A aplicação expõe operações de leitura identificadas e parametrizadas, em vez de SQL irrestrito escrito pelo modelo. A lição sobre consultas seguras também aborda introspeção e
análise sem sugerir que um filtro por palavra-chave SQL constitua um limite de segurança.
A seleção da loja é explícita em cada chamada; se não for selecionada nenhuma, é utilizado um pedido de
múltiplas rondas
MRTR (, e não o estado da ligação.)Escolha as verificações adequadas

## Os testes offline exercitam o

SDK oficial efetivo **descoberta, stdio JSON-RPC,**, obrigatório
, rejeição de versões, as cinco ferramentas, MRTR, validação de `resultType`argumentos, registo operacional em stderr e limites injetados do
fornecedor de bases de dados./Não
comprovam **a RLS do PostgreSQL, a qualidade da classificação pgvector, a identidade do Azure,** a disponibilidade da implementação do Foundry, a interoperabilidade com o VS Code, as compilações de contentores,
nem a infraestrutura do Azure.
O teste de base de dados em direto só é executado quando

identifica uma base de dados de laboratório já `TEST_DATABASE_URL` aprovisionada, preenchida com dados e descartável. Sem essa definição, o pytest
ignora o teste em direto; utilize uma base de dados real para verificar a RLS. O comando de teste predefinido
não implementa recursos na cloud, não inicia o Docker nem gera custos de cloud.
Referências oficiais

## Registo de alterações da revisão

- [Python SDK 2.3.0](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Autorização](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Boas práticas de segurança](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Comunidade MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Após o projeto final, avance para o](https://modelcontextprotocol.io/community/communication)

módulo 12 [módulo 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->