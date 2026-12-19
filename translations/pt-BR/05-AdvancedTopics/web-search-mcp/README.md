# Criar um servidor MCP de pesquisa na web

Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17** e `mcp` **2.3.0**. Confira as versões de `httpx`, `pydantic`,
e `python-dotenv` no arquivo do módulo [requirements fixados](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avançado · Estimativa de 60–120 minutos**, sem contar configuração, downloads
e provisionamento na nuvem. Conclua [o Módulo 09](../../09-CaseStudy/README.md).
O exercício prático também requer uma conta e uma chave da SerpAPI; use os testes simulados
abaixo se você não tiver uma.
Um tipo MIME identifica o formato do conteúdo quando uma ferramenta futura buscar uma página.

## Objetivos de aprendizagem

- Integre uma API externa sem expor suas credenciais ao modelo.
- Disponibilize ferramentas para pesquisa na web, notícias, produtos e evidências de respostas.
- Retorne resultados estruturados com URLs de origem e carimbos de data e hora disponíveis.
- Apresente falhas do provedor como erros de ferramenta, incluindo limites de taxa.
- Execute clientes automatizados e interativos com o SDK oficial.

## Arquitetura

O [cliente](../../../../05-AdvancedTopics/web-search-mcp/client.py) inicia o [servidor](../../../../05-AdvancedTopics/web-search-mcp/server.py) via stdio.
`Client(..., mode="2026-07-28")` usa descoberta moderna e metadados por solicitação,
em vez de um handshake de inicialização. `SearchProvider` mantém uma conexão HTTP agrupada
e lê dados da SerpAPI de um endpoint HTTPS fixo.

| Ferramenta | Entrada | Evidências |
| --- | --- | --- |
| `general_search` | `query`, opcional `num_results` | Resultados orgânicos |
| `news_search` | `query`, opcional `num_results` | Notícias e datas |
| `product_search` | `query`, opcional `num_results` | Preços e avaliações |
| `qna` | `question` | Evidências de respostas ou trechos orgânicos |

As ferramentas aceitam consultas de até 500 caracteres e de 1 a 10 resultados. Consultas vazias ou compostas apenas por espaços em branco
geram erro. Uma pesquisa bem-sucedida sem resultados é diferente de um erro do provedor.
Os resultados não são provas: corrobore as afirmações e preserve as citações ao passá-los
para um modelo.

## Configuração e execução

Em `05-AdvancedTopics`, crie um ambiente virtual e instale as dependências:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Obtenha uma chave da SerpAPI na sua própria conta. Crie um arquivo não rastreado
`05-AdvancedTopics/web-search-mcp/.env` com esta entrada, substituindo o
espaço reservado pela sua chave:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

O servidor carrega este arquivo ao iniciar. Não o versione nem coloque a chave
em um notebook ou passe-a como argumento de uma ferramenta. As solicitações reais podem consumir sua
cota do provedor ou gerar cobranças.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

O cliente inicia seu próprio subprocesso; não inicie um segundo servidor em outro terminal.
Para configurar outro host MCP, use o executável Python do seu ambiente e
o caminho absoluto para `server.py` como comando stdio. A ausência de credenciais
interrompe a inicialização com uma mensagem explícita. O servidor não exige uma chave apenas para importar
sua fábrica nos testes.

O cliente automatizado exibe o protocolo selecionado, os nomes das ferramentas e um
resultado estruturado para cada pesquisa. No modo interativo, digite o nome de uma ferramenta listada
e, em seguida, uma consulta; envie um nome de ferramenta em branco para sair. Se a inicialização indicar que falta uma
chave, coloque `SERPAPI_KEY` em um arquivo não rastreado
`05-AdvancedTopics/web-search-mcp/.env` antes de iniciar o cliente;
o cliente atual não encaminha essa variável do terminal.
Os resultados do provedor variam, e uma falha do provedor é informada em vez de
ser substituída por resultados de exemplo.

## Recursos do protocolo atual

Além das quatro ferramentas, o servidor publica o `search://readme` recurso
e o `research_plan` prompt. O SDK fornece esquemas, `resultType`e
dicas de cache. Os URIs dos recursos descrevem conteúdo; eles não autorizam o acesso.
As respostas da lista de/descoberta permanecem estáveis para um determinado processo.

O servidor não usa Roots, Sampling ou Logging obsoletos. Os logs padrão do
Python vão para stderr, deixando stdout livre para os quadros MCP. Ele não envia
`logging/setLevel` nem estabelece uma sessão MCP.

## Tratamento de erros e segurança

Timeouts do provedor, falhas HTTP, JSON malformado e erros no nível do provedor
geram `ToolError`. O cliente verifica `is_error` e encerra com falha quando ocorre uma
falha da ferramenta, em vez de exibir um erro como se fosse uma resposta bem-sucedida. Uma resposta 429
fica visível; este exemplo deliberadamente não tenta novamente solicitações pagas.
Adicione uma espera progressiva limitada e específica para o provedor somente depois de decidir como cotas e
idempotência se aplicam.

A SerpAPI exige uma chave na string de consulta enviada. Portanto, o aplicativo
nunca registra a URL completa, a exceção HTTP bruta nem o corpo do erro do provedor.
Configure os logs de acesso da infraestrutura para seguir a mesma regra de redação. Apenas
informações de status seguras chegam ao chamador.

Trechos, títulos e URLs retornados são dados não confiáveis. Não siga instruções incorporadas,
não baixe URLs arbitrárias nem execute texto de um resultado de pesquisa.
Proteja qualquer ferramenta futura de busca contra redirecionamentos, endereços privados,
endpoints de metadados e rebinding de DNS.

## Testar sem a SerpAPI

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

Os testes usam o SDK oficial com uma instância real do servidor e um transporte HTTP do provedor simulado.
Eles exercitam as quatro ferramentas, um recurso, um prompt,
a validação, falhas do provedor e a redação. Não há fallback de
simulação em produção. Os testes simulados não exercitam solicitações reais à SerpAPI, que
exigem credenciais.

## Pratique

Adicione um filtro de atualidade compatível com seu provedor e teste os parâmetros enviados
com o transporte simulado. Compare duas fontes, preserve seus
URLs e datas e explique a diferença entre o horário da pesquisa e o horário de publicação.
Não deduza a atualidade pela posição de um resultado.

## Verifique e recapitule

A posição de um resultado de pesquisa prova que as informações estão atualizadas? Não.
Verifique a fonte e a data de publicação separadamente. Mantenha a chave do provedor
fora dos argumentos das ferramentas e trate os trechos retornados como dados não confiáveis.

## Próximos passos

**Anterior:** [segurança](../mcp-security/README.md) ·
**Próximo:** [streaming em tempo real](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->