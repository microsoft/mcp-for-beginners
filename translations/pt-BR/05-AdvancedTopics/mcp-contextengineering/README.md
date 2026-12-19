# Engenharia de contexto no ecossistema MCP

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Os exemplos executáveis de contexto usam Python **3.13.17** e o
`mcp` SDK **2.3.0**, fixado em [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avançado · Duração estimada: 60–120 minutos**, sem incluir a configuração, os downloads
e o provisionamento na nuvem. Conclua o [Módulo 09](../../09-CaseStudy/README.md)
e a [lição sobre contexto explícito](../mcp-root-contexts/README.md).
A tokenização divide o texto em unidades processadas pelo modelo; os tokens nem sempre
correspondem individualmente às palavras.

O MCP não persiste uma conversa implicitamente nem inicializa uma sessão de protocolo.
Passe o contexto selecionado nos argumentos das ferramentas ou nos URIs dos recursos e use identificadores autorizados,
gerados pelo servidor, para o estado da aplicação entre chamadas. A
[lição sobre contexto explícito](../mcp-root-contexts/README.md) apresenta alternativas
ao Roots obsoleto. Os logs operacionais devem ser enviados ao stderr ou ao
OpenTelemetry, em vez de usar o recurso Logging obsoleto do protocolo.

## Visão geral

A engenharia de contexto é um conceito emergente no campo da IA que explora como as informações são estruturadas, fornecidas e mantidas durante as interações entre clientes e serviços de IA. À medida que o ecossistema do Protocolo de Contexto de Modelo (MCP) evolui, entender como gerenciar o contexto de forma eficaz torna-se cada vez mais importante. Este módulo apresenta o conceito de engenharia de contexto e explora suas possíveis aplicações em implementações do MCP.

## Objetivos de aprendizagem

Ao final deste módulo, você será capaz de:

- Compreender o conceito emergente de engenharia de contexto e seu possível papel em aplicações MCP
- Identificar os principais desafios do gerenciamento de contexto abordados pelo design do protocolo MCP
- Explorar técnicas para melhorar o desempenho do modelo por meio de um gerenciamento de contexto mais eficaz
- Considerar abordagens para medir e avaliar a eficácia do contexto
- Aplicar esses conceitos emergentes para aprimorar experiências de IA por meio da estrutura MCP

## Introdução à engenharia de contexto

A engenharia de contexto é um conceito emergente voltado ao design e ao gerenciamento deliberados do fluxo de informações entre usuários, aplicações e modelos de IA. Ao contrário de áreas consolidadas, como a engenharia de prompts, a engenharia de contexto ainda está sendo definida por profissionais que trabalham para resolver os desafios específicos de fornecer aos modelos de IA as informações certas no momento certo.

À medida que os grandes modelos de linguagem (LLMs) evoluíram, a importância do contexto tornou-se cada vez mais evidente. A qualidade, a relevância e a estrutura do contexto que fornecemos afetam diretamente as respostas do modelo. A engenharia de contexto explora essa relação e busca desenvolver princípios para o gerenciamento eficaz do contexto.

> “Em 2025, os modelos disponíveis são extremamente inteligentes. Mas nem mesmo o ser humano mais inteligente consegue fazer seu trabalho com eficácia sem o contexto do que lhe pedem para fazer... ‘Engenharia de contexto’ é o próximo nível da engenharia de prompts. Trata-se de fazer isso automaticamente em um sistema dinâmico.” — Walden Yan, Cognition AI

A engenharia de contexto pode abranger:

1. **Seleção de contexto**: Determinar quais informações são relevantes para uma determinada tarefa
2. **Estruturação do contexto**: Organizar as informações para maximizar a compreensão do modelo
3. **Fornecimento do contexto**: Otimizar como e quando as informações são enviadas aos modelos
4. **Manutenção do contexto**: Gerenciar o estado e a evolução do contexto ao longo do tempo
5. **Avaliação do contexto**: Medir e aprimorar a eficácia do contexto

Essas áreas de foco são particularmente relevantes para o ecossistema MCP, que oferece uma maneira padronizada para as aplicações fornecerem contexto aos LLMs.


## A perspectiva da jornada do contexto

Uma maneira de visualizar a engenharia de contexto é acompanhar o percurso das informações por um sistema MCP:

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

### Principais etapas da jornada do contexto:

1. **Entrada do usuário**: Informações brutas fornecidas pelo usuário (texto, imagens, documentos)
2. **Montagem do contexto**: Combinar a entrada do usuário com o contexto do sistema, o histórico da conversa e outras informações recuperadas
3. **Processamento pelo modelo**: O modelo de IA processa o contexto reunido
4. **Geração da resposta**: O modelo produz respostas com base no contexto fornecido
5. **Gerenciamento do estado**: O sistema atualiza seu estado interno com base na interação

Essa perspectiva destaca a natureza dinâmica do contexto nos sistemas de IA e levanta questões importantes sobre a melhor forma de gerenciar as informações em cada etapa.

## Princípios emergentes da engenharia de contexto

À medida que a área da engenharia de contexto toma forma, alguns princípios iniciais começam a surgir entre os profissionais. Esses princípios podem ajudar a orientar as escolhas de implementação do MCP:

### Princípio 1: Compartilhe contexto relevante e autorizado

Mantenha as evidências necessárias para uma decisão consistentes entre os componentes
autorizados a tomar essa decisão. Não compartilhe históricos completos, credenciais
ou documentos privados apenas para evitar a fragmentação. Selecione evidências relevantes,
preserve sua origem e aplique as permissões de cada destinatário.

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

Em aplicações MCP, passe conjuntos explícitos de evidências entre limites
autorizados. A consistência não se sobrepõe ao princípio do menor privilégio.

### Princípio 2: Reconheça que as ações envolvem decisões implícitas

Cada ação tomada por um modelo incorpora decisões implícitas sobre como interpretar o contexto. Quando vários componentes agem com base em contextos diferentes, essas decisões implícitas podem entrar em conflito e levar a resultados inconsistentes.

Este princípio tem implicações importantes para aplicações MCP:
- Prefira o processamento linear de tarefas complexas à execução paralela com contexto fragmentado
- Forneça a cada ponto de decisão as informações relevantes que ele tem autorização para ler
- Preserve decisões anteriores e identificadores de origem sem encaminhar segredos

### Princípio 3: Equilibre a profundidade do contexto com as limitações da janela

À medida que conversas e processos se alongam, as janelas de contexto acabam ficando cheias. A engenharia de contexto eficaz explora abordagens para gerenciar essa tensão entre um contexto abrangente e as limitações técnicas.

Entre as possíveis abordagens em exploração estão:
- Compactação do contexto que mantém as informações essenciais e reduz o uso de tokens
- Carregamento progressivo do contexto com base na relevância para as necessidades atuais
- Resumo de interações anteriores, preservando decisões e fatos importantes

## Desafios do contexto e design do protocolo MCP

O Protocolo de Contexto de Modelo (MCP) foi projetado levando em conta os desafios específicos do gerenciamento de contexto. Entender esses desafios ajuda a explicar aspectos importantes do design do protocolo MCP:


### Desafio 1: Limitações da janela de contexto
A maioria dos modelos de IA tem janelas de contexto de tamanho fixo, o que limita a quantidade de informações que podem processar de uma só vez.

**Resposta do design do MCP:** 
- O protocolo oferece suporte a contextos estruturados e baseados em recursos, que podem ser referenciados com eficiência
- Os recursos podem ser paginados e carregados progressivamente

### Desafio 2: Determinação da relevância
É difícil determinar quais informações são mais relevantes para incluir no contexto.

**Resposta do design do MCP:**
- As ferramentas flexíveis permitem a recuperação dinâmica de informações conforme a necessidade
- Os prompts estruturados permitem organizar o contexto de maneira consistente

### Desafio 3: Persistência do contexto
Gerenciar o estado entre interações exige o acompanhamento cuidadoso do contexto.

**Resposta do design do MCP:**
- Não há sessão de protocolo nem histórico de conversa implícitos
- O estado explícito da aplicação é passado como argumentos ou identificadores autorizados
- Nova autorização, expiração e revogação ao resolver um identificador armazenado

### Desafio 4: Contexto multimodal
Diferentes tipos de dados (texto, imagens, dados estruturados) exigem tratamentos diferentes.

**Resposta do design do MCP:**
- O design do protocolo acomoda vários tipos de conteúdo
- Representação padronizada de informações multimodais

### Desafio 5: Segurança e privacidade
O contexto geralmente contém informações confidenciais que precisam ser protegidas.

**Resposta do design do MCP:**
- Limites claros entre as responsabilidades do cliente e do servidor
- Opções de processamento local para minimizar a exposição de dados

Entender esses desafios e como o MCP os aborda é uma base para explorar técnicas mais avançadas de engenharia de contexto.

## Abordagens emergentes de engenharia de contexto

À medida que a área da engenharia de contexto se desenvolve, várias abordagens promissoras estão surgindo. Elas representam o pensamento atual, e não práticas recomendadas consolidadas, e provavelmente evoluirão conforme ganharmos mais experiência com implementações do MCP.

### 1. Processamento linear em fluxo único

Em contraste com arquiteturas multiagente que distribuem o contexto, alguns profissionais estão descobrindo que o processamento linear em fluxo único produz resultados mais consistentes. Isso está de acordo com o princípio de manter um contexto unificado.
O diagrama a seguir mostra uma tarefa passando por três etapas sequenciais de processamento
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

O processamento linear permite que cada etapa receba os resultados da etapa anterior. Se ele
é mais confiável ou eficiente que o processamento paralelo depende da tarefa;
compare as duas abordagens usando o mesmo conjunto de avaliação.

### 2. Divisão e priorização do contexto

Dividir contextos grandes em partes gerenciáveis e priorizar o que é mais importante.

Comece pelo servidor de contexto executável [de contexto](../../../../05-AdvancedTopics/samples/advanced_server.py) e pelo
[cliente](../../../../05-AdvancedTopics/samples/advanced_client.py). O servidor expõe um catálogo com lista de permissões e um modelo de recurso de documentos; o cliente seleciona um documento e
passa um identificador explícito entre chamadas de ferramentas. O recurso de exemplo não implementa divisão em partes, classificação nem geração.
Para um corpus maior, autorize os documentos antes de classificá-los, divida-os em

partes limitadas, classifique-as em relação à consulta e mantenha os identificadores de origem ao
reunir o contexto selecionado. Meça a recuperação e o uso de tokens com base em um
conjunto de avaliação fixo. Essa é uma lógica de recuperação da aplicação, não uma
funcionalidade do MCP. Compartilhe apenas contexto relevante e autorizado, não todos os
documentos disponíveis.
De

From `05-AdvancedTopics`, execute o exemplo:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

O recurso de exemplo usa documentos locais públicos; não consulta um índice de recuperação
ativo nem avalia a saída do modelo. Para avaliar esses aspectos separadamente, configure os
provedores e compare os resultados com um conjunto de dados de avaliação.

Verifique se a saída contém as entradas do catálogo `security` e `weather`, seguidas
pelo documento meteorológico selecionado e por um resumo para iniciantes. O identificador de contexto
faz referência ao estado mantido pelo servidor; não é uma credencial nem uma sessão de protocolo.
Se o cliente não conseguir importar `mcp`, ative o ambiente a partir de
[configuração do módulo](../README.md#run-and-validate) e execute novamente.

Faça esta verificação: se a pergunta for sobre o clima, qual recurso de exemplo você deve
selecionar e deve enviar o catálogo inteiro como contexto privado? Selecione
`weather` e envie somente informações relevantes e autorizadas. O catálogo é
sintético; selecioná-lo não comprova a qualidade de um sistema de recuperação ativo.

### 3. Carregamento progressivo do contexto

Carregar o contexto progressivamente conforme necessário, em vez de carregá-lo todo de uma vez.
No diagrama a seguir, uma aplicação envia uma solicitação inicial, o servidor
consulta o modelo usando um contexto mínimo e, se necessário, acrescenta contexto antes
de retornar uma resposta final ao usuário.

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

O carregamento progressivo do contexto começa com um contexto mínimo e só o expande quando necessário. Isso pode reduzir significativamente o uso de tokens em consultas simples, mantendo a capacidade de lidar com perguntas complexas.

### 4. Compactação e resumo do contexto

Reduzir o tamanho do contexto preservando as informações essenciais.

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

A compactação do contexto se concentra em:
- Remover informações redundantes
- Resumir conteúdo extenso
- Extrair fatos e detalhes importantes
- Preservar elementos essenciais do contexto
- Otimizar o uso de tokens

Essa abordagem pode ser particularmente valiosa para manter conversas longas dentro das janelas de contexto ou processar documentos grandes com eficiência. Alguns profissionais estão usando modelos especializados especificamente para compactar o contexto e resumir o histórico de conversas.


## Considerações exploratórias sobre engenharia de contexto

Ao explorar a área emergente da engenharia de contexto, vale ter em mente várias considerações ao trabalhar com implementações do MCP. Não são práticas recomendadas prescritivas, mas áreas de exploração que podem trazer melhorias para seu caso de uso específico.

### Considere seus objetivos para o contexto

Antes de implementar soluções complexas de gerenciamento de contexto, defina claramente o que você está tentando alcançar:
- De quais informações específicas o modelo precisa para ter sucesso?
- Quais informações são essenciais e quais são complementares?
- Quais são suas restrições de desempenho (latência, limites de tokens, custos)?

### Explore abordagens de contexto em camadas

Alguns profissionais estão obtendo bons resultados ao organizar o contexto em camadas conceituais:
- **Camada central**: Informações essenciais de que o modelo sempre precisa
- **Camada situacional**: Contexto específico da interação atual
- **Camada de apoio**: Informações adicionais que podem ser úteis
- **Camada de contingência**: Informações acessadas somente quando necessário

### Investigue estratégias de recuperação

A eficácia do seu contexto geralmente depende de como você recupera as informações:
Um embedding é uma representação numérica usada para comparar a similaridade semântica.

- Busca semântica e embeddings para encontrar informações conceitualmente relevantes
- Busca por palavras-chave para encontrar detalhes factuais específicos
- Abordagens híbridas que combinam vários métodos de recuperação
- Filtragem de metadados para restringir o escopo com base em categorias, datas ou fontes

### Experimente a coerência do contexto

A estrutura e o fluxo do contexto podem afetar a compreensão do modelo:
- Agrupar informações relacionadas
- Usar formatação e organização consistentes
- Manter uma ordem lógica ou cronológica quando apropriado
- Evitar informações contraditórias

### Pondere as compensações das arquiteturas multiagente

Embora as arquiteturas multiagente sejam populares em muitas estruturas de IA, elas trazem desafios significativos para o gerenciamento de contexto:
- A fragmentação do contexto pode levar a decisões inconsistentes entre agentes
- O processamento paralelo pode introduzir conflitos difíceis de conciliar
- A sobrecarga de comunicação entre agentes pode anular os ganhos de desempenho
- É necessário um gerenciamento complexo do estado para manter a coerência

Em muitos casos, uma abordagem com um único agente e gerenciamento abrangente de contexto pode produzir resultados mais confiáveis do que vários agentes especializados com contexto fragmentado.

### Desenvolva métodos de avaliação

Para aprimorar a engenharia de contexto ao longo do tempo, considere como medirá o sucesso:
- Teste A/B de diferentes estruturas de contexto
- Monitore o uso de tokens e os tempos de resposta
- Acompanhe a satisfação dos usuários e as taxas de conclusão de tarefas
- Analise quando e por que as estratégias de contexto falham

Essas considerações representam áreas de exploração ativas no campo da engenharia de contexto. À medida que a área amadurecer, provavelmente surgirão padrões e práticas mais definitivos.

## Medição da eficácia do contexto: uma estrutura em evolução

À medida que a engenharia de contexto emerge como conceito, os profissionais começam a explorar como podemos medir sua eficácia. Ainda não existe uma estrutura estabelecida, mas várias métricas estão sendo consideradas e podem ajudar a orientar trabalhos futuros.

### Possíveis dimensões de medição


#### 1. Considerações sobre a eficiência da entrada

- **Proporção entre contexto e resposta**: Quanto contexto é necessário em relação ao tamanho da resposta?
- **Utilização de tokens**: Qual porcentagem dos tokens de contexto fornecidos parece influenciar a resposta?
- **Redução de contexto**: Com que eficácia podemos compactar informações brutas?

#### 2. Considerações sobre desempenho

- **Impacto na latência**: Como o gerenciamento de contexto afeta o tempo de resposta?
- **Economia de tokens**: Estamos otimizando o uso de tokens de forma eficaz?
- **Precisão da recuperação**: Quão relevantes são as informações recuperadas?
- **Utilização de recursos**: Quais recursos computacionais são necessários?

#### 3. Considerações sobre qualidade

- **Relevância da resposta**: Em que medida a resposta atende à consulta?
- **Precisão factual**: O gerenciamento de contexto melhora a correção factual?
- **Consistência**: As respostas são consistentes em consultas semelhantes?
- **Taxa de alucinação**: Um contexto melhor reduz as alucinações do modelo?

#### 4. Considerações sobre a experiência do usuário

- **Taxa de perguntas de acompanhamento**: Com que frequência os usuários precisam de esclarecimentos?
- **Conclusão de tarefas**: Os usuários conseguem atingir seus objetivos?
- **Indicadores de satisfação**: Como os usuários avaliam a experiência?

### Abordagens exploratórias de medição

Ao experimentar a engenharia de contexto em implementações de MCP, considere estas abordagens exploratórias:

1. **Comparações com uma linha de base**: Estabeleça uma linha de base com abordagens simples de contexto antes de testar métodos mais sofisticados

2. **Mudanças incrementais**: Altere um aspecto do gerenciamento de contexto por vez para isolar seus efeitos

3. **Avaliação centrada no usuário**: Combine métricas quantitativas com feedback qualitativo dos usuários

4. **Análise de falhas**: Examine os casos em que as estratégias de contexto falham para identificar possíveis melhorias

5. **Avaliação multidimensional**: Considere as compensações entre eficiência, qualidade e experiência do usuário

Essa abordagem experimental e multifacetada de medição está alinhada à natureza emergente da engenharia de contexto.

## Considerações finais

A engenharia de contexto é uma área emergente de exploração que pode se tornar central para aplicações MCP eficazes. Ao considerar cuidadosamente como as informações fluem pelo seu sistema, você pode criar experiências de IA potencialmente mais eficientes, precisas e valiosas para os usuários.

As técnicas e abordagens apresentadas neste módulo representam ideias iniciais nessa área, não práticas consolidadas. A engenharia de contexto pode se desenvolver como uma disciplina mais definida à medida que os recursos de IA evoluírem e nosso entendimento se aprofundar. Por enquanto, a experimentação combinada com uma medição cuidadosa parece ser a abordagem mais produtiva.

## Possíveis direções futuras

A engenharia de contexto ainda está em seus estágios iniciais, mas algumas direções promissoras estão surgindo:

- Os princípios da engenharia de contexto podem ter um impacto significativo no desempenho dos modelos, na eficiência, na experiência do usuário e na confiabilidade
- Abordagens de thread única com gerenciamento abrangente de contexto podem superar arquiteturas multiagente em muitos casos de uso
- Modelos especializados de compactação de contexto podem se tornar componentes padrão em pipelines de IA
- A tensão entre a completude do contexto e os limites de tokens provavelmente impulsionará a inovação no tratamento de contexto
- À medida que os modelos se tornarem mais capazes de se comunicar de forma eficiente e semelhante à humana, a verdadeira colaboração multiagente poderá se tornar mais viável
- As implementações de MCP podem evoluir para padronizar padrões de gerenciamento de contexto que surjam da experimentação atual

O diagrama a seguir ilustra um ciclo: a exploração leva a padrões emergentes
; a validação, a práticas estabelecidas; a aplicação, a novos desafios;
e a inovação leva de volta à exploração.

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
- [SDK do MCP para Python](https://github.com/modelcontextprotocol/python-sdk)
- [SDK do MCP para TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Ferramenta visual para testar servidores MCP

### Artigos sobre engenharia de contexto
- [Não crie sistemas multiagente: princípios da engenharia de contexto](https://cognition.ai/blog/dont-build-multi-agents) - Ideias de Walden Yan sobre os princípios da engenharia de contexto
- [Um guia prático para criar agentes](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - Guia da OpenAI sobre o projeto eficaz de agentes
- [Criando agentes eficazes](https://www.anthropic.com/engineering/building-effective-agents) - Abordagem da Anthropic para o desenvolvimento de agentes

### Pesquisas relacionadas
- [Aumento dinâmico da recuperação para modelos de linguagem grandes](https://arxiv.org/abs/2310.01487) - Pesquisa sobre abordagens de recuperação dinâmica
- [Perdidos no meio: como os modelos de linguagem usam contextos longos](https://arxiv.org/abs/2307.03172) - Pesquisa importante sobre padrões de processamento de contexto
- [Geração hierárquica de imagens condicionada por texto com latentes CLIP](https://arxiv.org/abs/2204.06125) - Artigo sobre o DALL-E 2 com ideias sobre estruturação de contexto
- [Explorando o papel do contexto nas arquiteturas de modelos de linguagem grandes](https://aclanthology.org/2023.findings-emnlp.124/) - Pesquisa recente sobre tratamento de contexto
- [Colaboração multiagente: uma visão geral](https://arxiv.org/abs/2304.03442) - Pesquisa sobre sistemas multiagente e seus desafios

### Recursos adicionais
- [Gerenciar o histórico da conversa e as janelas de contexto](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: seleção dinâmica de comunidades](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Documentação do Semantic Kernel](https://github.com/microsoft/semantic-kernel)
- [Kit de ferramentas do Microsoft Foundry para Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## O que vem a seguir 

**Anterior:** [Integração de agentes do Foundry](../mcp-foundry-agent-integration/README.md) ·
**Próximo:** [Transporte personalizado do MCP](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->