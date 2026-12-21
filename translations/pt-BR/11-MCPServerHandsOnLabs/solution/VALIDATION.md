# Evidências de validação

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Data da validação: **2026-12-03 UTC**. Ambiente: Windows x64, isolado
**CPython 3.13.17** ambiente virtual, oficial **mcp 2.3.0**.

## Reproduzir as verificações

A partir de `11-MCPServerHandsOnLabs/solution`, use:

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements-test.txt
.\.venv\Scripts\python.exe -m pytest -q
.\.venv\Scripts\python.exe -m compileall -q server.py retail.py client.py ingest.py tests
```

O ambiente virtual foi criado usando o interpretador selecionado do CPython 3.13.17
As dependências foram instaladas com sucesso usando pip comum e
verificação de certificado, após falha no handshake TLS de download de pacotes do uv.
Não foram usados pacotes globais nem sinalizadores para ignorar TLS.

## Evidências observadas

| Verificação | Resultado e limite |
| --- | --- |
| Restauração de dependências | APROVADO em um novo ambiente isolado usando os requisitos fixados |
| Suíte pytest padrão | APROVADO: **39 aprovados, 1 ignorado**, com avisos tratados como erros (`-W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning`); não restam avisos de descontinuação do SDK |
| Consistência das dependências | APROVADO: `python -m pip check` não relata requisitos incompatíveis |
| Compilação do Python | APROVADO: o código-fonte de execução e os testes compilam |
| Lint do Markdown | APROVADO: markdownlint-cli2 0.24.2, 17 arquivos Markdown, nenhum problema; linhas longas de tabelas/de código isentas pela configuração específica do módulo |
| Exemplos de PowerShell | APROVADO: todos os blocos de código PowerShell foram analisados pelo analisador nativo do PowerShell; comandos externos não foram executados apenas por terem sido analisados |
| Roteamento de ferramentas do SDK oficial | APROVADO para as cinco ferramentas, os dois modos de pesquisa, a validação, os armazenamentos negados, o cancelamento e os casos de erro de dependência; a descoberta explícita na rede valida que/adota a resposta do servidor e confirma a versão selecionada |
| JSON-RPC por stdio | APROVADO: descoberta, tipos de resultado obrigatórios, erro de versão não compatível `-32022`, erro de recurso ausente `-32602`, MRTR, registro do operador em stderr e nenhuma notificação de registro de protocolo, mesmo quando `logLevel` é fornecido |
| Limite do banco de dados | APROVADO com pool injetado: contexto de locatário local à transação, valores SQL vinculados, rollback/liberação em erros e cancelamento |
| Limite do provedor | APROVADO com cliente HTTP real e transporte injetado: implantação, escopo, corpo da solicitação, validação de vetores e falhas com dados confidenciais ocultos |
| Exemplos de documentos | Trechos de código-fonte Python e SQL/verificações de estrutura sintática/executadas na suíte pytest padrão; não se trata de execução em serviços externos |
| Inspector 2.17.0 | APROVADO: versões modernas `tools/list` e `tools/call` para as cinco ferramentas no roteador real do aplicativo stdio, com dependências externas somente de teste/Inspector foi compilado a partir do código-fonte oficial da versão 2.17.0 em |

usando Node.js
`2069a1a4d8c777360621f4c90c04017012bd5fae`, usando Node.js **26.14.0**.
Isto é **evidência de interoperabilidade de uma compilação a partir do código-fonte**, não uma afirmação de que o
artefato npm publicado foi instalado. A invocação da CLI usou o interpretador Python do aplicativo e
e
`tests/stdio_server.py`, `--method tools/list`, `--protocol-era modern`, e
`--connect-timeout 15000`. Em seguida, cada ferramenta foi chamada com `--method tools/call`,
seu `--tool-name`, e explícito `--tool-args-json`.

O SDK marca como obsoleto seu auxiliar de notificação de registro (SEP-2577). O
aplicativo não o chama mais: a ferramenta de relatório registra uma contagem de linhas sanitizada
por meio do módulo `logging` do Python em stderr. Antes dessa alteração, a suíte
emitia quatro `MCPDeprecationWarning` mensagens da chamada do auxiliar; com
avisos tratados como erros, agora passa sem problemas. O teste de rede stdio confirma
que nenhum `notifications/message` é enviado, mesmo quando uma solicitação fornece
`io.modelcontextprotocol/logLevel`, que a linha de stderr aparece e que não há
mutação persistente do nível de registro.

### Revalidação da alteração de registro em 2026-12-04

A suíte foi executada novamente em 2026-12-04 UTC com CPython 3.13.17 e o pacote fixado
`mcp 2.3.0`. `httpx2` resolveu para **2.16.2** em vez do pacote fixado
**2.17.0**: o índice de pacotes acessível parou na versão 2.16.2 e o host do arquivo PyPI
falhou no handshake TLS nessa máquina. `mcp 2.3.0` requer apenas
`httpx2>=2.10.0`, mas a versão exata fixada **2.17.0 NÃO FOI VERIFICADA** aqui. Nenhum
sinalizador para ignorar TLS ou instalação global foi usado. O Inspector **não foi** executado novamente para
esta alteração de registro; as evidências do Inspector acima são anteriores a ela.

## Regressão da descoberta em modo fixo

O SDK 2.3.0 pré-carrega uma descoberta sintética para `Client(mode="2026-07-28")`;
`session.discover()` pode retorná-la sem enviar uma solicitação. O exemplo e os
testes de protocolo agora chamam `send_discover("2026-07-28")`, validam a resposta bruta
como `DiscoverResult`, adotam-na e verificam `session.protocol_version`.

A nova regressão do ponto de entrada do exemplo falhou com o cliente original:
não observou nenhuma solicitação de descoberta. Passa com o cliente corrigido por meio do
roteamento real do SDK. As verificações específicas de protocolo, stdio e documentação retornaram
**24 aprovados** (naquela ocasião, com quatro avisos do auxiliar de registro do SDK, já removidos):

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py tests\test_documents.py
```

A suíte completa foi executada novamente com o resultado acima. As evidências anteriores do Inspector
continuam independentes; o Inspector não foi executado novamente para essa correção do cliente Python.

## Explicitamente não verificado

- **PostgreSQL ativo/pgvector/RLS:** nenhum banco de dados de teste configurado e preparado.
  `test_live_database.py` é ignorado explicitamente sem `TEST_DATABASE_URL`.
  Mocks e o analisador SQL não são considerados prova de RLS.
- **Foundry:** nenhum endpoint ativo, implantação ou credencial do Azure; ingestão real,
  autorização do provedor, qualidade de similaridade, latência e comportamento das cotas não verificados.
- **VS Code:** nenhuma interação com o aplicativo desktop nem teste de interoperabilidade com a compilação exata do host.
- **Contêineres:** nenhuma compilação do Docker/executada nem validação da plataforma/da imagem base.
- **Nuvem:** nenhuma implantação no Azure nem teste do gateway do/servidor de autorização HTTP,
  failover de PostgreSQL HA/, recebimento pelo Application Insights ou medição dos custos de nuvem.
- **Carga/backup:** nenhum benchmark em escala de produção nem teste de/restauração de backup ativo.

São exercícios de aceitação externa com pré-requisitos claros, não motivos
para deixar o aplicativo MCP executável em um protocolo mais antigo. O
[mapa de origem da/lição](../README.md) distingue a implementação do trabalho guiado do
operador.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->