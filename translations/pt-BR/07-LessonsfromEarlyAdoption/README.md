# Lições da adoção inicial

[![Vídeo que apresenta lições dos primeiros usuários do MCP](../../../translated_images/pt-BR/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Use a fonte versionada abaixo quando o vídeo mostrar sintaxe antiga do SDK.

O MCP padroniza o acesso a ferramentas, recursos e prompts. Ele não escolhe um
modelo, não impõe conformidade com o setor nem torna segura, por si só, a ação de uma ferramenta.
Este módulo distingue **cenários ilustrativos de aprendizagem** de **projetos externos documentados
e**, depois transforma os cenários em um aplicativo local executável.

Esta lição tem como alvo a [especificação do MCP de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermediário, com orientações acessíveis para iniciantes. **Duração:** 20–40 minutos
para a lição principal e o exercício local, sem incluir configuração e downloads. Os
projetos opcionais levam mais tempo.

## Antes de começar

Continue a partir do [Módulo 06: Comunidade e contribuições](../06-CommunityContributions/README.md).
Revise os conceitos e saiba como host, cliente, servidor, ferramenta, recurso e
prompt se encaixam.
Se esses conceitos não forem familiares, reveja os [Conceitos básicos](../01-CoreConcepts/README.md).
O exercício local precisa de Python e de um terminal; as
[instruções de configuração](samples/python/README.md) indicam as versões. Não é necessário ter uma conta na nuvem
nem dados reais de clientes.

Nesta lição, um **fixture** é um conjunto fixo de dados de teste; **roteamento de modelos** significa
escolher qual provedor de modelos atende a uma solicitação; e **autorização** significa
verificar se uma identidade tem permissão para realizar uma ação.
Um **SDK** é um kit de desenvolvimento de software; um **esquema** descreve a estrutura dos
dados; e um **transporte** leva mensagens entre um cliente e um servidor.
**JSON-RPC** é o formato de mensagem que o MCP usa para solicitações, respostas e
notificações; **metadados** são informações adicionais anexadas a uma mensagem.
Um **cache** armazena resultados temporariamente para reutilização; um **tenant** é uma
organização ou outro cliente isolado.

Siga este percurso: execute o cliente local, leia os três cenários, verifique sua
compreensão e, em seguida, escolha se quer explorar o
[guia de servidores da Microsoft](microsoft-mcp-servers.md). O guia é um desvio opcional
antes de continuar para o [Módulo 10: Criar fluxos de trabalho com MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Objetivos de aprendizagem

Ao final deste módulo, você será capaz de:

- Analisar requisitos de integração para suporte ao cliente, saúde e finanças.
- Criar e exercitar um aplicativo MCP com ferramentas, recursos e prompts.
- Separar os recursos do protocolo das políticas de host, provedor e autorização.
- Avaliar uma implementação externa usando fontes e evidências executáveis.
- Projetar experimentos para roteamento, gerenciamento de prompts e geração revisada.

## Execute o aplicativo de aprendizagem

Comece pelo [exemplo em Python](samples/python/README.md). Ele usa o
`mcp==2.3.0` SDK e apenas dados sintéticos. Não é necessário ter conta, chave de API, baixar modelos,
nem usar prontuários de pacientes, bancos de dados ou recursos pagos.

O [servidor](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) expõe três ferramentas somente de leitura, um recurso
e um prompt. O [cliente](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) inicia esse servidor por meio da
entrada e saída padrão (stdio), descobre seus recursos e chama cada
funcionalidade. Siga o README do exemplo para executá-lo uma vez e mantenha a saída JSON
aberta enquanto lê os cenários abaixo. Se a descoberta exceder o tempo limite, consulte a
seção de solução de problemas do exemplo e use os valores esperados listados para acompanhar
os conceitos enquanto investiga o erro.

Uma linguagem executável mantém comparáveis as lições sobre os domínios. Para outras linguagens,
estude as implementações funcionais nos exemplos versionados em
[C# exemplo](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
e [exemplo em Java](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Esses são artefatos separados do Módulo 04, não implementações em C#/e Java dos
cenários deste Módulo 07.

### O que mudou no protocolo

O [registro de alterações de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
descreve as mudanças relevantes para estes exemplos. O SDK lida com as mensagens do protocolo
para que o código do aplicativo possa se concentrar nas ferramentas e nos dados.

- As solicitações modernas são autossuficientes; não exigem um
  `initialize`/`notifications/initialized` handshake nem uma sessão no nível do protocolo.
- `server/discover` anuncia as versões e os recursos compatíveis.
- Cada solicitação inclui a versão do protocolo e os recursos do cliente em `_meta`.
  Os resultados incluem `resultType` para identificar seu tipo. Para resultados que podem ser armazenados em cache,
  `ttlMs` fornece o prazo de validade em milissegundos e `cacheScope` indica
  se uma resposta é destinada ao público ou é privada.
- Recursos ausentes usam JSON-RPC `-32602`; revisões incompatíveis usam `-32022`.
- As solicitações HTTP Streamable exigem `Mcp-Method` e, quando aplicável, `Mcp-Name`.
  Este exemplo usa stdio e **não testa cabeçalhos HTTP nem autorização remota**.
- Aplicativos novos não devem adotar Roots, Sampling ou Logging obsoletos.
  Mantenha as chamadas a provedores de modelos no aplicativo e os diagnósticos de stdio no stderr.

O SDK lida com os envelopes. O Python `Client(mode="2026-07-28")` por si só não é
evidência de descoberta: esse modo inicializa um resultado de descoberta local. O exemplo
envia explicitamente uma solicitação de descoberta ao subprocesso e adota a resposta validada.
O SDK também pode oferecer suporte a clientes mais antigos; este não é um exemplo de rejeição de legado.

## Três cenários ilustrativos

Estes são **cenários de treinamento fictícios**, e não relatos sobre clientes identificados ou anônimos
. Não há comprovação de redução de custos, melhora clínica,
melhora na velocidade de implantação ou certificação de conformidade associada a eles.

### Cenário 1: Suporte ao cliente corporativo

**Problema:** Diferentes equipes de suporte querem respostas consistentes enquanto experimentam
provedores de modelos diferentes. O conhecimento compartilhado não deve depender dos dados de
treinamento de um modelo nem dar ao modelo permissão para atualizar contas de clientes.

**Projeto do aplicativo:** Disponibilize artigos de suporte aprovados por meio de uma ferramenta somente de leitura,
torne visíveis suas revisões e exponha um prompt de revisão reutilizável. O host
escolhe o modelo e apresenta a resposta proposta a um revisor. Uma ferramenta separada
para redigir chamados, se for adicionada posteriormente, precisa de política própria de autorização e confirmação;
um prompt que pede aprovação não é um mecanismo de aplicação de regras.

**Experimente:** Na saída do cliente, localize `support`. O cliente chama
`lookup_support_article` com `topic="billing"`.
O resultado contém o artigo `KB-DEMO-001`, sua revisão, orientações fixas e
`requires_human_review=true`. O `account_access` tópico alerta para não solicitar
senhas nem tokens de acesso. Tópicos desconhecidos geram erros explícitos da ferramenta.

O `review_support_response` prompt inclui o artigo e a revisão selecionados.
Recuperar um prompt não executa um modelo nem envia uma resposta ao cliente. O
`training://scenarios` recurso descreve o conjunto de dados fixo e os limites dos dados.

**Lição:** O MCP padroniza a interface para o contexto aprovado. O roteamento de modelos,
o armazenamento de credenciais, o isolamento do cache, a aplicação da revisão e as
permissões do sistema de chamados continuam sendo responsabilidades do aplicativo. As anotações das ferramentas são dicas,
não controles de acesso.

**Exercício de projeto:** Proponha uma chave de cache que inclua tenant, revisão do artigo,
contexto de autorização e configuração do modelo. Explique como a revogação de acesso
invalida respostas armazenadas em cache. Não armazene texto de clientes em cache só porque duas
solicitações parecem semelhantes.

**Meça antes de afirmar que houve melhora:** Use as mesmas perguntas sintéticas e a
mesma rubrica de revisão para cada provedor. Registre separadamente a correção das respostas, a atribuição das fontes,
a latência, os tokens e os custos reais. O exemplo não faz chamadas a modelos,
portanto não fornece evidências sobre custos de modelos nem qualidade das respostas.

### Cenário 2: Referências de saúde e revisão humana

**Problema:** Uma equipe clínica quer ensaiar a revisão de resumos gerados por IA
sem expor dados de pacientes nem confundir a recuperação de referências com diagnóstico.

**Projeto do aplicativo:** Comece com um caso fictício fixo e procedência explícita.
Uma implantação real exigiria verificação de identidade, autorização no nível do prontuário,
acesso mínimo necessário, regras de retenção e eventos de auditoria devidamente
protegidos. Uma organização de saúde deve avaliar de forma independente os requisitos legais,
clínicos e contratuais aplicáveis; uma configuração do SDK não pode certificar
a conformidade com a HIPAA.

**Experimente:** Localize `healthcare` na saída do cliente. O cliente chama
`get_training_case` com `case_id="DEMO-001"` e retorna um
fluxo de trabalho fictício e três etapas de revisão: confirmar os dados de teste, comparar com
uma fonte aprovada e solicitar revisão clínica qualificada para a interpretação.
Ele não aceita sintomas, histórico, identificador de paciente nem consultas arbitrárias.
Outros IDs de casos e argumentos obrigatórios ausentes falham.

**Lição:** Defina os limites dos dados antes de adicionar um conector de prontuário eletrônico
(EHR) . Este exemplo recupera uma referência de treinamento; não
diagnostica, recomenda tratamentos, integra-se a um EHR nem demonstra eficácia clínica.
Exercício de projeto

**Desenhe o limite de autorização entre o host, o:** servidor MCP e o repositório de EHR. Decida onde verificar o acesso do profissional que solicita
em
todas as solicitações **. Descreva eventos de auditoria úteis sem incluir**. texto de pacientes nos logs de diagnóstico.
Meça antes de afirmar que houve melhora

**Com dados de teste sintéticos aprovados por médicos,:** avalie a fidelidade às fontes e as informações omitidas. O exemplo não
estabelece segurança clínica, eficácia no mundo real ou conformidade legal: não foi realizado nenhum
estudo clínico, implantação real nem avaliação de conformidade.
Cenário 3: Cálculo de risco financeiro

### Problema

**Vários departamentos precisam de um cálculo reproduzível, com entradas explícitas:** e uma fórmula rastreável, em vez de números gerados por modelos sem revisão.
Projeto do aplicativo

**Mantenha os cálculos determinísticos no código do aplicativo.:** Exponha entradas limitadas e saídas estruturadas por meio do MCP. Versione a fórmula
independentemente do protocolo e preserve procedência suficiente para revisão.
Experimente

**Localize:** na saída do cliente. O cliente chama `finance` com estes argumentos de string:
`estimate_demo_expected_loss` A fórmula de demonstração é exposição multiplicada pela probabilidade de inadimplência,

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

multiplicada por um menos a taxa de recuperação. A perda esperada é de
USD. `"12.00"` A saída inclui as strings de entrada,
, e uma limitação que informa que isto não é um modelo de risco calibrado `formula_version="demo-el-v1"`,
`synthetic=true`nem aconselhamento financeiro.
Os valores são strings decimais de zero a

, com no máximo duas `999999999.99`casas decimais. As probabilidades e taxas de recuperação variam de zero a um, com
no máximo quatro casas decimais. Notação científica, valores não finitos e
valores fora do intervalo são rejeitados.
A aritmética `Decimal` evita desvios de ponto flutuante binário; o valor final usa arredondamento half-up até os centavos.
Lição

**Uma fórmula reproduzível não comprova a calibração do modelo,:** a imparcialidade, a aprovação regulatória nem a adequação para empréstimos ou investimentos.
Esses aspectos exigem evidências e governança independentes.
Exercício de projeto

**Adicione uma segunda versão da fórmula usando dados de teste sintéticos.:** Exija a seleção explícita da versão e casos de regressão nos limites de arredondamento.
Explique como um auditor distinguiria uma fórmula alterada de entradas alteradas.
Meça antes de afirmar que houve melhora

**Verifique resultados conhecidos, casos de limite:** e comportamento de rejeição. Os testes verificam a aritmética e o comportamento do transporte,
não a precisão da previsão de risco, a detecção de fraude nem a conformidade regulatória.
Aprenda com projetos externos documentados

## Leia o

guia de servidores MCP da Microsoft [para consultar fontes,](microsoft-mcp-servers.md) limites de configuração e status de compatibilidade por servidor. Um repositório público
ou uma página da Web acessível não comprova
compatibilidade no nível do protocolo. `2026-07-28` Automação de navegador com Playwright MCP

### O

código-fonte do Playwright MCP [descreve ferramentas de navegador que usam instantâneos estruturados de acessibilidade.](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
Um instantâneo de acessibilidade representa os elementos acessíveis da página e
suas relações como dados estruturados.
Use a implementação do fornecedor em vez de recriá-la com uma
API
inventada. `createServer` Para um experimento de aprendizagem, use um perfil de navegador isolado e uma página local descartável.

Peça primeiro navegação e inspeção; em seguida, compare qualquer teste gerado
com asserções explícitas. Trate o conteúdo da página como entrada não confiável.
O acesso ao navegador pode expor credenciais e realizar gravações; o MCP, por si só, não
coloca um navegador em sandbox nem torna cada interação auditável.
Antes de confiar no Playwright MCP, confira as revisões de protocolo compatíveis e

o comportamento do navegador para a versão que você usa; avalie separadamente
os efeitos sobre a produtividade.
Azure MCP e hospedagem são assuntos distintos

### O

README do Azure MCP [descreve ferramentas para serviços do Azure e opções separadas de hospedagem remota.](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
Azure MCP Server não é sinônimo de hospedagem gerenciada para aplicativos MCP
arbitrários. Use modelos de implantação documentados se optar por implantar;
não há um recurso
personalizado executável nesta lição. `mcp.microsoft.com/v1` Para um experimento, identifique uma operação somente de leitura e a função de privilégio mínimo

necessária antes de conectar uma conta. Não habilite operações de gravação
só para explorar o catálogo.
Verifique o acesso aos serviços do Azure, a implantação, a configuração de identidade, os limites de

permissões na nuvem e as revisões do protocolo para seu próprio ambiente.
NLWeb e Foundry

### O

README do NLWeb [descreve interfaces de sites conversacionais que usam conteúdo estruturado da Web e](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
um recurso voltado ao MCP.
Ele apresenta implementações de prova de conceito, `ask` não uma garantia geral para todas as implantações.
O

antigo repositório experimental do Foundry [agora direciona os usuários a uma versão prévia do Foundry MCP Server remoto. Não siga as](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
antigas instruções experimentais de inicialização como se fossem do serviço atual.
Verifique o suporte ao protocolo e a prontidão para produção de uma implantação específica;

não presuma que nenhum dos projetos tenha resultados de clientes mensurados.
Projetos práticos

## Estas são tarefas de extensão, não exemplos adicionais concluídos ou testados.

Comece localmente, usando dados de teste sintéticos e provedores simulados.
Projeto 1: Criar roteamento entre vários provedores

### Projeto 1: Criar roteamento entre vários provedores

**Objetivo:** Manter uma única interface MCP enquanto compara três adaptadores de modelo.

Implemente uma política de roteamento no host com IDs explícitos de provedor e modelo.
Comece com três stubs locais determinísticos e, em seguida, teste provedores indisponíveis,
tempos limite e formatos de resposta diferentes. Mantenha as credenciais dos provedores fora dos
prompts e do controle de versão. Adicione um cache com suporte a vários locatários somente depois de especificar suas
regras de invalidação. Relate decisões de roteamento, latência e erros sem
registrar corpos de solicitações confidenciais.

**Evidências de aceitação:** Execute o mesmo conjunto de fixtures em todos os adaptadores; mostre
qual provedor processou cada solicitação, teste a propagação de tempos limite e demonstre
que uma entrada de cache não pode ser compartilhada entre locatários nem ultrapassar limites de autorização. Um painel
só é útil se refletir essas medições, em vez de economias inventadas.

### Projeto 2: Gerenciar versões aprovadas de prompts

**Objetivo:** Versionar, revisar e recuperar prompts por meio de uma API consistente.

Amplie o cenário de suporte com um repositório de prompts versionado. Separe as versões de rascunho das
aprovadas, aplique a aprovação no código da aplicação e autorize leituras
e alterações de forma independente. Inclua a versão do prompt nos registros de avaliação.
No MCP moderno, não faça o catálogo de ferramentas depender de solicitações anteriores de uma conexão;
aplique o controle de acesso a dados protegidos no momento da execução.

**Evidências de aceitação:** Mostre que uma alteração não autorizada falha, que uma versão não aprovada
não pode ser disponibilizada como aprovada e que uma avaliação pode ser reproduzida
com base em uma versão especificada. Use somente um repositório de teste local.

### Projeto 3: Gerar conteúdo com revisão

**Objetivo:** Crie um fluxo de geração com revisão, feedback e proveniência.

Use a ferramenta e o prompt de suporte para preparar o contexto para um stub de modelo local.
Mantenha o conteúdo recuperado separado das instruções confiáveis. Armazene a revisão da
fonte, a configuração do modelo e a decisão do revisor junto a cada rascunho.
Faça da publicação uma operação separada e explicitamente autorizada; não adicione gravações reais em
e-mails, chamados ou redes sociais neste exercício.

**Evidências de aceitação:** Demonstre a geração de rascunhos e os fluxos de revisão
rejeitada e aprovada, além de uma entrada com instruções enganosas incorporadas.
Meça a concordância factual com os artigos fixos, não apenas a fluência do resultado.

## Direções futuras e pesquisa

Trate estas questões como tópicos de investigação, não como garantias implementadas pelo protocolo:

- Como a autorização e a atualidade do cache devem interagir entre organizações?
- Quais fluxos de trabalho multimodais se beneficiam de recursos MCP em vez de entradas de ferramentas?
- Como um host pode comparar alterações de esquema, permissões e versões antes de habilitar
  um servidor atualizado?
- Que evidências um registro deve exigir além da descrição do publicador?
- Como uma implantação na borda deve equilibrar os limites de recursos com a latência de resposta?

Compare as propostas com a
[especificação atual](https://modelcontextprotocol.io/specification/2026-07-28/)
e as [extensões](https://modelcontextprotocol.io/extensions/overview).
Não descreva uma extensão de conformidade proposta ou um processo de certificação como um
recurso que já existe.

## Verifique sua compreensão

1. Na saída do cliente, qual campo indica que o caso de saúde é
   sintético? Por que esse resultado não comprova a eficácia clínica?
2. Verifique se `finance.expected_loss_usd` é `"12.00"`. Calcule
   1,000 × 0.02 × (1 − 0.40) e compare com o resultado.
3. Se um prompt solicitar aprovação humana, o que mais a aplicação deve fazer
   antes de publicar uma resposta?

**Verifique:** O objeto de saúde tem o campo `synthetic` com o valor `true`; uma
fixture fictícia não é um estudo clínico. O cálculo é de 12 USD. A aplicação
deve aplicar a revisão e a autorização por conta própria: apenas o texto do prompt não
impede uma gravação.

## Exercícios adicionais

1. Substitua a política da aplicação de um cenário, mantendo sua interface MCP.
   Identifique quais testes devem mudar e quais devem permanecer iguais.
2. Escreva uma especificação técnica para um projeto prático, incluindo limites
   de dados, comportamento em caso de falha e critérios de aceitação executáveis.
3. Escolha um servidor externo no guia complementar. Registre sua versão exata,
   a versão do host, o transporte, a resposta à descoberta e o resultado de uma ferramenta somente de leitura.
   Registre qualquer etapa que não consiga executar e explique o motivo.
4. Proponha um experimento em outro setor. Separe os objetivos ilustrativos dos
   resultados medidos e indique o que refutaria sua hipótese.

## Recursos adicionais

- [SDK oficial do Python v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [Ciclo de vida de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Autorização de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Diretório de projetos MCP da Microsoft](https://github.com/microsoft/mcp)

## Resumo e próximos passos

O exemplo usa MCP para expor referências sintéticas e operações aritméticas
determinísticas. A aplicação continua responsável pelas permissões, pela revisão e por quaisquer chamadas de
modelo. Descrições de origem de servidores externos não comprovam compatibilidade
nem segurança.

Opcionalmente, explore o [guia de servidores da Microsoft](microsoft-mcp-servers.md), ou
continue a jornada guiada até o [Módulo 10: Criar fluxos de trabalho MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->