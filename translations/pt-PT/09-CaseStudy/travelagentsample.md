# Estudo de caso: Azure AI Travel Agents

## Visão geral

[Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
é uma aplicação de referência multiagente. O seu orquestrador interpreta um
pedido de viagem e chama ferramentas especializadas através de clientes MCP. O MCP normaliza essas
interações com ferramentas; não orquestra, por si só, agentes nem armazena conversas.

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermédio. **Duração:** 20–40 minutos, excluindo a configuração, as transferências
e o aprovisionamento na cloud. Conclua primeiro a [documentação do caso](./docs-mcp/README.md)
. Esta investigação requer um browser e o código-fonte indicado; a execução
da aplicação é opcional.

Um *orquestrador* é código da aplicação que coordena etapas. Um cliente MCP
liga essa aplicação a um servidor, que disponibiliza operações chamadas ferramentas.

Esta descrição segue o
[README a montante na revisão c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
, revisto a 3 de dezembro de 2026. A compatibilidade da aplicação externa com
o MCP 2026-07-28 não foi verificada aqui. Uma descrição da arquitetura não comprova o
suporte do protocolo nem a prontidão para produção.

## Objetivos de aprendizagem

- Distinguir a orquestração da aplicação do acesso a ferramentas MCP.
- Acompanhar um pedido de utilizador através de serviços especializados e de volta à interface.
- Comparar frameworks de orquestração mantendo consistente a fronteira das ferramentas.
- Identificar onde se enquadram a implementação, a identidade, a inferência do modelo e a observabilidade.

## Arquitetura

![Interface da aplicação de viagens, orquestradores e servidores de ferramentas MCP alojados de forma independente](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

A aplicação a montante documenta três opções de orquestração autónomas:
**LangChain.js**, **LlamaIndex.TS**, e **Microsoft Agent Framework**. Cada
orquestrador coordena agentes e clientes MCP. Os servidores MCP são implementados
de forma independente em Python, Node.js, Java e .NET.

As responsabilidades documentadas dos agentes são:

| Componente | Responsabilidade |
|---|---|
| Compreensão da consulta do cliente | Extrair as preferências de viagem do pedido do utilizador. |
| Recomendação de destino | Sugerir destinos com base nessas preferências. |
| Planeamento do itinerário | Elaborar um itinerário e um plano de viagem. |
| Echo Ping | Fornecer um pequeno exemplo de servidor MCP para testes de conectividade. |

Os contentores suportam a implementação no Azure Container Apps. O README a montante
também descreve a instrumentação OpenTelemetry e o Aspire Dashboard. O
orquestrador, o fornecedor do modelo e os servidores MCP são elementos distintos: alterar um
ponto final do modelo não tem de alterar o esquema de entrada de uma ferramenta.

Não parta do princípio de que todas as implementações incluem o Azure AI Search, que um servidor MCP
gere a conversa ou que os controlos de identidade estão ativados apenas
porque a aplicação é executada no Azure. Inspecione a variante a montante selecionada
e a configuração da implementação para verificar essas propriedades.

## Acompanhar um pedido de viagem

Considere o pedido: «Planeia uma visita de três dias a Paris, com museus e transportes públicos
.»

1. A interface envia o pedido para o orquestrador de aplicações selecionado.
2. O componente de compreensão da consulta extrai o destino, a duração e as
   preferências. O anfitrião conserva o estado da conversa de que necessita.
3. O orquestrador utiliza clientes MCP para invocar as ferramentas adequadas de destino e
   itinerário. Cada servidor valida os argumentos das ferramentas de forma independente.
4. O orquestrador combina os resultados das ferramentas com o resultado do modelo e devolve um plano
   à interface.
5. A observabilidade regista as chamadas individuais para que as falhas possam ser
   distinguidas de uma recomendação incompleta ou não suportada.

Este é um percurso conceptual dos componentes documentados, não uma
execução capturada. As recomendações de viagem não são reservas confirmadas. Qualquer extensão
que faça reservas ou pagamentos requer aprovação explícita e autorização no servidor;
as anotações das ferramentas são indicações, não mecanismos de imposição de permissões.

## Investigação prática

Utilize as instruções a montante de
[configuração e arquitetura](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
para a revisão escolhida, em vez de copiar um script de implementação antigo.

1. No README indicado, encontre o diagrama de arquitetura e selecione um
   orquestrador. Identifique no diagrama a interface, o orquestrador e os servidores de ferramentas.
2. Registe o percurso do pedido sobre Paris, desde o utilizador até ao serviço de itinerários
   e de volta. Compare-o com o [percurso conceptual acima](#follow-a-travel-request).
3. Opcional: inspecione a implementação escolhida para seguir o esquema e a
   implementação de uma ferramenta. Registe as respetivas entradas, saídas, fontes de dados e falhas.
4. Se a executar no seu próprio ambiente, inspecione a revisão real do protocolo.
   Para o MCP 2026-07-28, envie um pedido com a `2026-07-28` versão em
   `_meta` (por exemplo `server/discover`, e depois verifique `supportedVersions`),
   ; em seguida, enumere e invoque uma ferramenta só de leitura. Um `initialize` handshake funcional comprova
   apenas a interoperabilidade legada, não o suporte do protocolo atual.
5. Compare a mesma fronteira de ferramentas noutra variante de orquestração. Separe
   o estado específico do framework das mensagens do protocolo e da lógica de negócio.

A pré-visualização local a montante utiliza o Docker Model Runner e um modelo de grandes dimensões; não faz
parte do conjunto de testes Python offline deste módulo. A implementação no Azure pode criar
recursos faturáveis. Reveja os pré-requisitos, as estimativas de custos, as definições de identidade
e as instruções de limpeza antes de a executar.

Se o caminho para o código-fonte tiver mudado, utilize o README fixado acima, em vez de assumir
que o ramo mais recente é idêntico. Se um modelo local ou contentor não arrancar,
verifique os pré-requisitos e os registos a montante; o exercício do diagrama não
requer uma implementação.

## Verifique a sua compreensão

Que componente coordena os agentes? É o orquestrador; o MCP transporta
pedidos de ferramentas entre cliente e servidor. Uma recomendação não é uma reserva confirmada.
Para uma ferramenta de reserva, exija aprovação explícita e imponha a autorização no
servidor, não apenas no prompt.

## Padrões transferíveis

Mantenha a orquestração na aplicação, disponibilize interfaces de ferramentas restritas e
valide os dados na fronteira do servidor. Utilize identidade e autorização por pedido
para ferramentas HTTP protegidas, em vez de depender de uma ligação anterior ou de um
identificador de sessão. Prefira o
[fluxo de autorização MCP atual](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
para servidores remotos protegidos; obtenha as credenciais stdio do ambiente.

Estas são recomendações de conceção para a sua implementação, não afirmações de que
todas as variantes a montante já as implementam.

## Referências

- [Código-fonte do Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Versionamento do MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Cliente de documentação local para MCP moderno](./docs-mcp/solution/python/README.md)

## O que se segue

- Anterior: [Recuperação de documentação](./docs-mcp/README.md)
- Próximo caso opcional: [Atualizar itens do Azure DevOps a partir do YouTube](./UpdateADOItemsFromYT.md)
- Voltar a: [Visão geral dos estudos de caso](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->