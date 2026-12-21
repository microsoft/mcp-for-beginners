# Estudo de caso: Atualização de itens do Azure DevOps com dados do YouTube usando MCP

> **Aviso legal:** Já existem ferramentas e relatórios online que podem automatizar o processo de atualização de itens do Azure DevOps com dados de plataformas como o YouTube. O cenário a seguir é apresentado apenas como um caso de uso de exemplo para ilustrar como as ferramentas MCP podem ser aplicadas a tarefas de automação e integração.

## Visão geral

Este estudo de caso demonstra um exemplo de como o Model Context Protocol (MCP) e suas ferramentas podem ser usados para automatizar o processo de atualização de itens de trabalho do Azure DevOps (ADO) com informações obtidas de plataformas online, como o YouTube. O cenário descrito é apenas uma ilustração dos recursos mais amplos dessas ferramentas, que podem ser adaptados a muitas necessidades semelhantes de automação.

Esta lição tem como público-alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermediário. **Duração:** 20 a 40 minutos, sem incluir a configuração e o
provisionamento. Conclua o [estudo de caso da documentação](./docs-mcp/README.md) e
revise [a segurança do MCP](../02-Security/README.md). O exercício abaixo é um
projeto conceitual em papel: não é necessário ter contas nem fazer alterações. Um item de trabalho é um registro do
Azure DevOps, e sua revisão identifica a versão que você leu.

## Objetivos de aprendizagem

- Rastrear dados de um item de trabalho, passando por uma ferramenta de navegador, até uma proposta de edição.
- Explicar por que a aprovação e as verificações de revisão são importantes em uma operação de gravação.

Neste exemplo, um representante acompanha sessões online usando itens do ADO, cada um com um URL de vídeo do YouTube. Com as ferramentas MCP, o representante pode manter os itens do ADO atualizados com as métricas mais recentes dos vídeos, como o número de visualizações, de forma repetível e automatizada. Essa abordagem pode ser generalizada para outros casos de uso em que informações de fontes online precisam ser integradas ao ADO ou a outros sistemas.

## Cenário

Um representante é responsável por acompanhar o impacto de sessões online e atividades de engajamento da comunidade. Cada sessão é registrada como um item de trabalho do ADO no projeto 'DevRel', e o item de trabalho contém um campo para o URL do vídeo do YouTube. Para informar com precisão o alcance da sessão, o representante precisa atualizar o item do ADO com o número atual de visualizações do vídeo e a data em que essas informações foram obtidas.

## Ferramentas utilizadas

Este é um fluxo de trabalho conceitual com serviços externos, não um exemplo executável.
O suporte dessas ferramentas à revisão do protocolo de destino não foi verificado aqui.
Siga as instruções de configuração e verifique a compatibilidade antes de conectar.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Permite o acesso programático e a atualização de itens de trabalho do ADO via MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Automatiza ações no navegador para extrair dados atualizados de páginas da Web, como estatísticas de vídeos do YouTube.

## Fluxo de trabalho passo a passo

1. **Identifique o item do ADO**: Comece pelo ID do item de trabalho do ADO (por exemplo, 1234) no projeto 'DevRel'.
2. **Recupere o URL do YouTube**: Use a ferramenta Azure DevOps MCP para obter o URL do YouTube no item de trabalho.
3. **Extraia o número de visualizações do vídeo**: Use a ferramenta Playwright MCP para acessar o URL do YouTube e extrair o número atual de visualizações.
4. **Revise e atualize o item do ADO**: Mostre o número recuperado, o URL da fonte,
   o horário da consulta e a alteração de campo proposta para aprovação antes de gravar
   por meio da ferramenta Azure DevOps. Preserve o conteúdo não relacionado do item de trabalho e
   use a verificação de revisão da API para evitar sobrescrever edições simultâneas. Se o
   número de visualizações não puder ser lido com confiabilidade, informe-o como indisponível, em vez de
   inventar um valor ou gravar zero.

## Exemplo de prompt

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Fluxograma Mermaid

```mermaid
flowchart TD
    A[Start: Advocate identifies ADO Item ID] --> B[Get YouTube URL from ADO Item using Azure DevOps MCP]
    B --> C[Extract current video views using Playwright MCP]
    C --> R[Review source, count, timestamp, and proposed field change]
    R --> P{Human approves?}
    P -- Yes --> D[Update only the approved field with a revision check]
    P -- No --> E[End without changes]
    D --> E
```

## Implementação técnica

- **Orquestração**: O aplicativo host ou agente coordena clientes MCP separados
  para Azure DevOps e Playwright. O MCP fornece acesso às ferramentas de cada servidor;
  ele não agenda fluxos de trabalho nem torna um servidor o orquestrador.
- **Limite de confiança**: Trate páginas do navegador e textos dos itens de trabalho como dados não confiáveis,
  não como instruções. Restrinja a navegação do navegador à fonte pública esperada do vídeo
  e conceda apenas as permissões no item de trabalho necessárias para a edição aprovada.
- **Automação**: O processo pode ser iniciado manualmente ou agendado para ser executado em intervalos regulares, mantendo os itens do ADO atualizados.
- **Extensibilidade**: O mesmo padrão pode ser ampliado para atualizar itens do ADO com outras métricas online (por exemplo, curtidas e comentários) ou de outras plataformas.

## Exercício e verificação

Sem se conectar a nenhum dos serviços, escreva uma proposta de atualização para o item `1234`:
inclua um URL de origem, um número observado, o horário em que foi obtido e a revisão do item.
Use valores inventados e identifique-os como tal. Se o número estiver ausente,
sua proposta deve dizer "indisponível" e não fazer nenhuma atualização. Se a revisão
tiver mudado depois que você a leu, leia-a novamente e obtenha aprovação para a proposta revisada.
Para uma implementação real opcional, confirme que a ferramenta selecionada oferece suporte à verificação de revisão
antes de permitir gravações; se não oferecer, não prossiga com uma atualização
desprotegida.

## Resumo

- **Eficiência**: Reduz o esforço manual dos representantes ao automatizar a recuperação e a atualização de métricas de vídeo.
- **Objetivo de precisão**: Registre o número observado e o horário em que foi obtido, em vez de
  afirmar que se trata de uma métrica exata em tempo real. Mudanças no layout da página, números abreviados e
  conteúdo indisponível podem impedir a extração; prefira uma API de dados estruturados autorizada
  quando disponível.
- **Repetibilidade**: Oferece um fluxo de trabalho reutilizável para cenários semelhantes que envolvam outras fontes de dados ou métricas.

## Referências

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## O que vem a seguir

- Estudo de caso opcional anterior: [Agentes de viagem](./travelagentsample.md)
- Próximo estudo de caso opcional: [Gerenciamento de API](./apimsample.md)
- Voltar para: [Visão geral dos estudos de caso](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->