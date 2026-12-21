# Evidências de validação

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Data de validação: **2026-12-03 UTC**. Ambiente: Windows x64, isolado
**CPython 3.13.17** ambiente virtual, oficial **mcp 2.3.0**.

## Reproduzir as verificações

A partir de `11-MCPServerHandsOnLabs/solution`, execute:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

O ambiente virtual foi criado com o intérprete selecionado CPython 3.13.17
As dependências foram instaladas com sucesso usando o pip normal e a
verificação de certificados, após falhar o handshake TLS de transferência de pacotes do uv.
Não foram usados pacotes globais nem opções para contornar o TLS.

## Evidências observadas

| Verificação | Resultado e limites |
| --- | --- |
| Restauro das dependências | PASSOU num novo ambiente isolado, usando os requisitos fixados |
| Conjunto de testes pytest predefinido | PASSOU: **39 passaram, 1 ignorado**, com os avisos tratados como erros (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); já não há avisos de descontinuação do SDK |
| Consistência das dependências | PASSOU: `python -m pip check` não comunica requisitos incompatíveis |
| Compilação de Python | PASSOU: o código-fonte de execução e os testes são compilados |
| Lint de Markdown | PASSOU: markdownlint-cli2 0.24.2, 17 ficheiros Markdown, zero problemas; linhas de código longas em tabelas/isentas pela configuração específica do módulo |
| Exemplos de PowerShell | PASSOU: todos os blocos de código PowerShell foram analisados pelo analisador nativo de PowerShell; os comandos externos não foram executados apenas por serem analisáveis |
| Encaminhamento de ferramentas do SDK oficial | PASSOU para as cinco ferramentas, ambos os modos de pesquisa, validação, repositórios recusados, cancelamento e casos de erro de dependência; a descoberta explícita valida/a adoção da resposta do servidor e confirma a versão selecionada |
| JSON-RPC por stdio | PASSOU: descoberta, tipos de resultado obrigatórios, erro de versão não suportada `-32022`, erro de recurso em falta `-32602`, MRTR, registo do operador em stderr e nenhuma notificação de registo de protocolo, mesmo quando `logLevel` é fornecido |
| Limite da base de dados | PASSOU com um conjunto de ligações injetado: contexto de inquilino local à transação, valores SQL parametrizados, reversão/libertação em caso de erros e cancelamento |
| Limite do fornecedor | PASSOU com um cliente HTTP real e transporte injetado: implementação, âmbito, corpo do pedido, validação de vetores e erros com dados sensíveis ocultados |
| Exemplos de documentos | Excerto do código-fonte Python e SQL/verificações de estrutura de sintaxe de configuração executadas no conjunto de testes pytest predefinido; não se trata da execução de serviços externos/ficheiros Markdown, zero problemas; linhas de código longas em tabelas |
| Inspector 2.17.0 | PASSOU: versões modernas `tools/list` e `tools/call` para as cinco ferramentas, com o encaminhador stdio real da aplicação/e dependências externas apenas de teste |

O Inspector foi compilado a partir do código-fonte da versão oficial 2.17.0 em
`2069a1a4d8c777360621f4c90c04017012bd5fae`, usando Node.js **26.14.0**.
Isto constitui **evidência de interoperabilidade de compilação a partir do código-fonte**, e não uma afirmação de que o
artefacto npm publicado foi instalado. A invocação da CLI utilizou o interpretador Python da aplicação e
e
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, e
`--connect-timeout 15000`. Cada ferramenta foi então chamada com `--method tools/call`,
o seu `--tool-name`, e verificações explícitas de `--tool-args-json`.

O SDK assinala como obsoleto o seu auxiliar de notificação de registo (SEP-2577). A
aplicação já não o chama: a ferramenta de relatório regista um número de linhas sanitizado
através do módulo `logging` do Python para stderr. Antes desta alteração, o conjunto de testes
emitia quatro `MCPDeprecationWarning` mensagens da chamada ao auxiliar; com
os avisos tratados como erros, agora passa sem problemas. O teste da ligação stdio confirma
que nenhum `notifications/message` é enviado, mesmo quando um pedido fornece
`io.modelcontextprotocol/logLevel`, que a linha de stderr aparece e que não existe qualquer
alteração persistente do nível de registo.

### Revalidação da alteração ao registo em 2026-12-04

O conjunto de testes foi novamente executado em 2026-12-04 UTC com CPython 3.13.17 e as dependências fixadas
`mcp 2.3.0`. `httpx2` foi resolvido para **2.16.2** em vez da versão fixada
**2.17.0**: o índice de pacotes acessível só disponibilizava até à versão 2.16.2 e o anfitrião do ficheiro PyPI
falhou o handshake TLS a partir dessa máquina. `mcp 2.3.0` só exige
`httpx2>=2.10.0`, mas a versão exata **2.17.0 está NÃO VERIFICADA** aqui. Não foram utilizadas
opções para contornar o TLS nem instalações globais. O Inspector **não foi** novamente executado para
esta alteração ao registo; as evidências do Inspector acima são anteriores à alteração.

## Regressão de descoberta em modo fixo

O SDK 2.3.0 pré-carrega uma descoberta sintética para `Client(mode="2026-07-28")`;
`session.discover()` e pode devolvê-la sem enviar um pedido. O exemplo e os
testes de protocolo agora chamam `send_discover("2026-07-28")`, validam a resposta em bruto
como `DiscoverResult`, adotam-na e verificam `session.protocol_version`.

A nova regressão do ponto de entrada do exemplo falhou com o cliente original:
não detetou qualquer pedido de descoberta. Passa com o cliente corrigido através do
encaminhamento real do SDK. As verificações específicas de protocolo, stdio e documentos devolveram
**24 testes passaram** (na altura, com quatro avisos do auxiliar de registo do SDK, entretanto removidos):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

O conjunto completo de testes foi novamente executado, com o resultado acima. As evidências anteriores do Inspector
mantêm-se independentes; o Inspector não foi novamente executado para esta correção do cliente Python.

## Explicitamente não verificado

- **PostgreSQL ativo/pgvector/RLS:** não existe uma base de dados de teste configurada e preenchida.
  `test_live_database.py` é ignorado explicitamente sem `TEST_DATABASE_URL`.
  Os mocks e o analisador SQL não são considerados prova de RLS.
- **Foundry:** não há ponto final ativo, implementação nem credenciais do Azure; ingestão real,
  autorização do fornecedor, qualidade de similaridade, latência e comportamento das quotas não verificados.
- **VS Code:** não foi testada a interação com a aplicação de ambiente de trabalho nem a interoperabilidade exata com a compilação do anfitrião.
- **Contentores:** não foi executada uma compilação do Docker/nem foi validada a/plataforma da imagem base.
- **Nuvem:** não houve implementação no Azure nem teste do gateway do servidor de autorização HTTP,/nem teste,
  do failover do PostgreSQL HA/receção do Application Insights ou medição dos custos da nuvem.
- **Carga/cópia de segurança:** não foi realizado qualquer teste de desempenho à escala de produção nem qualquer teste ativo de restauro de/cópias de segurança.

Estes são exercícios de aceitação externos com pré-requisitos claros, não razões
para deixar a aplicação MCP executável num protocolo mais antigo. O
[mapa de/origem da lição](../README.md) distingue a implementação do trabalho orientado do
operador.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->