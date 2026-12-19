# Introdução

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Crie o seu primeiro servidor MCP](../../../translated_images/pt-PT/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Clique na imagem acima para ver o vídeo desta lição)_

## O seu percurso de aprendizagem

Conclua primeiro os [conceitos fundamentais](../01-CoreConcepts/README.md). Em seguida, siga estas
lições por ordem. Um **servidor** expõe ferramentas ou dados; um **cliente** liga-se
a ele. Um modelo de linguagem de grande dimensão (LLM) é opcional nas duas primeiras lições.
Stdio significa entrada e saída padrão: os fluxos que um anfitrião utiliza para trocar
mensagens com um processo de servidor local.

1. [Crie o seu primeiro servidor](01-first-server/README.md).
2. [Crie um cliente](02-client/README.md).
3. [Adicione um LLM ao seu cliente](03-llm-client/README.md).
4. [Utilize um servidor no Visual Studio Code](04-vscode/README.md).
5. [Utilize o transporte stdio local](05-stdio-server/README.md).
6. [Utilize HTTP Streamable](06-http-streaming/README.md).
7. [Inspecione e depure um servidor](13-mcp-inspector/README.md).

Em seguida, estude a [segurança do MCP](../02-Security/README.md), depois
[autenticação simples](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md)e
[segurança do Microsoft Entra](../05-AdvancedTopics/mcp-security-entra/README.md).
Volte aqui para [testes](08-testing/README.md) e
[implementação](09-deployment/README.md), e depois avance para a
[implementação prática](../04-PracticalImplementation/README.md).

### Percursos opcionais

Explore o [Microsoft Foundry Toolkit](07-aitk/README.md) ou
[outros anfitriões MCP](12-mcp-hosts/README.md) depois de conseguir executar um servidor local.
Depois do percurso principal, experimente a [utilização avançada do servidor](10-advanced/README.md),
[pedidos sem estado e identificadores explícitos](17-stateless-core/README.md),
[entrada do utilizador com várias rondas](18-multi-round-trip/README.md) (incluindo
modo URL: faça perguntas no browser sem expor credenciais),
[subscrições e eventos de alteração](19-subscriptions/README.md),
[migre um par de novembro e comprove que protocolo foi executado](20-migrate-legacy-peer/README.md), ou
[MCP Apps](15-mcp-apps/README.md). Estes tópicos vão além do percurso para principiantes.

As demonstrações de Sampling autónomas foram removidas. Consulte
[onde foi integrada a lição 3.14](14-sampling/README.md): pergunte a um utilizador na 3.18 ou invoque
um modelo diretamente na 5.6.

**Opcional – requer a nuvem:** [O que é o Foundry Toolbox?](16-foundry-toolbox/README.md)
apresenta as ferramentas de uma caixa de ferramentas do Microsoft Foundry. Requer recursos pagos do Azure (pagos)
e está fora do percurso gratuito para principiantes.

O Protocolo de Contexto do Modelo (MCP) é um protocolo aberto que normaliza a forma como as aplicações fornecem contexto aos LLM. Pense no MCP como uma porta USB-C para aplicações de IA: proporciona uma forma normalizada de ligar modelos de IA a diferentes fontes de dados e ferramentas.

## Objetivos de aprendizagem

No final desta lição, será capaz de:

- Configurar ambientes de desenvolvimento para MCP em C#, Java, Python, TypeScript e JavaScript
- Criar e implementar servidores MCP básicos com funcionalidades personalizadas (recursos, instruções e ferramentas)
- Criar aplicações anfitriãs que se ligam a servidores MCP
- Testar e depurar implementações MCP
- Compreender os desafios comuns de configuração e as respetivas soluções
- Ligar as suas implementações MCP a serviços LLM populares

## Configurar o seu ambiente MCP

