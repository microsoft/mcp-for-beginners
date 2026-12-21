# Primeiros passos

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

[![Crie seu primeiro servidor MCP](../../../translated_images/pt-BR/04.0ea920069efd979a.webp)](https://youtu.be/sNDZO9N4m9Y)

_(Clique na imagem acima para assistir ao vídeo desta lição)_

## Seu percurso de aprendizagem

Primeiro, conclua os [conceitos básicos](../01-CoreConcepts/README.md). Em seguida, siga estas
lições em ordem. Um **servidor** expõe ferramentas ou dados; um **cliente** se conecta
a ele. Um modelo de linguagem grande (LLM) é opcional nas duas primeiras lições.
Stdio significa entrada e saída padrão: os fluxos que um host usa para trocar
mensagens com um processo de servidor local.

1. [Crie seu primeiro servidor](01-first-server/README.md).
2. [Crie um cliente](02-client/README.md).
3. [Adicione um LLM ao seu cliente](03-llm-client/README.md).
4. [Use um servidor no Visual Studio Code](04-vscode/README.md).
5. [Use o transporte stdio local](05-stdio-server/README.md).
6. [Use o Streamable HTTP](06-http-streaming/README.md).
7. [Inspecione e depure um servidor](13-mcp-inspector/README.md).

Em seguida, estude [a segurança do MCP](../02-Security/README.md), depois
[autenticação simples](11-simple-auth/README.md),
[OAuth](../05-AdvancedTopics/mcp-oauth2-demo/README.md)e
[segurança do Microsoft Entra](../05-AdvancedTopics/mcp-security-entra/README.md).
Volte aqui para [testes](08-testing/README.md) e
[implantação](09-deployment/README.md), depois continue com a
[implementação prática](../04-PracticalImplementation/README.md).

### Percursos opcionais

Explore o [Microsoft Foundry Toolkit](07-aitk/README.md) ou
[outros hosts MCP](12-mcp-hosts/README.md) depois que conseguir executar um servidor local.
Depois do percurso básico, experimente [o uso avançado do servidor](10-advanced/README.md),
[solicitações sem estado e identificadores explícitos](17-stateless-core/README.md),
[entrada do usuário em várias interações](18-multi-round-trip/README.md) (incluindo
o modo URL: faça perguntas no navegador sem expor credenciais),
[inscrições e eventos de alteração](19-subscriptions/README.md),
[migre um peer de novembro e comprove qual protocolo foi executado](20-migrate-legacy-peer/README.md), ou
[MCP Apps](15-mcp-apps/README.md). Esses tópicos vão além do percurso para iniciantes.

As demonstrações independentes de Sampling foram removidas. Veja
[para onde foi a lição 3.14](14-sampling/README.md): peça informações a um usuário na 3.18 ou chame
um modelo diretamente na 5.6.

**Opcional – requer nuvem:** [O que é o Foundry Toolbox?](16-foundry-toolbox/README.md)
lista as ferramentas de um toolbox do Microsoft Foundry. Ele requer recursos pagos do Azure (com custo)
e fica fora do percurso gratuito para iniciantes.

O Model Context Protocol (MCP) é um protocolo aberto que padroniza como os aplicativos fornecem contexto aos LLMs. Pense no MCP como uma porta USB-C para aplicativos de IA: ele oferece uma maneira padronizada de conectar modelos de IA a diferentes fontes de dados e ferramentas.

## Objetivos de aprendizagem

Ao final desta lição, você será capaz de:

- Configurar ambientes de desenvolvimento para MCP em C#, Java, Python, TypeScript e JavaScript
- Criar e implantar servidores MCP básicos com recursos personalizados (recursos, prompts e ferramentas)
- Criar aplicativos host que se conectem a servidores MCP
- Testar e depurar implementações do MCP
- Compreender os desafios comuns de configuração e suas soluções
- Conectar suas implementações do MCP a serviços populares de LLM

## Configurando seu ambiente MCP

Antes de começar a trabalhar com MCP, é importante preparar seu ambiente de desenvolvimento e compreender o fluxo de trabalho básico. Esta seção vai orientar você pelas etapas iniciais de configuração para garantir um bom começo com MCP.

### Pré-requisitos

Antes de começar a desenvolver com MCP, verifique se você tem:

- **Ambiente de desenvolvimento**: Para a linguagem escolhida (C#, Java, Python, TypeScript ou JavaScript)
- **IDE/Editor**: Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm ou qualquer editor de código moderno
- **Gerenciadores de pacotes**: NuGet, Maven/Gradle, pip ou npm/yarn
- **Chaves de API**: Somente para exemplos que chamam um serviço externo de IA; o primeiro
  servidor e cliente locais não precisam de uma. Não inclua chaves no controle de versão.


### SDKs oficiais

Nos próximos capítulos, você verá soluções criadas com Python, TypeScript,
Java e .NET. Aqui estão os SDKs oficiais.

O suporte a SDKs para MCP `2026-07-28` está sendo disponibilizado de forma independente para cada linguagem.
Antes de executar um exemplo, confira a versão do pacote e as notas de versão do SDK
para verificar quais revisões do protocolo são compatíveis. Consulte a
[lista oficial de SDKs](https://modelcontextprotocol.io/docs/sdk):
- [C# SDK](https://github.com/modelcontextprotocol/csharp-sdk) - Mantido em colaboração com a Microsoft
- [SDK do Java](https://github.com/modelcontextprotocol/java-sdk) - Mantido em colaboração com o Spring AI
- [SDK do TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) - A implementação oficial do TypeScript
- [SDK do Python](https://github.com/modelcontextprotocol/python-sdk) - A implementação oficial do Python (`MCPServer`, chamado `FastMCP` antes do SDK 2.x)
- [SDK do Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) - A implementação oficial do Kotlin
- [SDK do Swift](https://github.com/modelcontextprotocol/swift-sdk) - Mantido em colaboração com a Loopwork AI
- [SDK do Rust](https://github.com/modelcontextprotocol/rust-sdk) - A implementação oficial do Rust
- [SDK do Go](https://github.com/modelcontextprotocol/go-sdk) - A implementação oficial do Go

## Verifique sua compreensão

1. Qual é a diferença entre um cliente MCP e um servidor MCP?
2. Qual transporte inicia um servidor local como subprocesso?
3. O que você deve estudar antes de disponibilizar um servidor para outros usuários?

Um cliente MCP se conecta a um servidor, que expõe recursos como ferramentas.
O transporte stdio usa um subprocesso local. Estude a etapa de segurança antes de
disponibilizar um servidor para outras pessoas.

## Principais conclusões

- Configurar um ambiente de desenvolvimento MCP é simples com SDKs específicos para cada linguagem
- A criação de servidores MCP envolve criar e registrar ferramentas com esquemas claros
- Os clientes MCP se conectam a servidores e modelos para aproveitar recursos ampliados
- Testes e depuração são essenciais para implementações MCP confiáveis
- As opções de implantação vão do desenvolvimento local a soluções baseadas na nuvem

## Prática

Temos um conjunto de exemplos que complementa os exercícios apresentados em todos os capítulos desta seção. Além disso, cada capítulo também tem seus próprios exercícios e tarefas

- [Calculadora em Java](./samples/java/calculator/README.md)
- [Calculadora em .NET](./samples/csharp/README.md)
- [Calculadora em JavaScript](./samples/javascript/README.md)
- [Calculadora em TypeScript](./samples/typescript/README.md)
- [Calculadora em Python](./samples/python/README.md)

## Recursos adicionais

- [Crie agentes usando o Model Context Protocol no Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## O que vem a seguir

Comece pela primeira lição: [Criando seu primeiro servidor MCP](01-first-server/README.md)

Depois do Inspector, siga as etapas de segurança e testes em
[seu percurso de aprendizagem](#your-learning-path) antes de continuar para o Módulo 4.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->