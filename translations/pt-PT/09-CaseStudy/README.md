# MCP em ação: estudos de casos reais

[![MCP em ação: estudos de casos reais](../../../translated_images/pt-PT/10.3262cc80b4de5071.webp)](https://youtu.be/IxshWb2Az5w)

_(Clique na imagem acima para ver o vídeo desta lição)_

O Model Context Protocol (MCP) está a transformar a forma como as aplicações de IA interagem com dados, ferramentas e serviços. Esta secção apresenta estudos de casos reais que demonstram aplicações práticas do MCP em vários cenários empresariais.

## Visão geral

Esta secção apresenta exemplos concretos de implementações do MCP, destacando a forma como as organizações estão a tirar partido deste protocolo para resolver desafios empresariais complexos. Ao analisar estes estudos de casos, ficará a conhecer a versatilidade, a escalabilidade e os benefícios práticos do MCP em cenários reais.

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Os servidores externos podem suportar uma revisão diferente; verifique a respetiva compatibilidade
antes de estabelecer ligação. O exemplo da documentação local suporta a revisão pretendida.

## O seu percurso pelos casos

Depois do [módulo 8](../08-BestPractices/README.md), comece pelo
[caso da documentação](./docs-mcp/README.md): o exercício offline requer Python
mas não uma conta na cloud. Em seguida, escolha um caso do seu interesse. Os outros casos
são sobretudo análises de conceção; os respetivos fluxos de trabalho em tempo real opcionais requerem
serviços externos e podem implicar custos.

| Caso | O que vai praticar | Nível e duração |
|---|---|---|
| [Obtenção de documentação](./docs-mcp/README.md) | Execute um cliente local e compare os resultados offline com a documentação em tempo real. | Intermédio, 45–90 minutos |
| [Agentes de viagens](./travelagentsample.md) | Siga um pedido através de uma aplicação e de ferramentas MCP. | Intermédio, 20–40 minutos |
| [Azure DevOps e YouTube](./UpdateADOItemsFromYT.md) | Conceba uma atualização aprovada e com revisão verificada. | Intermédio, 20–40 minutos |
| [API Management](./apimsample.md) | Disponibilize uma operação REST como ferramenta e pondere os controlos de acesso. | Intermédio, 20–40 minutos |
| [Publicação nas redes sociais](./publora-social-publishing.md) | Conceba salvaguardas para uma ferramenta que altera dados externos. | Intermédio, 20–40 minutos |
| [Diretório MCP do GitHub](#7-github-mcp-registry--accelerating-agentic-integration) | Avalie uma integração antes de confiar nela. | Intermédio, 20–40 minutos |

As estimativas não incluem a instalação, as transferências, a configuração da conta nem o aprovisionamento da cloud. O índice serve para navegação, não corresponde a uma lição cronometrada adicional.
As estimativas não incluem a instalação, as transferências, a configuração da conta nem o aprovisionamento da cloud. O índice serve para navegação, não corresponde a uma lição cronometrada adicional.
Antes de começar, conclua os exercícios essenciais de servidor e cliente no
[módulo 3](../03-GettingStarted/README.md) e reveja a
[segurança](../02-Security/README.md). Um *anfitrião* MCP é a aplicação que
utiliza um cliente MCP para comunicar com um servidor; uma *ferramenta* é uma operação que o
servidor disponibiliza. Consulte os [conceitos essenciais](../01-CoreConcepts/README.md) para rever a matéria.

## Principais objetivos de aprendizagem

Ao explorar estes estudos de casos, irá:

- Compreender como o MCP pode ser aplicado para resolver problemas empresariais específicos
- Aprender sobre diferentes padrões de integração e abordagens arquiteturais
- Reconhecer as melhores práticas para implementar o MCP em ambientes empresariais
- Obter perspetivas sobre os desafios e as soluções encontrados em implementações reais
- Identificar oportunidades para aplicar padrões semelhantes nos seus próprios projetos

## Estudos de casos em destaque

### 1. [Agentes de viagens com Azure AI – implementação de referência](./travelagentsample.md)

Siga um pedido de viagem através de um orquestrador de aplicações e de ferramentas MCP
alojadas de forma independente. O orquestrador coordena os agentes; o MCP fornece o limite
entre cliente e servidor para as ferramentas.

### 2. [Atualização de itens do Azure DevOps com dados do YouTube](./UpdateADOItemsFromYT.md)

Planeie uma atualização aprovada de um item de trabalho do Azure DevOps usando o número de visualizações de um vídeo do YouTube
Reveja a origem, o número, o carimbo temporal e a revisão do item antes de qualquer escrita.

### 3. [Obtenção de documentação em tempo real com MCP](./docs-mcp/README.md)

Execute um cliente Python num servidor de documentação local e selecionado. Opcionalmente,
compare o resultado com uma pesquisa em tempo real no Microsoft Learn usando explicitamente
a compatibilidade legada.

### 4. [Gerador interativo de planos de estudo com MCP](./docs-mcp/README.md)

No mesmo caso da documentação, introduza um tema e uma duração para criar secções semanais a partir dos resultados da pesquisa.
O resultado não é uma resposta gerada por um LLM nem um programa de certificação
validado.

### 5. [Documentação no editor com um servidor MCP no VS Code](./docs-mcp/README.md)

O mesmo caso da documentação inclui uma visita guiada opcional ao VS Code. Configure
o servidor remoto, peça uma pesquisa só de leitura e verifique as respetivas fontes.

### 6. [Criação de um servidor MCP no APIM](./apimsample.md)

Escolha uma operação da API para disponibilizar como ferramenta e pondere os controlos de acesso.
Uma visita guiada opcional utiliza o Azure API Management (APIM), que pode implicar custos.

### 7. [Registo MCP do GitHub — Acelerar a integração de agentes](https://github.com/mcp)

O diretório MCP do GitHub ajuda a encontrar integrações de servidores.

#### Visão geral
Os servidores ligam aplicações a ferramentas e dados externos. Um diretório pode ajudar
a encontrar opções; não garante a sua segurança nem compatibilidade.

#### Descrição do problema
Os servidores variam quanto ao publicador, às permissões, à qualidade e à versão do protocolo suportada.
Uma integração desconhecida deve ser analisada antes de estabelecer ligação.

#### Arquitetura da solução
Inspecione a listagem, a origem do publicador e as instruções de configuração. Verifique
as permissões solicitadas e a compatibilidade com o seu cliente antes de estabelecer ligação.

#### Potenciais benefícios
As listagens podem facilitar a localização dos detalhes de configuração. São pontos de partida
para avaliação, não recomendações.

#### Valor estratégico
Registe a versão e as permissões que analisou para que outra pessoa possa
repetir a avaliação.

#### Experimente: avaliar uma listagem

Abra o [diretório MCP do GitHub](https://github.com/mcp), escolha uma listagem
e registe o publicador, o repositório de origem, as permissões solicitadas e a
versão do protocolo documentada. Não instale o servidor para este exercício. Se algum destes
detalhes estiver em falta, assinale-o como desconhecido e consulte a documentação do publicador
antes de estabelecer ligação. Uma listagem de diretório é um recurso para descobrir opções, não
uma prova de que um servidor é seguro ou suporta uma revisão específica do protocolo.

### 8. [Publicação em redes sociais a partir de um agente](./publora-social-publishing.md)

Este estudo de caso analisa um **servidor MCP remoto com capacidade de escrita** — ou seja, cujas ferramentas
podem realizar ações externas — usando a publicação nas redes sociais como exemplo prático. Analisa
um rascunho, a aprovação humana e o agendamento sem exigir uma publicação real.

Pondere a autorização, a aprovação humana, as tentativas seguras e os testes isolados.
As anotações das ferramentas são indicações, não mecanismos de aplicação de permissões.

## Conclusão

Estes casos mostram diferentes utilizações do MCP: leitura de documentação, ligação a
APIs existentes e coordenação de tarefas que podem alterar dados externos. Use os
padrões como pontos de partida, não como certificações de prontidão para produção.
Verifique a revisão do protocolo selecionada, o SDK, o comportamento do fornecedor e a autorização
no ambiente em que pretende executar cada integração.

## Recursos adicionais

- [Repositório GitHub dos agentes de viagens do Azure AI](https://github.com/Azure-Samples/azure-ai-travel-agents)
- [Ferramenta MCP do Azure DevOps](https://github.com/microsoft/azure-devops-mcp)
- [Ferramenta MCP do Playwright](https://github.com/microsoft/playwright-mcp)
- [Servidor MCP do Microsoft Docs](https://github.com/MicrosoftDocs/mcp)
- [Registo MCP do GitHub — Acelerar a integração de agentes](https://github.com/mcp)
- [Exemplos da comunidade MCP](https://github.com/microsoft/mcp)

## Verifique a sua compreensão

Escolha um caso e explique que aplicação coordena o trabalho, que
operação é uma ferramenta MCP e de que permissão a ferramenta precisa. Por exemplo, no
caso da documentação, o cliente Python chama uma ferramenta de pesquisa só de leitura; o
servidor não coordena um plano de estudo.

## O que se segue

- Anterior: [Módulo 8: Melhores práticas](../08-BestPractices/README.md)
- Começar: [Obtenção de documentação](./docs-mcp/README.md)
- Depois dos casos: [Módulo 5: Tópicos avançados](../05-AdvancedTopics/README.md)
- Laboratório opcional posterior: [Módulo 10: Fluxos de trabalho de IA](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->