Antes de começar a trabalhar com MCP, é importante preparar o ambiente de desenvolvimento e compreender o fluxo de trabalho básico. Esta secção irá guiá-lo pelos passos de configuração inicial para garantir um início sem dificuldades com o MCP.

### Pré-requisitos

Antes de começar a desenvolver com MCP, certifique-se de que dispõe de:

- **Ambiente de desenvolvimento**: Para a linguagem escolhida (C#, Java, Python, TypeScript ou JavaScript)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm ou qualquer editor de código moderno
- **Gestores de pacotes**: NuGet, Maven/Gradle, pip ou npm/yarn
- **Chaves de API**: Apenas para exemplos que chamam um serviço de IA externo; o primeiro
  servidor e cliente locais não precisam de uma. Não inclua as chaves no controlo de versões.


### SDKs oficiais

Nos próximos capítulos, verá soluções criadas com Python, TypeScript,
Java e .NET. Seguem-se os SDKs oficiais.

O suporte dos SDKs para MCP `2026-07-28` está a ser disponibilizado de forma independente para cada linguagem.
Antes de executar um exemplo, verifique a versão do pacote e as notas de versão do SDK
para saber quais as revisões do protocolo suportadas. Consulte a
[lista oficial de SDKs](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Mantido em colaboração com a Microsoft
- [Java SDK](https://github.com/modelcontextprotocol/java-sdk) - Mantido em colaboração com o Spring AI
- [TypeScript SDK](https://github.com/modelcontextprotocol/typescript-sdk) - A implementação oficial para TypeScript
- [Python SDK](https://github.com/modelcontextprotocol/python-sdk) - A implementação oficial para Python (`MCPServer`, chamada `FastMCP` antes do SDK 2.x)
- [Kotlin SDK](https://github.com/modelcontextprotocol/kotlin-sdk) - A implementação oficial para Kotlin
- [Swift SDK](https://github.com/modelcontextprotocol/swift-sdk) - Mantido em colaboração com a Loopwork AI
- [Rust SDK](https://github.com/modelcontextprotocol/rust-sdk) - A implementação oficial para Rust
- [Go SDK](https://github.com/modelcontextprotocol/go-sdk) - A implementação oficial para Go

## Verifique o que aprendeu

1. Qual é a diferença entre um cliente MCP e um servidor MCP?
2. Que transporte inicia um servidor local como subprocesso?
3. O que deve estudar antes de disponibilizar um servidor a outros utilizadores?

Um cliente MCP liga-se a um servidor, que expõe capacidades como ferramentas.
O transporte stdio utiliza um subprocesso local. Estude a etapa de segurança antes de
disponibilizar um servidor a terceiros.

## Principais conclusões

- A configuração de um ambiente de desenvolvimento MCP é simples com SDKs específicos para cada linguagem
- A criação de servidores MCP implica criar e registar ferramentas com esquemas claros
- Os clientes MCP ligam-se a servidores e modelos para tirar partido de capacidades alargadas
- Testar e depurar são essenciais para garantir implementações MCP fiáveis
- As opções de implementação vão do desenvolvimento local a soluções baseadas na nuvem

## Prática

Temos um conjunto de exemplos que complementa os exercícios que encontrará em todos os capítulos desta secção. Além disso, cada capítulo também tem os seus próprios exercícios e tarefas

- [Calculadora em Java](./samples/java/calculator/README.md)
- [Calculadora em .NET](./samples/csharp/README.md)
- [Calculadora em JavaScript](./samples/javascript/README.md)
- [Calculadora em TypeScript](./samples/typescript/README.md)
- [Calculadora em Python](./samples/python/README.md)

## Recursos adicionais

- [Criar agentes com o Model Context Protocol no Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## O que se segue

Comece pela primeira lição: [Criar o seu primeiro servidor MCP](01-first-server/README.md)

Depois do Inspector, siga as etapas de segurança e testes no
[seu percurso de aprendizagem](#your-learning-path) antes de continuar para o Módulo 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->