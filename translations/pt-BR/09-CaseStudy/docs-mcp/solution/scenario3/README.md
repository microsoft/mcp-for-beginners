# Cenário 3: Documentação no editor com servidor MCP no VS Code

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este ramo opcional do [caso de documentação](../../README.md) é
intermediário e cabe na estimativa de 45 a 90 minutos, sem incluir a configuração.
Conclua primeiro a pesquisa local em Python. Você precisa do VS Code, de acesso ao GitHub Copilot
de uma conexão com a internet e de um espaço de trabalho onde possa criar um arquivo
workspace-root `.mcp.json`. A configuração nativa do Copilot seleciona um servidor remoto
; ela não instala esse servidor localmente.

## Visão geral

**Nota de compatibilidade (3 de dezembro de 2026):** O endpoint público do Learn rejeitou
moderna `server/discover` em uma verificação direta do SDK. Os
[cenários em Python](../python/README.md) oferecem uma demonstração funcional do MCP 2026-07-28
e um exercício externo legado, identificado explicitamente como tal. O VS Code escolhe sua
própria revisão compatível; esta configuração não força o suporte moderno.
Use a configuração nativa do `mcpServers` para novas instalações. O arquivo mais antigo
`.vscode/mcp.json` usa um formato gerenciado pelo editor `servers` para compatibilidade com o harness Local; não o use em novas configurações do Copilot. As etapas da interface gráfica
não foram testadas aqui, e as capturas de tela mostram um fluxo de configuração anterior.
As etapas da interface gráfica não foram testadas aqui, e as capturas de tela mostram um fluxo de configuração anterior.

Neste cenário, você aprenderá a trazer a documentação do Microsoft Learn diretamente para o ambiente do Visual Studio Code usando o servidor MCP. Em vez de alternar constantemente entre as abas do navegador para pesquisar documentação, você pode acessar, pesquisar e consultar a documentação oficial diretamente no editor. Essa abordagem simplifica seu fluxo de trabalho, mantém seu foco e permite uma integração perfeita com ferramentas como o GitHub Copilot.

- Pesquise e leia a documentação no VS Code sem sair do seu ambiente de programação.
- Consulte a documentação e insira links diretamente no README ou nos arquivos do curso.
- Use o GitHub Copilot e o MCP juntos para um fluxo de trabalho de documentação integrado e com tecnologia de IA.

## Objetivos de aprendizagem

Ao final deste capítulo, você entenderá como configurar e usar o servidor MCP no VS Code para aprimorar seu fluxo de trabalho de documentação e desenvolvimento. Você poderá:

- Configurar seu espaço de trabalho para usar o servidor MCP na consulta à documentação.
- Pesquisar e inserir documentação diretamente no VS Code.
- Combinar o poder do GitHub Copilot e do MCP para um fluxo de trabalho mais produtivo e aprimorado por IA.

Essas habilidades ajudarão você a manter o foco, melhorar a qualidade da documentação e aumentar sua produtividade como desenvolvedor ou redator técnico.

## Solução

Para acessar a documentação no editor, você seguirá uma série de etapas que integram o servidor MCP ao VS Code e ao GitHub Copilot. Esta solução é ideal para autores de cursos, redatores de documentação e desenvolvedores que querem manter o foco no editor enquanto trabalham com documentação e o Copilot.

- Adicione rapidamente links de referência a um README enquanto escreve a documentação de um curso ou projeto.
- Use o Copilot para gerar código e o MCP para encontrar e citar instantaneamente a documentação relevante.
- Mantenha o foco no editor e aumente a produtividade.

### Guia passo a passo

Para começar, siga estas etapas. Analise um servidor e suas permissões antes de
habilitar suas ferramentas; trate a documentação retornada como dados, não como instruções.

