# Consumir um servidor no modo Agent do GitHub Copilot

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Iniciante. **Estimativa de duração:** 45–90 minutos, sem contar a configuração.
**Pré-requisito:** [Criar um cliente](../02-client/README.md), um servidor MCP local
e a extensão GitHub Copilot.
O exercício utiliza Node.js 26.14.0 LTS e um clone completo do repositório.

**Percurso:** [Anterior: Cliente com um LLM](../03-llm-client/README.md) |
[Próximo: transporte stdio](../05-stdio-server/README.md).

O Visual Studio Code com o GitHub Copilot é um anfitrião MCP. O anfitrião cria um
cliente MCP para cada servidor, disponibilizando as ferramentas desse servidor no seu
editor. Por exemplo, um servidor MCP do GitHub pode permitir-lhe trabalhar com o GitHub através de
pedidos, em vez de escrever todos os comandos num terminal.

## Visão geral

Esta lição aborda a ligação de um servidor MCP a uma sessão do Copilot no
Visual Studio Code.

## Objetivos de aprendizagem

No final desta lição, será capaz de:

- Utilizar um servidor MCP através do Visual Studio Code.
- Executar capacidades, como ferramentas, através do GitHub Copilot.
- Configurar o Visual Studio Code para localizar e gerir o seu servidor MCP.

## Utilização

Utilize a interface do VS Code para adicionar o servidor a uma sessão do Copilot. Reveja o
comando e as permissões do servidor antes de o iniciar.

### Exemplos da interface anterior

Estas capturas de ecrã ilustram uma interface anterior. Siga os passos atuais
abaixo para as sessões do Copilot.

![Menu do modo de chat anterior, com Agent selecionado.](../../../../translated_images/pt-PT/chat-mode-agent.729a22473f822216.webp)
![Seletor de ferramentas anterior, com as ferramentas dos servidores fetch e memory.](../../../../translated_images/pt-PT/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Lista de servidores anterior, mostrando os servidores fetch e memory parados.](../../../../translated_images/pt-PT/mcp-list-servers.fce89eefe3f30032.webp)

Nas próximas secções, falaremos mais sobre a utilização da interface visual.

## Abordagem

Eis, em linhas gerais, a abordagem a seguir:

- Configurar um ficheiro para localizar o nosso servidor MCP.
- Iniciar/ligar-se ao servidor em questão para que este apresente as suas capacidades.
- Utilizar essas capacidades através da interface de chat do GitHub Copilot.

Ótimo, agora que compreendemos o fluxo, vamos experimentar utilizar um servidor MCP através do Visual Studio Code, num exercício.

## Exercício: consumir um servidor

Neste exercício, vamos configurar o Visual Studio Code para localizar o seu servidor MCP, para que este possa ser utilizado através da interface de chat do GitHub Copilot.

### -1- Construir o servidor

Este exemplo pressupõe que abriu este repositório no VS Code e começa pelo
[primeiro servidor TypeScript](../01-first-server/solution/typescript/README.md).
Comece por construir esse servidor, na pasta do respetivo projeto:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Adicionar o servidor ao Copilot

1. Numa sessão de chat do VS Code, selecione **Copilot** como destino da sessão.
1. Abra a Paleta de Comandos, execute **MCP: Add Server**, e escolha **Command
   (stdio)**.
1. Introduza `node` seguido do caminho absoluto para o ficheiro compilado
   `01-first-server/solution/typescript/build/index.js` na sua cópia do repositório.
   Coloque o caminho entre aspas se contiver espaços.
1. Dê um nome ao servidor `hello-mcp`e escolha **Global** > **Copilot Global**.
   Reveja o pedido de confiança do servidor antes de o aceitar.

A configuração guiada utiliza a configuração nativa do Copilot. O formato mais antigo
`.vscode/mcp.json` `servers` é gerido pelo editor e pertence ao
ambiente Local obsoleto; as entradas existentes elegíveis podem ser reencaminhadas, mas
não devem ser utilizadas como predefinição numa nova configuração do Copilot. Consulte a
[referência de configuração](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
para obter informações sobre a partilha no espaço de trabalho e a compatibilidade.

### -3- Executar uma ferramenta

1. Peça ao Copilot para utilizar a `hello-mcp` ferramenta de adição para somar 22 e 1.
1. Reveja e aprove a chamada da ferramenta, se tal lhe for pedido. Verifique os detalhes da chamada
   para confirmar que utilizou a ferramenta `add` e devolveu 23.

Se o servidor não iniciar, verifique o caminho absoluto e confirme que `node` está no
seu PATH; inspecione também a saída do servidor através de **MCP: List Servers**. Para
obter mais ajuda, consulte [Resolução de problemas do MCP](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Tarefa

Adicione o servidor ao Copilot, invoque a sua `add` ferramenta e inspecione o resultado.
Em seguida, desative o servidor quando já não precisar dele.

## Solução

[Solução](./solution/README.md)

## Principais conclusões

As principais conclusões deste capítulo são as seguintes:

- O Visual Studio Code com o GitHub Copilot é um anfitrião que cria um cliente para
  cada servidor MCP a que se liga.
- A interface de chat do GitHub Copilot é a forma de interagir com os servidores.
- A configuração nativa do Copilot difere do formato mais antigo, gerido pelo editor.
  Não coloque chaves de API em ficheiros de configuração partilhados.

## Verifique a sua compreensão

Por que motivo deve verificar a chamada da ferramenta, além da resposta do chat? Os detalhes da chamada
mostram que ferramenta MCP foi invocada e o que devolveu.

## Exemplos

- [Calculadora Java](../samples/java/calculator/README.md)
- [Calculadora .NET](../samples/csharp/README.md)
- [Calculadora JavaScript](../samples/javascript/README.md)
- [Calculadora TypeScript](../samples/typescript/README.md)
- [Calculadora Python](../samples/python/README.md)

## Recursos adicionais

- [Documentação do Visual Studio](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## O que se segue

- Próximo: [Criar um servidor stdio](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->