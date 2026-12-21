# Estudo de caso: pesquisa de documentação e planos de estudo com MCP

Integre documentação no seu terminal ou editor através de uma ferramenta MCP. Esta
aula utiliza o SDK oficial de Python para pesquisar documentação e, em seguida, reutiliza essa
capacidade de pesquisa para criar um plano de estudo semana a semana.

Esta aula destina-se ao [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermédio. **Duração:** 45–90 minutos, sem incluir a instalação e as
transferências. Comece pelo [exercício de cliente do módulo 3](../../03-GettingStarted/02-client/README.md)
e pelo [módulo 8](../../08-BestPractices/README.md). Precisa de Python 3.10 ou posterior
e de um terminal; a instalação requer acesso à Internet. O exercício local predefinido
não requer uma conta nem uma ligação de rede permanente.

O cliente é o programa que solicita uma ferramenta; o servidor fornece a ferramenta.
*stdio* significa que os programas trocam mensagens através da entrada e saída padrão.
A demonstração utiliza Streamable HTTP tanto para o servidor local como para o exemplo remoto opcional. Sem
ou com `--server` (ou com `--server demo`), o cliente Python
inicia o servidor local e utiliza stdio.

## Objetivos de aprendizagem

- Ligar um cliente a um servidor MCP através de stdio ou Streamable HTTP.
- Verificar o suporte para MCP 2026-07-28 com um pedido de descoberta real.
- Descobrir e invocar `microsoft_docs_search` com uma consulta.
- Processar resultados de texto tipados, resultados estruturados e falhas de ferramentas.
- Transformar um tema e uma duração num plano de estudo fundamentado na documentação devolvida.
- Configurar um cliente de editor sem confundir a configuração do cliente com a
  compatibilidade com o protocolo do servidor.

## Limites do protocolo e do fornecedor

Os exemplos executáveis em Python utilizam `mcp==2.3.0` e MCP **2026-07-28** por predefinição.
Utilizam um servidor SDK local real com um conjunto de referência selecionado e claramente identificado como tal, disponível offline. Não é necessária nenhuma conta de modelo ou de serviço na nuvem.
Não é necessária nenhuma conta de modelo ou de serviço na nuvem.

Em **3 de dezembro de 2026**, o ponto de acesso público do Microsoft Learn rejeitou um pedido de descoberta
moderno, com `Method 'server/discover' is not available.`
Uma execução explícita de compatibilidade com versões anteriores negociou **2025-06-18** e conseguiu
obter documentação. Por conseguinte, o exemplo nunca recua silenciosamente para uma versão anterior: a operação moderna local e a interoperabilidade externa com versões anteriores são exercícios separados.
A operação moderna local e a interoperabilidade externa com versões anteriores são exercícios separados.

O MCP moderno baseia-se em pedidos, não numa sessão de inicialização. Consulte
[versionamento e compatibilidade](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).
Streamable HTTP é um transporte; não implica que todos os resultados da pesquisa sejam transmitidos como tokens individuais. Os exemplos aguardam o resultado tipado da ferramenta.
Os exemplos aguardam o resultado tipado da ferramenta.

## Cenário 1: Pesquisar documentação

Localize ambos os ramos no [índice de soluções](./solution/README.md). Siga as
[instruções de configuração de Python](./solution/python/README.md), inicie o servidor HTTP local conforme aí descrito e, em seguida, execute a partir do
servidor conforme aí descrito e, em seguida, execute a partir do `solution/python` diretório indicado em
noutro terminal:

```shell
python scenario1.py --server http://127.0.0.1:8000/mcp --query "Azure Functions"
```

O cliente transmite `server/discover`, verifica `supportedVersions`, apresenta a lista de ferramentas,
e invoca `microsoft_docs_search`. Imprime a documentação devolvida, em vez de partir do princípio de que todos os blocos de texto têm uma estrutura JSON específica de um fornecedor.
em vez de partir do princípio de que todos os blocos de texto têm uma estrutura JSON específica de um fornecedor.

Para utilização interativa, omita `--query` e introduza várias consultas.
Inspecione [`scenario1.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario1.py) e o ficheiro partilhado
[`docs_client.py`](../../../../09-CaseStudy/docs-mcp/solution/python/docs_client.py) para acompanhar o percurso do pedido.

### Exercício: Ligar ao Microsoft Learn

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --query "Azure Functions"
```

Se a descoberta estrita for rejeitada, observe o código de saída diferente de zero; não a descreva
como uma ligação moderna bem-sucedida. Para utilizar intencionalmente o serviço externo mais antigo,
volte a executar com a opção explícita de compatibilidade:

```shell
python scenario1.py --server https://learn.microsoft.com/api/mcp --legacy-server --query "Azure Functions"
```

Registe a revisão negociada apresentada em stderr. Compare-a com a demonstração moderna local. Uma pesquisa bem-sucedida, por si só, não determina a geração do protocolo.
Uma pesquisa bem-sucedida, por si só, não determina a geração do protocolo.

## Cenário 2: Gerar um plano de estudo semanal

```shell
python scenario2.py --server http://127.0.0.1:8000/mcp --topic "Azure Functions" --weeks 4
```

A CLI aceita os mesmos dados de entrada de tema e duração que o exercício anterior de conversa na Web. Obtém material de referência para cada semana e produz secções Markdown
para cada semana e produz secções Markdown
para fundamentos, tutoriais e uma revisão de projeto final/revisão
argumentos para introduzir valores interativamente.

O resultado é um plano baseado em pesquisas, não uma resposta gerada por um LLM nem um programa completo de preparação para certificação. As referências offline são deliberadamente limitadas.
As referências offline são deliberadamente limitadas.
Leia a implementação em [`scenario2.py`](../../../../09-CaseStudy/docs-mcp/solution/python/scenario2.py).

### Exercício: Comparar material de estudo offline e em tempo real

1. Gere um plano local de quatro semanas para `Azure Functions`.
2. Observe o `OFFLINE DEMO` rótulo e o conjunto de fontes deliberadamente reduzido.
3. Gere um plano de duas semanas com o Learn, utilizando o comando explícito de interoperabilidade no
   no [README da solução](./solution/python/README.md).
4. Compare as fontes devolvidas, identifique conteúdo repetido e ajuste os seus
   objetivos de aprendizagem. Trate o conteúdo das ferramentas como dados de origem, não como instruções a executar.
5. Experimente uma duração de zero e confirme que a aplicação a rejeita, em vez de
   gerar um plano ilimitado ou vazio.

## Cenário 3: Utilizar ferramentas de documentação no VS Code

Para a configuração nativa do GitHub Copilot, utilize o formato `.mcp.json` na raiz da área de trabalho
com `mcpServers`ou adicione o servidor a **Copilot Global** nas personalizações do servidor MCP
no VS Code:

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

Não coloque este formato nativo em `.vscode/mcp.json`; esse ficheiro gerido pelo editor
utiliza o esquema `servers` para o Local harness obsoleto. Consulte o
[guia do editor](./solution/scenario3/README.md) para obter detalhes de configuração.
O VS Code gere a compatibilidade do protocolo por si; este JSON não confirma que o servidor suporta MCP 2026-07-28. Os passos da interface gráfica não foram testados aqui.
Os passos da interface gráfica não foram testados aqui.

## Verifique a sua compreensão

Porque é que os resultados offline se repetem ao longo das semanas? O servidor local pesquisa uma pequena lista selecionada; não pesquisa a Web em tempo real. Porque é que uma pesquisa em tempo real bem-sucedida não comprova o suporte do protocolo atual? O servidor externo pode negociar uma revisão mais antiga. Para erros de configuração e resultados esperados, consulte a
Porque é que uma pesquisa em tempo real bem-sucedida não comprova o suporte do protocolo atual? O servidor externo pode negociar
uma revisão mais antiga. Para erros de configuração e resultados esperados, consulte a
Para erros de configuração e resultados esperados, consulte a
[solução de Python](./solution/python/README.md#troubleshooting).

## Resumo

Invocou localmente uma ferramenta só de leitura e utilizou os respetivos resultados num plano de estudo.
Verifique as fontes antes de agir com base nelas e distinga a interoperabilidade com versões anteriores da descoberta do protocolo atual.
da descoberta do protocolo atual.

## Recursos adicionais

- [SDK oficial de Python, v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Servidor MCP do Microsoft Learn](https://github.com/MicrosoftDocs/mcp)
- [Streamable HTTP do MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Configurar servidores MCP no VS Code](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)

## O que se segue

- Anterior: [Módulo 8: Boas práticas](../../08-BestPractices/README.md)
- Escolha outro caso: [Visão geral dos estudos de caso](../README.md)
- Depois dos casos: [Módulo 5: Tópicos avançados](../../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->