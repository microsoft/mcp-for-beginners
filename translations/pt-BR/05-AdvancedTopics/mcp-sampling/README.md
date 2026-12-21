# Chamar um modelo diretamente

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, e
`azure-identity` **1.27.1**, fixadas em [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avançado · Estimativa de 60–120 minutos**, sem contar configuração, downloads
e provisionamento na nuvem. Conclua o [Módulo 09](../../09-CaseStudy/README.md)
e prepare o [ambiente de testes local](../README.md#run-and-validate).
Um provedor de modelos fornece o serviço que gera respostas do modelo.
A Responses API é a interface do provedor usada aqui para solicitar a geração.

## Objetivos de aprendizagem

- Selecione parâmetros de geração para extração, explicação e brainstorming.
- Limite o tamanho da entrada, o tamanho da saída, a latência e o custo.
- Integre-se diretamente a um provedor em vez de usar o MCP Sampling obsoleto.
- Separe os objetivos de reprodutibilidade das garantias que um serviço de modelo não oferece.
- Mantenha a aprovação humana e as credenciais do provedor fora das entradas não confiáveis do modelo.

## Arquitetura

O [servidor de geração](../../../../05-AdvancedTopics/samples/generation_server.py) expõe uma `generate`
ferramenta por meio do SDK oficial do MCP. Ela chama uma implantação configurada de modelo do Microsoft Foundry
pela Responses API compatível com OpenAI. Os transportes do MCP
transportam a solicitação e o resultado da ferramenta; eles não escolhem nem executam o modelo.

| Tarefa | Nível de raciocínio | Máximo de tokens de saída |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Estas são predefinições da aplicação, não campos do MCP nem parâmetros de modelo
com suporte universal. Este exemplo usa o nível de raciocínio do GPT-5 pela Responses API;
selecione uma implantação que ofereça suporte a ambos. Um nível maior pode aumentar a latência e o
uso de tokens de `max_output_tokens` raciocínio. O limite
inclui os tokens de raciocínio e a saída visível; portanto, a resposta pode ficar incompleta se o orçamento for pequeno demais.
Parâmetros sem suporte devem gerar uma falha explícita; não tente novamente silenciosamente com outro
modelo nem remova os controles.

O nível de raciocínio controla quanto o modelo raciocina; não é um controle de
aleatoriedade e **não garante uma saída determinística**. Alterações na versão do provedor,
na infraestrutura e nas operações não determinísticas podem alterar as respostas.
Fixe uma versão da implantação quando houver suporte, registre as entradas de avaliação e os identificadores do provedor
e compare métricas de qualidade em vez de prometer uma
reprodução byte a byte.

## Execute com sua implantação

Invocar o modelo configurado pode gerar cobranças; use uma implantação autorizada
e um orçamento.

Em `05-AdvancedTopics`, instale os requisitos fixados, entre na conta com
`az login`e defina o endpoint e o **nome real da sua implantação**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

O endpoint deve usar HTTPS e terminar em `/openai/v1/`. `DefaultAzureCredential`
obtém um token para o serviço Foundry; nenhuma chave de API nem token de acesso do usuário é
colocado em um argumento da ferramenta. Conceda somente a função necessária para invocar o modelo.
Execute este processo stdio a partir de um host MCP ou configure o host para iniciá-lo.
Não envie prompts de texto livre que contenham credenciais ou dados pessoais.

O servidor valida o tamanho da entrada e a enumeração da tarefa, encaminha uma
implantação explícita e uma predefinição com limites, e rejeita respostas incompletas ou vazias do provedor.
Falhas do provedor se tornam falhas da ferramenta MCP, em vez de respostas
inventadas. Revise a política de erros e de novas tentativas antes de adicionar novas tentativas automáticas a
uma operação paga.

## Teste sem acesso à nuvem

```powershell
python -m pytest tests\test_providers.py -q
```

Os testes injetam um provedor simulado e verificam os parâmetros reais da solicitação do SDK,
o tratamento de respostas incompletas e a propagação de erros. Eles não testam a geração ao vivo do
Foundry, que requer uma implantação configurada e credenciais.
Testes simulados não comprovam a disponibilidade regional, o suporte do modelo nem a
autorização em produção.

## Controle humano

As configurações de geração não são consentimento, e uma chamada ao modelo não é gratuita. Mantenha separadas três
questões:

| Questão | Onde é ensinada |
| --- | --- |
| **Custo**: limite tokens, latência, simultaneidade e gastos com o provedor | [Escalonamento: limites de custo do provedor](../mcp-scaling/README.md) e as predefinições acima |
| **Consentimento**: aprove antes que uma ferramenta envie mensagens, gaste dinheiro ou modifique dados | [Prática de segurança: avalie uma solicitação de ferramenta](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Entrada ausente**: o servidor precisa de um valor não confidencial do usuário | [solicitações com várias interações em 3.18](../../03-GettingStarted/18-multi-round-trip/README.md) |

Use a versão 3.18 somente para coletar entradas ausentes. O servidor retorna
`resultType: "input_required"` com uma solicitação de elicitação, e o cliente
tenta novamente a chamada original com a resposta do usuário. Essa resposta é uma entrada, não uma
aprovação para gastar dinheiro, e não é MCP Sampling: nesta lição, chamamos diretamente o
provedor do modelo.
Use stderr ou OpenTelemetry para registros operacionais; se mantiver o
registro de protocolo, respeite o campo
`io.modelcontextprotocol/logLevel` por solicitação do chamador e não emita registros de protocolo sem ele.

## Exercício

Adicione uma predefinição testada para sumarização com um orçamento de saída menor. Avalie-a
com as mesmas entradas usadas em `explain`, meça a latência e a qualidade das respostas e
registre a versão da implantação. Explique por que alterar o nível de raciocínio não é uma garantia de
correção nem de determinismo.

## Observação sobre legado

O MCP Sampling foi descontinuado em `2026-07-28`; novas implementações devem chamar
diretamente as APIs do provedor. Durante a manutenção de compatibilidade, as solicitações de sampling
usam MRTR, em vez de chamadas `sampling/createMessage` não solicitadas. Não adicione uma capacidade de
sampling ao exemplo.

## Verificação e revisão

Definir o nível de raciocínio como `none` garante a mesma resposta todas as vezes?
Não. A implantação e o provedor ainda podem produzir variações. O MCP transporta a
solicitação da ferramenta; o provedor configurado realiza a geração e deve aplicar
seus próprios controles de acesso e custo.

## Referências

- [Recursos descontinuados](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Endpoint compatível com OpenAI do Foundry](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## O que vem a seguir

**Anterior:** [roteamento](../mcp-routing/README.md) ·
**Próximo:** [escalonamento](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->