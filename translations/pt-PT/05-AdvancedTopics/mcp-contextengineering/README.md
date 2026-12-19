# Engenharia de contexto no ecossistema MCP

Esta lição destina-se à [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Os exemplos de contexto executáveis utilizam Python **3.13.17** e o SDK oficial
`mcp` SDK **2.3.0**, fixado em [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avançado · Duração estimada: 60–120 minutos**, sem contar a configuração, as transferências
e o aprovisionamento na cloud. Conclua o [Módulo 09](../../09-CaseStudy/README.md)
e a [lição sobre contexto explícito](../mcp-root-contexts/README.md).
A tokenização divide o texto em unidades que um modelo processa; os tokens nem sempre
correspondem individualmente a palavras.

O MCP não persiste implicitamente uma conversa nem inicializa uma sessão de protocolo.
Transmita o contexto selecionado nos argumentos das ferramentas ou nos URIs dos recursos e utilize identificadores autorizados, emitidos pelo
servidor, para o estado da aplicação entre chamadas. A
[lição sobre contexto explícito](../mcp-root-contexts/README.md) apresenta alternativas
ao Roots obsoleto. Os registos operacionais devem ser enviados para stderr ou para
OpenTelemetry, em vez de recorrerem à capacidade de Logging do protocolo, que está obsoleta.

## Visão geral

A engenharia de contexto é um conceito emergente no domínio da IA que explora a forma como a informação é estruturada, disponibilizada e mantida durante as interações entre clientes e serviços de IA. À medida que o ecossistema do Protocolo de Contexto de Modelo (MCP) evolui, torna-se cada vez mais importante compreender como gerir o contexto eficazmente. Este módulo apresenta o conceito de engenharia de contexto e explora as suas potenciais aplicações em implementações MCP.

## Objetivos de aprendizagem

No final deste módulo, será capaz de:

- Compreender o conceito emergente de engenharia de contexto e o seu potencial papel nas aplicações MCP
- Identificar os principais desafios da gestão de contexto abordados pela conceção do protocolo MCP
- Explorar técnicas para melhorar o desempenho dos modelos através de uma melhor gestão do contexto
- Considerar abordagens para medir e avaliar a eficácia do contexto
- Aplicar estes conceitos emergentes para melhorar as experiências de IA através da estrutura MCP

## Introdução à engenharia de contexto

A engenharia de contexto é um conceito emergente que se centra na conceção e gestão deliberadas do fluxo de informação entre utilizadores, aplicações e modelos de IA. Ao contrário de áreas já estabelecidas, como a engenharia de prompts, a engenharia de contexto ainda está a ser definida pelos profissionais que procuram resolver os desafios específicos de fornecer aos modelos de IA a informação certa no momento certo.

À medida que os modelos de linguagem de grande dimensão (LLMs) evoluíram, a importância do contexto tornou-se cada vez mais evidente. A qualidade, a relevância e a estrutura do contexto que fornecemos têm um impacto direto nos resultados dos modelos. A engenharia de contexto explora esta relação e procura desenvolver princípios para uma gestão eficaz do contexto.

> «Em 2025, os modelos existentes são extremamente inteligentes. Mas nem o ser humano mais inteligente consegue desempenhar eficazmente o seu trabalho sem o contexto daquilo que lhe pedem para fazer... A “engenharia de contexto” é o nível seguinte da engenharia de prompts. Consiste em fazê-lo automaticamente num sistema dinâmico.» — Walden Yan, Cognition AI

A engenharia de contexto poderá abranger:

1. **Seleção do contexto**: Determinar que informações são relevantes para uma determinada tarefa
2. **Estruturação do contexto**: Organizar a informação para maximizar a compreensão do modelo
3. **Disponibilização do contexto**: Otimizar a forma e o momento em que a informação é enviada aos modelos
4. **Manutenção do contexto**: Gerir o estado e a evolução do contexto ao longo do tempo
5. **Avaliação do contexto**: Medir e melhorar a eficácia do contexto

Estas áreas de incidência são particularmente relevantes para o ecossistema MCP, que proporciona uma forma normalizada de as aplicações fornecerem contexto aos LLMs.


## A perspetiva do percurso do contexto

Uma forma de visualizar a engenharia de contexto é acompanhar o percurso da informação através de um sistema MCP:

```mermaid
graph LR
    A[User Input] --> B[Context Assembly]
    B --> C[Model Processing]
    C --> D[Response Generation]
    D --> E[State Management]
    E -->|Next Interaction| A
    
    style A fill:#A8D5BA,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#7FB3D5,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#C39BD3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

### Etapas principais do percurso do contexto:

1. **Entrada do utilizador**: Informação em bruto fornecida pelo utilizador (texto, imagens, documentos)
2. **Montagem do contexto**: Combinação da entrada do utilizador com o contexto do sistema, o histórico da conversa e outras informações obtidas
3. **Processamento pelo modelo**: O modelo de IA processa o contexto reunido
4. **Geração da resposta**: O modelo produz resultados com base no contexto fornecido
5. **Gestão do estado**: O sistema atualiza o respetivo estado interno com base na interação

Esta perspetiva evidencia a natureza dinâmica do contexto nos sistemas de IA e levanta questões importantes sobre a melhor forma de gerir a informação em cada etapa.

## Princípios emergentes da engenharia de contexto

À medida que a área da engenharia de contexto se desenvolve, começam a surgir alguns princípios iniciais entre os profissionais. Estes princípios poderão ajudar a orientar as opções de implementação MCP:

### Princípio 1: Partilhar contexto relevante e autorizado

Manter as evidências necessárias para uma decisão consistentes entre os componentes
autorizados a tomar essa decisão. Não partilhe históricos completos, credenciais
ou documentos privados apenas para evitar a fragmentação. Selecione evidências relevantes,
preserve a respetiva proveniência e aplique as permissões de cada destinatário.

```mermaid
graph TD
    subgraph "Fragmented Context Approach"
    A1[Agent 1] --- C1[Context 1]
    A2[Agent 2] --- C2[Context 2]
    A3[Agent 3] --- C3[Context 3]
    end
    
    subgraph "Unified Context Approach"
    B1[Agent] --- D1[Authorized shared evidence]
    end
    
    style A1 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A2 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style A3 fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B1 fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C1 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C2 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C3 fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D1 fill:#D7BDE2,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

Nas aplicações MCP, transmita conjuntos explícitos de evidências através de
limites autorizados. A consistência não se sobrepõe ao princípio do menor privilégio.

### Princípio 2: Reconhecer que as ações implicam decisões

Cada ação de um modelo incorpora decisões implícitas sobre a forma de interpretar o contexto. Quando vários componentes atuam com base em contextos diferentes, essas decisões implícitas podem entrar em conflito e originar resultados inconsistentes.

Este princípio tem implicações importantes para as aplicações MCP:
- Preferir o processamento linear de tarefas complexas à execução paralela com contexto fragmentado
- Fornecer a cada ponto de decisão as informações relevantes que está autorizado a ler
- Preservar decisões anteriores e identificadores de origem sem transmitir segredos

### Princípio 3: Equilibrar a profundidade do contexto com os limites da janela

À medida que as conversas e os processos se prolongam, as janelas de contexto acabam por transbordar. A engenharia de contexto eficaz explora formas de gerir esta tensão entre um contexto abrangente e as limitações técnicas.

Entre as abordagens em estudo incluem-se:
- Compressão do contexto que preserva a informação essencial e reduz a utilização de tokens
- Carregamento progressivo do contexto com base na relevância para as necessidades atuais
- Síntese de interações anteriores que preserva decisões e factos essenciais

## Desafios do contexto e conceção do protocolo MCP

O Protocolo de Contexto de Modelo (MCP) foi concebido tendo em conta os desafios específicos da gestão de contexto. Compreender estes desafios ajuda a explicar aspetos fundamentais da conceção do protocolo MCP:


### Desafio 1: Limitações da janela de contexto
A maioria dos modelos de IA tem janelas de contexto de dimensão fixa, o que limita a quantidade de informação que consegue processar de cada vez.

**Resposta da conceção MCP:** 
- O protocolo suporta contexto estruturado baseado em recursos, que pode ser referenciado eficazmente
- Os recursos podem ser paginados e carregados progressivamente

### Desafio 2: Determinação da relevância
É difícil determinar que informações são mais relevantes para incluir no contexto.

**Resposta da conceção MCP:**
- As ferramentas flexíveis permitem obter informação dinamicamente, conforme necessário
- Os prompts estruturados permitem organizar o contexto de forma consistente

### Desafio 3: Persistência do contexto
A gestão do estado entre interações exige um acompanhamento cuidadoso do contexto.

**Resposta da conceção MCP:**
- Não existe uma sessão de protocolo nem um histórico de conversa implícitos
- O estado explícito da aplicação é transmitido como argumentos ou identificadores autorizados
- A nova autorização, a expiração e a revogação são aplicadas ao resolver um identificador armazenado

### Desafio 4: Contexto multimodal
Os diferentes tipos de dados (texto, imagens, dados estruturados) exigem tratamentos diferentes.

**Resposta da conceção MCP:**
- A conceção do protocolo acomoda vários tipos de conteúdo
- Representação normalizada de informação multimodal

### Desafio 5: Segurança e privacidade
O contexto contém frequentemente informações sensíveis que têm de ser protegidas.

**Resposta da conceção MCP:**
- Limites claros entre as responsabilidades do cliente e do servidor
- Opções de processamento local para minimizar a exposição de dados

Compreender estes desafios e a forma como o MCP lhes dá resposta constitui uma base para explorar técnicas mais avançadas de engenharia de contexto.

## Abordagens emergentes à engenharia de contexto

À medida que a área da engenharia de contexto se desenvolve, estão a surgir várias abordagens promissoras. Estas refletem o pensamento atual, não boas práticas estabelecidas, e provavelmente evoluirão à medida que adquirirmos mais experiência com implementações MCP.

### 1. Processamento linear num único fluxo

Em contraste com as arquiteturas multiagente que distribuem o contexto, alguns profissionais estão a concluir que o processamento linear num único fluxo produz resultados mais consistentes. Esta abordagem está em consonância com o princípio de manter um contexto unificado.
O diagrama seguinte mostra uma tarefa a passar por três etapas sequenciais de processamento
antes de produzir um resultado.

```mermaid
graph TD
    A[Task Start] --> B[Process Step 1]
    B --> C[Process Step 2]
    C --> D[Process Step 3]
    D --> E[Result]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

O processamento linear permite que cada etapa receba os resultados da etapa anterior. Se
é mais fiável ou eficiente do que o processamento paralelo depende da tarefa;
compare ambas as abordagens com o mesmo conjunto de avaliação.

### 2. Divisão do contexto em blocos e atribuição de prioridades

Dividir contextos extensos em partes geríveis e dar prioridade ao que é mais importante.

Comece pelo [servidor de contexto](../../../../05-AdvancedTopics/samples/advanced_server.py) executável e pelo
[cliente](../../../../05-AdvancedTopics/samples/advanced_client.py). O servidor disponibiliza um
catálogo autorizado e um modelo de recurso de documentos; o cliente seleciona um documento e
transmite um identificador explícito entre chamadas de ferramentas. Os dados de teste não implementam divisão em blocos, classificação nem geração.

Para um corpus maior, autorize os documentos antes de os classificar, divida-os em
blocos de dimensão limitada, classifique-os com base na consulta e mantenha os identificadores de origem ao
reunir o contexto selecionado. Avalie a cobertura e a utilização de tokens com base num
conjunto de avaliação fixo. Trata-se de lógica de obtenção da aplicação, não de uma
capacidade MCP. Partilhe apenas contexto relevante e autorizado, não todos os
documentos disponíveis.

Em `05-AdvancedTopics`, execute o exemplo:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Os dados de teste utilizam documentos locais públicos; não consultam um índice de obtenção
ativo nem avaliam os resultados do modelo. Para avaliar esses aspetos separadamente, configure os
fornecedores e compare os resultados com um conjunto de dados de avaliação.

Verifique se o resultado inclui as entradas do catálogo `security` e `weather`, seguidas
do documento meteorológico selecionado e de um resumo para principiantes. O identificador de contexto
refere-se ao estado mantido pelo servidor; não é uma credencial nem uma sessão de protocolo.
Se o cliente não conseguir importar `mcp`, ative o ambiente a partir de
[configuração do módulo](../README.md#run-and-validate) e execute novamente.

Experimente esta verificação: se a pergunta for sobre o tempo, que conjunto de dados de teste deve
selecionar e deve enviar o catálogo inteiro como contexto privado? Selecione
`weather` e envie apenas informações relevantes e autorizadas. O catálogo é
sintético; selecioná-lo não comprova a qualidade de um sistema de obtenção ativo.

### 3. Carregamento progressivo do contexto

Carregar o contexto progressivamente, conforme necessário, em vez de o carregar todo de uma vez.
No diagrama seguinte, uma aplicação envia um pedido inicial, o servidor
consulta o modelo com um contexto mínimo e, se necessário, acrescenta contexto antes de
devolver uma resposta final ao utilizador.

```mermaid
sequenceDiagram
    participant User
    participant App
    participant MCP Server
    participant AI Model

    User->>App: Ask Question
    App->>MCP Server: Initial Request
    MCP Server->>AI Model: Minimal Context
    AI Model->>MCP Server: Initial Response
    
    alt Needs More Context
        MCP Server->>MCP Server: Identify Missing Context
        MCP Server->>MCP Server: Load Additional Context
        MCP Server->>AI Model: Enhanced Context
        AI Model->>MCP Server: Final Response
    end
    
    MCP Server->>App: Response
    App->>User: Answer
```

O carregamento progressivo do contexto começa com um contexto mínimo e só o expande quando necessário. Isto pode reduzir significativamente a utilização de tokens em consultas simples, mantendo a capacidade de responder a perguntas complexas.

### 4. Compressão e síntese do contexto

Reduzir a dimensão do contexto preservando a informação essencial.

```mermaid
graph TD
    A[Full Context] --> B[Compression Model]
    B --> C[Compressed Context]
    C --> D[Main Processing Model]
    D --> E[Response]
    
    style A fill:#A9CCE3,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A3E4D7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F5CBA7,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#D2B4DE,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style E fill:#F9E79F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

A compressão do contexto centra-se em:
- Remover informação redundante
- Resumir conteúdos extensos
- Extrair factos e detalhes essenciais
- Preservar elementos críticos do contexto
- Otimizar a utilização de tokens

Esta abordagem pode ser especialmente útil para manter conversas longas dentro dos limites das janelas de contexto ou para processar documentos extensos de forma eficiente. Alguns profissionais estão a utilizar modelos especializados especificamente para a compressão do contexto e a síntese do histórico das conversas.


## Considerações exploratórias sobre engenharia de contexto

Ao explorarmos a área emergente da engenharia de contexto, há várias considerações a ter em conta ao trabalhar com implementações MCP. Não são boas práticas prescritivas, mas sim áreas de exploração que poderão trazer melhorias ao seu caso de utilização específico.

### Considere os seus objetivos para o contexto

Antes de implementar soluções complexas de gestão do contexto, defina claramente o que pretende alcançar:
- De que informações específicas precisa o modelo para ter êxito?
- Que informações são essenciais e quais são complementares?
- Quais são as suas limitações de desempenho (latência, limites de tokens, custos)?

### Explore abordagens de contexto em camadas

Alguns profissionais estão a obter bons resultados ao organizar o contexto em camadas conceptuais:
- **Camada central**: Informação essencial de que o modelo necessita sempre
- **Camada situacional**: Contexto específico da interação atual
- **Camada de apoio**: Informação adicional que poderá ser útil
- **Camada de contingência**: Informação acedida apenas quando necessário

### Investigue estratégias de obtenção

A eficácia do seu contexto depende frequentemente da forma como obtém a informação:
Um embedding é uma representação numérica utilizada para comparar a semelhança semântica.

- Pesquisa semântica e embeddings para encontrar informações conceptualmente relevantes
- Pesquisa baseada em palavras-chave para obter detalhes factuais específicos
- Abordagens híbridas que combinam vários métodos de obtenção
- Filtragem de metadados para restringir o âmbito com base em categorias, datas ou fontes

### Experimente manter a coerência do contexto

A estrutura e o fluxo do contexto poderão afetar a compreensão do modelo:
- Agrupar informações relacionadas
- Utilizar formatação e organização consistentes
- Manter uma ordenação lógica ou cronológica, quando apropriado
- Evitar informações contraditórias

### Pondere as contrapartidas das arquiteturas multiagente

Embora as arquiteturas multiagente sejam populares em muitas estruturas de IA, implicam desafios significativos para a gestão do contexto:
- A fragmentação do contexto pode originar decisões inconsistentes entre agentes
- O processamento paralelo pode introduzir conflitos difíceis de resolver
- A sobrecarga de comunicação entre agentes pode anular os ganhos de desempenho
- É necessária uma gestão complexa do estado para manter a coerência

Em muitos casos, uma abordagem de agente único com uma gestão abrangente do contexto poderá produzir resultados mais fiáveis do que vários agentes especializados com contexto fragmentado.

### Desenvolva métodos de avaliação

Para melhorar a engenharia de contexto ao longo do tempo, considere como irá medir o êxito:
- Testes/A/B de diferentes estruturas de contexto
- Acompanhar a utilização de tokens e os tempos de resposta
- Acompanhar a satisfação dos utilizadores e as taxas de conclusão de tarefas
- Analisar quando e por que motivo as estratégias de contexto falham

Estas considerações representam áreas de exploração ativas no domínio da engenharia de contexto. À medida que a área amadurece, é provável que surjam padrões e práticas mais definitivos.

## Medir a eficácia do contexto: uma estrutura em evolução

À medida que a engenharia de contexto emerge como conceito, os profissionais começam a explorar como poderemos medir a sua eficácia. Ainda não existe uma estrutura estabelecida, mas estão a ser ponderadas várias métricas que poderão orientar o trabalho futuro.

### Potenciais dimensões de avaliação


#### 1. Considerações sobre a eficiência da entrada

- **Rácio entre contexto e resposta**: De quanto contexto se precisa em relação à dimensão da resposta?
- **Utilização de tokens**: Que percentagem dos tokens de contexto fornecidos parece influenciar a resposta?
- **Redução do contexto**: Com que eficácia podemos comprimir informação em bruto?

#### 2. Considerações de desempenho

- **Impacto na latência**: Como é que a gestão do contexto afeta o tempo de resposta?
- **Economia de tokens**: Estamos a otimizar eficazmente a utilização de tokens?
- **Precisão da recuperação**: Qual é a relevância da informação recuperada?
- **Utilização de recursos**: Que recursos computacionais são necessários?

#### 3. Considerações de qualidade

- **Relevância da resposta**: Em que medida a resposta responde à consulta?
- **Precisão factual**: A gestão do contexto melhora a correção factual?
- **Consistência**: As respostas são consistentes em consultas semelhantes?
- **Taxa de alucinações**: Um contexto melhor reduz as alucinações do modelo?

#### 4. Considerações sobre a experiência do utilizador

- **Taxa de perguntas de seguimento**: Com que frequência os utilizadores precisam de esclarecimentos?
- **Conclusão de tarefas**: Os utilizadores conseguem atingir os seus objetivos?
- **Indicadores de satisfação**: Como avaliam os utilizadores a sua experiência?

### Abordagens exploratórias à medição

Ao experimentar a engenharia de contexto em implementações MCP, considere estas abordagens exploratórias:

1. **Comparações de referência**: Estabeleça uma referência com abordagens simples ao contexto antes de testar métodos mais sofisticados

2. **Alterações incrementais**: Altere um aspeto da gestão do contexto de cada vez para isolar os seus efeitos

3. **Avaliação centrada no utilizador**: Combine métricas quantitativas com comentários qualitativos dos utilizadores

4. **Análise de falhas**: Analise os casos em que as estratégias de contexto falham para compreender possíveis melhorias

5. **Avaliação multidimensional**: Tenha em conta os compromissos entre eficiência, qualidade e experiência do utilizador

Esta abordagem experimental e multifacetada à medição está alinhada com a natureza emergente da engenharia de contexto.

## Considerações finais

A engenharia de contexto é uma área de exploração emergente que poderá revelar-se central para aplicações MCP eficazes. Ao ponderar cuidadosamente a forma como a informação flui pelo seu sistema, poderá criar experiências de IA mais eficientes, precisas e valiosas para os utilizadores.

As técnicas e abordagens apresentadas neste módulo representam ideias iniciais nesta área, não práticas estabelecidas. A engenharia de contexto poderá vir a tornar-se uma disciplina mais definida à medida que as capacidades da IA evoluem e a nossa compreensão se aprofunda. Por enquanto, a experimentação aliada a uma medição cuidadosa parece ser a abordagem mais produtiva.

## Possíveis direções futuras

A área da engenharia de contexto ainda está numa fase inicial, mas estão a surgir várias direções promissoras:

- Os princípios da engenharia de contexto poderão ter um impacto significativo no desempenho dos modelos, na eficiência, na experiência do utilizador e na fiabilidade
- As abordagens de thread único com uma gestão abrangente do contexto poderão superar as arquiteturas multiagente em muitos casos de utilização
- Os modelos especializados de compressão de contexto poderão tornar-se componentes padrão nos pipelines de IA
- A tensão entre a abrangência do contexto e os limites de tokens deverá impulsionar a inovação na gestão do contexto
- À medida que os modelos se tornam mais capazes de comunicar de forma eficiente e semelhante à humana, a verdadeira colaboração multiagente poderá tornar-se mais viável
- As implementações MCP poderão evoluir para padronizar padrões de gestão do contexto que resultem da experimentação atual

O diagrama seguinte ilustra um ciclo: a exploração conduz a padrões emergentes,
a validação conduz a práticas estabelecidas, a aplicação conduz a novos desafios,
e a inovação conduz novamente à exploração.

```mermaid
graph TD
    A[Early Explorations] -->|Experimentation| B[Emerging Patterns]
    B -->|Validation| C[Established Practices]
    C -->|Application| D[New Challenges]
    D -->|Innovation| A
    
    style A fill:#AED6F1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style B fill:#A9DFBF,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style C fill:#F4D03F,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
    style D fill:#F5B7B1,stroke:#000000,stroke-width:2px,color:#000000,font-weight:bold
```

## Recursos

### Recursos oficiais do MCP
- [Site do Model Context Protocol](https://modelcontextprotocol.io/)
- [Especificação do Model Context Protocol](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [Documentação do MCP](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [SDK de MCP para Python](https://github.com/modelcontextprotocol/python-sdk)
- [SDK de MCP para TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Ferramenta de teste visual para servidores MCP

### Artigos sobre engenharia de contexto
- [Não crie sistemas multiagente: princípios da engenharia de contexto](https://cognition.ai/blog/dont-build-multi-agents) - Perspetivas de Walden Yan sobre os princípios da engenharia de contexto
- [Um guia prático para criar agentes](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - Guia da OpenAI para uma conceção eficaz de agentes
- [Criar agentes eficazes](https://www.anthropic.com/engineering/building-effective-agents) - Abordagem da Anthropic ao desenvolvimento de agentes

### Investigação relacionada
- [Aumento dinâmico da recuperação para modelos de linguagem de grande dimensão](https://arxiv.org/abs/2310.01487) - Investigação sobre abordagens de recuperação dinâmica
- [Perdido no meio: como os modelos de linguagem utilizam contextos longos](https://arxiv.org/abs/2307.03172) - Investigação importante sobre padrões de processamento do contexto
- [Geração hierárquica de imagens condicionada por texto com latentes CLIP](https://arxiv.org/abs/2204.06125) - Artigo sobre o DALL-E 2 com perspetivas sobre a estruturação do contexto
- [Explorar o papel do contexto nas arquiteturas de modelos de linguagem de grande dimensão](https://aclanthology.org/2023.findings-emnlp.124/) - Investigação recente sobre a gestão do contexto
- [Colaboração multiagente: uma análise](https://arxiv.org/abs/2304.03442) - Investigação sobre sistemas multiagente e os seus desafios

### Recursos adicionais
- [Gerir o histórico das conversas e as janelas de contexto](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: seleção dinâmica de comunidades](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Documentação do Semantic Kernel](https://github.com/microsoft/semantic-kernel)
- [Toolkit do Microsoft Foundry para Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## O que se segue 

**Anterior:** [Integração de agentes do Foundry](../mcp-foundry-agent-integration/README.md) ·
**Seguinte:** [Transporte personalizado do MCP](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->