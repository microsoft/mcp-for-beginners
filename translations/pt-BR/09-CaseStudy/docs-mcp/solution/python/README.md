# Pesquisa de documentação e planos de estudo com MCP

Use o SDK oficial de Python do MCP para pesquisar documentação e criar um
plano de estudos semana a semana. Ambos os cenários de linha de comando são executados em um
servidor MCP local real por padrão, sem credenciais nem acesso à rede após a instalação.
Os mesmos clientes são compatíveis com endpoints remotos de HTTP Streamable.

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Esta solução oferece suporte ao [caso de documentação](../../README.md), um
exercício intermediário estimado em 45–90 minutos, sem contar a configuração. Conclua
a [introdução ao cliente](../../../../03-GettingStarted/02-client/README.md)
primeiro. O cliente solicita uma pesquisa; o servidor local fornece um pequeno
conjunto selecionado de referências. O passo a passo abaixo se conecta ao servidor local
por HTTP Streamable usando `--server`. Sem `--server` (ou com
`--server demo`), o cliente inicia o servidor local e se comunica por
entrada e saída padrão (stdio) em vez disso.

## Pré-requisitos e instalação

Use Python 3.10 ou posterior. Este exemplo foi testado com Python 3.13.17 e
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

Não é necessário nenhum modelo do Azure OpenAI, credencial do Azure ou implantação paga.

## Iniciar o servidor offline

A partir deste diretório, inicie a demonstração em loopback em um terminal com o ambiente ativado:

```shell
python -c "from demo_server import server; server.run(transport='streamable-http', host='127.0.0.1', port=8000)"
```

Deixe-o em execução durante os exercícios e execute os comandos do cliente abaixo em um
segundo terminal com o ambiente ativado, no mesmo diretório. Interrompa o servidor com Ctrl+C
quando terminar. O loopback aceita conexões somente da sua máquina; esta demonstração
não tem autenticação e não é uma implantação de produção.

## Cenário 1: Pesquisar documentação

Execute uma pesquisa interativa:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp
```

Digite `Azure Functions`, `Key Vault`, ou `MCP`; digite `exit` ou `quit` para parar.
Para uma consulta única reproduzível:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

A `demo_server.py` ferramenta `microsoft_docs_search` usando
`MCPServer`. Ela pesquisa um pequeno conjunto selecionado de referências e rotula
cada resposta `OFFLINE DEMO`; ela não finge recuperar conteúdo atualizado do Learn.
Um tópico sem correspondência produz a mensagem explícita "Nenhuma referência local corresponde".
Para o comando de consulta única, espere `MCP 2026-07-28: server discovery verified.`
e um `OFFLINE DEMO` resultado que contenha a URL da visão geral do Azure Functions.

## Cenário 2: Gerar um plano de estudos

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

Omita os argumentos para informar o tópico e a duração de forma interativa. A duração é
limitada a 1–12 semanas para limitar as solicitações remotas. O cliente pesquisa
fundamentos na semana 1, tutoriais nas semanas intermediárias e uma revisão de projeto/na
semana final. Um plano de uma semana começa com fundamentos.

A saída inclui uma seção por semana e o conteúdo da documentação da ferramenta,
incluindo URLs de origem. Este é um plano determinístico baseado em pesquisa, **não é**
uma resposta gerada por LLM nem um programa de certificação verificado. Os resultados podem se sobrepor
entre as semanas; a demonstração offline tem deliberadamente apenas algumas referências. Revise
as fontes e adapte os exercícios aos seus objetivos de aprendizagem.
Para o comando acima, verifique se há `# Study plan: Azure Functions` e seções
`## Week 1` até `## Week 4`. Um valor de zero semanas é rejeitado antes da conexão.

## Solução de problemas

- **`No module named mcp`:** Ative o ambiente virtual e execute novamente os
  comandos de instalação acima usando o mesmo `python` executável.
- **A ativação está bloqueada no PowerShell:** Execute o
  interpretador do ambiente virtual diretamente com `-m pip` para a instalação e para ambos os comandos do servidor
  e do cliente acima, substituindo `python` por `.\.venv\Scripts\python.exe`.
- **Nenhuma referência local corresponde:** Tente `Azure Functions`, `Key Vault`, ou `MCP`.
  A demonstração offline não pesquisa tópicos arbitrários.
- **Falha na descoberta remota:** Verifique a URL e a revisão compatível do provedor.
  Use somente `--legacy-server` deliberadamente para um endpoint mais antigo; isso não
  comprova suporte ao protocolo atual.
- **A ferramenta de pesquisa está ausente:** Confirme que o servidor selecionado disponibiliza
  `microsoft_docs_search`; nem todo servidor MCP oferece essa ferramenta.
