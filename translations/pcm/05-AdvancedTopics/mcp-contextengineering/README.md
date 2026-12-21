# Context engineering insida MCP ecosystem

Dis lesson dey target [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Di executable context examples dey use Python **3.13.17** and di official
`mcp` SDK **2.3.0**, wey dem pin for [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Stage 5 · Advanced · Estimated 60–120 minutes**, wey no include setup, downloads,
and cloud provisioning. Complete [Module 09](../../09-CaseStudy/README.md)
and di [explicit-context lesson](../mcp-root-contexts/README.md).
Tokenization dey split text into units wey model dey process; tokens no always
match words one-to-one.

MCP no dey save conversation or start protocol session by default.
Pass selected context for tool arguments or resource URIs, and use authorized,
handles wey server create for application state wey dey continue across calls. Di
[explicit-context lesson](../mcp-root-contexts/README.md) show other options
instead of Roots wey don obsolete. Operational logs dey go stderr or
OpenTelemetry instead of protocol Logging capability wey don obsolete.

## Overview

Context engineering na new idea for AI space wey dey look how dem dey arrange, deliver, and maintain information throughout interactions between clients and AI services. As di Model Context Protocol (MCP) ecosystem dey develop, e dey more important to sabi how to manage context well. Dis module go introduce di idea of context engineering and look into how people fit use am for MCP implementations.

## Learning Objectives

By di time wey you finish dis module, you go fit:

- Understand di new idea of context engineering and how e fit play role for MCP applications
- Identify important challenges for context management wey MCP protocol design dey address
- Explore techniques to improve model performance through better context handling
- Consider ways to measure and evaluate how effective context be
- Use dis new ideas to improve AI experiences through MCP framework

## Introduction to Context Engineering

Context engineering na new idea wey focus on how to deliberately design and manage information flow between users, applications, and AI models. Unlike established fields like prompt engineering, practitioners still dey define context engineering as dem dey work to solve di special challenges of giving AI models di correct information for di correct time.

As large language models (LLMs) don develop, di importance of context don dey clear more and more. Di quality, relevance, and structure of di context wey we provide dey directly affect model outputs. Context engineering dey explore dis relationship and try to develop principles for effective context management.

> "For 2025, di models wey dey around dey extremely intelligent. But even di smartest human no go fit do dem work well without di context of wetin dem ask dem to do... 'Context engineering' na di next level of prompt engineering. Na about to do dis automatically inside dynamic system." — Walden Yan, Cognition AI

Context engineering fit include:

1. **Context Selection**: Decide which information matter for particular task
2. **Context Structuring**: Arrange information so model go understand am well
3. **Context Delivery**: Improve how and when dem dey send information to models
4. **Context Maintenance**: Manage context state and how e dey change over time
5. **Context Evaluation**: Measure and improve how effective context be

Dis focus areas matter especially for MCP ecosystem, wey dey provide standard way for applications to give LLMs context.


## The Context Journey Perspective

One way to picture context engineering na to follow di journey wey information dey take through MCP system:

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

### Important Stages for di Context Journey:

1. **User Input**: Raw information from user (text, images, documents)
2. **Context Assembly**: Combine user input with system context, conversation history, and other information wey dem retrieve
3. **Model Processing**: Di AI model dey process di context wey dem assemble
4. **Response Generation**: Di model dey produce output based on di context wey dem provide
5. **State Management**: Di system dey update im internal state based on di interaction

Dis perspective show say context for AI systems dey change, and e raise important questions about di best way to manage information for each stage.

## New Principles for Context Engineering

As context engineering dey take shape as field, some early principles don begin come from practitioners. Dis principles fit help guide MCP implementation choices:

### Principle 1: Share context wey relevant and authorized

Make sure say di evidence wey dem need to make decision dey consistent across di components
wey get authorization to make dat decision. No share complete histories, credentials,
or private documents just to prevent fragmentation. Choose evidence wey relevant,
keep im source information, and enforce each recipient permissions.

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

For MCP applications, pass clear evidence bundles between authorized
boundaries. Consistency no dey cancel least privilege.

### Principle 2: Know Say Actions Get Implicit Decisions

Each action wey model take carry implicit decisions about how to interpret di context. Wen different components act based on different contexts, dis implicit decisions fit clash and cause results wey no consistent.

Dis principle get important effects for MCP applications:
- Prefer make complex tasks dey process one after another instead of parallel execution wey context dey fragmented
- Give each decision point di relevant information wey e get permission to read
- Keep earlier decisions and source identifiers, but no forward secrets

### Principle 3: Balance Context Depth with Window Limitations

As conversations and processes dey get longer, context windows go eventually full. Effective context engineering dey explore ways to manage di tension between complete context and technical limitations.

Some approaches wey people dey explore include:
- Compress context to keep important information while reducing token use
- Load context gradually based on how relevant e be to current needs
- Summarize previous interactions while keeping important decisions and facts

## Context Challenges and MCP Protocol Design

Di Model Context Protocol (MCP) dem design am with awareness of di special challenges of context management. To understand dis challenges go help explain important parts of MCP protocol design:


### Challenge 1: Context Window Limitations
Most AI models get fixed context window sizes, wey limit how much information dem fit process at once.

**MCP Design Response:** 
- Di protocol support structured, resource-based context wey dem fit reference easily
- Dem fit paginate resources and load dem gradually

### Challenge 2: Relevance Determination
E hard to decide which information dey most relevant to include for context.

**MCP Design Response:**
- Flexible tools dey allow dynamic information retrieval based on need
- Structured prompts dey make context arrangement consistent

### Challenge 3: Context Persistence
To manage state across interactions, dem need to track context carefully.

**MCP Design Response:**
- No protocol session or conversation history by default
- Pass explicit application state as arguments or authorized handles
- Reauthorize, set expiry, and revoke access wen resolving stored handle

### Challenge 4: Multi-Modal Context
Different data types (text, images, structured data) need different handling.

**MCP Design Response:**
- Protocol design fit handle different content types
- Standard way to represent multi-modal information

### Challenge 5: Security and Privacy
Context often get sensitive information wey dem must protect.

**MCP Design Response:**
- Clear boundaries between client and server responsibilities
- Local processing options to reduce data exposure

To understand dis challenges and how MCP dey address dem, na good foundation to explore more advanced context engineering techniques.

## New Context Engineering Approaches

As context engineering dey develop as field, several promising approaches dey emerge. Dis na current ideas, no be established best practices, and dem go likely change as we gain more experience with MCP implementations.

### 1. Single-Threaded Linear Processing

Unlike multi-agent architectures wey dey distribute context, some practitioners don find say single-threaded linear processing dey produce more consistent results. Dis match di principle of keeping context unified.
Di diagram below show task wey dey pass through three processing steps
one after another before e produce result.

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

Linear processing allow each step to receive di results from di step before am. Whether e
more reliable or efficient pass parallel processing depend on di task;
compare both approaches with di same evaluation set.

### 2. Context Chunking and Prioritization

Break big context into manageable pieces and put di most important ones first.

Start with di runnable [context server](../../../../05-AdvancedTopics/samples/advanced_server.py) and
[client](../../../../05-AdvancedTopics/samples/advanced_client.py). Di server dey expose allowlisted
catalog and document resource template; di client dey select document and
pass clear handle between tool calls. Di fixture no dey implement chunking, ranking, or generation.

For bigger corpus, authorize documents before ranking, split dem into
chunks wey get limit, rank dem against di query, and keep source identifiers wen
you dey put di selected context together. Measure recall and token use against
fixed evaluation set. Dis na application retrieval logic, no be MCP
capability. Share only context wey relevant and authorized, no be every
document wey dey available.

From `05-AdvancedTopics`, run di example:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Di fixture dey use public local documents; e no dey search live retrieval
index or evaluate model output. To assess dem separately, set up di
providers and compare results against evaluation dataset.

Check di output for di catalog entries `security` and `weather`, then
di selected weather document and beginner brief. Di context handle dey point to state wey server hold; e no be credential or protocol session.
Di context handle dey point to state wey server hold; e no be credential or protocol session.
If di client no fit import `mcp`, activate di environment from di
[module setup](../README.md#run-and-validate) and run am again.

Try dis check: if di question dey about weather, which fixture you suppose
select, and you suppose send di whole catalog as private context? Select
`weather` and send only information wey relevant and authorized. Di catalog na
synthetic; to select am no prove say live retrieval system dey work well.

### 3. Progressive Context Loading

Load context bit by bit as e dey needed instead of all at once.
For di diagram below, application dey send initial request, di server
dey ask di model with minimal context, and if e need am, e add context before
e return final response to user.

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

Progressive context loading dey start with minimal context and dey expand am only wen necessary. Dis fit reduce token use plenty for simple questions, while still allowing system to handle complex questions.

### 4. Context Compression and Summarization

Reduce context size while keeping important information.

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

Context compression dey focus on:
- Remove information wey repeat
- Summarize long content
- Bring out important facts and details
- Keep critical parts of context
- Make token use efficient

Dis approach fit dey especially useful to keep long conversations inside context windows or process big documents efficiently. Some practitioners dey use special models just for context compression and to summarize conversation history.


## Things to Consider as You Explore Context Engineering

As we dey explore di new field of context engineering, e good to keep several things for mind wen you dey work with MCP implementations. Dis no be strict best practices, but areas to explore wey fit improve your specific use case.

### Think About Wetin You Want Your Context to Do

Before you implement complex context management solutions, clearly explain wetin you dey try to achieve:
- Which specific information model need to succeed?
- Which information dey essential and which one na extra?
- Wetin be your performance limits (latency, token limits, costs)?

### Explore Context Approaches with Layers

Some practitioners dey get good results by arranging context into conceptual layers:
- **Core Layer**: Important information wey model always need
- **Situational Layer**: Context wey specific to current interaction
- **Supporting Layer**: Extra information wey fit help
- **Fallback Layer**: Information wey dem access only wen dem need am

### Explore Retrieval Strategies

How effective your context be often depend on how you retrieve information:
Embedding na number-based representation wey dem dey use to compare meaning similarity.

- Semantic search and embeddings to find information wey relate by concept
- Keyword-based search for specific factual details
- Hybrid approaches wey combine different retrieval methods
- Metadata filtering to narrow scope based on categories, dates, or sources

### Test How Well Context Fit Together

Di structure and flow of your context fit affect how well model understand am:
- Group related information together
- Use consistent formatting and arrangement
- Keep logical or chronological order wen e make sense
- Avoid information wey dey contradict itself

### Consider Di Tradeoffs of Multi-Agent Architectures

Even though multi-agent architectures dey popular for many AI frameworks, dem get serious challenges for context management:
- Context fragmentation fit cause agents to make different decisions
- Parallel processing fit cause conflicts wey hard to settle
- Communication overhead between agents fit cancel out performance gains
- Dem need complex state management to keep things consistent

For many cases, single-agent approach with complete context management fit produce results wey more reliable than using several specialized agents with fragmented context.

### Develop Evaluation Methods

To improve context engineering as time dey go, consider how you go measure success:
- A/B testing different context structures
- Monitor token use and response time
- Track user satisfaction and task completion rates
- Analyze when and why context strategies dey fail

Dis considerations na active areas of exploration for context engineering. As di field dey mature, more definite patterns and practices go likely emerge.

## Measuring Context Effectiveness: Framework Wey Still Dey Develop

As context engineering dey emerge as idea, practitioners don begin explore how we fit measure how effective e be. No established framework dey yet, but people dey consider different metrics wey fit help guide future work.

### Possible Ways to Measure


#### 1. Things to Consider About Input Efficiency

- **Context-to-Response Ratio**: How much context dem need compared with di size of di response?
- **How dem dey use token**: Wetin percentage of the context tokens wey dem provide dey affect the response?
- **Context Reduction**: How well we fit compress raw information?

#### 2. Things Wey Concern Performance

- **Effect for Latency**: How context management dey affect response time?
- **Token Economy**: We dey use tokens well?
- **Retrieval Precision**: How relevant be the information wey dem retrieve?
- **Use of Resources**: Wetin computational resources dem need?

#### 3. Things Wey Concern Quality

- **Relevance of Response**: How well the response answer the question?
- **Correctness of Facts**: Context management dey make facts more correct?
- **Consistency**: Responses dey consistent for similar questions?
- **Rate of Hallucination**: Better context dey reduce the model hallucinations?

#### 4. Things Wey Concern User Experience

- **Rate of Follow-up**: How often users need make dem clarify something?
- **Complete Task**: Users dey successfully achieve wetin dem want?
- **Signs of Satisfaction**: How users dey rate their experience?

### Ways to Explore How to Measure Am

As you dey experiment with context engineering for MCP implementations, think about these ways to explore am:

1. **Compare with Baseline**: Set a baseline with simple context methods before you test more advanced methods

2. **Make Small Changes**: Change one part of context management at a time so you fit know the effect of each one

3. **Evaluation Wey Focus on Users**: Combine number-based measurements with feedback wey users give in their own words

4. **Analysis of Failure**: Check cases wey context strategies no work to understand wetin fit improve

5. **Assessment from Different Angles**: Think about the balance between efficiency, quality, and user experience

This experimental way wey look at am from many angles match the way context engineering still dey emerge.

## Final Thoughts

Context engineering na new area wey people still dey explore, and e fit become central to effective MCP applications. If you carefully consider how information dey move through your system, you fit create AI experiences wey work better, get more correct answers, and give users more value.

The techniques and methods we explain for this module na early ideas for this area, no be established practices. Context engineering fit become a more clearly defined discipline as AI abilities dey improve and we dey understand am more. For now, experimenting together with careful measurement seem to be the most useful approach.

## Possible Directions for the Future

Context engineering still dey for the early stage, but some promising directions don start to show:

- Context engineering principles fit greatly affect model performance, efficiency, user experience, and reliability
- For plenty use cases, one-thread approaches with complete context management fit perform better pass multi-agent architectures
- Specialized context compression models fit become standard parts of AI pipelines
- The tension between complete context and token limits go likely drive new ideas for how to handle context
- As models dey get better at communicating efficiently like people, true collaboration between multiple agents fit become more possible
- MCP implementations fit develop to standardize context management patterns wey come from current experiments

The diagram wey dey follow show one cycle: exploration dey lead to patterns wey dey emerge
patterns, validation dey lead to established practices, application dey lead to new challenges,
and innovation dey lead back to exploration.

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

## Resources

### Official MCP Resources
- [Model Context Protocol Website](https://modelcontextprotocol.io/)
- [Model Context Protocol Specification](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [MCP Documentation](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - Visual testing tool for MCP servers

### Articles About Context Engineering
- [No Build Multi-Agents: Principles of Context Engineering](https://cognition.ai/blog/dont-build-multi-agents) - Walden Yan insight about context engineering principles
- [Practical Guide to Build Agents](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - OpenAI guide about how to design effective agents
- [Build Effective Agents](https://www.anthropic.com/engineering/building-effective-agents) - Anthropic method for agent development

### Related Research
- [Dynamic Retrieval Augmentation for Large Language Models](https://arxiv.org/abs/2310.01487) - Research about dynamic retrieval methods
- [Lost in the Middle: How Language Models Use Long Contexts](https://arxiv.org/abs/2307.03172) - Important research about patterns for processing context
- [Hierarchical Text-Conditioned Image Generation with CLIP Latents](https://arxiv.org/abs/2204.06125) - DALL-E 2 paper with insight about how to structure context
- [Exploring the Role of Context in Large Language Model Architectures](https://aclanthology.org/2023.findings-emnlp.124/) - Recent research about handling context
- [Multi-Agent Collaboration: A Survey](https://arxiv.org/abs/2304.03442) - Research about multi-agent systems and their challenges

### Extra Resources
- [Manage conversation history and context windows](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG: Dynamic community selection](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Semantic Kernel Documentation](https://github.com/microsoft/semantic-kernel)
- [Microsoft Foundry Toolkit for Visual Studio Code](https://github.com/microsoft/foundry-dev-tools)

## Wetin come next 

**Previous:** [Foundry agent integration](../mcp-foundry-agent-integration/README.md) ·
**Next:** [MCP custom transport](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Disclaimer**:
Dis document don translate wit AI translation service [Co-op Translator](https://github.com/Azure/co-op-translator). Even tho we dey try make am correct, abeg make you know say automated translation fit get errors or mistakes. Di original document for dia own language na im be di correct source. For important info, make person wey sabi human translation do am. We no go responsible for any misunderstanding or wrong understanding wey fit happen because of dis translation.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->