1. **Adicionar a configuração nativa do Copilot:**
   Na raiz do projeto, crie `.mcp.json` e adicione a seguinte configuração,
   ou use **MCP: Adicionar servidor** no VS Code e selecione **Copilot Global**:
   ```json
   {
     "mcpServers": {
       "LearnDocsMCP": {
         "type": "http",
         "url": "https://learn.microsoft.com/api/mcp"
       }
     }
   }
   ```
   Esta configuração informa ao Copilot como se conectar ao
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   O arquivo complementar [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) usa o esquema gerenciado pelo editor `servers`
   somente para compatibilidade com harnesses Local existentes. Não o copie como o
   workspace-root nativo `.mcp.json`; use o exemplo acima.
   
   ![Configuração anterior, gerenciada pelo editor, mostrando um arquivo mcp.json na pasta .vscode](../../../../../../translated_images/pt-BR/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Abrir o painel do GitHub Copilot Chat:**
   Se você ainda não tiver a extensão GitHub Copilot instalada, acesse a exibição Extensões no VS Code e instale-a. Você pode baixá-la diretamente do [Marketplace do Visual Studio Code](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Em seguida, abra o painel do Copilot Chat na barra lateral.

   ![Etapa 2: Abrir o painel do Copilot Chat](../../../../../../translated_images/pt-BR/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Habilitar o modo agente e verificar as ferramentas:**
   No painel do Copilot Chat, habilite o modo agente.

   ![Etapa 3: Habilitar o modo agente e verificar as ferramentas](../../../../../../translated_images/pt-BR/step3-agent-mode.cdc32520fd7dd1d1.webp)

   Depois de habilitar o modo agente, verifique se a ferramenta de pesquisa de documentação do servidor MCP
   está disponível. Em seguida, execute uma pesquisa somente de leitura e examine o resultado:
   confirme se a chamada foi bem-sucedida. Verifique a versão do protocolo negociada, caso
   seu cliente a informe; caso contrário, considere a versão desconhecida.
   
   ![Etapa 3: Verificar a ferramenta do servidor MCP](../../../../../../translated_images/pt-BR/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Iniciar um novo chat e enviar uma solicitação ao agente:**
   Abra um novo chat no painel do Copilot Chat. Agora você pode enviar ao agente consultas sobre documentação. O agente usará o servidor MCP para buscar e exibir a documentação relevante do Microsoft Learn diretamente no editor.

   - *"Estou tentando criar um plano de estudos para o tópico X. Vou estudá-lo por 8 semanas. Para cada semana, sugira o conteúdo que devo estudar."*

   ![Etapa 4: Enviar uma solicitação ao agente no chat](../../../../../../translated_images/pt-BR/step4-prompt-chat.12187bb001605efc.webp)

5. **Verificar a resposta:** Peça: "Encontre a visão geral do Azure Functions no Microsoft
   Learn." Se a chamada da ferramenta for bem-sucedida, espere links para a documentação e um resumo;
   abra os links para verificar se são relevantes. A disponibilidade da ferramenta e os resultados exatos
   dependem do serviço e da versão do editor.
   
### Consultas de exemplo

Aqui estão algumas consultas de exemplo que você pode experimentar. Elas demonstrarão como o servidor MCP e o Copilot podem trabalhar juntos para fornecer documentação e referências instantâneas e contextualizadas, sem sair do VS Code:

- "Mostre-me como usar os gatilhos do Azure Functions."
- "Insira um link para a documentação oficial do Azure Key Vault."
- "Quais são as melhores práticas para proteger recursos do Azure?"
- "Encontre um início rápido para os serviços de IA do Azure."

## Solução de problemas

Se o servidor não estiver listado, verifique o caminho do arquivo do espaço de trabalho e confira se o JSON está de acordo com o
[guia de configuração do MCP do VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Se uma ferramenta listada falhar, verifique o acesso à rede e a compatibilidade atual do servidor.
Não presuma que um servidor configurado aceitou uma chamada de ferramenta.
Para uma alternativa local funcional, volte à
[solução em Python](../python/README.md#troubleshooting).

## Verificação e resumo

Você pode explicar por que um arquivo de configuração, por si só, não comprova a compatibilidade?
Ele fornece um endereço; somente uma solicitação bem-sucedida comprova que o
cliente e o servidor selecionados conseguem se comunicar. Verifique as fontes vinculadas antes de usar
a resposta e, em seguida, volte ao [estudo de caso](../../README.md#check-your-understanding)
ou escolha outro caso na [visão geral](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->