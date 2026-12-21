# Utilizar um servidor com o Microsoft Foundry Toolkit para Visual Studio Code

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Iniciante; opcional. **Estimativa de planeamento:** 45–90 minutos, sem contar com a
configuração. **Pré-requisito:** [O seu primeiro servidor](../01-first-server/README.md).

**Percurso opcional:** Comece pelo [seu primeiro servidor](../01-first-server/README.md);
e, em seguida, regresse ao [percurso de aprendizagem](../README.md#your-learning-path).

Quando cria um agente de IA, não se trata apenas de gerar respostas inteligentes; também é importante dar-lhe a capacidade de agir. É aqui que entra o Model Context Protocol (MCP) . O MCP facilita o acesso dos agentes a ferramentas e serviços externos de forma consistente. Imagine que liga o seu agente a uma caixa de ferramentas que pode *mesmo* utilizar.
Esta é apenas uma analogia, não o produto Microsoft Foundry Toolbox; consulte
[Toolkit vs Toolbox vs bridge](#toolkit-vs-toolbox-vs-bridge).

Imagine que liga um agente ao seu servidor MCP de calculadora. De repente, o agente consegue fazer operações matemáticas apenas recebendo uma instrução como «Quanto é 47 vezes 89?» — sem necessidade de programar a lógica de forma rígida ou criar APIs personalizadas.

## Descrição geral

Esta lição aborda a ligação de um servidor MCP de calculadora a um agente com o
[Microsoft Foundry Toolkit para Visual Studio Code](https://aka.ms/AIToolkit),
permitindo que o agente faça operações matemáticas através de linguagem natural.

O Microsoft Foundry Toolkit simplifica o desenvolvimento e os testes de aplicações de
IA generativa com modelos locais e alojados na cloud.

*Nota*: Atualmente, o Toolkit suporta modelos MCP para Python e TypeScript.

## Toolkit vs Toolbox vs bridge

Três nomes semelhantes com significados diferentes
([glossário](../../00-Introduction/glossary.md#foundry-toolkit)).

| Nome | O que é | Quando utilizar | Saiba mais |
| --- | --- | --- | --- |
| **Foundry Toolkit** | Uma extensão do VS Code, utilizada nesta lição | Desenvolve agentes e servidores MCP no seu editor | [Descrição geral do Toolkit](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/get-started-projects-visual-studio-code) |
| **Foundry Toolbox** | Um ponto final MCP gerido num projeto Foundry para várias ferramentas: servidores MCP, OpenAPI, A2A, pesquisa na Web e muito mais | Vários agentes precisam de um ponto final sujeito a governação; requer o Azure (recursos pagos) | [Descrição geral do Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview) |
| **MCP bridge** | Um padrão do curso: o código do anfitrião disponibiliza ferramentas MCP a um agente Foundry como ferramentas de função | Pretende que o seu código aprove e execute cada chamada | [Lição 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md) e [chamada de funções](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling) |

O Toolkit pode criar código inicial para um toolbox. Uma ferramenta do Toolbox marcada como
`require_approval=always` não bloqueia `tools/call`, pelo que o código do agente tem de
[perguntar primeiro ao utilizador](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

> **Nota sobre o protocolo:** A compatibilidade do Toolbox com MCP 2026-07-28 não foi
> testada; este curso não afirma que existe compatibilidade. Acompanhe o assunto em
> [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Objetivos de aprendizagem

No final desta lição, será capaz de:

- Utilizar um servidor MCP com o Microsoft Foundry Toolkit.
- Configurar um agente para que descubra e utilize as ferramentas disponibilizadas pelo servidor MCP.
- Utilizar ferramentas MCP através de linguagem natural.

## Abordagem

Eis a abordagem geral que temos de seguir:

- Criar um agente e definir o respetivo pedido de sistema.
- Criar um servidor MCP com ferramentas de calculadora.
- Ligar o Agent Builder ao servidor MCP.
- Testar a invocação de ferramentas pelo agente através de linguagem natural.

Ótimo, agora que compreendemos o fluxo, vamos configurar um agente de IA para utilizar ferramentas externas através do MCP e melhorar as suas capacidades!

## Pré-requisitos

- [Visual Studio Code](https://code.visualstudio.com/)
- [Microsoft Foundry Toolkit para Visual Studio Code](https://aka.ms/AIToolkit)
- Python 3.13.17 e um projeto do Microsoft Foundry com uma implementação de modelo.
  Os pedidos ao modelo podem implicar custos.

## Exercício: utilizar um servidor

Neste exercício, vai criar, executar e melhorar um agente de IA com ferramentas de
um servidor MCP no Visual Studio Code, utilizando o Microsoft Foundry Toolkit.

### -0- Passo preliminar: adicionar uma implementação do Microsoft Foundry GPT-5.1

Crie um recurso do Microsoft Foundry, implemente o **GPT-5.1**, e adicione a implementação
a **Os meus modelos**. Consulte o
[calendário de descontinuação de modelos](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
ao escolher uma implementação.

1. Abra o **Microsoft Foundry Toolkit** na **Barra de atividades**.
1. Na secção **Catálogo** selecione **Modelos** para abrir o **Catálogo de modelos**. Ao selecionar **Modelos** abre-se o **Catálogo de modelos** num novo separador do editor.
1. Ligue o seu projeto do Microsoft Foundry e selecione a implementação **GPT-5.1** .
1. Clique em **+ Adicionar** para adicionar a implementação à lista **Os meus modelos** .
1. Na **Barra de atividades**, confirme que a implementação aparece na lista.

### -1- Criar um agente

O **Agent (Prompt) Builder** permite-lhe criar e personalizar os seus próprios agentes com tecnologia de IA. Nesta secção, vai criar um novo agente e atribuir-lhe um modelo para dar suporte à conversa.

1. Abra o **Microsoft Foundry Toolkit** na **Barra de atividades**.
1. Na secção **Ferramentas** selecione **Agent (Prompt) Builder**. Ao selecionar **Agent (Prompt) Builder** abre-se o **Agent (Prompt) Builder** num novo separador do editor.
1. Clique no botão **+ Novo agente** . A extensão inicia um assistente de configuração através da **Paleta de comandos**.
1. Introduza o nome **Calculator Agent** e prima **Enter**.
1. No **Agent (Prompt) Builder**, selecione a sua implementação do Foundry **GPT-5.1** .

### -2- Criar um pedido de sistema para o agente

Com a estrutura do agente criada, está na altura de definir a sua personalidade e finalidade. Nesta secção, vai utilizar a funcionalidade **Gerar pedido de sistema** para descrever o comportamento pretendido para o agente — neste caso, um agente de calculadora — e pedir ao modelo que crie o pedido de sistema.

1. Na secção **Pedidos** clique no botão **Gerar pedido de sistema** . Este botão abre o criador de pedidos, que utiliza IA para gerar um pedido de sistema para o agente.
1. Na janela **Gerar um pedido** introduza o seguinte: `You are a helpful and efficient math assistant. When given a problem involving basic arithmetic, you respond with the correct result.`
1. Clique no botão **Gerar** . É apresentada uma notificação no canto inferior direito a confirmar que o pedido de sistema está a ser gerado. Quando a geração estiver concluída, o pedido aparece no campo **Pedido de sistema** do **Agent (Prompt) Builder**.
1. Reveja o **Pedido de sistema** e modifique-o, se necessário.

### -3- Criar um servidor MCP

Agora que definiu o pedido de sistema do agente — que orienta o seu comportamento e as respostas — está na altura de lhe dar capacidades práticas. Nesta secção, vai criar um servidor MCP de calculadora com ferramentas para efetuar operações de adição, subtração, multiplicação e divisão. Este servidor permitirá que o agente faça operações matemáticas em tempo real em resposta a instruções em linguagem natural.

![Captura de ecrã da secção inferior da interface do Calculator Agent no Microsoft Foundry Toolkit para Visual Studio Code.](../../../../translated_images/pt-PT/aitk-add-mcp-server.9742cfddfe808353.webp)

O Microsoft Foundry Toolkit inclui modelos para criar servidores MCP. Vamos
utilizar o modelo Python para o servidor MCP de calculadora.

Mantenha o servidor ligado à interface de loopback neste exercício local. Não envie dados confidenciais
em pedidos nem partilhe credenciais; o fornecedor do modelo recebe os pedidos.

*Nota*: Atualmente, o Toolkit suporta modelos MCP para Python e TypeScript.

1. Na secção **Ferramentas** do **Agent (Prompt) Builder**, clique no botão **+ Servidor MCP** . A extensão inicia um assistente de configuração através da **Paleta de comandos**.
1. Selecione **+ Adicionar servidor**.
1. Selecione **Criar um novo servidor MCP**.
1. Selecione **python-weather** como modelo.
1. Selecione **Pasta predefinida** para guardar o modelo do servidor MCP.
1. Introduza o seguinte nome para o servidor: **Calculator**
1. Será aberta uma nova janela do Visual Studio Code. Selecione **Sim, confio nos autores**.
1. Utilizando o terminal (**Terminal** > **Novo terminal**), crie um ambiente virtual: `python -m venv .venv`
1. Utilizando o terminal, ative o ambiente virtual:
    1. Windows PowerShell - `.\.venv\Scripts\Activate.ps1`
    1. macOS/Linux - `source .venv/bin/activate`
1. Abra **pyproject.toml** e certifique-se de que a dependência `mcp` está fixada na versão 2.x do SDK Python utilizada nesta lição: `"mcp[cli]>=2.3.0,<3"`.
1. Utilizando o terminal, instale as dependências: `pip install -e .[dev]`
1. Na vista **Explorador** da **Barra de atividades**, expanda o diretório **src** e selecione **server.py** para abrir o ficheiro no editor.
1. Substitua o código do ficheiro **server.py** pelo seguinte e guarde-o:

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

1. Abra **src/\_\_init\_\_.py**. No mcp 2.x, `host` e `port` são transmitidos a `server.run()` em vez de serem definidos em `server.settings`. Se o modelo contiver `server.settings.port = port` e `server.settings.host = "127.0.0.1"`, remova essas duas linhas e altere a chamada `server.run(...)` no mesmo ramo para que o servidor utilize o transporte Streamable HTTP (ponto final `/mcp`) em vez do transporte SSE obsoleto:

    ```python
    server.run(transport="streamable-http", host="127.0.0.1", port=port, stateless_http=True)
    ```

1. Abra **.aitk/mcp.json**. Se a entrada do servidor utilizar `"type": "sse"` com um URL terminado em `/sse`, altere-a para que o Agent Builder se ligue ao ponto final Streamable HTTP (mantenha o nome do servidor e a porta gerados pelo modelo):

    ```json
    {
      "type": "http",
      "url": "http://127.0.0.1:3001/mcp"
    }
    ```

### -4- Executar o agente com o servidor MCP de calculadora

Agora que o agente tem ferramentas, está na altura de as utilizar! Nesta secção, vai enviar instruções ao agente para testar e validar se utiliza a ferramenta adequada do servidor MCP de calculadora.

![Captura de ecrã do Calculator Agent a invocar ferramentas MCP de calculadora no Microsoft Foundry Toolkit.](../../../../translated_images/pt-PT/aitk-agent-response-with-tools.e7c781869dc8041a.webp)

Vai executar o servidor MCP de calculadora no seu computador local. O **Agent
Builder** aloja um cliente MCP que se liga ao servidor.

1. Prima `F5` para iniciar a depuração do servidor MCP. O **Agent (Prompt) Builder** abre-se num novo separador do editor. O estado do servidor é apresentado no terminal.
1. No campo **Pedido do utilizador** do **Agent (Prompt) Builder**, introduza o seguinte pedido: `I bought 3 items priced at $25 each, and then used a $20 discount. How much did I pay?`
1. Clique no botão **Executar** para gerar a resposta do agente.
1. Reveja o resultado do agente. O resultado aritmético correto é **$55**.
1. Verifique os detalhes das chamadas às ferramentas. O modelo pode escolher ferramentas diferentes ou responder
   sem utilizar nenhuma. Uma execução baseada em ferramentas pode seguir estes passos:
    - O agente seleciona as ferramentas **multiplicar** e **subtrair** .
    - Os valores correspondentes `a` e `b` são atribuídos à ferramenta **multiplicar** .
    - Os valores correspondentes `a` e `b` são atribuídos à ferramenta **subtrair** .
    - A resposta de cada ferramenta é apresentada na respetiva **Resposta da ferramenta**.
    - O resultado final do modelo é apresentado na resposta final do **Modelo**.
1. Envie instruções adicionais para testar melhor o agente. Pode modificar o pedido existente no campo **Pedido do utilizador** clicando no campo e substituindo o pedido existente.
1. Quando terminar de testar o agente, pode parar o servidor através do **terminal** introduzindo **CTRL/CMD+C** para sair.

## Resolução de problemas

Se a instalação das dependências falhar, verifique a versão do Python e o resultado
do terminal e, em seguida, tente novamente depois de ativar o ambiente virtual. Se o agente
não conseguir estabelecer ligação, verifique a porta gerada e o resultado do terminal do servidor.

## Trabalho prático

Experimente adicionar uma entrada de ferramenta adicional ao ficheiro **server.py** , (por exemplo, para devolver a raiz quadrada de um número). Envie instruções adicionais que exijam que o agente utilize a nova ferramenta (ou as ferramentas existentes). Não se esqueça de reiniciar o servidor para carregar as ferramentas adicionadas.

## Solução

[Solução](./solution/README.md)

## Principais conclusões

Eis as principais conclusões deste capítulo:

- O Microsoft Foundry Toolkit pode utilizar servidores MCP e as respetivas ferramentas.
- Pode adicionar novas ferramentas aos servidores MCP, ampliando as capacidades do agente para responder a requisitos em evolução.
- O Microsoft Foundry Toolkit inclui modelos de servidores MCP para criar ferramentas personalizadas.

## Verifique a sua compreensão

O que deve fazer depois de adicionar uma ferramenta a um servidor em execução? Reinicie o
servidor e, em seguida, confirme que o anfitrião descobre e invoca a nova ferramenta.

## Recursos adicionais

- [Documentação do Microsoft Foundry Toolkit](https://aka.ms/AIToolkit/doc)

## O que se segue

Regresse ao [percurso de aprendizagem](../README.md#your-learning-path) para continuar a
lições fundamentais e fase de segurança.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->