# Raciocínio multiagente adversarial com MCP

Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilize Python **3.13.17**, `mcp` **2.3.0**, e `openai` **3.44.0**, fixados em
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avançado · Duração estimada: 60–120 minutos**, sem contar a configuração, as transferências
e o aprovisionamento na cloud. Conclua [o Módulo 09](../../09-CaseStudy/README.md)
e prepare o [ambiente de testes local](../README.md#run-and-validate).
Aqui, adversarial significa que os agentes consideram deliberadamente argumentos opostos;
isso não lhes dá permissão para contornar as salvaguardas das ferramentas.
Uma referência de base é uma abordagem de comparação, como responder às mesmas perguntas
com um único agente, em relação à qual avalia o debate.

## Objetivos de aprendizagem

- Atribua papéis de raciocínio opostos a agentes independentes, com base em evidências MCP partilhadas.
- Preserve a proveniência, mantendo separadas as conversas de cada agente.
- Acrescente uma etapa de avaliação limitada que indique a incerteza.
- Distinga o consenso no debate da correção e aplique centralmente as políticas das ferramentas.

## Explore o exemplo

A [função debate](../../../../05-AdvancedTopics/samples/debate.py) utiliza o SDK atual do fornecedor e um
MCP oficial `Client`. Obtém as mesmas evidências só de leitura através de
`route_query`, e depois envia-as a duas chamadas Responses independentes:

| Papel | Instrução |
| --- | --- |
| A favor | Defenda a afirmação, citando a fonte e a incerteza |
| Contra | Argumente contra a afirmação usando as mesmas evidências |
| Avaliador | Compare ambos os argumentos com as evidências; o consenso não é prova |

`asyncio.TaskGroup` limita as duas tarefas de argumentação paralelas e cancela a
tarefa irmã se uma delas falhar. Uma terceira chamada separada ao fornecedor avalia os resultados.
Cada argumento tem um limite de 400 tokens de saída; o avaliador tem um limite de 500 tokens.
Não há criação recursiva de agentes nem ciclos de debate sem limites.

As evidências provêm do fixture sintético explícito em
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Não é apresentado como
meteorologia em tempo real nem como substituto em caso de falha do fornecedor. Para um exercício
de investigação em tempo real, substitua-o deliberadamente pelo
[servidor de pesquisa testado](../web-search-mcp/README.md), mantendo os URLs e as datas.

## Executar e testar

A partir de `05-AdvancedTopics`:

```powershell
python -m pytest tests\test_providers.py -q
```

O teste chama `debate` com um cliente MCP moderno real e um fornecedor simulado.
Verifica as evidências partilhadas, os papéis opostos, as chamadas distintas,
a entrada do avaliador, os limites de saída e o tratamento de falhas. A
[ponte Foundry](../mcp-foundry-agent-integration/README.md) fornece o padrão de
implementação e credenciais para uma aplicação anfitriã em tempo real.

Para invocar o debate a partir dessa aplicação anfitriã, forneça o cliente do fornecedor configurado,
`Client(..., mode="2026-07-28")`, o nome da implementação e uma afirmação limitada.
Mantenha as credenciais do fornecedor fora dos prompts e dos argumentos das ferramentas.
Os testes locais não exercitam debates com modelos em tempo real nem demonstram melhorias
na qualidade ou o comportamento da faturação na cloud. Para avaliar esses aspetos, são necessárias credenciais
e um conjunto de dados de avaliação.

## Limites e segurança

Dois agentes podem partilhar a mesma premissa falsa. Um avaliador pode preferir uma prosa fluente
às evidências. Avalie o padrão em relação a uma referência de base com um único agente, usando
perguntas com respostas conhecidas, verificação de citações e revisão humana. Meça também a latência
e o custo adicionais, além da taxa de erro.

O acesso às ferramentas continua a ser uma decisão de política do/servidor anfitrião. Os papéis opostos não concedem
permissão para executar código, navegar em recursos privados ou contornar aprovações.
Este exemplo não disponibiliza deliberadamente nenhuma ferramenta de execução arbitrária de código.
O texto obtido continua a ser dado não fidedigno, mesmo quando ambos os agentes o citam.

O MCP não tem uma sessão de protocolo que partilhe implicitamente o histórico dos agentes. Esta
função envia um conjunto explícito de evidências a chamadas separadas ao fornecedor.
Se persistir artefactos do debate, associe os identificadores ao principal autenticado,
limite o período de retenção e volte a autorizar as leituras.

## Exercício

Crie um pequeno conjunto de avaliação com afirmações ambíguas e falsas. Compare os resultados
de um único agente, do debate e da revisão humana. Acrescente um caso de falha do fornecedor
e confirme que a aplicação comunica a falha, em vez de inventar um
argumento ou declarar consenso.

## Verificação e recapitulação

Se ambos os agentes concordarem, fica a afirmação provada? Não. Podem partilhar uma premissa falsa
ou evidências enganadoras. Verifique as fontes de forma independente e compare o debate
com uma referência de base; o anfitrião continua a aplicar as mesmas permissões das ferramentas.

## O que se segue

**Anterior:** [funcionalidades do protocolo](../mcp-protocol-features/README.md) ·
**Seguinte:** Volte ao [índice de tópicos avançados](../README.md) para escolher outro tópico.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->