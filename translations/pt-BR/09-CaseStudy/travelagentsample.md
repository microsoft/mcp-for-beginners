# Estudo de caso: Azure AI Travel Agents

## Visão geral

[Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
é um aplicativo de referência multiagente. Seu orquestrador interpreta uma solicitação
de viagem e chama ferramentas especializadas por meio de clientes MCP. O MCP padroniza essas
interações com ferramentas; ele não orquestra agentes nem armazena conversas.

Esta lição tem como alvo [a especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermediário. **Tempo:** 20–40 minutos, sem incluir configuração, downloads,
e provisionamento na nuvem. Primeiro, conclua o [caso da documentação](./docs-mcp/README.md)
. Esta investigação requer um navegador e o código-fonte vinculado; executar
o aplicativo é opcional.

Um *orquestrador* é um código de aplicativo que coordena etapas. Um cliente MCP
conecta esse aplicativo a um servidor, que expõe operações chamadas ferramentas.

Esta descrição segue o
[README upstream na revisão c80ca461](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md),
, revisado em 3 de dezembro de 2026. A compatibilidade do aplicativo externo com
o MCP 2026-07-28 não foi verificada aqui. Uma descrição da arquitetura não comprova suporte ao
protocolo nem prontidão para produção.

## Objetivos de aprendizagem

- Diferenciar a orquestração do aplicativo do acesso às ferramentas MCP.
- Acompanhar uma solicitação do usuário por serviços especializados e de volta à interface.
- Comparar estruturas de orquestração mantendo consistente o limite das ferramentas.
- Identificar onde se encaixam implantação, identidade, inferência de modelos e observabilidade.

## Arquitetura

![Interface do aplicativo de viagens, orquestradores e servidores MCP de ferramentas hospedados de forma independente](https://raw.githubusercontent.com/Azure-Samples/azure-ai-travel-agents/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/docs/ai-travel-agents-architecture-diagram.png)

O aplicativo upstream documenta três opções de orquestração independentes:
**LangChain.js**, **LlamaIndex.TS**, e **Microsoft Agent Framework**. Cada
orquestrador coordena agentes e clientes MCP. Os servidores MCP são implementados
de forma independente em Python, Node.js, Java e .NET.

As responsabilidades documentadas dos agentes são:

| Componente | Responsabilidade |
|---|---|
| Compreensão da consulta do cliente | Extrair as preferências de viagem da solicitação do usuário. |
| Recomendação de destino | Sugerir destinos com base nessas preferências. |
| Planejamento do itinerário | Montar um itinerário e um plano de viagem. |
| Echo Ping | Fornecer um pequeno exemplo de servidor MCP para verificações de conectividade. |

Os contêineres oferecem suporte à implantação no Azure Container Apps. O README upstream
também descreve a instrumentação do OpenTelemetry e o Aspire Dashboard. O
orquestrador, o provedor de modelos e os servidores MCP são aspectos distintos: mudar um
endpoint de modelo não precisa alterar o esquema de entrada de uma ferramenta.

Não presuma que toda implantação inclui o Azure AI Search, que um servidor MCP
gerencia a conversa ou que os controles de identidade estão habilitados simplesmente
porque o aplicativo é executado no Azure. Inspecione a variante upstream selecionada
e a configuração da implantação para verificar essas propriedades.

## Acompanhar uma solicitação de viagem

Considere a solicitação: "Planeje uma visita de três dias a Paris com museus e transporte público
."

1. A interface envia a solicitação ao orquestrador de aplicativos selecionado.
2. O componente de compreensão da consulta extrai o destino, a duração e as
   preferências. O host mantém o estado de conversa de que precisar.
3. O orquestrador usa clientes MCP para invocar as ferramentas apropriadas de destino e
   itinerário. Cada servidor valida os argumentos de suas ferramentas de forma independente.
4. O orquestrador combina os resultados das ferramentas com a saída do modelo e retorna um plano
   à interface.
5. A observabilidade registra as chamadas individuais para que seja possível
   distinguir falhas de recomendações incompletas ou sem suporte.

Este é um rastreamento conceitual dos componentes documentados, não uma execução
capturada. As recomendações de viagem não são reservas confirmadas. Qualquer extensão
que faça reservas ou pagamentos precisa de aprovação explícita e autorização no servidor;
as anotações das ferramentas são dicas, não mecanismos de aplicação de permissões.

## Investigação prática

Use as instruções upstream de
[configuração e arquitetura](https://github.com/Azure-Samples/azure-ai-travel-agents/blob/c80ca461ca69b5a074e6ff754d52ebcd89c05de2/README.md)
para a revisão escolhida, em vez de copiar um script de implantação antigo.

1. No README vinculado, encontre o diagrama de arquitetura e selecione um
   orquestrador. Identifique no diagrama a interface, o orquestrador e os servidores de ferramentas.
2. Registre o caminho da solicitação sobre Paris do usuário até o serviço de itinerário
   e de volta. Compare-o com [o rastreamento conceitual acima](#follow-a-travel-request).
3. Opcional: inspecione a implementação escolhida para rastrear o esquema e a
   implementação de uma ferramenta. Registre suas entradas, saídas, fontes de dados e falhas.
4. Se for executá-la em seu próprio ambiente, inspecione a revisão real do protocolo.
   Para o MCP 2026-07-28, envie uma solicitação com a `2026-07-28` versão em
   `_meta` (por exemplo `server/discover`, e então verifique `supportedVersions`),
   ; em seguida, liste e chame uma ferramenta somente de leitura. Um `initialize` handshake bem-sucedido comprova
   apenas interoperabilidade legada, não suporte ao protocolo atual.
5. Compare o mesmo limite de ferramenta em outra variante de orquestração. Separe
   o estado específico da estrutura das mensagens do protocolo e da lógica de negócios.

A pré-visualização local upstream usa o Docker Model Runner e um modelo grande; ela
não faz parte do conjunto de testes Python offline deste módulo. A implantação no Azure pode criar
recursos cobrados. Revise os pré-requisitos, as estimativas de custo, as configurações de identidade
e as instruções de limpeza antes de executá-la.

Se um caminho no código-fonte tiver mudado, use o README fixado acima em vez de presumir
que a ramificação mais recente é idêntica. Se um modelo local ou contêiner não iniciar,
verifique os pré-requisitos e os logs upstream; o exercício do diagrama não
requer uma implantação.

## Verifique sua compreensão

Qual componente coordena os agentes? O orquestrador; o MCP transporta
solicitações de ferramentas entre cliente e servidor. Uma recomendação não é uma reserva confirmada.
Para uma ferramenta de reserva, exija aprovação explícita e aplique a autorização no
servidor, não apenas no prompt.

## Padrões aplicáveis a outros contextos

Mantenha a orquestração no aplicativo, exponha interfaces de ferramentas restritas e
valide os dados no limite do servidor. Use identidade e autorização por solicitação
para ferramentas HTTP protegidas, em vez de depender de uma conexão anterior ou de um
identificador de sessão. Prefira o
[fluxo de autorização MCP atual](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
para servidores remotos protegidos; obtenha as credenciais de stdio do ambiente.

Estas são recomendações de design para sua implementação, não afirmações de que
todas as variantes upstream já as implementam.

## Referências

- [Código-fonte do Azure AI Travel Agents](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Versionamento do MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/)
- [Cliente da documentação do MCP moderno local](./docs-mcp/solution/python/README.md)

## Próximos passos

- Anterior: [Recuperação de documentação](./docs-mcp/README.md)
- Próximo caso opcional: [Atualizar itens do Azure DevOps a partir do YouTube](./UpdateADOItemsFromYT.md)
- Voltar para: [Visão geral dos estudos de caso](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->