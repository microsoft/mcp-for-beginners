# Laboratório 2: Ligar um agente de navegador a ferramentas MCP modernas

Crie um agente de automatização do navegador que descobre ferramentas, navega numa página com
Playwright e, opcionalmente, envia os resultados das ferramentas para um modelo do Microsoft Foundry.
Esta lição destina-se à [Especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Nível:** Intermédio. **Duração:** 45–90 minutos, sem contar a configuração, as transferências,
nem o aprovisionamento na cloud.

## Objetivos de aprendizagem

- Distinga o anfitrião do agente, o cliente MCP, o servidor e a API do fornecedor do modelo.
- Descubra as capacidades do servidor sem o handshake de inicialização legado.
- Navegue numa página e extraia conteúdo visível com um navegador headless real.
- Converta esquemas de ferramentas MCP tipados e resultados em mensagens do fornecedor do modelo.
- Limite as permissões, os custos e os ciclos de chamadas de ferramentas.

## Pré-requisitos

Conclua [o Laboratório 1](../lab1/README.md), depois instale o CPython **3.13.17**.
O exemplo fixa as versões do SDK MCP **2.3.0**, do **1.65.2**, do **3.59.0**,
e do debugpy opcional **1.8.22**. Os comandos de instalação, ambos os transportes e os testes
estão no [exemplo executável](code/README.md).

## Como funciona a ferramenta de navegador

O [servidor de navegador](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) usa o SDK Python e encapsula
a API Chromium do Playwright. O Playwright controla um navegador a partir de Python. A
única ferramenta do servidor, `inspect_lesson_page`, carrega uma página incluída no pacote
através da interceção de pedidos do Playwright; todos os outros pedidos do navegador são
abortados. Não é necessária nenhuma conta, recolha de dados de sites, carregamento de ficheiros ou alteração de sites reais.
Este é um adaptador de navegador deliberadamente limitado, não um substituto
de todas as ferramentas do projeto externo Playwright MCP.

## Execute e inspecione o agente

1. Siga a [configuração do exemplo](code/README.md#install-and-run) e execute `agent.py`
   sem `--model`.
2. Encontre `MCP 2026-07-28` e `"resultType": "complete"` na saída.
   O resultado estruturado tem o título `MCP browser lesson` e três
   títulos: `Browser automation with MCP`, `Discover`, e `Inspect`.
3. Compare o texto devolvido com [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Altere o
   texto na sua cópia local, volte a executar o agente e observe as alterações no resultado.
   Restaure o texto original depois.

Abra [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). A ligação fixa
`mode="2026-07-28"` e envia `client.session.send_discover("2026-07-28")`
explicitamente, depois valida e aceita a resposta. Um resultado de descoberta em cache ou sintético
não constitui prova suficiente de uma resposta do servidor.
O SDK inclui em cada pedido a versão do protocolo e as capacidades do cliente;
não há handshake de inicialização nem sessão de protocolo implícita.

A integração do modelo apresenta as ferramentas e passa cada `input_schema` ao fornecedor,
regista os IDs das chamadas de ferramentas do assistente, chama a ferramenta escolhida e, em seguida, devolve o
resultado estruturado completo numa mensagem de ferramenta correspondente. As ferramentas desconhecidas e os
argumentos malformados geram erros explícitos. Oito rondas do modelo limitam o ciclo.

## Ligue um modelo ou anfitrião visual

O [caminho opcional do modelo](code/README.md#optional-microsoft-foundry-inference)
usa a API `/openai/v1/` do Azure OpenAI nos Microsoft Foundry Models. Forneça o seu
próprio nome de implementação através de `AZURE_OPENAI_DEPLOYMENT`. A execução com `--model`
permite incorrer em custos de inferência; a execução predefinida não.

Para um anfitrião visual de ambiente de trabalho, inicie `browser_server.py http` e adicione um servidor
HTTP Streamable personalizado em `http://127.0.0.1:3001/mcp`. Utilize o
[Inspector 2.18.0](../inspector/README.md) ou uma versão do Toolkit compatível com
o protocolo atual. Não selecione todas as ferramentas de um catálogo externo só
para conseguir estabelecer uma ligação. Verifique a descoberta e ative apenas a ferramenta necessária
para este exercício.

Se o anfitrião continuar a enviar `initialize`, não está a demonstrar o caminho do protocolo atual deste laboratório.
Utilize o cliente Python fixado em vez de fazer um downgrade silencioso.
Os agentes alojados remotamente no Foundry não conseguem aceder a este ponto final de loopback.

## Teste e reflita

No diretório do módulo, utilize o [comando de teste completo](../README.md#install-and-test-the-complete-module).
O teste do navegador executa o Chromium real na página de teste incluída no pacote; os testes do fornecedor
utilizam o SDK OpenAI real com respostas HTTP tipadas e encaminhamento real de ferramentas MCP.
Não são utilizadas credenciais da cloud.

Explique que limite impede que o conteúdo da página se transforme em instruções,
porque é que esta ferramenta não tem um parâmetro de URL arbitrário e de que forma os campos
`resultType`/`structuredContent` diferem das mensagens de chat do fornecedor.

**Verificação:** O modelo recebe o texto da página como dados não fidedignos da ferramenta, enquanto o
servidor limita a navegação à página incluída no pacote. O resultado MCP descreve a
chamada da ferramenta; as mensagens do fornecedor transportam a conversa e a resposta da ferramenta.
As instruções do modelo, por si só, não constituem um limite de segurança.

Se o Chromium estiver em falta, volte a executar o comando de instalação do navegador no ambiente
do exemplo. Para erros de ligação ou do fornecedor, consulte a
[resolução de problemas do exemplo](code/README.md#troubleshooting).

Descobriu um servidor e inspecionou uma página com limites definidos. Regresse a
à [lição anterior: Laboratório 1](../lab1/README.md), ou avance para
[Laboratório 3: Criar e depurar um servidor meteorológico](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->