- **A descoberta local por stdio atinge o tempo limite:** No Windows com Python 3.13.14 e
  `mcp==2.3.0`, a demonstração padrão atingiu o tempo limite durante `server/discover` em um
  ambiente. Definir `$env:PYTHONUNBUFFERED = "1"` no PowerShell permitiu
  que algumas chamadas por stdio fossem bem-sucedidas nesse ambiente, mas não eliminou todos os
  tempos limite. Use o [servidor HTTP de loopback](#start-the-offline-server) em vez disso
  se uma chamada ainda falhar. Os resultados podem variar conforme outras configurações.

## Servidores remotos modernos

Selecione seu próprio endpoint moderno com `--server`:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "MCP"
```

O [servidor offline](#start-the-offline-server) acima é um exemplo. Mantenha-o
vinculado ao loopback; ele não tem autenticação.

O cliente usa explicitamente **MCP 2026-07-28** . Ele transmite `server/discover`,
e valida a `supportedVersions`do servidor, adota esse resultado, lista as ferramentas e
então chama `microsoft_docs_search`. O modo de data do SDK pode iniciar a descoberta localmente
por isso, o uso explícito de `send_discover` é importante ao verificar um servidor.
Não há um `initialize` handshake moderno. O SDK fornece metadados por solicitação
e cabeçalhos de roteamento HTTP, incluindo `Mcp-Method` e `Mcp-Name` para chamadas de ferramenta.

Uma descoberta rejeitada resulta em um código de saída diferente de zero. O cliente nunca
faz downgrade automaticamente. Não se presume que o conteúdo textual seja JSON; resultados contendo apenas dados estruturados
são serializados, e erros de ferramenta, resultados vazios e conteúdo não textual sem suporte
falham explicitamente, em vez de serem tratados como um plano de estudos bem-sucedido.

## Microsoft Learn: Interoperabilidade legada explícita

Em **3 de dezembro de 2026**, uma solicitação real do SDK para
`https://learn.microsoft.com/api/mcp` retornou
`Method 'server/discover' is not available.` A pesquisa ao vivo e um plano de duas semanas
só tiveram sucesso com interoperabilidade legada explícita, negociando **2025-06-18**.
Isso não é uma evidência de que o serviço externo seja compatível com MCP 2026-07-28.

As [observações de protocolo de 5 de dezembro](../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md)
mantêm o erro de descoberta moderna e uma listagem separada do catálogo do handshake legado/de ferramentas.
Elas observaram novamente 2025-06-18, sem chamar nenhuma ferramenta. Essas capturas datadas
complementam, mas não substituem, a observação de 3 de dezembro.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions best practices"
python scenario2.py --server https://learn.microsoft.com/api/mcp --legacy-server --topic "Azure Functions" --weeks 2
```

Estas são chamadas de rede somente para leitura. `--legacy-server` exibe a revisão realmente negociada
em stderr e exige um endpoint selecionado explicitamente. Use-o somente quando
pretender testar um servidor externo mais antigo, não para certificar o suporte moderno.
Quando o provedor atualizar, remova a flag e execute novamente a verificação estrita de descoberta.
Não é necessária uma chave de API nem uma conta do Azure para estas consultas do Learn.

## Validação offline reproduzível

A partir da raiz do repositório, depois de instalar os requisitos deste exemplo:

```shell
python -m unittest discover -s 09-CaseStudy/docs-mcp/solution/python -p "test_*.py" -v
python -m compileall -q 09-CaseStudy/docs-mcp/solution/python
```

Os testes iniciam instâncias reais de `MCPServer` , usam o `Client`instalado e
injetam somente a saída do provedor de documentação. Os testes HTTP inspecionam as solicitações realmente
enviadas por loopback: descoberta, listagem de ferramentas/e chamadas, metadados de versão,
`Mcp-Method`, `Mcp-Name`e ausência de handshake de inicialização ou cabeçalho de sessão.
Eles também testam os subprocessos da CLI, o padrão stdio, o conteúdo semanal,
os limites de entrada e a propagação de erros. Eles não entram em contato com serviços de nuvem.

Os testes offline não comprovam que o VS Code, provedores autenticados ou
implantações de nuvem de terceiros sejam compatíveis com a revisão-alvo.

## Cenário 3: Documentação no editor

Para configurar o Copilot nativamente, consulte o `mcpServers` exemplo no
[passo a passo no editor](../scenario3/README.md). O
[arquivo de configuração](../../../../../../09-CaseStudy/docs-mcp/solution/scenario3/mcp.json) usa o formato gerenciado pelo editor `servers`
somente para manter a compatibilidade com harnesses locais existentes; não o use como um
arquivo na raiz do workspace `.mcp.json`. O VS Code gerencia sua própria compatibilidade de protocolo, portanto
a configuração, por si só, não confirma o suporte à revisão-alvo.

## Fontes

- [SDK oficial de Python na v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Implementação do cliente](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/client.py)
- [Implementação da descoberta de sessão](https://github.com/modelcontextprotocol/python-sdk/blob/v2.3.0/src/mcp/client/session.py)
- [Versionamento do MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Servidor MCP do Microsoft Learn](https://github.com/MicrosoftDocs/mcp)

## Próximos passos

Volte ao [estudo de caso](../../README.md#check-your-understanding) para comparar
pesquisas locais e remotas, ou experimente o opcional [ramo do VS Code](../scenario3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->