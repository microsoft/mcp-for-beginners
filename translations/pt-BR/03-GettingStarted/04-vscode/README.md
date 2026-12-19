# Consumindo um servidor do GitHub Copilot no modo Agent

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Iniciante. **Estimativa de duração:** 45–90 minutos, sem incluir a configuração.
**Pré-requisito:** [Criar um cliente](../02-client/README.md), um servidor MCP
local, Visual Studio Code e a extensão GitHub Copilot.
O exercício usa o Node.js 26.14.0 LTS e um clone completo do repositório.

**Jornada:** [Anterior: Cliente com um LLM](../03-llm-client/README.md) |
[Próxima: transporte stdio](../05-stdio-server/README.md).

O Visual Studio Code com GitHub Copilot é um host MCP. O host cria um
cliente MCP para cada servidor, disponibilizando as ferramentas desse servidor no seu
editor. Por exemplo, um servidor MCP do GitHub pode permitir que você trabalhe com o GitHub por meio de
prompts, em vez de digitar cada comando em um terminal.

## Visão geral

Esta lição aborda como conectar um servidor MCP a uma sessão do Copilot no
Visual Studio Code.

## Objetivos de aprendizagem

Ao final desta lição, você será capaz de:

- Consumir um servidor MCP pelo Visual Studio Code.
- Executar recursos como ferramentas pelo GitHub Copilot.
- Configurar o Visual Studio Code para localizar e gerenciar seu servidor MCP.

## Uso

Use a interface do VS Code para adicionar o servidor a uma sessão do Copilot. Revise o comando e as permissões do
servidor antes de iniciá-lo.

### Exemplos anteriores da interface

Estas capturas de tela ilustram uma interface anterior. Siga as etapas atuais
abaixo para as sessões do Copilot.

![Menu anterior do modo de chat com Agent selecionado.](../../../../translated_images/pt-BR/chat-mode-agent.729a22473f822216.webp)
![Seletor anterior de ferramentas listando ferramentas dos servidores fetch e memory.](../../../../translated_images/pt-BR/agent-mode-select-tools.522c7ba5df0848f8.webp)
![Lista anterior de servidores mostrando os servidores fetch e memory parados.](../../../../translated_images/pt-BR/mcp-list-servers.fce89eefe3f30032.webp)

Vamos falar mais sobre como usamos a interface visual nas próximas seções.

## Abordagem

Veja como devemos abordar isso em linhas gerais:

- Configurar um arquivo para localizar nosso servidor MCP.
- Iniciar/Conectar-se ao servidor para que ele liste seus recursos.
- Usar esses recursos pela interface do GitHub Copilot Chat.

Ótimo, agora que entendemos o fluxo, vamos tentar usar um servidor MCP pelo Visual Studio Code em um exercício.

## Exercício: consumindo um servidor

Neste exercício, vamos configurar o Visual Studio Code para localizar seu servidor MCP, para que ele possa ser usado pela interface do GitHub Copilot Chat.

### -1- Compilar o servidor

Este exemplo pressupõe que você abriu este repositório no VS Code e começa pelo
[primeiro servidor TypeScript](../01-first-server/solution/typescript/README.md).
Compile esse servidor primeiro, na pasta do projeto correspondente:

```bash
cd 03-GettingStarted/01-first-server/solution/typescript
npm install
npm run build
```

### -2- Adicionar o servidor ao Copilot

1. Em uma sessão de chat do VS Code, selecione **Copilot** como destino da sessão.
1. Abra a Paleta de Comandos, execute **MCP: Add Server**, e escolha **Command
   (stdio)**.
1. Digite `node` seguido do caminho absoluto para o arquivo compilado
   `01-first-server/solution/typescript/build/index.js` no seu checkout.
   Coloque o caminho entre aspas se ele contiver espaços.
1. Dê um nome ao servidor `hello-mcp`e escolha **Global** > **Copilot Global**.
   Revise o aviso de confiança do servidor antes de aceitá-lo.

A configuração guiada usa a configuração nativa do Copilot. O formato antigo
`.vscode/mcp.json` `servers` é gerenciado pelo editor e faz parte do
harness Local obsoleto; entradas existentes elegíveis podem ser encaminhadas, mas
não devem ser usadas como padrão para uma nova configuração do Copilot. Consulte a
[referência de configuração](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
para compartilhamento no workspace e compatibilidade.

### -3- Executar uma ferramenta

1. Peça ao Copilot para usar a `hello-mcp` ferramenta addition para somar 22 e 1.
1. Revise e aprove a chamada da ferramenta, se solicitado. Confira os detalhes da chamada
   para confirmar que ela usou a ferramenta `add` e retornou 23.

Se o servidor não iniciar, confira o caminho absoluto, confirme que `node` está no
seu PATH e inspecione a saída do servidor por meio de **MCP: List Servers**. Para
mais ajuda, consulte [Solução de problemas do MCP](https://code.visualstudio.com/docs/agents/run/manage-mcp-servers).

## Tarefa

Adicione o servidor ao Copilot, chame sua ferramenta `add` e inspecione o resultado.
Em seguida, desative o servidor quando não precisar mais dele.

## Solução

[Solução](./solution/README.md)

## Principais conclusões

As principais conclusões deste capítulo são as seguintes:

- O Visual Studio Code com GitHub Copilot é um host que cria um cliente para
  cada servidor MCP ao qual se conecta.
- A interface do GitHub Copilot Chat é como você interage com os servidores.
- A configuração nativa do Copilot é diferente do formato antigo, gerenciado pelo editor.
  Não coloque chaves de API em arquivos de configuração compartilhados.

## Verifique seu entendimento

Por que verificar a chamada da ferramenta além da resposta do chat? Os detalhes da chamada
mostram qual ferramenta MCP foi invocada e o que ela retornou.

## Exemplos

- [Calculadora em Java](../samples/java/calculator/README.md)
- [.NET Calculator](../samples/csharp/README.md)
- [Calculadora em JavaScript](../samples/javascript/README.md)
- [Calculadora em TypeScript](../samples/typescript/README.md)
- [Calculadora em Python](../samples/python/README.md)

## Recursos adicionais

- [Documentação do Visual Studio](https://code.visualstudio.com/docs/copilot/chat/mcp-servers)

## Próximos passos

- Próximo: [Criando um servidor stdio](../05-stdio-server/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->