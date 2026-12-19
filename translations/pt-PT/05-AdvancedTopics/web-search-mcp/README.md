# Criar um servidor MCP de pesquisa na web

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilize Python **3.13.17** e `mcp` **2.3.0**. Encontre as `httpx`, `pydantic`,
e `python-dotenv` versões nas [dependências fixadas](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avançado · 60–120 minutos estimados**, excluindo a configuração, as transferências
e o aprovisionamento na cloud. Conclua o [Módulo 09](../../09-CaseStudy/README.md).
O exercício em direto também requer uma conta e uma chave SerpAPI; utilize os testes simulados
abaixo se não tiver uma.
Um tipo MIME identifica um formato de conteúdo quando uma ferramenta futura obtém uma página.

## Objetivos de aprendizagem

- Integrar uma API externa sem expor as respetivas credenciais ao modelo.
- Disponibilizar ferramentas para a web, notícias, produtos e evidências de respostas.
- Devolver resultados estruturados com URLs de origem e carimbos temporais disponíveis.
- Apresentar falhas do fornecedor como erros da ferramenta, incluindo limites de taxa.
- Executar clientes automatizados e interativos do SDK oficial.

## Arquitetura

O [cliente](../../../../05-AdvancedTopics/web-search-mcp/client.py) inicia o [servidor](../../../../05-AdvancedTopics/web-search-mcp/server.py) através de stdio.
`Client(..., mode="2026-07-28")` utiliza a descoberta moderna e metadados por pedido, não uma negociação de inicialização.
gere uma `SearchProvider` ligação HTTP agrupada
e lê dados da SerpAPI a partir de um único ponto final HTTPS fixo.

| Ferramenta | Entrada | Evidências |
| --- | --- | --- |
| `general_search` | `query`, opcional `num_results` | Resultados orgânicos |
| `news_search` | `query`, opcional `num_results` | Notícias e datas |
| `product_search` | `query`, opcional `num_results` | Preços e classificações |
| `qna` | `question` | Evidências da resposta ou excertos orgânicos |

As ferramentas aceitam consultas com um máximo de 500 caracteres e 1 a 10 resultados. As consultas vazias ou compostas apenas por espaços em branco
falham. Uma pesquisa bem-sucedida sem resultados é diferente de um erro do fornecedor.
Os resultados não são provas: corrobore as afirmações e preserve as citações ao passá-los
a um modelo.

## Configuração e execução

A partir de `05-AdvancedTopics`, crie um ambiente virtual e instale as dependências:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements.txt
```

Obtenha uma chave SerpAPI através da sua própria conta. Crie um ficheiro não rastreado
`05-AdvancedTopics/web-search-mcp/.env` com esta entrada, substituindo o
marcador de posição pela sua chave:

```text
SERPAPI_KEY=YOUR_SERPAPI_KEY
```

O servidor carrega este ficheiro quando é iniciado. Não o submeta, não coloque a chave
num bloco de notas nem a passe como argumento de uma ferramenta. Os pedidos em direto podem consumir a sua
quota do fornecedor ou gerar custos.

```powershell
python web-search-mcp\client.py
python web-search-mcp\client.py --interactive
```

O cliente inicia o seu próprio subprocesso; não inicie um segundo terminal de servidor.
Para configurar outro anfitrião MCP, utilize o executável Python do seu ambiente e
o caminho absoluto para `server.py` como comando stdio. A ausência de credenciais
impede explicitamente o arranque. O servidor não precisa de uma chave apenas para importar
a sua fábrica para testes.

O cliente automatizado apresenta o protocolo selecionado, os nomes das ferramentas e um
resultado estruturado para cada pesquisa. No modo interativo, introduza o nome de uma ferramenta listada
e, em seguida, uma consulta; submeta um nome de ferramenta vazio para sair. Se o arranque indicar que falta uma
chave, coloque `SERPAPI_KEY` num ficheiro não rastreado
`05-AdvancedTopics/web-search-mcp/.env` antes de iniciar o cliente;
o cliente atual não encaminha essa variável a partir do terminal.
Os resultados do fornecedor variam, e uma falha do fornecedor é comunicada em vez de
ser substituída por resultados de exemplo.

## Funcionalidades do protocolo atual

Além das quatro ferramentas, o servidor publica o `search://readme` recurso
e o `research_plan` prompt. O SDK fornece esquemas, `resultType`e
indicações de cache. Os URIs dos recursos descrevem conteúdo; não autorizam o acesso.
As respostas à lista de/descoberta mantêm-se estáveis para um determinado processo.

O servidor não utiliza Roots, Sampling ou Logging obsoletos. Os registos padrão do Python
são enviados para stderr, deixando stdout disponível para as tramas MCP. Não envia
`logging/setLevel` nem estabelece uma sessão MCP.

## Tratamento de erros e segurança

Os tempos limite do fornecedor, as falhas HTTP, o JSON malformado e os erros ao nível do fornecedor
geram `ToolError`. O cliente verifica `is_error` e termina com um código de erro em caso de
falha da ferramenta, em vez de apresentar um erro como resposta bem-sucedida. Uma resposta 429
é visível; este exemplo não tenta novamente pedidos pagos, deliberadamente.
Adicione uma espera progressiva limitada e adaptada ao fornecedor apenas depois de decidir como se aplicam as quotas e a
idempotência.

A SerpAPI requer uma chave na cadeia de consulta enviada. Por isso, a aplicação
nunca regista o URL completo, a exceção HTTP em bruto ou o corpo da resposta de erro do fornecedor.
Configure os registos de acesso da infraestrutura com a mesma regra de redação. Apenas
as informações de estado seguras chegam ao autor do pedido.

Os excertos, títulos e URLs devolvidos são dados não fidedignos. Não siga instruções neles incorporadas,
não transfira URLs arbitrários nem execute texto de um resultado de pesquisa.
Proteja qualquer futura ferramenta de obtenção de conteúdos contra redirecionamentos, endereços privados,
pontos finais de metadados e falsificação de DNS.

## Testar sem a SerpAPI

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_search.py -q
```

Os testes utilizam o SDK oficial com uma instância real do servidor e um transporte HTTP do fornecedor simulado.
Testam as quatro ferramentas, um recurso, um prompt, a validação, as falhas do fornecedor e a redação. Não existe uma alternativa simulada
para produção. Os testes simulados não abrangem pedidos em direto à SerpAPI, que
requerem credenciais.
Experimente

## Adicionar um filtro de atualidade suportado pelo seu fornecedor e testar os parâmetros enviados

com o transporte simulado. Compare duas fontes, preserve os respetivos
URLs e datas e explique a diferença entre a hora da pesquisa e a data de publicação.
Não deduza a atualidade com base na posição de um resultado.
Verificar e recapitular

## A posição de um resultado de pesquisa prova que a informação está atualizada? Não.

Verifique a fonte e a data de publicação de forma independente. Mantenha a chave do fornecedor
fora dos argumentos das ferramentas e trate os excertos devolvidos como dados não fidedignos.
O que se segue

## Anterior

**segurança:** [Seguinte](../mcp-security/README.md) ·
**transmissão em fluxo em tempo real:** [transmissão em fluxo em tempo real](../mcp-realtimestreaming/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->