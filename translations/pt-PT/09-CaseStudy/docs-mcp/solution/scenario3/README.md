# Cenário 3: Documentação no editor com servidor MCP no VS Code

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Este ramo opcional do [caso de documentação](../../README.md) é
de nível intermédio e enquadra-se na estimativa de 45–90 minutos, sem contar com a configuração.
Conclua primeiro a pesquisa local em Python. Precisa do VS Code, de acesso ao GitHub Copilot
de uma ligação à Internet e de uma área de trabalho onde possa criar um ficheiro na
raiz da área de trabalho `.mcp.json`. A configuração nativa do Copilot seleciona um servidor remoto
; não instala esse servidor localmente.

## Descrição geral

**Nota de compatibilidade (3 de dezembro de 2026):** O ponto de acesso público do Learn rejeitou a
moderna `server/discover` num teste direto do SDK. Os
[cenários Python](../python/README.md) fornecem uma demonstração local funcional do MCP 2026-07-28
e um exercício externo legado devidamente identificado. O VS Code escolhe a sua
própria revisão compatível; esta configuração não força o suporte moderno.
Use a `mcpServers` configuração
`.vscode/mcp.json` mais antigo `servers` formato gerido pelo editor para compatibilidade com o harness Local; não o use para novas configurações do Copilot. Os passos da interface gráfica
não foram testados aqui, e as capturas de ecrã mostram um fluxo de configuração anterior.
As capturas de ecrã mostram um fluxo de configuração anterior.

Neste cenário, irá aprender a integrar diretamente a documentação do Microsoft Learn no seu ambiente do Visual Studio Code através do servidor MCP. Em vez de mudar constantemente de separador no navegador para procurar documentação, poderá aceder à documentação oficial, pesquisá-la e consultá-la diretamente no editor. Esta abordagem simplifica o seu fluxo de trabalho, mantém o seu foco e permite uma integração perfeita com ferramentas como o GitHub Copilot.

- Pesquise e leia documentação no VS Code sem sair do seu ambiente de programação.
- Consulte a documentação e insira ligações diretamente no seu README ou nos ficheiros do curso.
- Utilize o GitHub Copilot e o MCP em conjunto para um fluxo de trabalho de documentação fluido e baseado em IA.

## Objetivos de aprendizagem

No final deste capítulo, compreenderá como configurar e utilizar o servidor MCP no VS Code para melhorar o seu fluxo de trabalho de documentação e desenvolvimento. Será capaz de:

- Configurar a sua área de trabalho para utilizar o servidor MCP na consulta de documentação.
- Pesquisar e inserir documentação diretamente no VS Code.
- Combinar o poder do GitHub Copilot e do MCP para um fluxo de trabalho mais produtivo e assistido por IA.

Estas competências irão ajudá-lo a manter o foco, melhorar a qualidade da documentação e aumentar a sua produtividade como programador ou redator técnico.

## Solução

Para aceder à documentação no editor, irá seguir uma série de passos que integram o servidor MCP com o VS Code e o GitHub Copilot. Esta solução é ideal para autores de cursos, redatores de documentação e programadores que pretendem manter o foco no editor enquanto trabalham com documentação e o Copilot.

- Adicione rapidamente ligações de referência a um README enquanto escreve documentação para um curso ou projeto.
- Utilize o Copilot para gerar código e o MCP para encontrar e citar instantaneamente documentação relevante.
- Mantenha o foco no editor e aumente a produtividade.

### Guia passo a passo

Para começar, siga estes passos. Analise um servidor e as respetivas permissões antes de
ativar as suas ferramentas; trate a documentação devolvida como dados, não como instruções.

