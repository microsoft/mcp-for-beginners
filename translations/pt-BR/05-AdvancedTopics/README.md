# Tópicos avançados do MCP

Esta lição tem como alvo [a especificação do MCP de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Os exemplos em Python usam **3.13.17** e o `mcp` SDK oficial **2.3.0**.
O exemplo de OAuth usa Java **25.0.5.1+2**, Spring AI **2.1.0**, e o MCP Java
SDK **2.2.0**. Consulte [os exemplos executáveis](./samples/README.md) para ver todas as versões fixadas dos provedores
e a [configuração do OAuth](./mcp-oauth2-demo/README.md) para as versões do Maven e do Spring Boot.

[![MCP avançado: agentes de IA seguros, escaláveis e multimodais](../../../translated_images/pt-BR/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Selecione a imagem para assistir ao vídeo da lição.

Explore a integração multimodal, a escalabilidade, a segurança e a integração empresarial
no Model Context Protocol (MCP) de aplicações.

## Onde este módulo se encaixa

Os números dos módulos não indicam a ordem em que cada lição deve ser lida. Volte a este
índice em dois momentos da jornada guiada:

1. **Etapa 3: autorização.** Conclua o [módulo 02 sobre segurança](../02-Security/README.md)
   e a [autenticação simples](../03-GettingStarted/11-simple-auth/README.md).
   Depois, estude [OAuth](./mcp-oauth2-demo/README.md) e
   [Microsoft Entra ID](./mcp-security-entra/README.md), nessa ordem. Depois, volte
   aos [testes](../03-GettingStarted/08-testing/README.md) e à implantação.
2. **Etapa 5: tópicos avançados.** Após o [Módulo 09](../09-CaseStudy/README.md),
   volte aqui e escolha as outras lições de acordo com seus objetivos. Comece pela
   [integração](./mcp-integration/README.md)ou escolha um tópico na tabela.

As lições sobre OAuth e Entra são intermediárias; as demais são avançadas.
Reserve aproximadamente **60–120 minutos por lição**, sem incluir a configuração, os downloads
e o provisionamento na nuvem. O índice serve para navegação, não é uma lição cronometrada.

## Visão geral

Use os exemplos locais para aprender o comportamento do protocolo e, em seguida, avalie separadamente a identidade,
a disponibilidade do serviço e a capacidade antes de implantar.

As lições executáveis usam descoberta moderna e metadados por solicitação, sem uma
etapa inicial de handshake nem uma sessão de protocolo. Os exemplos obsoletos de Roots e Sampling
foram substituídos por contexto explícito e chamadas diretas aos provedores.
Tasks é uma extensão opcional, não um recurso experimental do núcleo.
Uma solicitação com várias idas e voltas (MRTR) permite que um servidor solicite informações adicionais e
que o cliente tente novamente a operação com a resposta.

## Objetivos de aprendizagem

Ao final desta lição, você poderá:

- Implementar recursos multimodais em frameworks MCP
- Projetar arquiteturas MCP escaláveis para cenários de alta demanda
- Aplicar práticas recomendadas de segurança alinhadas aos princípios de segurança do MCP
- Integrar o MCP a sistemas e frameworks de IA empresariais
- Otimizar o desempenho e a confiabilidade em ambientes de produção

## Lições e projetos de exemplo

| Link | Título | Descrição |
| ------ | ------- | ------------- |
| [5.1 Integração com Azure](./mcp-integration/README.md) | Integrar com Azure | Aprenda a integrar seu servidor MCP no Azure |
| [5.2 Exemplo multimodal](./mcp-multi-modality/README.md) | Exemplos multimodais do MCP | Exemplos de áudio, imagem e respostas multimodais |
| [5.3 Exemplo de OAuth2 do MCP](./mcp-oauth2-demo/README.md) | Demonstração de OAuth2 | Autorização local vinculada a recursos e ferramentas MCP reais; a implantação no Azure exige configuração e validação separadas. |
| [5.4 Contexto explícito](./mcp-root-contexts/README.md) | Contexto explícito | Passe o contexto por meio de argumentos, URIs de recursos e identificadores autorizados emitidos pelo servidor |
| [5.5 Roteamento](./mcp-routing/README.md) | Roteamento | Aprenda sobre diferentes tipos de roteamento |
| [5.6 Chamada direta a um modelo](./mcp-sampling/README.md) | Chamada direta a um modelo | Substitua o Sampling obsoleto por chamadas a provedores limitadas e configuradas explicitamente |
| [5.7 Escalabilidade](./mcp-scaling/README.md) | Escalabilidade | Aprenda sobre escalabilidade |
| [5.8 Segurança](./mcp-security/README.md) | Segurança | Proteja seu servidor MCP |
| [5.9 Exemplo de pesquisa na Web](./web-search-mcp/README.md) | MCP de pesquisa na Web | Servidor e cliente MCP em Python integrados ao SerpAPI para pesquisa em tempo real na Web, de notícias e produtos, além de perguntas e respostas. Demonstra orquestração de várias ferramentas, integração com APIs externas e tratamento robusto de erros. |
| [5.10 Transmissão em tempo real](./mcp-realtimestreaming/README.md) | Transmissão | A transmissão de dados em tempo real tornou-se essencial no mundo atual, orientado por dados, em que empresas e aplicações precisam de acesso imediato a informações para tomar decisões oportunas. |
| [5.11 Pesquisa na Web em tempo real](./mcp-realtimesearch/README.md) | Pesquisa na Web | Veja como a pesquisa na Web em tempo real transforma esse recurso ao oferecer uma abordagem padronizada para o gerenciamento de contexto entre modelos de IA, mecanismos de pesquisa e aplicações. |
| [5.12 Autenticação do Entra ID para servidores do Model Context Protocol](./mcp-security-entra/README.md) | Autenticação do Entra ID | O Microsoft Entra ID oferece uma solução robusta de gerenciamento de identidade e acesso baseada na nuvem, ajudando a garantir que apenas usuários e aplicações autorizados possam interagir com seu servidor MCP. |
| [5.13 Integração com agentes do Microsoft Foundry](./mcp-foundry-agent-integration/README.md) | Integração com o Microsoft Foundry | Aprenda a integrar servidores do Model Context Protocol a agentes do Microsoft Foundry, habilitando uma poderosa orquestração de ferramentas e recursos de IA empresarial com conexões padronizadas a fontes de dados externas. |
| [5.14 Engenharia de contexto](./mcp-contextengineering/README.md) | Engenharia de contexto | Conheça as oportunidades futuras das técnicas de engenharia de contexto para servidores MCP, incluindo otimização de contexto, gerenciamento dinâmico de contexto e estratégias para uma engenharia de prompts eficaz em frameworks MCP. |
| [5.15 Transporte personalizado do MCP](./mcp-transport/README.md) | Transporte personalizado | Aprenda a implementar mecanismos de transporte personalizados para cenários especializados de comunicação MCP. |
| [5.16 Análise aprofundada dos recursos do protocolo](./mcp-protocol-features/README.md) | Recursos do protocolo | Domine recursos avançados do protocolo, incluindo notificações de progresso, cancelamento de solicitações, modelos de recursos e padrões de tratamento de erros. |
| [5.17 Raciocínio adversarial multiagente](./mcp-adversarial-agents/README.md) | Agentes adversariais | Use dois agentes com posições opostas e um único conjunto compartilhado de ferramentas MCP para detectar alucinações, revelar casos extremos e produzir respostas mais bem calibradas por meio de um debate estruturado. |
| [5.18 Agente hospedado com o Foundry Toolbox](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Opcional – requer nuvem.** Crie um agente hospedado em Python ou .NET que obtenha suas ferramentas de um Foundry Toolbox da Microsoft, peça autorização ao usuário antes de usar ferramentas que exigem aprovação, fixe as versões do toolbox e use a pesquisa de ferramentas. Requer recursos pagos do Azure (recursos pagos). |
| [5.19 Extensões beta](./mcp-beta-extensions/README.md) | Extensões | **Eletiva.** Compare Skills, Server Cards e Events por etapa do ciclo de vida e data; em seguida, execute uma fixture local de Events em modo de polling. Nenhum desses recursos é obrigatório no núcleo. |
| [5.20 Extensão Tasks: retorne uma tarefa, não uma promessa](./mcp-tasks/README.md) | Extensões | Negocie a extensão beta Tasks, retorne um identificador de tarefa durável para uma chamada longa de ferramenta e, em seguida, consulte o status, forneça informações com `tasks/update`, cancele e retome após uma reinicialização. Tasks permanece sem uso se não houver adesão explícita. |
| [5.21 Política de gateway: autorize a solicitação que o gateway realmente encaminha](./mcp-gateway-policy/README.md) | Gateways | Verifique o roteamento e os `Mcp-Param-*` cabeçalhos em relação ao corpo, autorize com base no token, eleve os escopos, propague o contexto de rastreamento W3C e tente novamente gravações perdidas com segurança. Python e TypeScript, com uma política APIM opcional. |
| [5.22 Autenticação empresarial: quem emitiu este token e para quem?](./mcp-enterprise-auth/README.md) | Autorização empresarial (eletiva) | Compare a delegação de usuário, as credenciais de cliente e a troca Enterprise-Managed Authorization ID-JAG por emissor e público-alvo, usando apenas emissores locais. Python e TypeScript. |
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

O cliente exibe o protocolo selecionado, as ferramentas, um recurso e um resultado de observação limitado. O comando de teste apresenta um resumo de aprovações e
falhas. Se uma/política do PowerShell impedir a ativação, use
no lugar de `.\.venv\Scripts\python.exe`
em cada comando. Se não for possível instalar uma dependência, `python` verifique sua versão do Python e o erro do pacote antes de executar novamente.
No Windows com Python 3.13.14, o cliente stdio e o notebook offline atingiram o tempo limite

durante a descoberta sem
; defini-la como mostrado permitiu que `PYTHONUNBUFFERED=1`ambos fossem executados. A causa subjacente é desconhecida, e a solução alternativa pode se comportar
de maneira diferente com o Python 3.13.17. Se a descoberta ainda atingir o tempo limite, use o
exercício de fila em processo e relate a falha em vez de considerá-lo uma
execução bem-sucedida.
O

índice de exemplos [associa cada lição ao código-fonte executável.](./samples/README.md) Os testes usam clientes MCP oficiais reais com limites de provedores de nuvem simulados.
O/notebook offline
não requer credenciais de nuvem. Para integração com agentes, use a ponte Python [e o exercício offline de protocolo.](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
NÃO VERIFICADO
O Azure em tempo real, o

**Foundry, os provedores de identidade externos, o SerpAPI:** e a implantação do broker não foram testados aqui porque os recursos e as credenciais necessários não estavam disponíveis. As características de carga não foram medidas;/avalie-as em relação à sua implantação.
Os dados locais sintéticos são identificados explicitamente e
nunca servem como alternativa para produção. Os exemplos locais de HTTP com operações aritméticas não são implantações protegidas;
use o exemplo de OAuth para um transporte protegido e consulte os requisitos atuais de
autorização
.
Referências adicionais
[Para obter as informações mais atualizadas sobre tópicos avançados do MCP, consulte:](./mcp-security/README.md) Documentação do MCP

## Especificação do MCP

Repositório do GitHub

- [Open Worldwide Application Security Project](https://modelcontextprotocol.io/)
- [OWASP (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [riscos](https://github.com/modelcontextprotocol)
- [Riscos de segurança e medidas de mitigação (Workshop de segurança Sherpa) Treinamento prático de segurança][owasp] -
  Principais conclusões
- [As implementações multimodais do MCP ampliam os recursos de IA para além do processamento de texto](https://azure-samples.github.io/sherpa/) -
  Escale implantações empresariais com escalabilidade horizontal e vertical medida

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Medidas abrangentes de segurança protegem os dados e garantem o controle de acesso adequado

- Integre o Azure OpenAI e o Microsoft Foundry por meio de limites explícitos
- Otimize a arquitetura e gerencie os recursos de forma deliberada
- Exercício
- Projete uma implementação MCP de nível empresarial para um caso de uso específico:
- Identifique os requisitos multimodais do seu caso de uso

## Descreva os controles de segurança necessários para proteger dados confidenciais

Projete uma arquitetura escalável capaz de lidar com cargas variáveis

1. Planeje os pontos de integração com sistemas de IA empresariais
2. Documente possíveis gargalos de desempenho e estratégias de mitigação
3. Recursos adicionais
4. Documentação do Azure OpenAI
5. Documentação do Microsoft Foundry

## Próximos passos

- [Na Etapa 3, comece por](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [OAuth](https://learn.microsoft.com/azure/foundry/)

---

## . Na Etapa 5,

comece pela [integração](./mcp-oauth2-demo/README.md)ou use a tabela de lições
para escolher um tópico avançado. Depois de concluir os tópicos escolhidos, continue com [contribuições da comunidade](./mcp-integration/README.md) e
.
[contribuições da comunidade](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->