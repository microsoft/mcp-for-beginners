# Laboratórios de banco de dados e recuperação do MCP

Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este percurso avançado opcional vem após o módulo 10 e aplica conceitos anteriores do MCP
a um cenário de varejo. Crie um servidor de análise de varejo somente leitura com PostgreSQL,
segurança em nível de linha (RLS), e recuperação de produtos usando o Azure OpenAI no Microsoft
Foundry. Use **CPython 3.13.17**, **mcp 2.3.0**, e, opcionalmente,
**MCP Inspector 2.18.0**.
As [dependências fixadas](../../../11-MCPServerHandsOnLabs/solution/requirements.txt) e a
[solução executável](./solution/README.md) fazem parte deste currículo.
A geração aumentada por recuperação (RAG) usa dados recuperados para fundamentar as respostas de um modelo
Uma solicitação com várias idas e voltas (MRTR) permite que um servidor solicite ao cliente
dados ausentes antes de concluir uma operação.

## Escolha seu próximo laboratório

Estes 13 laboratórios usam um único aplicativo compartilhado; não são servidores separados. Reserve
de 45 a 90 minutos por laboratório, sem contar configuração, downloads e provisionamento na nuvem.
Os primeiros laboratórios explicam o design; os seguintes se baseiam na configuração e no trabalho
com o banco de dados. Os exercícios de nuvem e de host são opcionais e exigem serviços adicionais.
Este exemplo didático não é uma certificação de produção.

| Lição | Foco | Fonte ou exercício |
| --- | --- | --- |
| [00 Introdução](./00-Introduction/README.md) | Benefícios do MCP, requisitos de varejo, arquitetura, padrões corporativos, tecnologias | Caso de negócios e limites de confiança |
| [01 Arquitetura](./01-Architecture/README.md) | Camadas, multitenancy, pooling, ciclo de vida dos recursos, erros e compensações | `server.py`, `retail.py`, `schema.sql` |
| [02 Segurança](./02-Security/README.md) | RLS, identidade do Azure, autorização, auditoria, testes e resposta a ameaças | Verificações de principal, contexto local à transação, design atual de autorização HTTP |
| [03 Configuração](./03-Setup/README.md) | Ferramentas, provisionamento do Azure, contêineres, conectividade, solução de problemas, fluxo de trabalho | Primeiro, configuração offline; serviços opcionais controlados pelo operador |
| [04 Banco de dados](./04-Database/README.md) | Esquema de varejo, pgvector, RLS, dados sintéticos, desempenho, backup e recuperação | `schema.sql`, `seed.sql`, verificação de banco de dados real |
| [05 Servidor](./05-MCP-Server/README.md) | Servidor SDK, pooling, introspecção, execução de consultas, contexto, integridade, testes locais | Oficial `MCPServer`, descoberta, composição de stdio |
| [06 Ferramentas](./06-Tools/README.md) | Validação, consultas seguras, introspecção, análise, erros, otimização | Cinco ferramentas roteadas e seleção de loja por MRTR |
| [07 Pesquisa](./07-Semantic-Search/README.md) | Incorporações, pgvector, pesquisa semântica/híbrida, otimização, recomendações | Adaptador de provedor, ingestão, classificação e ferramentas de recomendação |
| [08 Testes](./08-Testing/README.md) | Testes unitários/testes de integração, depuração, carga realista, monitoramento, CI | Testes offline do SDK/de protocolo, além de teste RLS ativo opcional |
| [09 VS Code](./09-VS-Code/README.md) | Configurações do host, chat, depuração, prompts, espaço de trabalho e vários servidores | Configuração stdio atual e argumentos explícitos da solicitação |
| [10 Implantação](./10-Deployment/README.md) | Contêiner de vários estágios, Container Apps, rede, alta disponibilidade do PostgreSQL, CI/CD, escalabilidade, monitoramento | Contêiner stdio e exercício de implantação remota com acesso controlado; eletivo [laboratório com duas réplicas](./10-Deployment/two-replicas/README.md) |
| [11 Monitoramento](./11-Monitoring/README.md) | Application Insights, logs, métricas, alertas, painéis, procedimentos operacionais | Telemetria local e exercícios opcionais de observabilidade na nuvem |
| [12 Boas práticas](./12-Best-Practices/README.md) | Desempenho, fortalecimento da segurança, escalabilidade, operações, custo, comunidade | Projeto final mensurável e critérios de aceitação para produção |

## Comece aqui

**Jornada anterior:** [módulo 10](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).
Se você já tem experiência equivalente executando um servidor e um cliente MCP,
continue com esta etapa opcional. É útil ter familiaridade com Python, um terminal, SQL
básico e variáveis de ambiente.
Leia [a introdução](./00-Introduction/README.md), depois siga os laboratórios
na ordem. Comece pelos [testes offline](./solution/README.md#run-without-external-services)
antes de provisionar qualquer recurso. Python e o download de dependências são necessários;
Azure, PostgreSQL, Docker e VS Code não são necessários para os testes offline.

O aplicativo expõe operações de leitura nomeadas e parametrizadas, em vez de permitir SQL irrestrito
escrito pelo modelo. A lição sobre consultas seguras ainda aborda introspecção e
análise sem sugerir que um filtro de palavras-chave SQL seja um limite de segurança.
A seleção da loja é explícita em cada chamada; se nenhuma for selecionada, será usada uma solicitação com
várias idas e voltas (MRTR), não o estado da conexão.

## Escolha as verificações adequadas

Os testes offline exercitam o **SDK oficial real**, descoberta, stdio de JSON-RPC,
obrigatórios `resultType`, rejeição de versões, as cinco ferramentas, MRTR, validação de
argumentos, registro de operações em stderr e limites injetados do/provedor de banco de dados.
Eles **não** comprovam a RLS do PostgreSQL, a qualidade da classificação do pgvector, a identidade do Azure,
a disponibilidade da implantação do Foundry, a interoperabilidade com o VS Code, a criação de contêineres,
nem a infraestrutura do Azure.

O teste de banco de dados ativo é executado somente quando `TEST_DATABASE_URL` indica um banco de dados de laboratório já
provisionado, preenchido com dados e descartável. Sem essa configuração, o pytest ignora
o teste ativo; use um banco de dados real para verificar a RLS. O comando de teste padrão
não implanta recursos na nuvem, não inicia o Docker nem gera cobranças de nuvem.

## Referências oficiais

- [Registro de alterações da revisão](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [SDK do Python 2.3.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)
- [Autorização](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Práticas recomendadas de segurança](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Comunidade MCP](https://modelcontextprotocol.io/community/communication)

Após o projeto final, continue para o [módulo 12](../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->