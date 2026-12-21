# Utilizar servidores MCP na aplicação GitHub Copilot

Esta lição destina-se a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Anterior:** [Descrição geral do Módulo 12](../README.md)

**Nível:** Intermédio. **Duração:** 45–90 minutos, sem contar a instalação,
a transferência de dependências e o aprovisionamento na cloud.

Ligue um servidor de documentação e uma calculadora local à
[aplicação GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
A aplicação é o **anfitrião**: o respetivo cliente MCP liga-se a cada servidor e disponibiliza ferramentas selecionadas
ao agente. Uma **ferramenta** é uma operação disponibilizada por um servidor, como
somar dois números. Um pedido, por si só, não prova que uma ferramenta foi executada; inspecione a
chamada à ferramenta e o respetivo resultado.

Os exercícios utilizam duas formas de comunicação, denominadas **transportes**. O HTTP liga-se
a um ponto final de rede ou URL. Com **stdio**, a aplicação inicia um processo de servidor local
e troca mensagens através da respetiva entrada e saída padrão.

## Objetivos de aprendizagem

- Localizar e gerir servidores MCP na aplicação.
- Ligar um servidor de documentação alojado e verificar os resultados das ferramentas.
- Registar um servidor stdio local com um executável e argumentos.
- Distinguir definições de transporte, autenticação e compatibilidade de protocolo.

## Antes de começar

Precisa da [aplicação GitHub Copilot](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
de uma conta com sessão iniciada e autorizada a utilizá-la, e de permissão para adicionar servidores MCP.
O exercício do Microsoft Learn requer acesso à Internet. O exercício da calculadora
requer uma sessão local, um clone deste repositório e o CPython 3.13.17.
Não são necessários recursos na cloud nem chaves de API.

Para o exercício local, crie um ambiente virtual e instale as
[dependências do exemplo da calculadora](../../03-GettingStarted/samples/python/README.md).
A aplicação poderá não herdar o ambiente ativado ou o diretório de trabalho do terminal,
por isso, registe os caminhos absolutos para o executável do Python e para
`mcp_calculator_server.py`.

Os passos seguem as [instruções de personalização da aplicação](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
As capturas de ecrã mostram uma interface mais antiga. A interface atual da aplicação e a respetiva ligação
a estes servidores não foram testadas aqui, pelo que os nomes e as mensagens poderão ser diferentes.
Se a política da organização o impedir de continuar, peça ajuda ao administrador.

## Passo 1: Localizar os controlos MCP

1. Na barra lateral da aplicação, selecione **Personalizar**, e, em seguida, **MCP**.
2. Explore os servidores disponíveis ou escolha a opção para adicionar um servidor personalizado.
3. Para gerir um servidor já instalado, abra **Instalados**.

De acordo com as instruções oficiais, os servidores MCP configurados no repositório e através da CLI também estão disponíveis na aplicação.
Verifique o âmbito da configuração antes de a
alterar: uma instalação pessoal e um servidor definido no repositório não são a
mesma definição. Não copie as definições do VS Code para a aplicação nem parta do princípio de que todos os clientes
utilizam o mesmo esquema de configuração.

Antes da instalação, verifique o publicador do servidor, a origem, o acesso pedido e o comando de iniciação.
Um servidor local executa código na máquina que o inicia.
Ative apenas as ferramentas necessárias para o exercício e reveja as respetivas permissões antes de
permitir a execução. Não parta do princípio de que adicionar um servidor concede acesso irrestrito
ou de que todas as versões da aplicação requerem um reinício; verifique o estado e as instruções de
recarregamento.

## Passo 2: Ligar o Microsoft Learn

O [servidor MCP do Microsoft Learn](https://learn.microsoft.com/en-us/training/support/mcp)
pesquisa documentação oficial e obtém artigos e exemplos de código. O respetivo
ponto final publicado utiliza HTTP Streamable e não requer autenticação.
O HTTP Streamable pode devolver uma resposta como um fluxo de eventos. Os eventos enviados pelo servidor
(SSE) são o formato utilizado para esse tipo de fluxo; o transporte SSE antigo é uma
opção separada.

1. Em **Personalizar** > **MCP**, procure Microsoft Learn. Se estiver listado, selecione-o
   e reveja as mensagens de instalação. Se não estiver listado, adicione um servidor
   personalizado com estes valores:

   | Definição | Valor |
   | --- | --- |
   | Nome | `Microsoft Learn` |
   | Transporte | HTTP (HTTP Streamable), não o transporte SSE antigo |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Autenticação | Nenhuma; não adicione credenciais |

2. Confirme o ponto final e conclua a instalação. Em **Instalados**, inspecione
   o estado da ligação e os erros comunicados.
3. Num chat em que o servidor esteja disponível, envie:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Inspecione a invocação da ferramenta, os respetivos argumentos e as ligações para
   a documentação devolvidas. Uma resposta do modelo sem um resultado da ferramenta não prova que
   esta ligação funcionou. Se a ferramenta não estiver disponível, verifique o estado do servidor, as
   restrições de política e os erros, em vez de considerar a resposta um sucesso.

O ponto final devolveu resultados utilizando a revisão `2025-03-26` antiga.
O suporte para `2026-07-28` não foi confirmado; uma pesquisa bem-sucedida
não permite determinar que revisão a aplicação utilizou.

Abrir o ponto final num browser não é um teste MCP. A documentação do Learn
indica que o acesso através do browser poderá devolver HTTP 405. Uma falha na ligação também não é
motivo para desativar a verificação TLS ou adicionar credenciais a este ponto final público.

## Passo 3: Ligar o seu próprio servidor stdio

Utilize a [calculadora Python](../../03-GettingStarted/samples/python/README.md).
Esta disponibiliza `add`, `subtract`, `multiply`, e `divide`, e não requer uma chave de API
nem uma base de dados.

1. Num terminal, mude para `03-GettingStarted/samples/python` no seu clone,
   ative o ambiente virtual descrito no README do exemplo e execute:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Os mesmos comandos funcionam em macOS e Linux depois de ativar o ambiente.
   O resultado esperado é `1 passed`. O teste inicia a calculadora com a opção do Python `-u` para saída sem buffer.
   Verifica a calculadora através de stdio, não a ligação à aplicação.
   Resolva quaisquer falhas de dependências ou testes antes de continuar.
2. Em **Personalizar** > **MCP**, adicione um servidor personalizado com as seguintes definições.
   Os nomes exatos dos campos dependem da versão da aplicação; a captura de ecrã mais antiga abaixo
   designa o transporte stdio como **Local**.

   | Definição | Valor |
   | --- | --- |
   | Nome | `Calculator` |
   | Transporte | stdio (Local), não HTTP nem SSE antigo |
   | Comando | Caminho absoluto para o executável do Python do seu ambiente virtual |
   | Argumentos | `-u`, seguido do caminho absoluto para `mcp_calculator_server.py`, como dois argumentos |
   | Variáveis de ambiente | Nenhuma necessária para este exemplo |

   Por exemplo, no Windows, o comando poderá ser
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   e o argumento do script poderá ser
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Substitua ambos pelos seus caminhos reais. Se um caminho contiver espaços, mantenha o executável separado dos respetivos argumentos. Introduza
   antes do caminho do script, `-u` e mantenha o caminho do script como um único argumento, seguindo as regras de
   introdução de argumentos do formulário. Esta configuração do processo do servidor da aplicação é independente do teste.
   Esta configuração do processo do servidor da aplicação é independente do teste.

   ![Captura de ecrã de um formulário antigo de servidor personalizado, mostrando o transporte Local, o comando, os argumentos e as variáveis de ambiente.](../../../../translated_images/pt-PT/config-stdio.7f605ca4d41a23a1.webp)

   Os valores de marcador de posição para o servidor de ficheiros presentes na captura de ecrã não se aplicam a este
   exercício da calculadora. O anfitrião inicia o processo stdio; não inicie um
   servidor HTTP separado nem introduza um URL. Fora do Windows, selecione o executável do Python do
   ambiente virtual para o sistema operativo em questão.

3. Guarde a configuração e inspecione o estado do servidor e as ferramentas disponibilizadas.
4. Num chat em que o servidor esteja disponível, envie:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Confirme que a `add` invocação foi realmente executada com esses argumentos e
   devolveu `8`. Opcionalmente, repita com `divide`, utilizando `a=10` e `b=0`, para
   inspecionar o erro da ferramenta em vez de o interpretar como um resultado válido.

Em stdio, o stdout transporta as mensagens MCP. Os diagnósticos do servidor devem ser enviados para stderr
em vez disso. Um processo à espera de entrada MCP num terminal não prova que tenha falhado nem que tenha
tido sucesso; utilize um cliente MCP para verificar a deteção, a listagem e a invocação.

A ligação entre a aplicação e a calculadora, bem como a apresentação dos respetivos erros, não foram
testadas aqui. O teste autónomo não permite determinar que revisão a sua
aplicação instalada irá utilizar.

## Passo 4: Configurar a autenticação e as variáveis de ambiente

Para um servidor HTTP que requeira autenticação, siga as instruções do fornecedor. Prefira o fluxo de início de sessão OAuth suportado pelo anfitrião quando o fornecedor
requer OAuth, um protocolo para conceder acesso limitado a um serviço. Um ID de cliente OAuth
identifica um cliente; não é um token de
acesso e, se o introduzir isoladamente, não conclui a autorização.
Se um fornecedor exigir explicitamente um cabeçalho de chave de API, introduza-o apenas na configuração do servidor prevista para o efeito e confirme como o anfitrião o armazena.

Não cole
tokens em pedidos, capturas de ecrã, código-fonte ou configurações partilhadas. Utilize
HTTPS para pontos finais remotos; mantenha qualquer servidor HTTP de desenvolvimento vinculado ao endereço
loopback na máquina que executa o cliente.
na máquina que executa o cliente.

![Captura de ecrã de um formulário antigo de servidor HTTP, mostrando o URL, os cabeçalhos e um campo opcional para o ID de cliente OAuth.](../../../../translated_images/pt-PT/config-http.b30537274d2c549a.webp)

Este formulário antigo ilustra campos específicos do transporte, não a compatibilidade confirmada
com o fluxo OAuth de todos os fornecedores. O armazenamento de credenciais, o registo OAuth,
a renovação de tokens e as ligações autenticadas não foram testados aqui.

Para stdio, forneça as variáveis de ambiente necessárias ao processo subordinado, em vez de as
colocar nos argumentos do comando. Não parta do princípio de que são herdadas variáveis arbitrárias
de uma shell interativa. A calculadora não requer segredos.
Reveja as permissões de um servidor, mesmo quando não são necessárias credenciais.

## Verifique a compatibilidade do protocolo separadamente

A [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
é a referência de base, não uma afirmação generalizada sobre todos os anfitriões e serviços externos.

- [Controlo de versões](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  cada pedido moderno inclui metadados do protocolo; não existe uma `initialize`
  negociação inicial. Os servidores implementam `server/discover`, que os clientes podem utilizar para
  descobrir versões e capacidades suportadas.
- [HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  os pedidos utilizam POST, cabeçalhos de versão e método, e metadados correspondentes no pedido.
  `tools/call` Também requer `Mcp-Name`. As sessões de protocolo e o fluxo SSE GET antigo
  foram removidos. A resposta a um pedido pode continuar a ser um fluxo SSE.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  um processo subordinado local comunica através de stdin e stdout. Selecionar stdio
  não seleciona, por si só, o protocolo moderno.

A opção de transporte **SSE** antigo não é o mesmo que uma resposta SSE a um pedido
HTTP Streamable. Utilize-a apenas quando pretender ligar-se a um serviço antigo
com um cliente compatível. Registe qualquer ligação antiga como antiga,
não como prova de compatibilidade moderna.

O teste autónomo da calculadora verifica a deteção e as chamadas modernas; não
prova que revisão a aplicação selecionou. Para a sua própria ligação, registe a versão
da compilação do anfitrião, a versão do servidor, o transporte, a revisão do protocolo observada, os argumentos da ferramenta
e o resultado ou erro. As versões do SDK e um indicador de ligação verde não são
provas ao nível do protocolo.

## Resolução de problemas

| Sintoma | O que verificar |
| --- | --- |
| O Microsoft Learn não aparece na lista | Adicione-o como servidor HTTP personalizado utilizando o URL acima; verifique a política da organização e o acesso à rede. |
| A calculadora não inicia | Verifique os caminhos absolutos do Python e do script, se selecionou o transporte stdio e se as dependências estão instaladas nesse ambiente Python. Execute novamente o comando pytest. |
| O teste da calculadora excede o tempo limite em `server/discover` | Verifique as versões do Python e do SDK e repita o teste. O teste inicia o servidor com `-u`; se continuar a falhar, registe o erro em vez de presumir que a ligação funciona. |
| A ligação da aplicação à calculadora excede o tempo limite | Verifique se `-u` precede o caminho do script nos argumentos do servidor da aplicação. Se a ligação continuar a falhar, inspecione o estado e o erro do servidor. |
| A ferramenta não está disponível no chat | Verifique o estado do servidor e as ferramentas ativadas em **Instalados**, e, em seguida, reveja eventuais pedidos de permissão ou erros. Confirme que o chat utiliza o ambiente em que o servidor está disponível. |
| A resposta não inclui uma chamada à ferramenta | Peça explicitamente a ferramenta indicada e inspecione a invocação. Não considere uma resposta sem assistência uma ligação bem-sucedida. |
| A divisão por zero devolve um erro | É o comportamento esperado: o exemplo rejeita um divisor igual a zero. Experimente um divisor diferente de zero para obter um resultado com sucesso. |

Não desative a verificação TLS nem partilhe credenciais para contornar um erro.

## Resumo

Aprendeu a configurar um servidor HTTP alojado e um servidor stdio local
e, em seguida, a distinguir uma invocação real de uma resposta não verificada. Mantenha
a autenticação, as permissões das ferramentas e a compatibilidade do protocolo como verificações distintas
quando ligar os seus próprios serviços.

Como verificação final, explique por que motivo um resultado `add` bem-sucedido não prova que a aplicação
utilizou `2026-07-28`: uma ligação antiga compatível poderia produzir o mesmo resultado.
Quando terminar, desative ou remova o servidor da calculadora em **Personalizar** >
**Instalados** se já não precisar dele.

Regresse à [descrição geral do módulo](../README.md#finish-the-journey) para escolher um
projeto seguinte ou partilhar o que aprendeu.

## Recursos adicionais

- [Personalizar a aplicação GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Referência de configuração do repositório da aplicação](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Utiliza `.github/github-app.yml` para as definições do repositório da aplicação; não parta do princípio de que este é
  um esquema de configuração de servidor MCP.
- [Servidor MCP do Microsoft Learn](https://learn.microsoft.com/en-us/training/support/mcp)
- [Canais de comunicação da comunidade MCP](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->