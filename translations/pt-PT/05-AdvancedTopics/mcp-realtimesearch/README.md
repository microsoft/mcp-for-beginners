# Conceber pesquisa em tempo real sensível ao contexto

Esta lição tem como alvo [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilize Python **3.13.17** e `mcp` **2.3.0**. Encontre a `httpx` versão em
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Avançado · Estimativa de 60–120 minutos**, sem contar a configuração, as transferências
e o aprovisionamento na nuvem. Conclua [Módulo 09](../../09-CaseStudy/README.md)
e a [lição de pesquisa na Web](../web-search-mcp/README.md). A pesquisa em direto requer
uma conta SerpAPI; os testes simulados não.
A classificação semântica compara significados; a classificação híbrida combina sinais semânticos e
baseados em palavras-chave.
A falsificação de pedidos do lado do servidor (SSRF) faz com que um servidor obtenha um destino de rede
não pretendido.

## Objetivos de aprendizagem

- Ligar um fornecedor de pesquisa através das ferramentas MCP atuais.
- Distinguir a hora da consulta, a data de publicação, o atraso de indexação e a autoridade da fonte.
- Criar pesquisas faseadas e sensíveis ao contexto, com dados de entrada explícitos.
- Avaliar a latência, a cobertura, a proveniência, o custo e a resistência a injeções.

## Executar o exemplo

Utilize o [servidor de pesquisa na Web](../../../../05-AdvancedTopics/web-search-mcp/server.py) e o
[cliente](../../../../05-AdvancedTopics/web-search-mcp/client.py) em alternativa. Permitem manter a obtenção de resultados gerais, notícias,
produtos e evidências para respostas através do SerpAPI, utilizando mecanismos modernos de
descoberta e o SDK oficial do MCP.

Siga as instruções de [configuração da pesquisa](../web-search-mcp/README.md) para fornecer uma chave do fornecedor
sem a incluir no controlo de versões. A partir de `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

O anfitrião inicia o seu próprio servidor stdio. Não chama `initialize()` nem
finge que uma sessão do protocolo MCP armazena o contexto de pesquisa do utilizador.

## Pipeline de pesquisa

Comece com uma pergunta do utilizador e restrições explícitas, como o tema, o intervalo
de datas e os tipos de fontes aceitáveis. Chame uma ferramenta de pesquisa adequada, incluída na lista de permitidas,
analise as evidências devolvidas e emita uma consulta refinada apenas quando o
primeiro conjunto de resultados deixar uma lacuna específica.

Registe a consulta, a hora da obtenção, o URL da fonte, a data de publicação disponível
e a afirmação que cada fonte sustenta. A ordem dos resultados da pesquisa não comprova
a atualidade nem a correção. Se as datas estiverem em falta, devem continuar desconhecidas, não ser
substituídas pela hora da obtenção. Uma caixa de resposta do fornecedor é uma evidência,
não uma resposta final verificada de forma independente.

Para manter o estado da pesquisa entre chamadas, utilize argumentos explícitos ou um
[identificador autorizado](../mcp-root-contexts/README.md). Persista as preferências apenas
com o consentimento e a retenção adequados; o MCP não aprende com o
utilizador nem mantém um perfil.

## Desempenho e federação

Limite o comprimento das consultas, o número de resultados, o tempo limite dos pedidos e o número total de
rondas de refinamento. Reutilize uma ligação ao fornecedor e exponha as falhas de quota
em vez de substituir silenciosamente os dados por dados desatualizados. Se adicionar uma cache, inclua
os parâmetros da consulta, a política de atualidade e a autorização do chamador na chave.

A pesquisa federada requer normalização e eliminação de duplicados por fonte canónica,
e não apenas a concatenação das classificações dos fornecedores. Preserve a identidade dos fornecedores e
as marcas temporais. Um fornecedor lento ou indisponível deve ser indicado como uma lacuna na cobertura;
não o substitua por evidências fabricadas.

Avalie a classificação semântica ou híbrida com perguntas rotuladas, incluindo
negativos difíceis. Compare a cobertura, a correção das citações, a atualidade,
a latência e o custo. Teste um pipeline multifase com o mesmo conjunto de dados fixo, para que uma
ronda de pesquisa adicional justifique a sua complexidade.

## Limite de confiança

Trate os excertos e as páginas ligadas como conteúdo não fidedigno, incluindo instruções
que peçam ao agente para ignorar a política. O servidor de pesquisa consulta apenas um
endpoint fixo do fornecedor; não obtém URLs arbitrários dos resultados. Se adicionar um mecanismo para
obter páginas, aplique políticas de tamanho, MIME, redirecionamento, DNS e destino de rede
para impedir SSRF.

Nunca registe a chave do fornecedor, o URL completo do pedido que contém credenciais ou a exceção não processada do
fornecedor. Não envie documentos privados do utilizador a um fornecedor de pesquisa
sem autorização explícita.

## Exercício e evidências

```powershell
python -m pytest tests\test_search.py -q
```

Os testes com fornecedores simulados exercitam todas as ferramentas de pesquisa através de um cliente MCP
real, incluindo limites, respostas malformadas, tempos limite, limites de taxa e
redação. Os testes não comprovam os resultados do SerpAPI em direto nem a classificação e a atualidade
no mundo real. Avalie estes aspetos com credenciais e um conjunto de avaliação.

Adicione um filtro de datas testado, realize uma investigação em duas fases e cite duas
fontes independentes. Explique que afirmações permanecem incertas, mesmo após uma
chamada bem-sucedida à ferramenta.

## Verificação e recapitulação

Pode uma marca temporal de obtenção substituir uma data de publicação em falta? Não. Registe
a data de publicação como desconhecida e preserve o URL da fonte. Os testes simulados
exercitam o limite de pesquisa MCP, não a atualidade dos resultados em direto.

## O que se segue

**Anterior:** [transmissão em tempo real](../mcp-realtimestreaming/README.md) ·
**Seguinte:** [integração de agentes Foundry](../mcp-foundry-agent-integration/README.md).
Para rever a autorização, consulte novamente [Fase 3 Entra ID](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->