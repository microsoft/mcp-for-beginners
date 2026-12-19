# Raciocínio multiagente adversarial com MCP

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17**, `mcp` **2.3.0**, e `openai` **3.44.0**, fixados em
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Estágio 5 · Avançado · Duração estimada: 60–120 minutos**, sem contar configuração, downloads,
e provisionamento de nuvem. Conclua [Módulo 09](../../09-CaseStudy/README.md)
e prepare o [ambiente de teste local](../README.md#run-and-validate).
Aqui, adversarial significa que os agentes consideram deliberadamente argumentos opostos;
isso não lhes dá permissão para contornar as proteções das ferramentas.
Uma linha de base é uma abordagem de comparação, como responder às mesmas perguntas
com um agente, em relação à qual você avalia o debate.

## Objetivos de aprendizagem

- Atribuir papéis de raciocínio opostos a agentes independentes, usando evidências MCP compartilhadas.
- Preservar a proveniência e manter separadas as conversas de cada agente.
- Adicionar uma etapa limitada de avaliação que informe a incerteza.
- Distinguir concordância no debate de correção e aplicar centralmente a política de ferramentas.

## Explore o exemplo

A [função de debate](../../../../05-AdvancedTopics/samples/debate.py) usa o SDK atual do provedor e um
MCP oficial `Client`Ele recupera as mesmas evidências somente leitura por meio de
`route_query`, e então as envia a duas chamadas independentes de Responses:

| Papel | Instrução |
| --- | --- |
| A favor | Defenda a afirmação, citando a fonte e a incerteza |
| Contra | Argumente contra a afirmação usando as mesmas evidências |
| Juiz | Compare os dois argumentos com as evidências; concordância não é prova |

`asyncio.TaskGroup` limita as duas tarefas paralelas de argumentação e cancela o
processo irmão se uma delas falhar. Uma terceira chamada separada ao provedor avalia os resultados.
Cada argumento tem um limite de saída de 400 tokens; o juiz tem um limite de 500 tokens.
Não há criação recursiva de agentes nem ciclo de debate sem limites.

As evidências vêm do fixture sintético explícito em
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)Não é apresentado como
clima em tempo real nem como substituto após uma falha do provedor. Para um exercício de pesquisa em tempo real,
substitua-o deliberadamente pelo
[servidor de busca testado](../web-search-mcp/README.md), mantendo URLs e datas.

## Executar e testar

Em `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

O teste chama `debate` com um cliente MCP moderno real e um
provedor simulado. Ele verifica as evidências compartilhadas, os papéis opostos, as chamadas distintas,
a entrada do juiz, os limites de saída e o tratamento de falhas. A
[ponte Foundry](../mcp-foundry-agent-integration/README.md) fornece o
padrão de implantação e credenciais para um aplicativo host em tempo real.

Para invocar o debate a partir desse host, forneça o cliente do provedor configurado,
`Client(..., mode="2026-07-28")`, o nome da implantação e uma afirmação com limites.
Mantenha as credenciais do provedor fora dos prompts e dos argumentos das ferramentas.
Os testes locais não exercitam debates ao vivo com modelos nem comprovam melhorias
de qualidade ou comportamento de cobrança na nuvem. Avaliá-los requer credenciais
e um conjunto de dados de avaliação.

## Limites e segurança

Dois agentes podem compartilhar a mesma premissa falsa. Um juiz pode preferir prosa fluente
em vez de evidências. Avalie o padrão em comparação
com uma linha de base de agente único usando perguntas com respostas conhecidas, verificações
de citações e revisão humana. Meça também a latência e o custo adicionais, além da taxa de erro.

O acesso às ferramentas continua sendo uma decisão de política do host/servidor. Papéis opostos não concedem
permissão para executar código, navegar por recursos privados ou contornar aprovações.
Este exemplo não expõe deliberadamente nenhuma ferramenta arbitrária de execução de código.
O texto recuperado permanece como dado não confiável, mesmo quando ambos os agentes o citam.

MCP não tem uma sessão de protocolo que compartilhe implicitamente o histórico dos agentes. Esta
função envia um pacote explícito de evidências para chamadas separadas ao provedor.
Se você persistir artefatos de debate, vincule os identificadores ao principal autenticado,
limite a retenção e reautorize as leituras.

## Exercício

Crie um pequeno conjunto de avaliação contendo afirmações ambíguas e falsas. Compare
os resultados de agente único, debate e revisão humana. Adicione um caso de falha do provedor
e confirme que o aplicativo relata a falha em vez de fabricar um
argumento ou declarar consenso.

## Verifique e recapitule

Se os dois agentes concordarem, a afirmação está provada? Não. Eles podem compartilhar uma premissa falsa
ou evidências enganosas. Verifique as fontes de forma independente e compare o debate
com uma linha de base; o host ainda aplica as mesmas permissões de ferramentas.

## Próximos passos

**Anterior:** [recursos do protocolo](../mcp-protocol-features/README.md) ·
**Próximo:** volte ao [índice de tópicos avançados](../README.md) para escolher outro tópico.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->