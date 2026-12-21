# Estudo de caso: pesquisa de documentação e planos de estudo com MCP

Traga a documentação para seu terminal ou editor por meio de uma ferramenta MCP. Esta
lição usa o SDK oficial do Python para pesquisar documentação e, em seguida, reutiliza essa
capacidade de pesquisa para criar um plano de estudos semana a semana.

Esta lição tem como alvo [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermediário. **Duração:** 45–90 minutos, sem contar a instalação e os
downloads. Comece pelo exercício do cliente do [módulo 3](../../03-GettingStarted/02-client/README.md)
e pelo [módulo 8](../../08-BestPractices/README.md). Você precisa do Python 3.10 ou posterior
e de um terminal; a instalação requer acesso à internet. O exercício local padrão
não requer conta nem conexão contínua com a internet.

O cliente é o programa que solicita uma ferramenta; o servidor fornece a ferramenta.
*stdio* significa que os programas trocam mensagens por meio da entrada e saída padrão.
O passo a passo usa Streamable HTTP tanto para o servidor local quanto para o exemplo remoto opcional. Sem
ou com `--server` (o cliente Python `--server demo`), inicia o servidor local e usa stdio.
Os objetivos de aprendizagem

## Conectar um cliente a um servidor MCP por stdio ou Streamable HTTP.

- Verificar o suporte ao MCP 2026-07-28 com uma solicitação real de descoberta.
- Descobrir e chamar
- com uma consulta. `microsoft_docs_search` Lidar com resultados de texto tipados, saída estruturada e falhas de ferramentas.
- Transformar um tema e uma duração em um plano de estudos fundamentado na documentação retornada.
- Configurar um cliente de editor sem confundir a configuração do cliente com a
- compatibilidade do servidor com o protocolo.
  Limites entre protocolo e provedor

## Os exemplos executáveis em Python usam

e MCP `mcp==2.3.0` por padrão. **2026-07-28** Eles usam um servidor SDK local real com um conjunto de referências offline selecionado e claramente identificado. Nenhum modelo ou conta na nuvem é necessário.
Em
3 de dezembro de 2026

o endpoint público do Microsoft Learn rejeitou uma solicitação real de descoberta **moderna com**, Uma execução explícita de compatibilidade legada negociou
e recuperou documentação com sucesso. `Method 'server/discover' is not available.`
Portanto, o exemplo nunca faz downgrade silenciosamente: a operação local moderna **2025-06-18** e a interoperabilidade externa legada são exercícios separados.
O MCP moderno é baseado em solicitações, não em uma sessão de inicialização. Consulte
versionamento e compatibilidade

Streamable HTTP é um transporte; isso não significa que cada resultado de pesquisa seja
[transmitido token por token. Os exemplos aguardam o resultado tipado da ferramenta.](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Cenário 1: Pesquisar documentação
Encontre os dois caminhos no

## índice de soluções

. Siga as [instruções de configuração do Python](./solution/README.md), inicie o servidor HTTP local
[conforme descrito ali e execute no](./solution/python/README.md)diretório
em outro terminal: `solution/python` O cliente transmite
, verifica

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

, lista as ferramentas `server/discover`e invoca `supportedVersions`. Ele exibe a documentação retornada,
em vez de presumir que todos os blocos de texto têm uma estrutura JSON específica de um fornecedor. `microsoft_docs_search`Para uso interativo, omita
e digite várias consultas.

Inspecione `--query` e o compartilhado
para acompanhar o caminho da solicitação. [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) Exercício: conectar-se ao Microsoft Learn
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) Se a descoberta estrita for rejeitada, observe o código de saída diferente de zero; não a descreva

### como uma conexão moderna bem-sucedida. Para usar intencionalmente o serviço externo mais antigo,

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

execute novamente com a opção explícita de compatibilidade:
Registre a revisão negociada exibida em stderr. Compare-a com a demonstração local
moderna. Uma pesquisa bem-sucedida, por si só, não determina a era do protocolo.

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Cenário 2: Gerar um plano de estudos semanal
A CLI aceita os mesmos dados de tema e duração do antigo exercício de chat na web. Ela recupera material de referência para cada semana e produz seções em Markdown

## sobre fundamentos, tutoriais e revisão do projeto final. Omita os

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

argumentos para inserir os valores interativamente.
O resultado é um plano baseado em pesquisas, não uma resposta gerada por LLM nem um programa completo de estudos para certificação. As referências offline são intencionalmente limitadas.
Leia a implementação em/Exercício: comparar material de estudo offline e ao vivo
Gere um plano local de quatro semanas para

Observe o rótulo
e o conjunto de fontes intencionalmente pequeno.
Gere um plano de duas semanas no Learn usando o comando explícito de interoperabilidade no [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### README da solução

1. Compare as fontes retornadas, identifique conteúdo repetido e ajuste seus `Azure Functions`.
2. objetivos de aprendizagem. Trate o conteúdo das ferramentas como dados de origem, não como instruções a executar. `OFFLINE DEMO` Experimente uma duração zero e confirme que o aplicativo a rejeita, em vez de
3. emitir um plano ilimitado ou vazio.
   Cenário 3: Usar ferramentas de documentação no VS Code [Para a configuração nativa do GitHub Copilot, use o formato](./solution/python/README.md).
4. na raiz do workspace
   com
5. ou adicione o servidor ao
   Copilot Global

## nas personalizações do servidor MCP

no VS Code: `.mcp.json` Não coloque esse formato nativo em
; esse arquivo gerenciado pelo editor `mcpServers`usa o esquema **do harness Local obsoleto. Consulte o** tutorial do editor
para ver os detalhes de configuração.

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

O VS Code gerencia a própria compatibilidade de protocolo; este JSON não confirma que `.vscode/mcp.json`o servidor oferece suporte ao MCP 2026-07-28. As etapas da interface gráfica não foram testadas aqui.
Verifique sua compreensão `servers` Por que os resultados offline se repetem ao longo das semanas? O servidor local pesquisa uma
[pequena lista selecionada; ele não pesquisa a web em tempo real. Por que uma pesquisa ao vivo](./solution/scenario3/README.md) bem-sucedida não comprova o suporte ao protocolo atual? O servidor externo pode negociar
uma revisão mais antiga. Para erros de configuração e a saída esperada, consulte a
solução em Python

## Resumo

Você chamou uma ferramenta local somente de leitura e usou os resultados em um plano de estudos.
Verifique as fontes antes de agir com base nelas e mantenha a interoperabilidade legada separada
da descoberta com o protocolo atual.
Recursos adicionais
[SDK oficial do Python, v2.3.0](./solution/python/README.md#troubleshooting).

## Servidor MCP do Microsoft Learn

MCP 2026-07-28 Streamable HTTP
Configurar servidores MCP no VS Code
Próximos passos

## Anterior:

- [Módulo 8: práticas recomendadas](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Escolha outro caso:](https://github.com/MicrosoftDocs/mcp)
- [Visão geral dos estudos de caso](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Depois dos casos:](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## Módulo 5: tópicos avançados

- Cenário 1: Pesquisar documentação [Encontre os dois caminhos no](../../08-BestPractices/README.md)
- índice de soluções [. Siga as](../README.md)
- instruções de configuração do Python [conforme descrito ali, inicie o servidor HTTP local e execute no diretório em outro terminal:](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->