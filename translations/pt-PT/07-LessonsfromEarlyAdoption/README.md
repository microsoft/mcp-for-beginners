# Lições da adoção inicial

[![Vídeo de apresentação das lições dos primeiros utilizadores do MCP](../../../translated_images/pt-PT/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Utilize a fonte com versão indicada abaixo quando o vídeo apresentar sintaxe antiga do SDK.

O MCP normaliza o acesso a ferramentas, recursos e prompts. Não seleciona um
modelo, não impõe conformidade com o setor nem torna, por si só, seguras as ações de uma ferramenta.
Este módulo distingue **cenários de aprendizagem ilustrativos** de **projetos externos
documentados**, e, em seguida, transforma os cenários numa aplicação local executável.

Esta lição tem como alvo [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nível:** Intermédio, com orientação acessível a principiantes. **Duração:** 20–40 minutos
para a lição principal e o exercício local, excluindo a configuração e as transferências. Os
projetos opcionais demoram mais tempo.

## Antes de começar

Continue a partir do [Módulo 06: Comunidade e contribuições](../06-CommunityContributions/README.md).
Reveja os conceitos e compreenda como se articulam um anfitrião, um cliente, um servidor, uma ferramenta, um recurso e um
prompt.
Se não estiver familiarizado com estes conceitos, reveja [Conceitos fundamentais](../01-CoreConcepts/README.md).
O exercício local requer Python e um terminal; as respetivas
[instruções de configuração](samples/python/README.md) indicam as versões. Não é necessária qualquer conta na nuvem
nem dados reais de clientes.

Nesta lição, um **fixture** é um conjunto fixo de dados de teste, **encaminhamento de modelos** significa
escolher qual o fornecedor de modelos que trata um pedido, e **autorização** significa
verificar se uma identidade tem permissão para executar uma ação.
Um **SDK** é um kit de desenvolvimento de software, um **esquema** descreve a estrutura dos
dados, e um **transporte** transporta mensagens entre um cliente e um servidor.
**JSON-RPC** é o formato de mensagem que o MCP utiliza para pedidos, respostas e
notificações; **metadados** são informações adicionais associadas a uma mensagem.
Uma **cache** armazena temporariamente resultados para reutilização; um **inquilino** é uma
organização ou outro cliente isolado.

Siga este percurso: execute o cliente local, leia os três cenários, verifique a sua
compreensão e, em seguida, decida se quer explorar o
[guia do servidor Microsoft](microsoft-mcp-servers.md). O guia é um ramo opcional
antes de prosseguir para o [Módulo 10: Criar fluxos de trabalho MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Objetivos de aprendizagem

No final deste módulo, será capaz de:

- Analisar requisitos de integração de apoio ao cliente, cuidados de saúde e finanças.
- Criar e testar uma aplicação MCP com ferramentas, recursos e prompts.
- Distinguir as capacidades do protocolo das políticas do anfitrião, do fornecedor e de autorização.
- Avaliar uma implementação externa com base em fontes e provas executáveis.
- Conceber experiências para encaminhamento, gestão de prompts e geração sujeita a revisão.

## Executar a aplicação de aprendizagem

Comece pelo [exemplo Python](samples/python/README.md). Utiliza o SDK oficial e
`mcp==2.3.0` apenas dados sintéticos. Não é necessária qualquer conta, chave de API, transferência de modelo,
registo de paciente, base de dados ou recurso pago.

O [servidor](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) expõe três ferramentas só de leitura, um recurso,
e um prompt. O [cliente](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) inicia esse servidor através da
entrada e saída padrão (stdio), descobre as respetivas capacidades e chama cada
funcionalidade. Siga o README do exemplo para o executar uma vez e, em seguida, mantenha a saída JSON aberta
enquanto lê os cenários abaixo. Se a descoberta exceder o tempo limite, consulte a
secção de resolução de problemas do exemplo e utilize os valores esperados indicados para acompanhar
os conceitos enquanto investiga o erro.

Uma única linguagem executável mantém comparáveis as lições de domínio. Para outras linguagens,
estude as implementações funcionais no
[exemplo em C# exemplo](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
e no [exemplo em Java](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Estes são artefactos distintos do Módulo 04, não implementações em C#/ou Java
destes cenários do Módulo 07.

### O que mudou no protocolo

O [registo de alterações de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
descreve as alterações relevantes para estes exemplos. O SDK trata as mensagens do protocolo
para que o código da aplicação se possa concentrar nas ferramentas e nos dados.

- Os pedidos modernos são autónomos; não requerem um
  `initialize`/`notifications/initialized` handshake nem uma sessão ao nível do protocolo.
- `server/discover` anuncia as versões e capacidades suportadas.
- Cada pedido inclui a versão do protocolo e as capacidades do cliente em `_meta`.
  Os resultados incluem `resultType` para identificar o respetivo tipo. Para resultados que podem ser armazenados em cache,
  `ttlMs` indica o prazo de validade em milissegundos e `cacheScope` indica
  se uma resposta se destina a ser pública ou privada.
- Recursos inexistentes utilizam JSON-RPC `-32602`; revisões não suportadas utilizam `-32022`.
- Os pedidos Streamable HTTP requerem `Mcp-Method` e, quando aplicável, `Mcp-Name`.
  Este exemplo utiliza stdio e **não testa cabeçalhos HTTP nem autorização remota**.
- As novas aplicações não devem adotar Roots, Sampling ou Logging obsoletos.
  Mantenha as chamadas a fornecedores de modelos na aplicação e os diagnósticos de stdio em stderr.

O SDK trata dos envelopes. Python `Client(mode="2026-07-28")` por si só não constitui
prova de descoberta: esse modo inicializa um resultado de descoberta local. O exemplo
envia explicitamente a descoberta ao subprocesso e adota a resposta validada.
O SDK também pode suportar clientes mais antigos; este não é um exemplo de rejeição de versões antigas.

## Três cenários ilustrativos

Estes são **cenários de formação inventados**, e não relatos de clientes identificados ou anónimos.
Não há por detrás deles qualquer redução de custos medida, melhoria clínica,
melhoria da velocidade de implementação ou certificação de conformidade.

### Cenário 1: Apoio ao cliente empresarial

**Problema:** Diferentes equipas de apoio querem respostas consistentes enquanto experimentam
diferentes fornecedores de modelos. O conhecimento partilhado não deve depender dos dados de
treino de um modelo nem dar-lhe permissão para atualizar contas de clientes.

**Conceção da aplicação:** Disponibilize artigos de apoio aprovados através de uma ferramenta só de leitura,
torne visíveis as respetivas revisões e disponibilize um prompt de revisão reutilizável. O anfitrião
escolhe o modelo e apresenta a resposta proposta a um revisor. Uma ferramenta separada
para escrever tickets, se vier a ser adicionada, precisa da sua própria política de autorização e confirmação;
um prompt que peça aprovação não é um mecanismo de imposição.

**Experimente:** Na saída do cliente, encontre `support`. O cliente chama
`lookup_support_article` com `topic="billing"`.
O resultado contém o artigo `KB-DEMO-001`, a respetiva revisão, orientações fixas e
`requires_human_review=true`. O `account_access` tópico alerta para não pedir
palavras-passe ou tokens de acesso. Tópicos desconhecidos geram erros explícitos da ferramenta.

O `review_support_response` prompt inclui o artigo e a revisão selecionados.
Obter um prompt não executa um modelo nem envia uma resposta ao cliente. O
`training://scenarios` recurso descreve o conjunto de dados fixo e os limites dos dados.

**Lição:** O MCP normaliza a interface para o contexto aprovado. O encaminhamento de modelos,
o armazenamento de credenciais, o isolamento da cache, a imposição da revisão e as
permissões do sistema de tickets continuam a ser responsabilidades da aplicação. As anotações das ferramentas são indicações,
não controlos de acesso.

**Exercício de conceção:** Proponha uma chave de cache que inclua o inquilino, a revisão do artigo,
o contexto de autorização e a configuração do modelo. Explique como a revogação do acesso
invalida as respostas em cache. Não armazene em cache texto de clientes apenas porque dois
pedidos parecem semelhantes.

**Meça antes de afirmar que houve melhorias:** Utilize as mesmas perguntas sintéticas e a
grelha de avaliação para cada fornecedor. Registe separadamente a correção das respostas, a atribuição de fontes,
a latência, os tokens e os dados de preços efetivos. O exemplo não faz chamadas a modelos,
pelo que não fornece provas sobre custos de modelos nem qualidade das respostas.

### Cenário 2: Referências de saúde e revisão humana

**Problema:** Uma equipa clínica pretende ensaiar a revisão de resumos gerados por IA
sem expor dados de pacientes nem confundir a consulta de referências com o diagnóstico.

**Conceção da aplicação:** Comece com um caso fictício fixo e proveniência explícita.
Uma implementação real exigiria verificação de identidade, autorização ao nível do registo,
acesso estritamente necessário, regras de retenção e eventos de auditoria devidamente
protegidos. Uma organização de saúde tem de avaliar independentemente os requisitos legais,
clínicos e contratuais aplicáveis; uma definição do SDK não pode certificar a
conformidade com a HIPAA.

**Experimente:** Encontre `healthcare` na saída do cliente. O cliente chama
`get_training_case` com `case_id="DEMO-001"` e devolve um
fluxo de trabalho fictício e três passos de revisão: confirmar o fixture, comparar com
uma fonte aprovada e solicitar a revisão de um profissional clínico qualificado para a interpretação.
Não aceita sintomas, historial, identificador de paciente nem consultas arbitrárias.
Outros IDs de casos e argumentos obrigatórios em falta são rejeitados.

**Lição:** Defina o limite dos dados antes de adicionar um conector a um registo de saúde eletrónico
(RSE) . Este exemplo obtém uma referência de formação; não
diagnostica, recomenda tratamentos, integra com um RSE nem demonstra
eficácia clínica.

**Exercício de conceção:** Desenhe o limite de autorização entre o anfitrião, o
servidor MCP e o repositório RSE. Decida onde verificar o
acesso do profissional requerente em **cada pedido**. Descreva eventos de auditoria úteis sem incluir
texto de pacientes nos registos de diagnóstico.

**Meça antes de afirmar que houve melhorias:** Com fixtures sintéticos aprovados por médicos,
avalie a fidelidade às fontes e a informação omitida. O exemplo não
demonstra segurança clínica, eficácia no mundo real nem conformidade legal: não foi realizado
qualquer estudo clínico, implementação real ou avaliação de conformidade.

### Cenário 3: Cálculo de risco financeiro

**Problema:** Vários departamentos precisam de um cálculo reproduzível com entradas explícitas
e uma fórmula rastreável, em vez de números gerados por modelos sem revisão.

**Conceção da aplicação:** Mantenha os cálculos determinísticos no código da aplicação.
Disponibilize entradas delimitadas e resultados estruturados através do MCP. Faça o versionamento da fórmula
independentemente do protocolo e preserve proveniência suficiente para revisão.

**Experimente:** Encontre `finance` na saída do cliente. O cliente chama
`estimate_demo_expected_loss` com estes argumentos de cadeia de caracteres:

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

A fórmula de demonstração é a exposição multiplicada pela probabilidade de incumprimento,
multiplicada por um menos a taxa de recuperação. A perda esperada é de `"12.00"` USD.
O resultado inclui as cadeias de entrada, `formula_version="demo-el-v1"`,
`synthetic=true`, e uma limitação que indica que não se trata de um modelo de risco calibrado
nem de aconselhamento financeiro.

Os montantes são cadeias decimais de zero a `999999999.99`, com, no máximo, duas
casas decimais. As probabilidades e taxas de recuperação variam entre zero e um, com
no máximo, quatro casas decimais. A notação científica, os valores não finitos e as
entradas fora do intervalo são rejeitados. `Decimal` A aritmética
evita desvios de vírgula flutuante binária; o montante final utiliza arredondamento comercial às décimas.

**Lição:** Uma fórmula reproduzível não demonstra a calibração do modelo,
a equidade, a aprovação regulamentar nem a adequação para crédito ou investimento.
Estes aspetos exigem provas e governação independentes.

**Exercício de conceção:** Acrescente uma segunda versão da fórmula utilizando fixtures sintéticos.
Exija seleção explícita da versão e casos de regressão nos limites de arredondamento.
Explique como um auditor distinguiria uma alteração da fórmula de uma alteração das entradas.

**Meça antes de afirmar que houve melhorias:** Verifique resultados conhecidos, casos-limite
e o comportamento de rejeição. Os testes verificam a aritmética e o comportamento do transporte,
não a precisão da previsão de risco, a deteção de fraude nem a conformidade regulamentar.

## Aprender com projetos externos documentados

Leia o [guia de servidores MCP da Microsoft](microsoft-mcp-servers.md) para consultar fontes,
limites de configuração e um estado de compatibilidade por servidor. Um repositório
público ou uma página Web acessível não demonstra `2026-07-28` compatibilidade ao nível do protocolo.

### Automatização de browser com Playwright MCP

A [fonte do Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
descreve ferramentas de browser que utilizam instantâneos de acessibilidade estruturados.
Um instantâneo de acessibilidade representa os elementos acessíveis da página e
as respetivas relações como dados estruturados.
Utilize a implementação do publicador em vez de a reconstruir com uma
API `createServer` inventada.

Para uma experiência de aprendizagem, utilize um perfil de browser isolado e uma página local descartável.
Peça primeiro a navegação e a inspeção e, em seguida, compare qualquer teste gerado
com asserções explícitas. Trate o conteúdo da página como entrada não fidedigna.
O acesso ao browser pode expor credenciais e executar operações de escrita; o próprio MCP não
isola o browser numa sandbox nem torna todas as interações auditáveis.

Antes de confiar no Playwright MCP, verifique as revisões de protocolo suportadas e
o comportamento do browser para a versão utilizada; meça separadamente
os efeitos na produtividade.

### Azure MCP e alojamento são questões distintas

O [README do Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
descreve ferramentas para serviços do Azure e opções distintas de alojamento remoto.
Azure MCP Server não é sinónimo de alojamento gerido para aplicações MCP arbitrárias.
Utilize modelos de implementação documentados se optar por implementar; não existe
nenhum recurso `mcp.microsoft.com/v1` personalizado executável nesta lição.

Para uma experiência, identifique uma operação só de leitura e a função com privilégios mínimos
de que necessita antes de ligar uma conta. Não ative operações de escrita
apenas para explorar o catálogo.

Verifique o acesso aos serviços do Azure, a implementação, a configuração de identidade, os limites
das permissões na nuvem e as revisões do protocolo no seu próprio ambiente.

### NLWeb e Foundry

O [README do NLWeb](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
descreve interfaces de sites conversacionais que utilizam conteúdo Web estruturado e uma
capacidade com interface MCP. `ask` Apresenta implementações de prova de conceito,
não uma garantia geral para todas as implementações.

O [antigo repositório experimental do Foundry](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
encaminha agora os utilizadores para uma pré-visualização remota do Foundry MCP Server. Não siga as
antigas instruções experimentais de lançamento como se fossem relativas ao serviço atual.

Verifique o suporte do protocolo e a preparação para produção de uma implementação específica;
não presuma que qualquer um dos projetos mediu resultados para clientes.

## Projetos práticos

Estas são tarefas de extensão, não exemplos adicionais concluídos ou testados.
Comece localmente com fixtures sintéticos e fornecedores simulados.

### Projeto 1: Criar encaminhamento entre vários fornecedores

**Objetivo:** Manter uma única interface MCP ao comparar três adaptadores de modelos.

Implementar uma política de encaminhamento no lado do anfitrião, com IDs explícitos de fornecedor e modelo.
Começar com três stubs locais determinísticos e, em seguida, testar fornecedores indisponíveis,
tempos limite e formatos de resposta diferentes. Manter as credenciais dos fornecedores fora dos
prompts e do controlo de versões. Adicionar uma cache por inquilino apenas depois de especificar as respetivas regras de
invalidação. Comunicar as decisões de encaminhamento, a latência e os erros sem
registar os corpos dos pedidos que contenham dados sensíveis.

**Evidências de aceitação:** Executar o mesmo conjunto de casos de teste através de cada adaptador; mostrar
qual o fornecedor que tratou cada pedido, testar a propagação dos tempos limite e demonstrar
que uma entrada da cache não pode ser partilhada entre inquilinos nem ultrapassar os limites de autorização. Um painel
só é útil se refletir estas medições, em vez de poupanças inventadas.

### Projeto 2: Gerir versões aprovadas de prompts

**Objetivo:** Criar versões, rever e obter prompts através de uma API consistente.

Ampliar o cenário de suporte com um repositório de prompts com controlo de versões. Separar as versões de rascunho das
versões aprovadas, impor a aprovação no código da aplicação e autorizar as leituras
e as alterações de forma independente. Incluir a versão do prompt nos registos de avaliação.
No MCP moderno, não fazer depender o catálogo de ferramentas dos
pedidos anteriores de uma ligação; impor o acesso aos dados protegidos no momento da execução.

**Evidências de aceitação:** Demonstrar que uma alteração não autorizada falha, que uma versão não aprovada
não pode ser disponibilizada como aprovada e que uma avaliação pode ser reproduzida
com base numa versão especificada. Utilizar apenas um repositório de teste local.

### Projeto 3: Gerar conteúdo com revisão

**Objetivo:** Criar um fluxo de trabalho de geração com revisão, feedback e proveniência.

Utilizar a ferramenta de suporte e o prompt para preparar o contexto de um stub de modelo local.
Manter o conteúdo obtido separado das instruções fidedignas. Armazenar a revisão da
fonte, a configuração do modelo e a decisão do revisor juntamente com cada rascunho.
Tornar a publicação numa operação separada e explicitamente autorizada; não adicionar operações reais de escrita
de e-mail, tickets ou redes sociais neste exercício.

**Evidências de aceitação:** Demonstrar a geração de rascunhos, os fluxos de revisão
rejeitados e aprovados, e um pedido que contenha instruções enganadoras incorporadas.
Medir a concordância factual com os artigos fixos, e não apenas a fluidez do texto gerado.

## Perspetivas futuras e investigação

Considere estas questões para investigação, não como garantias implementadas do protocolo:

- Como devem interagir a autorização e a atualização da cache entre organizações?
- Que fluxos de trabalho multimodais beneficiam de recursos MCP em vez de dados de entrada para ferramentas?
- Como pode um anfitrião comparar alterações de esquemas, permissões e versões antes de ativar
  um servidor atualizado?
- Que evidências deve um registo exigir para além da descrição do editor?
- Como deve uma implementação na periferia equilibrar os limites de recursos e a latência das respostas?

Compare as propostas com a
[especificação atual](https://modelcontextprotocol.io/specification/2026-07-28/)
e as [extensões](https://modelcontextprotocol.io/extensions/overview).
Não descreva uma extensão de conformidade proposta ou um processo de certificação como uma
funcionalidade que já existe.

## Verifique a sua compreensão

1. Na saída do cliente, que campo mostra que o caso de cuidados de saúde é
   sintético? Porque é que esse resultado não comprova a eficácia clínica?
2. Confirme que `finance.expected_loss_usd` é `"12.00"`. Calcule
   1,000 × 0.02 × (1 − 0.40) e compare o resultado com esse valor.
3. Se um prompt pedir aprovação humana, o que mais tem de fazer a aplicação
   antes de publicar uma resposta?

**Verificação:** O objeto de cuidados de saúde tem o campo `synthetic` definido como `true`; um
caso de teste fictício não é um estudo clínico. O cálculo é 12 USD. A aplicação
tem de impor ela própria a revisão e a autorização: o texto do prompt, por si só, não
impede uma operação de escrita.

## Exercícios adicionais

1. Substitua a política da aplicação de um dos cenários, mantendo a respetiva interface MCP.
   Identifique que testes devem mudar e quais devem permanecer inalterados.
2. Redija uma especificação técnica para um dos projetos práticos, incluindo os limites dos
   dados, o comportamento perante falhas e critérios de aceitação executáveis.
3. Escolha um servidor externo do guia complementar. Registe a versão exata, a
   versão do anfitrião, o transporte, a resposta de descoberta e o resultado de uma ferramenta só de leitura.
   Registe qualquer passo que não consiga executar e explique porquê.
4. Proponha uma experiência noutro setor. Distinga os objetivos ilustrativos dos
   resultados medidos e indique o que refutaria a sua hipótese.

## Recursos adicionais

- [SDK oficial de Python v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [Ciclo de vida de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Autorização de 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Diretório de projetos MCP da Microsoft](https://github.com/microsoft/mcp)

## Resumo e próximos passos

O exemplo utiliza MCP para disponibilizar referências sintéticas e operações aritméticas
determinísticas. A aplicação continua a ser responsável pelas permissões, pela revisão e por quaisquer chamadas ao modelo.
As descrições de origem de servidores externos não comprovam a compatibilidade
nem a segurança.

Opcionalmente, explore o [guia de servidores da Microsoft](microsoft-mcp-servers.md), ou
continue o percurso guiado até ao [Módulo 10: Criar fluxos de trabalho MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->