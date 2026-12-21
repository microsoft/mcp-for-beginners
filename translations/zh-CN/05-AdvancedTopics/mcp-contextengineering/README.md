# MCP 生态系统中的上下文工程

本课程面向 [MCP 规范 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
可执行的上下文示例使用 Python **3.13.17** 以及官方
`mcp` SDK **2.3.0**, 固定在 [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**阶段 5 · 高级 · 预计用时 60–120 分钟**, 不包括环境设置、下载
和云资源配置。请先完成 [模块 09](../../09-CaseStudy/README.md)
以及 [显式上下文课程](../mcp-root-contexts/README.md).
分词会将文本拆分为模型处理的单元；这些 token 并不总是
与单词一一对应。

MCP 不会隐式持久化对话或初始化协议会话。
在工具参数或资源 URI 中传递选定的上下文，并使用经过授权且由服务器
生成的句柄来保存跨调用的应用状态。
[显式上下文课程](../mcp-root-contexts/README.md) 介绍了替代方案
以替代已弃用的 Roots。运维日志应写入 stderr 或
OpenTelemetry，而不是使用已弃用的协议 Logging 功能。

## 概述

上下文工程是 AI 领域一个新兴概念，探讨如何在客户端与 AI 服务交互的过程中组织、传递和维护信息。随着模型上下文协议 (（MCP）) 生态系统不断发展，了解如何有效管理上下文也变得日益重要。本模块将介绍上下文工程的概念，并探讨它在 MCP 实现中的潜在应用。

## 学习目标

完成本模块后，你将能够：

- 理解上下文工程这一新兴概念及其在 MCP 应用中的潜在作用
- 识别 MCP 协议设计所应对的上下文管理关键挑战
- 探索通过改进上下文处理来提升模型性能的技术
- 考虑衡量和评估上下文效果的方法
- 将这些新兴概念应用于 MCP 框架，以改善 AI 体验

## 上下文工程简介

上下文工程是一个新兴概念，重点在于有意识地设计和管理用户、应用程序与 AI 模型之间的信息流。与提示工程等成熟领域不同，上下文工程仍在由从业者不断定义，他们致力于解决独特挑战：在恰当的时间向 AI 模型提供恰当的信息。

随着大型语言模型 (（LLM）) 不断发展，上下文的重要性也日益显现。我们提供的上下文的质量、相关性和结构会直接影响模型输出。上下文工程探讨这种关系，并致力于制定有效管理上下文的原则。

> “到了 2025 年，现有模型已经非常智能。但即使是最聪明的人，如果不了解自己被要求完成的工作的背景，也无法有效地开展工作……‘上下文工程’是提示工程的更高阶段。它是在动态系统中自动完成这件事。”——Cognition AI 的 Walden Yan

上下文工程可能涉及：

1. <strong>上下文选择</strong>: 确定哪些信息与特定任务相关
2. <strong>上下文组织</strong>: 组织信息以最大限度地提升模型的理解能力
3. <strong>上下文传递</strong>: 优化向模型发送信息的方式和时机
4. <strong>上下文维护</strong>: 管理上下文随时间的状态和演变
5. <strong>上下文评估</strong>: 衡量并提升上下文的有效性

这些关注领域与 MCP 生态系统尤为相关，因为它为应用程序向 LLM 提供上下文提供了标准化方式。


## 上下文旅程视角

理解上下文工程的一种方式，是追踪信息在 MCP 系统中的流转过程：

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

### 上下文旅程的关键阶段：

1. <strong>用户输入</strong>: 用户提供的原始信息 (文本、图像、文档)
2. <strong>上下文组装</strong>: 将用户输入与系统上下文、对话历史以及其他检索到的信息结合起来
3. <strong>模型处理</strong>: AI 模型处理组装好的上下文
4. <strong>响应生成</strong>: 模型根据所提供的上下文生成输出
5. <strong>状态管理</strong>: 系统根据交互更新其内部状态

这一视角凸显了 AI 系统中上下文的动态特性，并提出了重要问题：如何在每个阶段最好地管理信息。

## 上下文工程的新兴原则

随着上下文工程领域逐渐成形，从业者开始提出一些初步原则。这些原则有助于为 MCP 实现选择提供参考：

### 原则 1：共享相关且经过授权的上下文

确保各个组件在作出决策时使用一致的必要依据
并且有权作出该决策。不要为了避免信息碎片化而共享完整历史记录、凭据
或私人文档。应选择相关依据，
保留其来源信息，并强制执行每个接收方的权限。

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

在 MCP 应用中，应在经过授权的边界之间传递
明确的依据集合。一致性不能凌驾于最小权限原则之上。

### 原则 2：认识到行动包含隐式决策

模型采取的每项行动都体现了对如何解释上下文的隐式决策。当多个组件依据不同的上下文采取行动时，这些隐式决策可能相互冲突，导致结果不一致。

这一原则对 MCP 应用有重要影响：
- 复杂任务应优先采用线性处理，而不是在上下文碎片化的情况下并行执行
- 确保每个决策点都能获取其有权读取的相关信息
- 保留先前的决策和来源标识符，但不要转发机密信息

### 原则 3：平衡上下文深度与窗口限制

随着对话和流程不断延长，上下文窗口最终会溢出。有效的上下文工程会探索管理这一矛盾的方法，即在全面上下文与技术限制之间取得平衡。

正在探索的潜在方法包括：
- 压缩上下文，在减少 token 用量的同时保留关键信息
- 根据当前需求的相关性逐步加载上下文
- 总结先前交互，同时保留关键决策和事实

## 上下文挑战与 MCP 协议设计

模型上下文协议 (（MCP）) 的设计考虑到了上下文管理所面临的独特挑战。了解这些挑战有助于解释 MCP 协议设计的关键方面：


### 挑战 1：上下文窗口限制
大多数 AI 模型的上下文窗口大小固定，因此一次能够处理的信息量有限。

**MCP 的设计应对方式:** 
- 该协议支持结构化的、基于资源的上下文，可供高效引用
- 资源可以分页，并逐步加载

### 挑战 2：确定相关性
难以确定哪些信息与纳入上下文最相关。

**MCP 的设计应对方式:**
- 灵活的工具支持根据需要动态检索信息
- 结构化提示可实现一致的上下文组织

### 挑战 3：上下文持久化
跨交互管理状态需要仔细跟踪上下文。

**MCP 的设计应对方式:**
- 没有隐式的协议会话或对话历史记录
- 通过参数或经过授权的句柄显式传递应用状态
- 解析已存储的句柄时重新授权，并检查有效期和撤销状态

### 挑战 4：多模态上下文
不同类型的数据 (文本、图像、结构化数据) 需要采用不同的处理方式。

**MCP 的设计应对方式:**
- 协议设计支持多种内容类型
- 对多模态信息进行标准化表示

### 挑战 5：安全与隐私
上下文通常包含必须受到保护的敏感信息。

**MCP 的设计应对方式:**
- 明确划分客户端与服务器的职责边界
- 提供本地处理选项，以尽量减少数据暴露

了解这些挑战以及 MCP 如何应对它们，可为探索更高级的上下文工程技术奠定基础。

## 新兴的上下文工程方法

随着上下文工程领域不断发展，一些有前景的方法正在兴起。这些方法体现的是当前的思路，而非已经确立的最佳实践；随着我们积累更多 MCP 实现经验，它们很可能继续演变。

### 1. 单线程线性处理

与分散上下文的多智能体架构不同，一些从业者发现，单线程线性处理可以产生更一致的结果。这与保持统一上下文的原则一致。
下图展示了一个任务依次经过三个处理
步骤后生成结果。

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

线性处理使每一步都能接收前面步骤的结果。它是否比并行处理
更可靠或高效，取决于具体任务；
请使用同一评估集比较这两种方法。

### 2. 上下文分块与优先级排序

将大型上下文拆分为易于管理的部分，并为最重要的内容设置优先级。

先从可运行的 [上下文服务器](../../../../05-AdvancedTopics/samples/advanced_server.py) 和
[客户端](../../../../05-AdvancedTopics/samples/advanced_client.py)开始。服务器会公开一个允许列表
目录和文档资源模板；客户端选择一份文档，并在工具调用之间
传递显式句柄。该示例装置未实现分块、排序或生成。

对于更大的语料库，应先授权文档，再进行排序，将其拆分为
有界的文本块，根据查询进行排序，并在
组装选定上下文时保留来源标识符。使用固定的评估集衡量召回率和 token 用量。
这是应用层的检索逻辑，而非 MCP
功能。只共享相关且经过授权的上下文，而不是所有可用
文档。

从 `05-AdvancedTopics`开始，运行示例：

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

该示例装置使用公开的本地文档；它不会查询实时检索
索引，也不会评估模型输出。如需单独评估这些功能，请配置
提供方，并使用评估数据集比较结果。

检查输出中是否包含目录条目 `security` 和 `weather`，然后是
所选的天气文档和初学者简报。上下文句柄
指向服务器持有的状态；它不是凭据，也不是协议会话。
如果客户端无法导入 `mcp`，请从模块设置中激活环境，
[并](../README.md#run-and-validate) 重新运行。

试着思考：如果问题与天气有关，你应该选择哪个示例文档，是否应该将整个目录作为私有上下文发送？应选择
并只发送相关且经过授权的信息。该目录是
`weather` 合成的；选择它并不能证明实时检索系统的质量。
3. 渐进式上下文加载

### 按需逐步加载上下文，而不是一次性全部加载。

在下图中，应用程序发送初始请求，服务器
使用最少上下文向模型提问，并在需要时补充上下文，
然后向用户
返回最终响应。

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

渐进式上下文加载从最少的上下文开始，只在必要时扩展。这样可以显著降低简单查询的 token 用量，同时仍能处理复杂问题。

### 4. 上下文压缩与摘要

在保留关键信息的同时缩减上下文规模。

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

上下文压缩侧重于：
- 删除冗余信息
- 总结冗长内容
- 提取关键事实和细节
- 保留关键上下文要素
- 优化 token 使用效率

这种方法对于在上下文窗口内维持长对话，或高效处理大型文档，尤其有价值。一些从业者正在使用专门模型来压缩上下文并总结对话历史。


## 探索上下文工程时的考量

在探索上下文工程这一新兴领域时，使用 MCP 实现时有几点值得考虑。这些并非规定性的最佳实践，而是一些探索方向，可能会改进你的特定用例。

### 考虑你的上下文目标

在实施复杂的上下文管理解决方案之前，请明确说明你希望实现什么：
- 模型需要哪些具体信息才能成功完成任务？
- 哪些信息是必需的，哪些只是补充信息？
- 你的性能限制是什么 (延迟、token 限制、成本)?

### 探索分层上下文方法

一些从业者发现，将上下文按概念分层组织很有效：
- <strong>核心层</strong>: 模型始终需要的必要信息
- <strong>情境层</strong>: 与当前交互相关的上下文
- <strong>支持层</strong>: 可能有帮助的补充信息
- <strong>后备层</strong>: 仅在需要时访问的信息

### 研究检索策略

上下文的有效性通常取决于信息的检索方式：
嵌入是一种用于比较语义相似度的数值表示。

- 使用语义搜索和嵌入来查找概念上相关的信息
- 使用基于关键词的搜索查找具体事实细节
- 结合多种检索方法的混合方法
- 按类别、日期或来源筛选元数据以缩小范围

### 尝试提升上下文连贯性

上下文的结构和流程可能会影响模型的理解：
- 将相关信息归在一起
- 采用一致的格式和组织方式
- 在适当情况下保持逻辑或时间顺序
- 避免信息相互矛盾

### 权衡多智能体架构的取舍

虽然多智能体架构在许多 AI 框架中很受欢迎，但它们也给上下文管理带来了重大挑战：
- 上下文碎片化可能导致不同智能体作出不一致的决策
- 并行处理可能引发难以调和的冲突
- 智能体之间的通信开销可能抵消性能收益
- 需要进行复杂的状态管理来维持连贯性

在许多情况下，与其使用上下文碎片化的多个专用智能体，不如采用配备全面上下文管理的单智能体方案，后者可能产生更可靠的结果。

### 制定评估方法

如要持续改进上下文工程，请考虑如何衡量成效：
- A/对不同的上下文结构进行 B 测试
- 监控 token 用量和响应时间
- 跟踪用户满意度和任务完成率
- 分析上下文策略在何时以及为何失效

这些考量是上下文工程领域正在积极探索的方向。随着该领域逐渐成熟，更明确的模式和实践很可能会出现。

## 衡量上下文效果：不断演进的框架

随着上下文工程成为一个新兴概念，从业者开始探索如何衡量其效果。目前尚无成熟的框架，但人们正在考虑各种指标，这些指标或许有助于指导未来的工作。

### 潜在的衡量维度


#### 1. 输入效率考量

- <strong>上下文与响应比</strong>: 相对于响应规模，需要多少上下文？
- <strong>令牌利用率</strong>: 提供的上下文令牌中，有多大比例会影响响应？
- <strong>上下文缩减</strong>: 压缩原始信息的效果如何？

#### 2. 性能考量

- <strong>延迟影响</strong>: 上下文管理会如何影响响应时间？
- <strong>令牌经济性</strong>: 我们是否有效地优化了令牌使用？
- <strong>检索精度</strong>: 检索到的信息有多相关？
- <strong>资源利用率</strong>: 需要哪些计算资源？

#### 3. 质量考量

- <strong>响应相关性</strong>: 响应对查询的回应程度如何？
- <strong>事实准确性</strong>: 上下文管理是否能提高事实正确性？
- <strong>一致性</strong>: 对于类似查询，响应是否一致？
- <strong>幻觉率</strong>: 更好的上下文是否能减少模型幻觉？

#### 4. 用户体验考量

- <strong>后续询问率</strong>: 用户需要澄清的频率有多高？
- <strong>任务完成情况</strong>: 用户是否成功实现了自己的目标？
- <strong>满意度指标</strong>: 用户如何评价自己的体验？

### 测量的探索性方法

在 MCP 实现中尝试上下文工程时，可考虑以下探索性方法：

1. <strong>基线比较</strong>: 在测试更复杂的方法之前，先使用简单的上下文方法建立基线

2. <strong>渐进式更改</strong>: 每次只更改上下文管理的一个方面，以便单独评估其影响

3. <strong>以用户为中心的评估</strong>: 将定量指标与定性用户反馈相结合

4. <strong>失败分析</strong>: 分析上下文策略未能奏效的情况，以了解可能的改进方向

5. <strong>多维度评估</strong>: 考虑效率、质量和用户体验之间的权衡

这种实验性、多方面的测量方法与上下文工程仍处于起步阶段的现状相符。

## 结语

上下文工程是一个新兴的探索领域，可能会成为构建有效 MCP 应用的关键。通过审慎考虑信息在系统中的流动方式，你或许能够打造出效率更高、更准确、对用户更有价值的 AI 体验。

本模块概述的技术和方法代表了这一领域的早期思考，并非成熟的实践。随着 AI 能力的发展和我们认识的加深，上下文工程可能会逐渐成为一门更加成熟的学科。目前，将实验与审慎测量相结合，似乎是最有成效的方法。

## 未来可能的发展方向

上下文工程领域仍处于早期阶段，但已经显现出几个有前景的发展方向：

- 上下文工程原则可能会对模型性能、效率、用户体验和可靠性产生重大影响
- 对于许多用例，采用全面上下文管理的单线程方法可能胜过多智能体架构
- 专用的上下文压缩模型可能会成为 AI 流水线中的标准组件
- 上下文完整性与令牌限制之间的矛盾很可能会推动上下文处理方式的创新
- 随着模型更擅长以高效、类似人类的方式交流，真正的多智能体协作可能会变得更加可行
- MCP 实现可能会逐步制定标准化的上下文管理模式，这些模式将源自当前的实验

下图展示了一个循环：探索带来新兴
模式，验证形成成熟实践，应用应对新挑战，
创新则推动探索再次开始。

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

## 资源

### MCP 官方资源
- [Model Context Protocol 网站](https://modelcontextprotocol.io/)
- [Model Context Protocol 规范](https://github.com/modelcontextprotocol/modelcontextprotocol)
- [MCP 文档](https://modelcontextprotocol.io/docs)
- [MCP C# SDK](https://github.com/modelcontextprotocol/csharp-sdk)
- [MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk)
- [MCP TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk)
- [MCP Inspector](https://github.com/modelcontextprotocol/inspector) - 用于对 MCP 服务器进行可视化测试的工具

### 上下文工程文章
- [不要构建多智能体：上下文工程原则](https://cognition.ai/blog/dont-build-multi-agents) - Walden Yan 对上下文工程原则的见解
- [构建智能体的实用指南](https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf) - OpenAI 关于有效智能体设计的指南
- [构建有效的智能体](https://www.anthropic.com/engineering/building-effective-agents) - Anthropic 的智能体开发方法

### 相关研究
- [大型语言模型的动态检索增强](https://arxiv.org/abs/2310.01487) - 关于动态检索方法的研究
- [迷失在中间：语言模型如何利用长上下文](https://arxiv.org/abs/2307.03172) - 关于上下文处理模式的重要研究
- [使用 CLIP 潜变量进行层次化文本条件图像生成](https://arxiv.org/abs/2204.06125) - DALL-E 2 论文，其中包含关于上下文结构化的见解
- [探索上下文在大型语言模型架构中的作用](https://aclanthology.org/2023.findings-emnlp.124/) - 关于上下文处理的最新研究
- [多智能体协作：综述](https://arxiv.org/abs/2304.03442) - 关于多智能体系统及其挑战的研究

### 更多资源
- [管理对话历史和上下文窗口](https://learn.microsoft.com/azure/foundry/openai/how-to/chatgpt)
- [GraphRAG：动态社区选择](https://www.microsoft.com/en-us/research/blog/graphrag-improving-global-search-via-dynamic-community-selection/)
- [Semantic Kernel 文档](https://github.com/microsoft/semantic-kernel)
- [适用于 Visual Studio Code 的 Microsoft Foundry Toolkit](https://github.com/microsoft/foundry-dev-tools)

## 接下来是什么 

**上一页:** [Foundry 智能体集成](../mcp-foundry-agent-integration/README.md) ·
**下一页:** [MCP 自定义传输](../mcp-transport/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**免责声明**：
本文件由 AI 翻译服务 [Co-op Translator](https://github.com/Azure/co-op-translator) 翻译完成。尽管我们力求准确，但请注意，自动翻译可能包含错误或不准确之处。原始语言版文件应视为权威来源。对于重要信息，建议使用专业人工翻译。我们对因使用本翻译而产生的任何误解或误释不承担责任。
<!-- CO-OP TRANSLATOR DISCLAIMER END -->