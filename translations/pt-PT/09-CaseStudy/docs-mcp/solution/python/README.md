# Pesquisa de documentação e planos de estudo com MCP

Utilize o SDK oficial de MCP para Python para pesquisar documentação e criar um
plano de estudo semana a semana. Ambos os cenários de linha de comandos são executados num
servidor MCP local real por predefinição, sem credenciais nem acesso à rede após a instalação.
Os mesmos clientes suportam pontos finais remotos Streamable HTTP.

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta solução suporta o [caso de documentação](../../README.md), um
exercício de nível intermédio estimado em 45–90 minutos, sem contar com a configuração. Conclua
primeiro a [introdução ao cliente](../../../../03-GettingStarted/02-client/README.md)
. O cliente solicita uma pesquisa; o servidor local fornece um pequeno
conjunto selecionado de referências. O percurso abaixo estabelece ligação ao servidor local
através de Streamable HTTP, usando `--server`. Sem `--server` (ou com
`--server demo`), o cliente inicia o servidor local e comunica através de
entrada e saída padrão (stdio) em vez disso.

## Pré-requisitos e instalação

Utilize Python 3.10 ou posterior. Este exemplo foi testado com Python 3.13.17 e
`mcp==2.3.0`. A partir deste diretório:

```shell
python -m venv .venv
```

Ative o ambiente:

```powershell
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

```bash
# macOS or Linux
source .venv/bin/activate
```

```shell
python -m pip install -r requirements.txt
python -m pip check
```

Não é necessário qualquer modelo do Azure OpenAI, credenciais do Azure ou implementação paga.

## Iniciar o servidor offline

A partir deste diretório, inicie a demonstração na interface de loopback, num terminal com o ambiente ativado:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Deixe-o em execução durante os exercícios e execute os comandos do cliente abaixo num
segundo terminal com o ambiente ativado, no mesmo diretório. Pare o servidor com Ctrl+C
quando terminar. A interface de loopback só aceita ligações do seu computador; esta demonstração
não tem autenticação e não é uma implementação de produção.

## Cenário 1: Pesquisar documentação

Execute uma pesquisa interativa:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Introduza `Azure Functions`, `Key Vault`, ou `MCP`; introduza `exit` ou `quit` para parar.
Para uma consulta única reproduzível:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

O `demo_server.py` servidor expõe a `microsoft_docs_search` ferramenta através de
`MCPServer`. Pesquisa num pequeno conjunto selecionado de referências e identifica
todas as respostas `OFFLINE DEMO`; não finge obter conteúdo atualizado do Learn.
Um tópico sem correspondências produz a mensagem explícita «Não há referências locais correspondentes».
Para o comando de consulta única, espere `MCP 2026-07-28: server discovery verified.`
e um resultado `OFFLINE DEMO` que contenha o URL da descrição geral do Azure Functions.

## Cenário 2: Gerar um plano de estudo

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Omita os argumentos para introduzir o tópico e a duração interativamente. A duração está
limitada a 1–12 semanas para limitar os pedidos remotos. O cliente pesquisa
conceitos fundamentais na semana 1, tutoriais nas semanas intermédias e uma revisão/do projeto na
semana final. Um plano de uma semana começa pelos conceitos fundamentais.

O resultado inclui uma secção por semana e o conteúdo de documentação da ferramenta,
incluindo quaisquer URLs de origem. Este plano determinístico, baseado em pesquisas, **não é**
uma resposta gerada por um LLM nem um programa de certificação validado. Os resultados podem sobrepor-se
entre semanas; a demonstração offline tem deliberadamente apenas algumas referências. Reveja
as fontes e adapte os exercícios aos seus objetivos de aprendizagem.
Para o comando acima, confirme a presença de `# Study plan: Azure Functions` e de secções
`## Week 1` até `## Week 4`. Um valor de zero semanas é rejeitado antes da ligação.

## Resolução de problemas

- **`No module named mcp`:** Ative o ambiente virtual e volte a executar os
  comandos de instalação acima, utilizando o mesmo `python` executável.
- **A ativação está bloqueada no PowerShell:** Execute diretamente o
  interpretador do ambiente virtual, com `-m pip` para a instalação e para os comandos do servidor
  e do cliente acima, substituindo `python` por `.\.venv\Scripts\python.exe`.
- **Não há referências locais correspondentes:** Experimente `Azure Functions`, `Key Vault`, ou `MCP`.
  A demonstração offline não pesquisa tópicos arbitrários.
- **A descoberta remota falha:** Verifique o URL e a revisão suportada pelo fornecedor.
  Utilize apenas `--legacy-server` deliberadamente para um ponto final mais antigo; isso não
  comprova o suporte ao protocolo atual.
- **A ferramenta de pesquisa não está disponível:** Confirme que o servidor selecionado expõe
  `microsoft_docs_search`; nem todos os servidores MCP disponibilizam essa ferramenta.
