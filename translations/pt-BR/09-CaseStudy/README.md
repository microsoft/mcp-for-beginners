# MCP em ação: estudos de caso do mundo real

[![MCP em ação: estudos de caso do mundo real](../../../translated_images/pt-BR/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Clique na imagem acima para assistir ao vídeo desta lição)_

O Protocolo de Contexto do Modelo (MCP) está transformando a maneira como aplicações de IA interagem com dados, ferramentas e serviços. Esta seção apresenta estudos de caso do mundo real que demonstram aplicações práticas do MCP em diversos cenários empresariais.

## Visão geral

Esta seção apresenta exemplos concretos de implementações do MCP, destacando como as organizações estão aproveitando esse protocolo para resolver desafios empresariais complexos. Ao examinar esses estudos de caso, você entenderá a versatilidade, a escalabilidade e os benefícios práticos do MCP em situações reais.

Esta lição tem como alvo a [especificação do MCP de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Servidores externos podem oferecer suporte a uma revisão diferente; verifique a compatibilidade deles
antes de se conectar. O exemplo da documentação local é compatível com a revisão desejada.

## Seu percurso pelos casos

Após o [módulo 8](../08-BestPractices/README.md), comece pelo
[caso da documentação](./docs-mcp/README.md): o exercício offline requer Python
mas não exige uma conta na nuvem. Depois, escolha um caso que interesse a você. Os outros casos
são principalmente análises de design; seus fluxos de trabalho opcionais ao vivo exigem
serviços externos e podem gerar custos.

| Caso | O que você vai praticar | Nível e duração |
|---|---|---|
| [Recuperação de documentação](./docs-mcp/README.md) | Execute um cliente local e compare os resultados offline com a documentação online. | Intermediário, 45–90 minutos |
| [Agentes de viagem](./travelagentsample.md) | Acompanhe uma solicitação por uma aplicação e pelas ferramentas MCP. | Intermediário, 20–40 minutos |
| [Azure DevOps e YouTube](./UpdateADOItemsFromYT.md) | Projete uma atualização aprovada e com a revisão verificada. | Intermediário, 20–40 minutos |
| [API Management](./apimsample.md) | Exponha uma operação REST como ferramenta e considere os controles de acesso. | Intermediário, 20–40 minutos |
| [Publicação em redes sociais](./publora-social-publishing.md) | Projete proteções para uma ferramenta que altera dados externos. | Intermediário, 20–40 minutos |
| [Diretório MCP do GitHub](#7-github-mcp-registry--accelerating-agentic-integration) | Avalie uma integração antes de confiar nela. | Intermediário, 20–40 minutos |

As estimativas não incluem instalação, downloads, configuração de contas nem
provisionamento na nuvem. O índice serve para navegação, não é uma lição adicional com duração estimada.
Antes de começar, conclua os exercícios básicos de servidor e cliente do
[módulo 3](../03-GettingStarted/README.md) e revise a
[segurança](../02-Security/README.md). Um MCP *host* é a aplicação que
usa um cliente MCP para se comunicar com um servidor; uma *ferramenta* é uma operação que o
servidor expõe. Consulte os [conceitos básicos](../01-CoreConcepts/README.md) para relembrar.

## Principais objetivos de aprendizagem

Ao explorar estes estudos de caso, você vai:

- Entender como o MCP pode ser aplicado para resolver problemas empresariais específicos
- Conhecer diferentes padrões de integração e abordagens arquitetônicas
- Reconhecer as práticas recomendadas para implementar o MCP em ambientes empresariais
- Compreender os desafios e as soluções encontrados em implementações do mundo real
- Identificar oportunidades de aplicar padrões semelhantes em seus próprios projetos

## Estudos de caso em destaque

### 1. [Agentes de viagem com Azure AI — implementação de referência](./travelagentsample.md)

Acompanhe uma solicitação de viagem por um orquestrador de aplicações e por ferramentas MCP
hospedadas de forma independente. O orquestrador coordena os agentes; o MCP fornece o
limite entre cliente e servidor para as ferramentas.

### 2. [Atualização de itens do Azure DevOps com dados do YouTube](./UpdateADOItemsFromYT.md)

Planeje uma atualização aprovada de um item de trabalho do Azure DevOps usando a contagem
de visualizações do YouTube. Antes de qualquer gravação, confira a origem, a contagem, o horário e a revisão do item.

### 3. [Recuperação de documentação em tempo real com MCP](./docs-mcp/README.md)

Execute um cliente Python em um servidor de documentação local e selecionado. Opcionalmente,
compare o resultado com uma pesquisa ao vivo no Microsoft Learn usando compatibilidade
legada explícita.

### 4. [Gerador interativo de planos de estudo com MCP](./docs-mcp/README.md)

No mesmo caso de documentação, informe um tema e uma duração para criar seções semanais a partir dos resultados
da pesquisa. O resultado não é uma resposta gerada por LLM nem um programa de certificação
verificado.

### 5. [Documentação no editor com servidor MCP no VS Code](./docs-mcp/README.md)

O mesmo caso de documentação inclui um passo a passo opcional no VS Code. Configure
o servidor remoto, solicite uma pesquisa somente para leitura e confira as fontes.

### 6. [Criação de servidor MCP no APIM](./apimsample.md)

Escolha uma operação de API para expor como ferramenta e considere os controles de acesso.
Um passo a passo opcional usa o Azure API Management (APIM), que pode gerar custos.

### 7. [Registro MCP do GitHub — acelerando a integração de agentes](https://github.com/mcp)

O diretório MCP do GitHub ajuda você a encontrar integrações de servidores.

#### Visão geral
Os servidores conectam aplicações a ferramentas e dados externos. Um diretório pode ajudar
você a encontrar opções; ele não comprova que sejam seguras ou compatíveis.

#### Enunciado do problema
Os servidores variam quanto ao editor, às permissões, à qualidade e à versão do protocolo compatível.
Uma integração desconhecida precisa ser analisada antes de você se conectar a ela.

#### Arquitetura da solução
Examine a listagem, a origem do editor e as instruções de configuração. Confira
as permissões solicitadas e a compatibilidade com seu cliente antes de se conectar.

#### Benefícios potenciais
As listagens podem facilitar a localização de detalhes de configuração. Elas são pontos de
partida para avaliação, não recomendações.

#### Valor estratégico
Registre a versão e as permissões que você analisou para que outra pessoa possa
repetir a avaliação.

#### Experimente: avalie uma listagem

Abra o [diretório MCP do GitHub](https://github.com/mcp), escolha uma listagem
e registre o editor, o repositório de origem, as permissões solicitadas e a
versão do protocolo documentada. Não instale o servidor para este exercício. Se algum desses
detalhes estiver faltando, marque-o como desconhecido e consulte a documentação do editor
antes de se conectar. Uma listagem de diretório ajuda na descoberta; não é
uma prova de que um servidor é seguro ou compatível com uma revisão específica do protocolo.

### 8. [Publicação em redes sociais por meio de um agente](./publora-social-publishing.md)

Este estudo de caso explora um **servidor MCP remoto com capacidade de escrita** — ou seja, cujas ferramentas
podem executar ações externas — usando a publicação em redes sociais como exemplo prático. Ele
considera um rascunho, a aprovação humana e o agendamento sem exigir uma publicação real.

Considere a autorização, a aprovação humana, as novas tentativas seguras e os testes isolados.
As anotações das ferramentas são indicações, não mecanismos de aplicação de permissões.

## Conclusão

Estes casos mostram diferentes usos do MCP: leitura de documentação, conexão com
APIs existentes e coordenação de trabalhos que podem alterar dados externos. Use os
padrões como pontos de partida, não como certificações de prontidão para produção.
Verifique a revisão do protocolo, o SDK, o comportamento do provedor e a autorização
no ambiente em que você pretende executar cada integração.

## Recursos adicionais

- [Repositório do Azure AI Travel Agents no GitHub](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Ferramenta MCP do Azure DevOps](https://github.com/microsoft/azure-devops-mcp)
- [Ferramenta MCP do Playwright](https://github.com/microsoft/playwright-mcp)
- [Servidor MCP do Microsoft Docs](https://github.com/MicrosoftDocs/mcp)
- [Registro MCP do GitHub — acelerando a integração de agentes](https://github.com/mcp)
- [Exemplos da comunidade MCP](https://github.com/microsoft/mcp)

## Verifique sua compreensão

Escolha um caso e explique qual aplicação coordena o trabalho, qual
operação é uma ferramenta MCP e de qual permissão a ferramenta precisa. Por exemplo, no
caso da documentação, o cliente Python chama uma ferramenta de pesquisa somente para leitura; o
servidor não coordena um plano de estudos.

## Próximos passos

- Anterior: [Módulo 8: práticas recomendadas](../08-BestPractices/README.md)
- Começar: [Recuperação de documentação](./docs-mcp/README.md)
- Depois dos casos: [Módulo 5: tópicos avançados](../05-AdvancedTopics/README.md)
- Laboratório opcional mais adiante: [Módulo 10: fluxos de trabalho de IA](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->