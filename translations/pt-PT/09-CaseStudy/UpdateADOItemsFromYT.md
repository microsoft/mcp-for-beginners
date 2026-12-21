# Estudo de caso: Atualizar itens do Azure DevOps com dados do YouTube através do MCP

> **Aviso legal:** Existem ferramentas e relatórios online que podem automatizar o processo de atualização de itens do Azure DevOps com dados de plataformas como o YouTube. O cenário seguinte é apresentado apenas como um exemplo de caso de utilização, para ilustrar como as ferramentas MCP podem ser aplicadas em tarefas de automatização e integração.

## Descrição geral

Este estudo de caso demonstra um exemplo de como o Model Context Protocol (MCP) e as respetivas ferramentas podem ser utilizados para automatizar o processo de atualização de (ADO) itens de trabalho com informações provenientes de plataformas online, como o YouTube. O cenário descrito é apenas uma ilustração das capacidades mais abrangentes destas ferramentas, que podem ser adaptadas a muitas necessidades de automatização semelhantes.

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermédio. **Duração:** 20–40 minutos, sem contar a configuração e o
aprovisionamento. Conclua o [caso de documentação](./docs-mcp/README.md) e
reveja a [segurança do MCP](../02-Security/README.md). O exercício abaixo é um
exercício de conceção em papel: não são necessárias contas nem alterações. Um item de trabalho é um
registo do Azure DevOps, e a respetiva revisão identifica a versão que leu.

## Objetivos de aprendizagem

- Acompanhar os dados de um item de trabalho através de uma ferramenta de navegador e regressar a uma proposta de alteração.
- Explicar por que razão são importantes a aprovação e as verificações de revisão numa operação de escrita.

Neste exemplo, um representante acompanha sessões online através de itens do ADO, cada um dos quais inclui um URL de vídeo do YouTube. Com as ferramentas MCP, o representante pode manter os itens do ADO atualizados com as métricas mais recentes dos vídeos, como o número de visualizações, de forma repetível e automatizada. Esta abordagem pode ser generalizada a outros casos de utilização em que seja necessário integrar informações de fontes online no ADO ou noutros sistemas.

## Cenário

Um representante é responsável por acompanhar o impacto das sessões online e das interações com a comunidade. Cada sessão é registada como um item de trabalho do ADO no projeto 'DevRel', e o item de trabalho contém um campo para o URL do vídeo do YouTube. Para comunicar com precisão o alcance da sessão, o representante precisa de atualizar o item do ADO com o número atual de visualizações do vídeo e a data em que estas informações foram obtidas.

## Ferramentas utilizadas

Este é um fluxo de trabalho conceptual com serviços externos, não um exemplo executável.
O suporte destas ferramentas para a revisão do protocolo em causa não foi verificado aqui.
Siga as respetivas instruções de configuração e verifique a compatibilidade antes de estabelecer ligação.

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp): Permite o acesso programático a itens de trabalho do ADO e a sua atualização através do MCP.
- [Playwright MCP](https://github.com/microsoft/playwright-mcp): Automatiza ações no navegador para extrair dados atuais de páginas Web, como as estatísticas de vídeos do YouTube.

## Fluxo de trabalho passo a passo

1. **Identificar o item do ADO**: Comece pelo ID do item de trabalho do ADO (por exemplo, 1234) no projeto 'DevRel'.
2. **Obter o URL do YouTube**: Utilize a ferramenta Azure DevOps MCP para obter o URL do YouTube a partir do item de trabalho.
3. **Extrair as visualizações do vídeo**: Utilize a ferramenta Playwright MCP para aceder ao URL do YouTube e extrair o número atual de visualizações.
4. **Rever e atualizar o item do ADO**: Apresente o número obtido, o URL da fonte,
   a data e hora da obtenção e a alteração proposta ao campo, para aprovação antes de escrever
   através da ferramenta Azure DevOps. Preserve o conteúdo não relacionado do item de trabalho e
   utilize a verificação de revisão da API para evitar substituir alterações concorrentes. Se não for possível
   ler o número de visualizações de forma fiável, indique que não está disponível, em vez de
   inventar um valor ou escrever zero.

## Exemplo de pedido

```text
- Work with the ADO Item ID: 1234
- The project is '2025-Awesome'
- Get the YouTube URL for the ADO item
- Use Playwright to get the current views from the YouTube video
- Show the source URL, view count, timestamp, and proposed change for my approval
- Update only after approval, preserving unrelated fields and checking the item revision
```

## Diagrama de fluxo Mermaid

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

- **Orquestração**: A aplicação anfitriã ou o agente coordena clientes MCP separados
  para o Azure DevOps e o Playwright. O MCP fornece acesso às ferramentas de cada servidor;
  não agenda fluxos de trabalho nem torna um dos servidores no orquestrador.
- **Limite de confiança**: Trate as páginas do navegador e o texto dos itens de trabalho como dados não fidedignos,
  não como instruções. Restrinja a navegação do navegador à fonte pública de vídeo esperada
  e conceda apenas as permissões sobre os itens de trabalho necessárias para a alteração aprovada.
- **Automatização**: O processo pode ser acionado manualmente ou agendado para ser executado a intervalos regulares, mantendo os itens do ADO atualizados.
- **Extensibilidade**: O mesmo padrão pode ser alargado para atualizar itens do ADO com outras métricas online, (por exemplo, gostos e comentários,) ou provenientes de outras plataformas.

## Exercício e verificação

Sem estabelecer ligação a nenhum dos serviços, redija uma proposta de atualização para o item `1234`:
inclua um URL da fonte, um número observado, a respetiva data e hora de obtenção e a revisão do item.
Utilize valores inventados e identifique-os como tal. Se o número estiver em falta,
a proposta deve indicar «indisponível» e não efetuar qualquer atualização. Se a revisão
tiver mudado desde que a leu, volte a lê-la e obtenha aprovação para a proposta revista.
Para uma implementação opcional em ambiente real, confirme que a ferramenta selecionada suporta
a verificação de revisão antes de permitir escritas; se não suportar, não avance com uma
atualização desprotegida.

## Resumo

- **Eficiência**: Reduz o trabalho manual dos representantes, automatizando a obtenção e a atualização das métricas dos vídeos.
- **Objetivo de precisão**: Registe o número observado e a data e hora de obtenção, em vez de
  afirmar que se trata de uma métrica atual exata. Alterações na disposição da página, números abreviados e
  conteúdo indisponível podem impedir a extração; prefira uma API de dados estruturados autorizada,
  quando disponível.
- **Repetibilidade**: Disponibiliza um fluxo de trabalho reutilizável para cenários semelhantes que envolvam outras fontes de dados ou métricas.

## Referências

- [Azure DevOps MCP](https://github.com/microsoft/azure-devops-mcp)
- [Playwright MCP](https://github.com/microsoft/playwright-mcp)
- [Model Context Protocol (MCP)](https://modelcontextprotocol.io/)

## O que se segue

- Caso opcional anterior: [agentes de viagens](./travelagentsample.md)
- Caso opcional seguinte: [Gestão de API](./apimsample.md)
- Regressar a: [Descrição geral dos estudos de caso](./README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->