- **A descoberta local stdio excede o tempo limite:** No Windows com Python 3.13.14 e
  `mcp==2.3.0`, a demonstração predefinida excedeu o tempo limite durante `server/discover` num
  ambiente. Definir `$env:PYTHONUNBUFFERED = "1"` no PowerShell permitiu
  que algumas chamadas stdio fossem bem-sucedidas nesse ambiente, mas não eliminou todos os
  tempos limite. Utilize o servidor HTTP de [loopback](#start-the-offline-server) em vez disso
  se uma chamada continuar a falhar. Os resultados podem variar com outras configurações.

## Servidores remotos modernos

Selecione o seu próprio ponto final moderno com `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

O [servidor offline](#start-the-offline-server) acima é um exemplo. Mantenha-o
associado à interface de loopback; não tem autenticação.

O cliente utiliza explicitamente **MCP 2026-07-28** . Transmite `server/discover`,
e valida a `supportedVersions`do servidor, adota esse resultado, apresenta a lista de ferramentas e
em seguida, chama `microsoft_docs_search`. O modo de data do SDK, por si só, pode iniciar a descoberta
localmente; por isso, a definição explícita de `send_discover` é importante ao verificar um servidor.
Não existe um `initialize` handshake moderno. O SDK fornece metadados por pedido
e cabeçalhos de encaminhamento HTTP, incluindo `Mcp-Method` e `Mcp-Name` para chamadas de ferramentas.

Uma descoberta rejeitada termina com um código de saída diferente de zero. O cliente nunca
recua automaticamente para uma versão anterior. Não se pressupõe que o conteúdo textual seja JSON; os resultados apenas estruturados
são serializados, e os erros de ferramentas, resultados vazios e conteúdo não textual não suportado
originam falhas explícitas, em vez de serem apresentados como um plano de estudo bem-sucedido.

## Microsoft Learn: Interoperabilidade legada explícita

Em **3 de dezembro de 2026**, um pedido real do SDK a
`https://learn.microsoft.com/api/mcp` devolveu
`Method 'server/discover' is not available.` A pesquisa em direto e um plano de duas semanas
só foram bem-sucedidos com interoperabilidade legada explícita, negociando **2025-06-18**.
Isso não é prova de que o serviço externo suporte MCP 2026-07-28.

As [observações do protocolo de 5 de dezembro](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
mantêm o erro de descoberta moderna e um catálogo separado do handshake legado/com
listagem. Voltaram a observar 2025-06-18, sem chamar qualquer ferramenta. Estas capturas datadas
complementam, mas não substituem, a observação de 3 de dezembro.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Estas são chamadas de rede só de leitura. `--legacy-server` apresenta a revisão efetivamente negociada no stderr e exige um ponto final
selecionado explicitamente. Utilize-o apenas quando
pretender testar um servidor externo mais antigo, não para certificar o suporte moderno.
Quando o fornecedor atualizar o serviço, remova a opção e volte a executar a verificação rigorosa de descoberta.
Não é necessária uma chave de API nem uma conta do Azure para estas consultas do Learn.

## Validação offline reproduzível

A partir da raiz do repositório, depois de instalar os requisitos deste exemplo:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Os testes iniciam instâncias `MCPServer` reais, utilizam o `Client`instalado e
injetam apenas o resultado do fornecedor de documentação. Os testes HTTP inspecionam os pedidos efetivamente
enviados através de loopback: descoberta, listagem de ferramentas,/chamadas, metadados de versão,
`Mcp-Method`, `Mcp-Name`e ausência de um handshake de inicialização ou de um cabeçalho de sessão
. Também testam os subprocessos da CLI, o comportamento predefinido stdio, o conteúdo semanal,
os limites de entrada e a propagação de erros. Não contactam serviços na nuvem.

Os testes offline não demonstram que o VS Code, os fornecedores autenticados ou
as implementações na nuvem de terceiros suportem a revisão pretendida.

## Cenário 3: Documentação no editor

Para a configuração nativa do Copilot, consulte o `mcpServers` exemplo no
[guia passo a passo no editor](../scenario3/README.md). O ficheiro de
[configuração](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) complementar utiliza o formato gerido pelo editor `servers`
apenas para compatibilidade com os harnesses locais existentes; não o utilize como
ficheiro na raiz da área de trabalho `.mcp.json`. O VS Code gere a compatibilidade do protocolo por si próprio, pelo que
a configuração, por si só, não confirma o suporte à revisão pretendida.

## Fontes

- [SDK oficial para Python, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Implementação do cliente](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Implementação da descoberta de sessões](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [Versionamento MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Servidor MCP do Microsoft Learn](https://github.com/MicrosoftDocs/mcp)

## O que se segue

Regresse ao [estudo de caso](../../README.md#check-your-understanding) para comparar
pesquisas locais e remotas, ou experimente a opção [ramificação do VS Code](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->