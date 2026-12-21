# Consumir um servidor com o Microsoft Foundry Toolkit para Visual Studio Code

Esta lição tem como alvo [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Iniciante; opcional. **Estimativa de planejamento:** 45–90 minutos, sem incluir
a configuração. **Pré-requisito:** [Seu primeiro servidor](../01-first-server/README.md).

**Caminho opcional:** De [seu primeiro servidor](../01-first-server/README.md);
depois, volte para [o roteiro de aprendizagem](../README.md#your-learning-path).

Ao criar um agente de IA, não se trata apenas de gerar respostas inteligentes; também é preciso dar ao agente a capacidade de agir. É aí que entra o Model Context Protocol (MCP) . O MCP facilita o acesso dos agentes a ferramentas e serviços externos de maneira consistente. Pense nele como se você conectasse seu agente a uma caixa de ferramentas que ele pode *realmente* usar.
Isso é apenas uma analogia, não o produto Microsoft Foundry Toolbox; consulte
[Toolkit vs Toolbox vs bridge](#toolkit-vs-toolbox-vs-bridge).

Digamos que você conecte um agente ao seu servidor MCP de calculadora. De repente, seu agente pode realizar operações matemáticas simplesmente recebendo um prompt como “Quanto é 47 vezes 89?” — sem precisar codificar a lógica diretamente nem criar APIs personalizadas.

## Visão geral

Esta lição aborda como conectar um servidor MCP de calculadora a um agente com o
[Microsoft Foundry Toolkit para Visual Studio Code](https://aka.ms/AIToolkit),
permitindo que seu agente realize operações matemáticas usando linguagem natural.

O Microsoft Foundry Toolkit simplifica o desenvolvimento e o teste de aplicativos de IA
generativa com modelos locais e hospedados na nuvem.

*Observação*: Atualmente, o Toolkit é compatível com modelos de MCP em Python e TypeScript.

## Toolkit vs Toolbox vs bridge

Três nomes semelhantes significam coisas diferentes
([glossário](../../00-Introduction/glossary.md#foundry-toolkit)).

| Nome | O que é | Quando usar | Saiba mais |
| --- | --- | --- | --- |
| **Foundry Toolkit** | Uma extensão do VS Code, usada nesta lição | Você desenvolve agentes e servidores MCP no editor | [Visão geral do Toolkit](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Um endpoint MCP gerenciado em um projeto do Foundry para várias ferramentas: servidores MCP, OpenAPI, A2A, pesquisa na Web e muito mais | Vários agentes precisam de um endpoint governado; requer Azure (recursos pagos) | [Visão geral do Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **Ponte MCP** | Um padrão do curso: seu código de host oferece ferramentas MCP a um agente do Foundry como ferramentas de função | Você quer que seu código aprove e execute cada chamada | [Lição 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) e [chamadas de função](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

O Toolkit pode criar um esqueleto de código inicial para um toolbox. Uma ferramenta do Toolbox marcada como
`require_approval=always` não bloqueia `tools/call`, então o código do seu agente precisa
[perguntar primeiro ao usuário](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Observação sobre o protocolo:** A compatibilidade do Toolbox com MCP 2026-07-28 não foi
> testada; este curso não faz nenhuma afirmação de compatibilidade. Acompanhe em
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Objetivos de aprendizagem

Ao final desta lição, você será capaz de:

- Consumir um servidor MCP com o Microsoft Foundry Toolkit.
- Configurar as definições de um agente para permitir que ele descubra e utilize as ferramentas fornecidas pelo servidor MCP.
- Utilizar ferramentas MCP por meio de linguagem natural.

## Abordagem

Veja como abordar isso em linhas gerais:

- Criar um agente e definir seu prompt de sistema.
- Criar um servidor MCP com ferramentas de calculadora.
- Conectar o Agent Builder ao servidor MCP.
- Testar a invocação das ferramentas pelo agente usando linguagem natural.

Ótimo, agora que entendemos o fluxo, vamos configurar um agente de IA para aproveitar ferramentas externas por meio do MCP e ampliar seus recursos!

## Pré-requisitos

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit para Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 e um projeto do Microsoft Foundry com uma implantação de modelo.
  As solicitações ao modelo podem gerar cobranças.

## Exercício: consumir um servidor

Neste exercício, você criará, executará e aprimorará um agente de IA com ferramentas de
um servidor MCP no Visual Studio Code usando o Microsoft Foundry Toolkit.

### -0- Etapa preliminar: adicionar uma implantação do Microsoft Foundry GPT-5.1

Crie um recurso do Microsoft Foundry, implante o **GPT-5.1**, e adicione a implantação
a **Meus modelos**. Consulte o
[cronograma de desativação de modelos](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
ao escolher uma implantação.

1. Abra o **Microsoft Foundry Toolkit** na **Barra de Atividades**.
1. Na seção **Catálogo** selecione **Modelos** para abrir o **Catálogo de modelos**. Ao selecionar **Modelos** o **Catálogo de modelos** é aberto em uma nova guia do editor.
1. Conecte seu projeto do Microsoft Foundry e selecione sua implantação do **GPT-5.1** .
1. Clique em **+ Adicionar** para adicionar a implantação à sua lista de **Meus modelos** .
1. Na **Barra de Atividades**, confirme se a implantação aparece na lista.

### -1- Criar um agente

O **Agent (Prompt) Builder** permite criar e personalizar seus próprios agentes com tecnologia de IA. Nesta seção, você criará um novo agente e atribuirá um modelo para conduzir a conversa.

1. Abra o **Microsoft Foundry Toolkit** na **Barra de Atividades**.
1. Na seção **Ferramentas** selecione **Agent (Prompt) Builder**. Ao selecionar **Agent (Prompt) Builder** o **Agent (Prompt) Builder** é aberto em uma nova guia do editor.
1. Clique no botão **+ Novo agente** . A extensão iniciará um assistente de configuração pela **Paleta de Comandos**.
1. Digite o nome **Calculator Agent** e pressione **Enter**.
1. No **Agent (Prompt) Builder**, selecione sua implantação do Foundry **GPT-5.1** .

### -2- Criar um prompt de sistema para o agente

Com o esqueleto do agente criado, é hora de definir sua personalidade e propósito. Nesta seção, você usará o recurso **Gerar prompt de sistema** para descrever o comportamento pretendido do agente — neste caso, um agente de calculadora — e pedir ao modelo que escreva o prompt de sistema para você.

1. Na seção **Prompts** clique no botão **Gerar prompt de sistema** . Esse botão abre o criador de prompts, que usa IA para gerar um prompt de sistema para o agente.
1. Na janela **Gerar um prompt** insira o seguinte: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Clique no botão **Gerar** . Uma notificação aparecerá no canto inferior direito confirmando que o prompt de sistema está sendo gerado. Quando a geração do prompt for concluída, ele aparecerá no campo **Prompt de sistema** do **Agent (Prompt) Builder**.
1. Revise o **Prompt de sistema** e faça alterações, se necessário.

### -3- Criar um servidor MCP

Agora que você definiu o prompt de sistema do agente — que orienta seu comportamento e suas respostas — é hora de equipá-lo com recursos práticos. Nesta seção, você criará um servidor MCP de calculadora com ferramentas para executar operações de adição, subtração, multiplicação e divisão. Esse servidor permitirá que seu agente realize operações matemáticas em tempo real em resposta a prompts em linguagem natural.

![Captura de tela da seção inferior da interface do Calculator Agent no Microsoft Foundry Toolkit para Visual Studio Code.](../../../../translated_images/pt-BR/aitk-add-mcp-server.9742cfddfe808353.webp)

O Microsoft Foundry Toolkit inclui modelos para criar servidores MCP. Vamos
usar o modelo Python para o servidor MCP de calculadora.

Mantenha o servidor vinculado ao loopback neste exercício local. Não envie informações confidenciais
em prompts nem compartilhe credenciais; o provedor do modelo recebe os prompts.

*Observação*: Atualmente, o Toolkit é compatível com modelos de MCP em Python e TypeScript.

1. Na seção **Ferramentas** do **Agent (Prompt) Builder**, clique no botão **+ Servidor MCP** . A extensão iniciará um assistente de configuração pela **Paleta de Comandos**.
1. Selecione **+ Adicionar servidor**.
1. Selecione **Criar um novo servidor MCP**.
1. Selecione **python-weather** como modelo.
1. Selecione **Pasta padrão** para salvar o modelo de servidor MCP.
1. Digite o seguinte nome para o servidor: **Calculator**
1. Uma nova janela do Visual Studio Code será aberta. Selecione **Sim, confio nos autores**.
1. Usando o terminal (**Terminal** > **Novo Terminal**), crie um ambiente virtual: `python -m venv .venv`
1. Usando o terminal, ative o ambiente virtual:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. Abra **pyproject.toml** e confirme se a dependência está fixada `mcp` na versão 2.x do SDK do Python usada nesta lição: `"mcp[cli]>=2.3.0,<3"`.
1. Usando o terminal, instale as dependências: `pip install -e .[dev]`
1. Na exibição **Explorer** da **Barra de Atividades**, expanda o diretório **src** e selecione **server.py** para abrir o arquivo no editor.
1. Substitua o código no arquivo **server.py** pelo seguinte e salve:

    ```python
    """Calculator tools for an MCP server."""

    from mcp.server import MCPServer
    from mcp.server.mcpserver.exceptions import ToolError

    server = MCPServer("calculator")

    @server.tool()
    def add(a: float, b: float) -> float:
        """Add two numbers together and return the result."""
        return a + b

    @server.tool()
    def subtract(a: float, b: float) -> float:
        """Subtract b from a and return the result."""
        return a - b

    @server.tool()
    def multiply(a: float, b: float) -> float:
        """Multiply two numbers together and return the result."""
        return a * b

    @server.tool()
    def divide(a: float, b: float) -> float:
        """Divide a by b, or raise ToolError if b is zero."""
        if b == 0:
            raise ToolError("Cannot divide by zero")
        return a / b
    ```

1. Abra **src/\_\_init\_\_.py**. No mcp 2.x, `host` e `port` são passados para `server.run()` em vez de serem definidos em `server.settings`. Se o modelo contiver `server.settings.port = port` e `server.settings.host = "127.0.0.1"`, remova essas duas linhas e altere a chamada `server.run(...)` no mesmo bloco para que o servidor use o transporte HTTP Streamable (endpoint `/mcp`) em vez do transporte SSE obsoleto:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Abra **.aitk/mcp.json**. Se a entrada do servidor usar `"type": "sse"` com uma URL terminada em `/sse`, altere-a para que o Agent Builder se conecte ao endpoint HTTP Streamable (mantenha o nome do servidor e a porta gerados pelo modelo):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- Executar o agente com o servidor MCP de calculadora

Agora que seu agente tem ferramentas, é hora de usá-las! Nesta seção, você enviará prompts ao agente para testar e validar se ele aproveita a ferramenta adequada do servidor MCP de calculadora.

![Captura de tela do Calculator Agent invocando ferramentas MCP de calculadora no Microsoft Foundry Toolkit.](../../../../translated_images/pt-BR/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Você executará o servidor MCP de calculadora em sua máquina local. O **Agent
Builder** hospeda um cliente MCP que se conecta a ele.

1. Pressione `F5` para iniciar a depuração do servidor MCP. O **Agent (Prompt) Builder** será aberto em uma nova guia do editor. O status do servidor fica visível no terminal.
1. No campo **Prompt do usuário** do **Agent (Prompt) Builder**, insira o seguinte prompt: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Clique no botão **Executar** para gerar a resposta do agente.
1. Revise a saída do agente. O resultado aritmético correto é **$55**.
1. Confira os detalhes das chamadas de ferramentas. O modelo pode escolher ferramentas diferentes ou responder
   sem usar nenhuma. Uma execução baseada em ferramentas poderia seguir estas etapas:
    - O agente seleciona as ferramentas **multiplicar** e **subtrair** .
    - Os valores correspondentes de `a` e `b` são atribuídos à ferramenta **multiplicar** .
    - Os valores correspondentes de `a` e `b` são atribuídos à ferramenta **subtrair** .
    - A resposta de cada ferramenta é fornecida na respectiva **Resposta da ferramenta**.
    - A saída final do modelo é fornecida na resposta final do **Modelo**.
1. Envie prompts adicionais para testar melhor o agente. Você pode modificar o prompt existente no campo **Prompt do usuário** clicando no campo e substituindo o prompt existente.
1. Quando terminar de testar o agente, você poderá parar o servidor pelo **terminal** digitando **CTRL/CMD+C** para encerrá-lo.

## Solução de problemas

Se a instalação das dependências falhar, confira a versão do Python e a saída
do terminal e tente novamente após ativar o ambiente virtual. Se o agente
não conseguir se conectar, confira a porta gerada e a saída do terminal do servidor.

## Atividade

Tente adicionar uma entrada de ferramenta adicional ao arquivo **server.py** file (por exemplo, para retornar a raiz quadrada de um número). Envie prompts adicionais que exijam que o agente aproveite sua nova ferramenta (ou as ferramentas existentes). Não se esqueça de reiniciar o servidor para carregar as ferramentas adicionadas.

## Solução

[Solução](./solution/README.md)

## Principais conclusões

Estas são as principais conclusões deste capítulo:

- O Microsoft Foundry Toolkit pode consumir servidores MCP e suas ferramentas.
- Você pode adicionar novas ferramentas a servidores MCP, ampliando os recursos do agente para atender a requisitos em evolução.
- O Microsoft Foundry Toolkit inclui modelos de servidor MCP para criar ferramentas personalizadas.

## Verifique sua compreensão

O que você deve fazer depois de adicionar uma ferramenta a um servidor em execução? Reinicie o
servidor e verifique se o host descobre e invoca a nova ferramenta.

## Recursos adicionais

- [Documentação do Microsoft Foundry Toolkit](https://aka.ms/AIToolkit/doc)

## Próximas etapas

Volte para [o roteiro de aprendizagem](../README.md#your-learning-path) para continuar o
principais lições e etapa de segurança.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->