1. **Adicione a configuração nativa do Copilot:**
   Na raiz do projeto, crie `.mcp.json` e adicione a seguinte configuração,
   ou utilize **MCP: Adicionar servidor** no VS Code e selecione **Global do Copilot**:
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
   Esta configuração indica ao Copilot como estabelecer ligação ao
   [`Microsoft Learn Docs MCP server`](https://github.com/MicrosoftDocs/mcp).
   O ficheiro [`mcp.json`](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) que o acompanha utiliza o esquema gerido pelo editor `servers`
   apenas para compatibilidade com o harness Local existente. Não o copie como configuração nativa da
   raiz da área de trabalho `.mcp.json`; utilize antes o exemplo acima.
   
   ![Configuração anterior, gerida pelo editor, que mostra um ficheiro mcp.json na pasta .vscode](../../../../../../translated_images/pt-PT/step1-mcp-json.c06a007fccc3edfa.webp)
    
2. **Abra o painel do GitHub Copilot Chat:**
   Se ainda não tiver a extensão GitHub Copilot instalada, aceda à vista Extensões no VS Code e instale-a. Pode transferi-la diretamente do [Marketplace do Visual Studio Code](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot-chat). Em seguida, abra o painel Copilot Chat na barra lateral.

   ![Passo 2: Abra o painel Copilot Chat](../../../../../../translated_images/pt-PT/step2-copilot-panel.f1cc86e9b9b8cd1a.webp)

3. **Ative o modo de agente e verifique as ferramentas:**
   No painel Copilot Chat, ative o modo de agente.

   ![Passo 3: Ative o modo de agente e verifique as ferramentas](../../../../../../translated_images/pt-PT/step3-agent-mode.cdc32520fd7dd1d1.webp)

   Depois de ativar o modo de agente, verifique se a ferramenta de pesquisa de documentação do servidor MCP
   está disponível. Em seguida, execute uma pesquisa só de leitura e inspecione o resultado:
   confirme que a chamada é bem-sucedida. Verifique a versão do protocolo negociada, caso
   o seu cliente a indique; caso contrário, considere a versão desconhecida.
   
   ![Passo 3: Verifique a ferramenta do servidor MCP](../../../../../../translated_images/pt-PT/step3-verify-mcp-tool.76096a6329cbfecd.webp)
4. **Inicie uma nova conversa e dê uma instrução ao agente:**
   Abra uma nova conversa no painel Copilot Chat. Agora pode dar instruções ao agente com as suas consultas sobre documentação. O agente utilizará o servidor MCP para obter e apresentar documentação relevante do Microsoft Learn diretamente no editor.

   - *"Estou a tentar elaborar um plano de estudo para o tema X. Vou estudá-lo durante 8 semanas; para cada semana, sugere conteúdos que eu deva abordar."*

   ![Passo 4: Dê uma instrução ao agente na conversa](../../../../../../translated_images/pt-PT/step4-prompt-chat.12187bb001605efc.webp)

5. **Verifique a resposta:** Peça: «Encontre a descrição geral do Azure Functions no Microsoft
   Learn.» Se a chamada à ferramenta for bem-sucedida, espere ligações para documentação e um resumo;
   abra as ligações para verificar se são relevantes. A disponibilidade das ferramentas e os resultados exatos
   dependem do serviço e da versão do seu editor.
   
### Consultas de exemplo

Eis alguns exemplos de consultas que pode experimentar. Estas consultas demonstram como o servidor MCP e o Copilot podem trabalhar em conjunto para fornecer documentação e referências instantâneas e contextualizadas, sem sair do VS Code:

- «Mostre-me como utilizar acionadores do Azure Functions.»
- «Insira uma ligação para a documentação oficial do Azure Key Vault.»
- «Quais são as melhores práticas para proteger os recursos do Azure?»
- «Encontre um guia de introdução rápida para os serviços de IA do Azure.»

## Resolução de problemas

Se o servidor não aparecer na lista, verifique o caminho do ficheiro da área de trabalho e o JSON de acordo com o
[guia de configuração MCP do VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration).
Se uma ferramenta listada falhar, verifique o acesso à rede e a compatibilidade atual do servidor.
Não presuma que um servidor configurado aceitou uma chamada à ferramenta.
Para uma alternativa local funcional, regresse à
[solução Python](../python/README.md#troubleshooting).

## Verificação e resumo

Pode explicar por que razão um ficheiro de configuração, por si só, não comprova a compatibilidade?
Fornece um endereço; só um pedido bem-sucedido confirma que o
cliente e o servidor selecionados conseguem comunicar. Verifique as fontes ligadas antes de utilizar
a resposta e, em seguida, regresse ao [estudo de caso](../../README.md#check-your-understanding)
ou escolha outro caso na [descrição geral](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->