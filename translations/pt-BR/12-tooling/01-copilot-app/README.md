# Usar servidores MCP no app GitHub Copilot

Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Anterior:** [visão geral do módulo 12](../README.md)

**Nível:** Intermediário. **Duração:** 45–90 minutos, sem contar a instalação,
o download de dependências e o provisionamento na nuvem.

Conecte um servidor de documentação e uma calculadora local ao
[app GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
O app é o **host**: seu cliente MCP se conecta a cada servidor e disponibiliza ferramentas selecionadas
para o agente. Uma **ferramenta** é uma operação oferecida por um servidor, como
somar dois números. Um prompt, por si só, não comprova que uma ferramenta foi executada; inspecione a
chamada da ferramenta e o resultado.

Os exercícios usam duas formas de comunicação, chamadas de **transportes**. HTTP se conecta
a um endpoint de rede, ou URL. Com **stdio**, o app inicia um processo
de servidor local e troca mensagens por meio da entrada e da saída padrão.

## Objetivos de aprendizagem

- Localizar e gerenciar servidores MCP no app.
- Conectar um servidor de documentação hospedado e verificar os resultados de suas ferramentas.
- Registrar um servidor stdio local com um executável e argumentos.
- Distinguir configurações de transporte, autenticação e compatibilidade de protocolo.

## Antes de começar

Você precisa do [app GitHub Copilot](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
de uma conta conectada com permissão para usá-lo e de permissão para adicionar servidores MCP.
O exercício do Microsoft Learn precisa de acesso à internet. O exercício da calculadora
precisa de uma sessão local, de um clone deste repositório e do CPython 3.13.17.
Não são necessários recursos de nuvem nem chaves de API.

Para o exercício local, crie um ambiente virtual e instale as
[dependências do exemplo da calculadora](../../03-GettingStarted/samples/python/README.md).
Talvez o app não herde o ambiente ativado no terminal nem o diretório de trabalho;
por isso, anote os caminhos absolutos para o executável do Python e para
`mcp_calculator_server.py`.

As etapas seguem as [instruções de personalização do app](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
As capturas de tela mostram um layout antigo. A interface atual do app e sua conexão
com esses servidores não foram testadas aqui; portanto, os rótulos e as instruções podem ser diferentes.
Se uma política da organização impedir você de continuar, peça ajuda ao administrador.

## Etapa 1: Localizar os controles de MCP

1. Na barra lateral do app, selecione **Personalizar**, e depois **MCP**.
2. Explore os servidores disponíveis ou escolha a opção para adicionar um servidor personalizado.
3. Para gerenciar um servidor já instalado, abra **Instalados**.

De acordo com as instruções oficiais, os servidores MCP configurados no repositório e pela CLI também ficam disponíveis no app.
Verifique o escopo da configuração antes de alterá-la:
uma instalação pessoal e um servidor definido no repositório não são a
mesma configuração. Não copie configurações do VS Code para o app nem presuma que todos os clientes
usam o mesmo esquema de configuração.

Antes da instalação, verifique o publicador, a origem, o acesso solicitado e o comando de inicialização do servidor.
Um servidor local executa código na máquina que o inicia.
Ative somente as ferramentas necessárias para o exercício e examine as permissões antes de
permitir a execução. Não presuma que adicionar um servidor concede acesso irrestrito
nem que todas as versões do app exigem uma reinicialização; confira o status e as instruções
de recarregamento.

## Etapa 2: Conectar o Microsoft Learn

O [servidor MCP do Microsoft Learn](https://learn.microsoft.com/en-us/training/support/mcp)
pesquisa a documentação oficial e recupera artigos e exemplos de código. Seu
endpoint publicado usa HTTP com transmissão de fluxo e não exige autenticação.
O HTTP com transmissão de fluxo pode retornar uma resposta como um fluxo de eventos. Server-Sent Events
((SSE)) é o formato usado para esse tipo de fluxo; o transporte SSE antigo é uma
opção separada.

1. Em **Personalizar** > **MCP**, pesquise Microsoft Learn. Se ele estiver listado, selecione-o
   e confira as instruções de instalação. Se não estiver listado, adicione um servidor
   personalizado usando estes valores:

   | Configuração | Valor |
   | --- | --- |
   | Nome | `Microsoft Learn` |
   | Transporte | HTTP (HTTP com transmissão de fluxo), não o transporte SSE legado |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Autenticação | Nenhuma; não adicione credenciais |

2. Confirme o endpoint e conclua a instalação. Em **Instalados**, verifique
   o status da conexão e os erros relatados.
3. Em um chat no qual o servidor esteja disponível, envie:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Inspecione a chamada da ferramenta, seus argumentos e os links da documentação
   retornados. Uma resposta do modelo sem o resultado de uma ferramenta não comprova que
   a conexão funcionou. Se a ferramenta não estiver disponível, verifique o status do servidor,
   as restrições de política e os erros, em vez de considerar a resposta um sucesso.

O endpoint retornou resultados usando a revisão `2025-03-26` legada.
O suporte dele a `2026-07-28` não foi confirmado; uma pesquisa bem-sucedida
não permite determinar qual revisão seu app usou.

Abrir o endpoint em um navegador não é um teste de MCP. A documentação do Learn
observa que o acesso pelo navegador pode retornar HTTP 405. Uma falha de conexão também não é
motivo para desativar a verificação de TLS ou adicionar credenciais a esse endpoint público.

## Etapa 3: Conectar seu próprio servidor stdio

Use a [calculadora em Python](../../03-GettingStarted/samples/python/README.md).
Ela disponibiliza `add`, `subtract`, `multiply`e `divide`e não precisa de chave de API
nem de banco de dados.

1. No terminal, acesse `03-GettingStarted/samples/python` no seu clone,
   ative o ambiente virtual descrito no README do exemplo e execute:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Os mesmos comandos funcionam no macOS e no Linux depois de ativar o ambiente.
   O resultado esperado é `1 passed`. O teste inicia a calculadora com a opção do Python `-u` para saída sem buffer.
   Ele testa a calculadora por stdio, não a conexão dela
   com o app. Resolva eventuais falhas de dependência ou de teste antes de continuar.
2. Em **Personalizar** > **MCP**, adicione um servidor personalizado com as configurações a seguir.
   Os nomes exatos dos campos dependem da versão do app; a captura de tela antiga abaixo
   chama o transporte stdio de **Local**.

   | Configuração | Valor |
   | --- | --- |
   | Nome | `Calculator` |
   | Transporte | stdio (Local), não HTTP nem SSE legado |
   | Comando | Caminho absoluto para o executável do Python do seu ambiente virtual |
   | Argumentos | `-u`, seguido do caminho absoluto para `mcp_calculator_server.py`, como dois argumentos |
   | Variáveis de ambiente | Nenhuma necessária para este exemplo |

   Por exemplo, no Windows, o comando poderia ser
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   e o argumento do script poderia ser
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Substitua ambos pelos caminhos reais. Se um caminho contiver espaços, mantenha o
   executável separado dos argumentos. Insira `-u` antes do caminho do script
   e mantenha o caminho do script como um único argumento, seguindo as regras de entrada de argumentos
   do formulário. Isso configura o processo do servidor do app separadamente do teste.

   ![Captura de tela de um formulário antigo de servidor personalizado, mostrando o transporte Local, o comando, os argumentos e as variáveis de ambiente.](../../../../translated_images/pt-BR/config-stdio.7f605ca4d41a23a1.webp)

   Os valores de exemplo do servidor de arquivos na captura de tela não se aplicam a este
   exercício da calculadora. O host inicia o processo stdio; não inicie um
   listener HTTP separado nem insira uma URL. Fora do Windows, selecione o executável do Python do
   seu ambiente virtual para o sistema operacional em uso.

3. Salve a configuração e confira o status do servidor e as ferramentas disponibilizadas.
4. Em um chat no qual o servidor esteja disponível, envie:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Confirme se a chamada de `add` foi realmente executada com esses argumentos e
   retornou `8`. Opcionalmente, repita com `divide`, usando `a=10` e `b=0`, para
   inspecionar o erro da ferramenta, em vez de interpretá-lo como um resultado válido.

No stdio, o stdout transporta as mensagens MCP. Os diagnósticos do servidor devem ser enviados para o stderr.
Um processo aguardando entrada MCP em um terminal não comprova sucesso nem
falha; use um cliente MCP para verificar a descoberta, a listagem e a chamada.

A conexão entre o app e a calculadora e a exibição de erros não foram
testadas aqui. O teste independente não determina qual revisão o app
instalado usará.

## Etapa 4: Configurar a autenticação e as variáveis de ambiente

Para um servidor HTTP que exige autenticação, siga as
instruções do provedor. Prefira o fluxo de entrada OAuth compatível com o host quando o provedor
exigir OAuth, um protocolo para conceder acesso limitado a um serviço. Um ID de cliente OAuth
identifica um cliente; não é um token de acesso, e inseri-lo sozinho
não conclui a autorização.

Se um provedor exigir explicitamente um cabeçalho de chave de API, insira-o somente na
configuração do servidor apropriada e confirme como o host o armazena. Não cole
tokens em prompts, capturas de tela, código-fonte ou configurações compartilhadas. Use
HTTPS para endpoints remotos; mantenha qualquer listener HTTP de desenvolvimento vinculado ao
loopback na máquina que executa o cliente.

![Captura de tela de um formulário antigo de servidor HTTP, mostrando URL, cabeçalhos e um campo opcional para o ID de cliente OAuth.](../../../../translated_images/pt-BR/config-http.b30537274d2c549a.webp)

Este formulário antigo ilustra campos específicos do transporte, não o suporte confirmado
ao fluxo OAuth de todos os provedores. O armazenamento de credenciais, o registro OAuth,
a renovação de tokens e as conexões autenticadas não foram testados aqui.

No stdio, forneça as variáveis de ambiente necessárias ao processo filho, em vez de
incluí-las nos argumentos do comando. Não presuma que variáveis arbitrárias
de um shell interativo sejam herdadas. A calculadora não exige segredos.
Confira as permissões do servidor, mesmo quando não forem necessárias credenciais.

## Verifique separadamente a compatibilidade do protocolo

A [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
é a referência básica, não uma afirmação genérica sobre todos os hosts e serviços externos.

- [Versionamento](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  cada solicitação moderna inclui metadados de protocolo; não há `initialize`
  handshake. Os servidores implementam `server/discover`, que os clientes podem usar para
  descobrir versões e recursos compatíveis.
- [HTTP com transmissão de fluxo](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  usa solicitações POST, cabeçalhos de versão e método e metadados correspondentes na solicitação.
  `tools/call` também exige `Mcp-Name`. As sessões de protocolo e o antigo fluxo GET SSE
  foram removidos. A resposta a uma solicitação ainda pode ser um fluxo SSE.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  um processo filho local se comunica por stdin e stdout. Selecionar stdio
  não seleciona, por si só, o protocolo moderno.

A opção de transporte **SSE** legado não é o mesmo que uma resposta SSE a uma solicitação
HTTP com transmissão de fluxo. Use-a somente quando for se conectar intencionalmente a um serviço legado
com um cliente compatível. Registre qualquer conexão legada como legada,
e não como evidência de compatibilidade moderna.

O teste independente da calculadora verifica a descoberta e as chamadas modernas; ele não
comprova qual revisão o app selecionou. Para sua conexão, registre a compilação do host,
a versão do servidor, o transporte, a revisão de protocolo observada, os argumentos da ferramenta
e o resultado ou erro. As versões do SDK e um indicador de conexão verde não são
evidências do tráfego no protocolo.

## Solução de problemas

| Sintoma | O que verificar |
| --- | --- |
| O Microsoft Learn não aparece na lista | Adicione-o como servidor HTTP personalizado usando a URL acima; verifique a política da organização e o acesso à rede. |
| A calculadora não inicia | Verifique os caminhos absolutos do Python e do script, se o transporte stdio foi selecionado e se as dependências estão instaladas nesse ambiente do Python. Execute o comando pytest novamente. |
| O teste da calculadora expira ao `server/discover` | verificar as versões do Python e do SDK e repetir o teste. O teste inicia o servidor com `-u`; se ainda falhar, registre o erro em vez de presumir que a conexão funciona. |
| A conexão da calculadora no app expira | Verifique se `-u` vem antes do caminho do script nos argumentos do servidor do app. Se a conexão continuar falhando, examine o status e o erro do servidor. |
| A ferramenta não está disponível no chat | Confira o status do servidor e as ferramentas ativadas em **Instalados**, e depois examine eventuais solicitações de permissão ou erros. Confirme que o chat está usando o ambiente no qual o servidor está disponível. |
| Uma resposta não contém chamada de ferramenta | Peça explicitamente a ferramenta pelo nome e examine a chamada. Não considere uma resposta sem auxílio da ferramenta como uma conexão bem-sucedida. |
| A divisão por zero retorna um erro | Isso é esperado: o exemplo rejeita um divisor igual a zero. Use um divisor diferente de zero para obter um resultado válido. |

Não desative a verificação de TLS nem compartilhe credenciais para contornar um erro.

## Resumo

Você aprendeu a configurar um servidor HTTP hospedado e um servidor stdio local,
e a distinguir uma chamada real de ferramenta de uma resposta não verificada. Mantenha
a autenticação, as permissões das ferramentas e a compatibilidade do protocolo como verificações separadas
ao conectar seus próprios serviços.

Como verificação final, explique por que um resultado `add` bem-sucedido não comprova que o app
usou `2026-07-28`: uma conexão legada compatível poderia produzir o mesmo resultado.
Ao terminar, desative ou remova o servidor da calculadora em **Personalizar** >
**Instalados** se não precisar mais dele.

Volte à [visão geral do módulo](../README.md#finish-the-journey) para escolher um
próximo projeto ou compartilhar o que aprendeu.

## Recursos adicionais

- [Personalizar o app GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Referência de configuração do repositório do app](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Usa `.github/github-app.yml` para as configurações do repositório do app; não presuma que esse seja
  um esquema de configuração de servidor MCP.
- [Servidor MCP do Microsoft Learn](https://learn.microsoft.com/en-us/training/support/mcp)
- [Canais de comunicação da comunidade MCP](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->