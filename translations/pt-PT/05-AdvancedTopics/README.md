# Tópicos avançados no MCP

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Os exemplos em Python usam **3.13.17** e o SDK oficial `mcp` SDK **2.3.0**.
O exemplo OAuth utiliza Java **25.0.5.1+2**, Spring AI **2.1.0**, e o MCP Java
SDK **2.2.0**. Consulte os [exemplos executáveis](./samples/README.md) para ver as versões fixadas de todos os fornecedores
e a [configuração do OAuth](./mcp-oauth2-demo/README.md) para as versões do Maven e do Spring Boot.

[![MCP avançado: agentes de IA seguros, escaláveis e multimodais](../../../translated_images/pt-PT/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Selecione a imagem para ver o vídeo da lição.

Explore a integração multimodal, a escalabilidade, a segurança e a integração empresarial
em aplicações do Model Context Protocol (MCP) .

## Onde se enquadra este módulo

A numeração dos módulos não indica a ordem pela qual deve ler todas as lições. Regresse a este
índice em dois momentos do percurso orientado:

1. **Etapa 3: autorização.** Conclua [o módulo 02 sobre segurança](../02-Security/README.md)
   e [a autenticação simples](../03-GettingStarted/11-simple-auth/README.md).
   Em seguida, avance para [OAuth](./mcp-oauth2-demo/README.md) e
   [Microsoft Entra ID](./mcp-security-entra/README.md), por esta ordem. Regresse
   aos [testes](../03-GettingStarted/08-testing/README.md) e à implementação.
2. **Etapa 5: tópicos avançados.** Depois de [concluir o módulo 09](../09-CaseStudy/README.md),
   regresse aqui e escolha as outras lições de acordo com os seus objetivos. Comece pela
   [integração](./mcp-integration/README.md)ou escolha um tópico na tabela.

As lições sobre OAuth e Entra são de nível intermédio; as restantes são avançadas.
Conte com cerca de **60–120 minutos por lição**, sem incluir a configuração, as transferências
e o aprovisionamento na cloud. O índice serve para navegação, não é uma lição cronometrada.

## Visão geral

Utilize os exemplos locais para aprender o comportamento do protocolo e, em seguida, avalie separadamente a identidade,
a disponibilidade do serviço e a capacidade antes da implementação.

As lições executáveis utilizam descoberta moderna e metadados por pedido, sem uma
negociação inicial de inicialização nem uma sessão de protocolo. Os exemplos obsoletos de Roots e Sampling
foram substituídos por contexto explícito e chamadas diretas ao fornecedor.
Tasks é uma extensão opcional, não uma funcionalidade experimental do núcleo.
Um pedido com várias rondas de comunicação (MRTR) permite que um servidor peça dados adicionais e que
o cliente tente novamente a operação com a resposta.

## Objetivos de aprendizagem

No final desta lição, será capaz de:

- Implementar capacidades multimodais em estruturas MCP
- Conceber arquiteturas MCP escaláveis para cenários de elevada procura
- Aplicar as melhores práticas de segurança alinhadas com os princípios de segurança do MCP
- Integrar o MCP com sistemas e estruturas de IA empresariais
- Otimizar o desempenho e a fiabilidade em ambientes de produção

## Lições e projetos de exemplo

| Ligação | Título | Descrição |
| ------ | ------- | ------------- |
| [5.1 Integração com Azure](./mcp-integration/README.md) | Integrar com Azure | Aprenda a integrar o seu servidor MCP no Azure |
| [5.2 Exemplo multimodal](./mcp-multi-modality/README.md) | Exemplos multimodais do MCP | Exemplos de áudio, imagem e respostas multimodais |
| [5.3 Exemplo de OAuth2 do MCP](./mcp-oauth2-demo/README.md) | Demonstração de OAuth2 | Autorização local vinculada a recursos e ferramentas MCP reais; a implementação no Azure requer configuração e validação separadas. |
| [5.4 Contexto explícito](./mcp-root-contexts/README.md) | Contexto explícito | Transmita o contexto através de argumentos, URIs de recursos e identificadores opacos emitidos pelo servidor autorizado |
| [5.5 Encaminhamento](./mcp-routing/README.md) | Encaminhamento | Conheça diferentes tipos de encaminhamento |
| [5.6 Chamar diretamente um modelo](./mcp-sampling/README.md) | Chamar diretamente um modelo | Substitua o Sampling obsoleto por chamadas a fornecedores com limites e configuração explícita |
| [5.7 Dimensionamento](./mcp-scaling/README.md) | Dimensionamento | Saiba mais sobre dimensionamento |
| [5.8 Segurança](./mcp-security/README.md) | Segurança | Proteja o seu servidor MCP |
| [5.9 Exemplo de pesquisa na Web](./web-search-mcp/README.md) | MCP de pesquisa na Web | Servidor e cliente MCP em Python integrados com a SerpAPI para pesquisa na Web, notícias, produtos e perguntas e respostas em tempo real. Demonstra a orquestração de várias ferramentas, a integração com APIs externas e um tratamento de erros robusto. |
| [5.10 Transmissão em fluxo em tempo real](./mcp-realtimestreaming/README.md) | Transmissão em fluxo | A transmissão de dados em tempo real tornou-se essencial no mundo atual, orientado por dados, onde as empresas e as aplicações precisam de acesso imediato à informação para tomar decisões atempadas. |
| [5.11 Pesquisa na Web em tempo real](./mcp-realtimesearch/README.md) | Pesquisa na Web | Saiba como a pesquisa na Web em tempo real é transformada pelo MCP, que proporciona uma abordagem normalizada à gestão do contexto entre modelos de IA, motores de pesquisa e aplicações. |
| [5.12 Autenticação do Entra ID para servidores do Model Context Protocol](./mcp-security-entra/README.md) | Autenticação do Entra ID | O Microsoft Entra ID proporciona uma solução robusta de gestão de identidades e acessos baseada na cloud, ajudando a garantir que apenas utilizadores e aplicações autorizados podem interagir com o seu servidor MCP. |
| [5.13 Integração de agentes do Microsoft Foundry](./mcp-foundry-agent-integration/README.md) | Integração do Microsoft Foundry | Aprenda a integrar servidores do Model Context Protocol com agentes do Microsoft Foundry, permitindo uma poderosa orquestração de ferramentas e capacidades de IA empresarial com ligações normalizadas a origens de dados externas. |
| [5.14 Engenharia de contexto](./mcp-contextengineering/README.md) | Engenharia de contexto | As oportunidades futuras das técnicas de engenharia de contexto para servidores MCP, incluindo a otimização do contexto, a gestão dinâmica do contexto e estratégias para uma engenharia de prompts eficaz em estruturas MCP. |
| [5.15 Transporte personalizado do MCP](./mcp-transport/README.md) | Transporte personalizado | Aprenda a implementar mecanismos de transporte personalizados para cenários especializados de comunicação MCP. |
| [5.16 Análise aprofundada das funcionalidades do protocolo](./mcp-protocol-features/README.md) | Funcionalidades do protocolo | Domine funcionalidades avançadas do protocolo, incluindo notificações de progresso, cancelamento de pedidos, modelos de recursos e padrões de tratamento de erros. |
| [5.17 Raciocínio adversarial multiagente](./mcp-adversarial-agents/README.md) | Agentes adversariais | Utilize dois agentes com posições opostas que partilham um único conjunto de ferramentas MCP para detetar alucinações, revelar casos-limite e produzir resultados mais bem calibrados através de um debate estruturado. |
| [5.18 Agente alojado com Foundry Toolbox](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Opcional – requer cloud.** Crie um agente alojado em Python ou .NET que obtenha as ferramentas de uma caixa de ferramentas do Microsoft Foundry; peça a aprovação do utilizador antes de utilizar ferramentas que a exijam, fixe as versões da caixa de ferramentas e utilize a pesquisa de ferramentas. Requer recursos pagos do Azure (recursos pagos). |
| [5.19 Extensões beta](./mcp-beta-extensions/README.md) | Extensões | **Opcional.** Compare Skills, Server Cards e Events por fase do ciclo de vida e data e, em seguida, execute uma instância local de Events em modo de consulta periódica. Nenhuma destas funcionalidades é obrigatória no núcleo. |
| [5.20 Extensão Tasks: devolver uma tarefa, não uma promessa](./mcp-tasks/README.md) | Extensões | Negocie a extensão beta Tasks, devolva um identificador de tarefa duradouro para uma chamada longa a uma ferramenta e, em seguida, consulte o estado, forneça dados de entrada com `tasks/update`, cancele e retome após um reinício. Tasks não é utilizado sem adesão explícita. |
| [5.21 Política de gateway: autorizar o pedido que o gateway encaminha efetivamente](./mcp-gateway-policy/README.md) | Gateways | Verifique o encaminhamento e os `Mcp-Param-*` cabeçalhos em relação ao corpo, autorize com base no token, solicite âmbitos adicionais quando necessário, propague o contexto de rastreio W3C e tente novamente as escritas perdidas em segurança. Python e TypeScript, com uma política APIM opcional. |
| [5.22 Autenticação empresarial: quem emitiu este token e para quem?](./mcp-enterprise-auth/README.md) | Autorização empresarial (opcional) | Compare a delegação do utilizador, as credenciais do cliente e a troca Enterprise-Managed Authorization ID-JAG por emissor e público, utilizando apenas emissores locais. Python e TypeScript. |
## Executar e validar

Para os exemplos locais em Python, abra o PowerShell em `05-AdvancedTopics` e
crie e ative um ambiente virtual:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

O cliente apresenta o protocolo selecionado, as ferramentas, um recurso e um resultado de observação com limites definidos. O comando de teste apresenta um resumo de aprovações e falhas. Se uma
resumo de aprovações e falhas. Se uma/falha,
política do PowerShell impedir a ativação, utilize `.\.venv\Scripts\python.exe`
em vez de `python` em cada comando. Se não for possível instalar uma dependência,
verifique a versão do Python e o erro do pacote antes de voltar a executar.

No Windows com Python 3.13.14, o cliente stdio e o notebook offline excederam o tempo limite durante a descoberta sem
; defini-lo como indicado permitiu `PYTHONUNBUFFERED=1`que ambos fossem executados. A causa subjacente é desconhecida e a solução alternativa poderá comportar-se
de forma diferente com o Python 3.13.17. Se a descoberta continuar a exceder o tempo limite, utilize o
exercício de fila em processo e comunique a falha, em vez de a considerar uma
execução bem-sucedida.
execução bem-sucedida.

O [índice de exemplos](./samples/README.md) associa cada lição ao código-fonte executável.
Os testes utilizam clientes MCP oficiais reais com limites de fornecedores cloud simulados./Os testes utilizam clientes MCP oficiais reais com limites de fornecedores cloud simulados.
O [notebook offline](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
não requer credenciais cloud. Para a integração de agentes, utilize a ponte Python
e o exercício de protocolo offline.

**NÃO VERIFICADO:** O Azure em direto, o/Foundry, os fornecedores de identidade externos, a SerpAPI
e a implementação do mediador não foram testados aqui, pois os recursos
e as credenciais necessários não estavam disponíveis. As características de carga não foram medidas;
meça-as em relação à sua implementação.
Os dados locais sintéticos estão identificados explicitamente e
nunca constituem uma solução alternativa para produção. Os exemplos locais de HTTP com operações aritméticas não são implementações seguras;
utilize o exemplo OAuth para um transporte protegido e consulte os requisitos de
[autorização](./mcp-security/README.md) atuais.

## Referências adicionais

Para obter as informações mais atualizadas sobre tópicos avançados do MCP, consulte:

- [Documentação do MCP](https://modelcontextprotocol.io/)
- [Especificação do MCP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Repositório do GitHub](https://github.com/modelcontextprotocol)
- [Projeto Aberto de Segurança de Aplicações Web (OWASP) riscos][owasp] -
  Riscos de segurança e medidas de mitigação
- [Workshop de segurança Sherpa](https://azure-samples.github.io/sherpa/) -
  Formação prática em segurança

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Principais conclusões

- As implementações multimodais do MCP expandem as capacidades da IA para além do processamento de texto
- Dimensione as implementações empresariais através de escalabilidade horizontal e vertical medida
- Medidas de segurança abrangentes protegem os dados e asseguram o controlo de acesso adequado
- Integre o Azure OpenAI e o Microsoft Foundry através de limites explícitos
- Otimize a arquitetura e faça uma gestão deliberada dos recursos

## Exercício

Conceba uma implementação MCP de nível empresarial para um caso de utilização específico:

1. Identifique os requisitos multimodais do seu caso de utilização
2. Descreva os controlos de segurança necessários para proteger dados sensíveis
3. Conceba uma arquitetura escalável capaz de suportar cargas variáveis
4. Planeie os pontos de integração com sistemas de IA empresariais
5. Documente os potenciais estrangulamentos de desempenho e as estratégias de mitigação

## Recursos adicionais

- [Documentação do Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Documentação do Microsoft Foundry](https://learn.microsoft.com/azure/foundry/)

---

## O que se segue

Na Etapa 3, comece por [OAuth](./mcp-oauth2-demo/README.md). Na Etapa 5,
comece pela [integração](./mcp-integration/README.md) ou utilize a tabela de lições
para selecionar um tópico avançado. Depois de concluir os tópicos escolhidos, prossiga para
[contribuições da comunidade](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->