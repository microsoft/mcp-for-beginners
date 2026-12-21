# Chamar diretamente um modelo

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilize Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, e
`azure-identity` **1.27.1**, fixado em [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Avançado · Duração estimada: 60–120 minutos**, excluindo a configuração, as transferências,
e o aprovisionamento na nuvem. Conclua [o Módulo 09](../../09-CaseStudy/README.md)
e prepare o [ambiente de testes local](../README.md#run-and-validate).
Um fornecedor de modelos disponibiliza o serviço que gera respostas do modelo.
A Responses API é a interface do fornecedor utilizada aqui para solicitar a geração.

## Objetivos de aprendizagem

- Selecionar parâmetros de geração para extração, explicação e geração de ideias.
- Limitar o tamanho da entrada, o tamanho da saída, a latência e o custo.
- Integrar diretamente com um fornecedor em vez de utilizar o MCP Sampling obsoleto.
- Distinguir os objetivos de reprodutibilidade das garantias que um serviço de modelos não oferece.
- Manter a aprovação humana e as credenciais do fornecedor fora da entrada não fiável do modelo.

## Arquitetura

O [servidor de geração](../../../../05-AdvancedTopics/samples/generation_server.py) expõe uma `generate`
ferramenta através do SDK oficial do MCP. Chama uma implementação de modelo do Microsoft Foundry
configurada através da Responses API compatível com OpenAI. O MCP transporta
o pedido e o resultado da ferramenta; não escolhe nem executa o modelo.

| Tarefa | Esforço de raciocínio | Número máximo de tokens de saída |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Estas são predefinições da aplicação, não campos do MCP nem parâmetros de modelo
suportados universalmente. Este exemplo utiliza o esforço de raciocínio do GPT-5 através da Responses API;
selecione uma implementação que suporte ambos. Um esforço mais elevado pode aumentar a latência e a
utilização de tokens de raciocínio. O `max_output_tokens` limite inclui o raciocínio e a
saída visível, pelo que uma resposta pode ficar incompleta se o orçamento for demasiado reduzido.
Os parâmetros não suportados têm de falhar de forma explícita; não tente novamente em silêncio com outro
modelo nem remova os controlos.

O esforço de raciocínio controla a quantidade de raciocínio do modelo; não é um controlo de
aleatoriedade e **não garante uma saída determinística**. As alterações à versão do fornecedor,
à infraestrutura e às operações não determinísticas podem alterar as respostas.
Fixe uma versão da implementação, quando suportado, registe as entradas de avaliação e os identificadores do fornecedor
e compare as métricas de qualidade em vez de prometer uma
reprodução byte a byte.

## Executar com a sua implementação

A invocação do modelo configurado pode implicar custos; utilize uma implementação autorizada
e um orçamento definido.

A partir de `05-AdvancedTopics`, instale os requisitos fixados, inicie sessão com
`az login`e defina o endpoint e **o nome real da sua implementação**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

O endpoint tem de utilizar HTTPS e terminar em `/openai/v1/`. `DefaultAzureCredential`
obtém um token para o serviço Foundry; nenhuma chave de API nem token de acesso do utilizador é
incluído num argumento da ferramenta. Conceda apenas a função necessária para invocar o modelo.
Execute este processo stdio a partir de um anfitrião MCP ou configure o anfitrião para o iniciar.
Não envie pedidos de texto livre que contenham credenciais ou dados pessoais.

O servidor valida o comprimento da entrada e a enumeração da tarefa, encaminha uma
implementação explícita e uma predefinição com limites, e rejeita respostas incompletas ou vazias do fornecedor.
As falhas do fornecedor são apresentadas como falhas da ferramenta MCP, em vez de originarem uma
resposta inventada. Reveja a política de erros e de novas tentativas antes de adicionar novas tentativas automáticas a
uma operação paga.

## Testar sem acesso à cloud

```powershell
python -m pytest tests\test_providers.py -q
```

Os testes injetam um fornecedor simulado e verificam os parâmetros reais do pedido ao SDK,
o tratamento de respostas incompletas e a propagação de erros. Não testam a geração em direto
no Foundry, que requer uma implementação configurada e credenciais.
Os testes com simulações não demonstram a disponibilidade regional, o suporte do modelo nem a
autorização em direto.

## Controlo humano

As definições de geração não são consentimento, e uma chamada ao modelo não é gratuita. Mantenha separadas três
questões:

| Questão | Onde é abordada |
| --- | --- |
| **Custo**: limitar os tokens, a latência, a simultaneidade e os gastos com o fornecedor | [Dimensionamento: limites de custos do fornecedor](../mcp-scaling/README.md) e as predefinições acima |
| **Consentimento**: aprovar antes de uma ferramenta enviar mensagens, gastar dinheiro ou modificar dados | [Práticas de segurança: avaliar um pedido de ferramenta](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Dados em falta**: o servidor precisa de um valor não sensível do utilizador | [pedidos de múltiplas rondas 3.18](../../03-GettingStarted/18-multi-round-trip/README.md) |

Utilize 3.18 apenas para recolher dados em falta. O servidor devolve
`resultType: "input_required"` com um pedido de elicitação, e o cliente
repete a chamada original com a resposta do utilizador. Essa resposta é uma entrada, não uma
aprovação para gastar dinheiro, e não é MCP Sampling: nesta lição, é chamado diretamente o fornecedor
do modelo.
Utilize stderr ou OpenTelemetry para registos operacionais; se mantiver o registo
do protocolo, respeite o nível de registo por pedido definido pelo chamador
`io.modelcontextprotocol/logLevel` e não emita qualquer registo do protocolo sem esse nível.

## Exercício

Adicione uma predefinição testada para a sumarização, com um orçamento de saída mais reduzido. Avalie-a
com as mesmas entradas que `explain`e meça a latência e a qualidade das respostas;
registe também a versão da implementação. Explique por que motivo alterar o esforço de raciocínio não é uma
garantia de correção nem de determinismo.

## Nota sobre versões anteriores

O MCP Sampling foi descontinuado em `2026-07-28`; as novas implementações devem chamar diretamente as
APIs dos fornecedores. Durante a manutenção da compatibilidade, os pedidos de sampling
utilizam MRTR em vez de `sampling/createMessage` chamadas não solicitadas. Não adicione uma capacidade de
sampling ao exemplo.

## Verificação e resumo

Definir o esforço de raciocínio como `none` garante a mesma resposta todas as vezes?
Não. A implementação e o fornecedor ainda podem produzir resultados variáveis. O MCP transporta o
pedido da ferramenta; o fornecedor configurado realiza a geração e tem de aplicar
os seus próprios controlos de acesso e de custos.

## Referências

- [Funcionalidades descontinuadas](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Endpoint compatível com OpenAI do Foundry](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## O que se segue

**Anterior:** [encaminhamento](../mcp-routing/README.md) ·
**Seguinte:** [dimensionamento](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->