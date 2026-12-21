# Laboratório 2: Conecte um agente de navegador a ferramentas MCP modernas

Crie um agente de automação de navegador que descubra ferramentas, navegue por uma página com
Playwright e, opcionalmente, envie resultados de ferramentas para um modelo do Microsoft Foundry.
Esta aula tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Nível:** Intermediário. **Duração:** 45–90 minutos, sem incluir configuração, downloads,
e provisionamento na nuvem.

## Objetivos de aprendizagem

- Distinguir o host do agente, o cliente MCP, o servidor e a API do provedor do modelo.
- Descobrir os recursos do servidor sem o handshake de inicialização legado.
- Navegar por uma página e extrair o conteúdo visível com um navegador headless real.
- Converter esquemas e resultados tipados de ferramentas MCP em mensagens do provedor do modelo.
- Limitar permissões, custos e loops de chamadas de ferramentas.

## Pré-requisitos

Conclua [Laboratório 1](../lab1/README.md), depois instale o CPython **3.13.17**.
O exemplo fixa a versão do SDK MCP **2.3.0**, Playwright **1.65.2**, OpenAI SDK **3.59.0**,
e debugpy opcional **1.8.22**. Os comandos de instalação, os dois transportes e os testes
estão no [exemplo executável](code/README.md).

## Como funciona a ferramenta de navegador

O [servidor de navegador](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) usa o SDK Python e encapsula
a API Chromium do Playwright. O Playwright controla um navegador a partir do Python. A
única ferramenta do servidor, `inspect_lesson_page`, carrega uma página incluída
por meio da interceptação de solicitações do Playwright; todas as outras solicitações do navegador são
abortadas. Não é necessário ter uma conta, extrair dados de sites, enviar arquivos nem alterar um site real.
Este é um adaptador de navegador intencionalmente limitado, não um substituto
para todas as ferramentas do projeto externo Playwright MCP.

## Execute e inspecione o agente

1. Siga [as instruções de configuração do exemplo](code/README.md#install-and-run) e execute `agent.py`
   sem `--model`.
2. Localize `MCP 2026-07-28` e `"resultType": "complete"` na saída.
   O resultado estruturado tem o título `MCP browser lesson` e três
   cabeçalhos: `Browser automation with MCP`, `Discover`, e `Inspect`.
3. Compare o texto retornado com [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Altere o
   texto na sua cópia local, execute o agente novamente e observe a saída alterada.
   Restaure o texto original depois.

Abra [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). A conexão fixa
`mode="2026-07-28"` e envia `client.session.send_discover("2026-07-28")`
explicitamente; em seguida, valida e adota a resposta. Um resultado de descoberta em cache ou sintético
não é evidência suficiente de uma resposta do servidor.
O SDK marca cada solicitação com a versão do protocolo e os recursos do cliente;
não há handshake de inicialização nem sessão de protocolo implícita.

A integração do modelo lista as ferramentas, passa cada `input_schema` uma ao provedor,
registra os IDs das chamadas de ferramenta do assistente, chama a ferramenta escolhida e, em seguida, retorna o
resultado estruturado completo em uma mensagem de ferramenta correspondente. Ferramentas desconhecidas e
argumentos malformados falham explicitamente. Oito rodadas do modelo limitam o loop.

## Conecte um modelo ou host visual

O [caminho opcional do modelo](code/README.md#optional-microsoft-foundry-inference)
usa o Azure OpenAI na API dos Microsoft Foundry Models `/openai/v1/` . Informe o nome da sua
própria implantação por meio de `AZURE_OPENAI_DEPLOYMENT`. A execução com `--model`
ativa custos de inferência; a execução padrão não.

Para um host visual de desktop, inicie `browser_server.py http` e adicione um servidor personalizado
Streamable HTTP em `http://127.0.0.1:3001/mcp`. Use
[Inspector 2.18.0](../inspector/README.md) ou uma versão do Toolkit compatível com
o protocolo atual. Não selecione todas as ferramentas de um catálogo externo só
para fazer uma conexão funcionar. Verifique a descoberta e habilite apenas a ferramenta necessária
para este exercício.

Se o host ainda enviar `initialize`, isso não comprova o caminho de protocolo atual desta
aula. Use o cliente Python com versão fixada em vez de fazer downgrade silenciosamente.
Agentes hospedados remotamente no Foundry não podem acessar este endpoint de loopback.

## Teste e reflita

No diretório do módulo, use o [comando de teste completo](../README.md#install-and-test-the-complete-module).
O teste do navegador executa o Chromium real na fixture incluída; os testes do provedor
usam o SDK OpenAI real com respostas HTTP tipadas e roteamento real de ferramentas MCP.
Nenhuma credencial de nuvem é usada.

Explique qual limite impede que o conteúdo da página se transforme em instruções,
por que esta ferramenta não tem um parâmetro de URL arbitrário e como os
`resultType`/`structuredContent` campos diferem das mensagens de chat do provedor.

**Verificação:** O modelo recebe o texto da página como dados de ferramenta não confiáveis, enquanto o
servidor limita a navegação à página incluída. O resultado MCP descreve a
chamada da ferramenta; as mensagens do provedor transportam a conversa e a resposta da ferramenta.
As instruções do modelo, por si só, não são um limite de segurança.

Se o Chromium estiver ausente, execute novamente o comando de instalação do navegador no ambiente
do exemplo. Para erros de conexão ou do provedor, consulte a
[solução de problemas do exemplo](code/README.md#troubleshooting).

Você descobriu um servidor e inspecionou uma página com limites definidos. Volte para
a [aula anterior: Laboratório 1](../lab1/README.md), ou continue para
[Laboratório 3: Crie e depure um servidor de clima](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->