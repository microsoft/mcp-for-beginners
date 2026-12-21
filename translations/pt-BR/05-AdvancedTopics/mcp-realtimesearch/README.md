# Crie uma pesquisa em tempo real com reconhecimento de contexto

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17** e `mcp` **2.3.0**. Encontre a `httpx` versão em
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avançado · Tempo estimado: 60–120 minutos**, sem contar configuração, downloads,
e provisionamento na nuvem. Conclua [o Módulo 09](../../09-CaseStudy/README.md)
e a [lição de pesquisa na web](../web-search-mcp/README.md). A pesquisa ao vivo requer
uma conta SerpAPI; os testes simulados não.
A classificação semântica compara significados; a classificação híbrida combina sinais semânticos e
baseados em palavras-chave.
A falsificação de solicitação do lado do servidor (SSRF) faz com que um servidor busque um destino de rede
não pretendido.

## Objetivos de aprendizagem

- Conecte um provedor de pesquisa usando ferramentas MCP atuais.
- Diferencie o horário da consulta, a data de publicação, o atraso de indexação e a autoridade da fonte.
- Crie pesquisas em etapas e com reconhecimento de contexto, usando entradas explícitas.
- Avalie latência, cobertura, procedência, custo e resistência a injeções.

## Execute o exemplo

Use o [servidor de pesquisa na web](../../../../05-AdvancedTopics/web-search-mcp/server.py) e o
[cliente](../../../../05-AdvancedTopics/web-search-mcp/client.py) em vez disso. Eles mantêm a recuperação geral, de notícias,
de produtos e de evidências para respostas via SerpAPI, usando recursos modernos de
descoberta e o SDK oficial do MCP.

Siga as instruções de [configuração da pesquisa](../web-search-mcp/README.md) para fornecer uma chave do provedor
sem incluí-la no controle de versão. Em `05-AdvancedTopics`:

```powershell
python web-search-mcp\client.py --interactive
```

O host inicia seu próprio servidor stdio. Ele não chama `initialize()` nem
finge que uma sessão do protocolo MCP armazena o contexto de pesquisa do usuário.

## Pipeline de pesquisa

Comece com uma pergunta do usuário e restrições explícitas, como tópico, intervalo
de datas e tipos de fonte aceitáveis. Chame uma ferramenta de pesquisa apropriada e permitida,
inspecione as evidências retornadas e faça uma consulta refinada somente quando o
primeiro conjunto de resultados deixar uma lacuna específica.

Mantenha um registro da consulta, do horário de recuperação, do URL da fonte, da data de publicação disponível
e da afirmação respaldada por cada fonte. A ordem dos resultados da pesquisa não comprova
atualidade nem correção. Datas ausentes devem permanecer desconhecidas, e não ser
substituídas pelo horário de recuperação. A caixa de resposta do provedor é uma evidência,
não uma resposta final verificada de forma independente.

Para manter o estado da pesquisa entre chamadas, use argumentos explícitos ou um
[identificador autorizado](../mcp-root-contexts/README.md). Persista preferências somente
com consentimento e retenção apropriados; o MCP não aprende com o
usuário nem mantém um perfil.

## Desempenho e federação

Limite o tamanho da consulta, a quantidade de resultados, o tempo limite da solicitação e o número total de
rodadas de refinamento. Reutilize a conexão com o provedor e exponha falhas de cota,
em vez de substituir silenciosamente os dados por dados desatualizados. Se adicionar
um cache, inclua os parâmetros da consulta, a política de atualidade e a autorização do solicitante na chave.

A pesquisa federada exige normalização e deduplicação por fonte canônica,
não apenas a concatenação das classificações dos provedores. Preserve a identidade do provedor e
os carimbos de data e hora. Um provedor lento ou com falha deve ser informado como cobertura ausente;
não o substitua por evidências inventadas.

Avalie a classificação semântica ou híbrida com base em perguntas rotuladas, incluindo
negativos difíceis. Compare revocação, correção das citações, atualidade, latência
e custo. Teste um pipeline de várias etapas com o mesmo conjunto de dados fixo para que uma
rodada extra de pesquisa justifique sua complexidade.

## Limite de confiança

Trate trechos e páginas vinculadas como conteúdo não confiável, inclusive instruções
que peçam ao agente para ignorar a política. O servidor de pesquisa consulta apenas um endpoint fixo do
provedor; ele não busca URLs arbitrários de resultados. Se adicionar um buscador de páginas,
imponha políticas para tamanho, MIME, redirecionamentos, DNS e destinos de rede
para evitar SSRF.

Nunca registre a chave do provedor, a URL completa da solicitação que contenha credenciais ou a resposta bruta
de erro do provedor. Não envie documentos privados do usuário a um provedor de pesquisa
sem autorização explícita.

## Exercício e evidências

```powershell
python -m pytest tests\test_search.py -q
```

Os testes com provedor simulado exercitam todas as ferramentas de pesquisa por meio de um cliente MCP
real, incluindo limites, respostas malformadas, tempos limite, limites de taxa e
redação de dados sensíveis. Os testes não comprovam resultados reais do SerpAPI nem a classificação e a atualidade
no mundo real. Avalie esses aspectos com credenciais e um conjunto de avaliação.

Adicione um filtro de datas testado, faça uma investigação em duas etapas e cite duas
fontes independentes. Explique quais afirmações continuam incertas mesmo após uma
chamada bem-sucedida da ferramenta.

## Verificação e recapitulação

Um horário de recuperação pode substituir uma data de publicação ausente? Não. Registre
a data de publicação como desconhecida e preserve o URL da fonte. Os testes simulados
exercitam o limite de pesquisa do MCP, não a atualidade dos resultados ao vivo.

## Próximos passos

**Anterior:** [transmissão em tempo real](../mcp-realtimestreaming/README.md) ·
**Próximo:** [integração do agente Foundry](../mcp-foundry-agent-integration/README.md).
Para relembrar a autorização, revise [Etapa 3: Entra ID](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->