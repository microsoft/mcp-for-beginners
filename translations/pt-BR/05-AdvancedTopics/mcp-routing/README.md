# Roteamento de solicitações de ferramentas MCP

Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Use Python **3.13.17** e `mcp` **2.3.0** do arquivo requirements do módulo
[requisitos](../../../../05-AdvancedTopics/requirements.txt).

**Etapa 5 · Avançado · Tempo estimado: 60–120 minutos**, sem contar a configuração, os downloads
e o provisionamento na nuvem. Conclua o [Módulo 09](../../09-CaseStudy/README.md)
e prepare o [ambiente de teste local](../README.md#run-and-validate).
O roteamento escolhe o destino que atende a uma solicitação.
O controle de contrapressão desacelera ou rejeita novas tarefas quando um serviço atinge sua capacidade.
Uma operação idempotente pode ser repetida sem causar um efeito adicional.

## Objetivos de aprendizagem

- Implemente roteamento baseado em conteúdo para serviços conhecidos.
- Diferencie o roteamento da aplicação do roteamento pelo nome do método/HTTP.
- Planeje o balanceamento de carga com prazos, verificações de integridade e controle de contrapressão.
- Aplique a autorização antes de selecionar um backend.

## Execute o exemplo

O [servidor avançado](../../../../05-AdvancedTopics/samples/advanced_server.py) expõe a
`route_query` ferramenta por meio do SDK oficial do MCP. Sua enumeração de tópicos seleciona
um de dois backends conhecidos, `weather` ou `security`, e retorna tanto o texto quanto
um identificador de origem. Destinos não compatíveis falham na validação do esquema.

Execute `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

O cliente exibe a descoberta do protocolo e os documentos de fixture; ele não
invoca `route_query`. O teste invoca essa ferramenta com `security` e verifica que
o `source` do resultado é `security`; ele também verifica se uma URL arbitrária é
rejeitada. O resumo de aprovação e/falha do pytest é esperado. Se `mcp` não puder ser importado,
ative o ambiente na [configuração do módulo](../README.md#run-and-validate).

A [ponte do Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
mostra um modelo selecionando essa ferramenta, com uma lista de permissões explícita e aprovação
antes de o host executar a chamada. O modelo não pode fornecer uma URL de destino
arbitrária nem alterar quais ferramentas são permitidas.

## Camadas de roteamento

| Camada | Responsabilidade |
| --- | --- |
| Transporte HTTP do MCP | Associar `Mcp-Method`/`Mcp-Name` à operação |
| Política da aplicação | Verificar identidade, permissões, entradas e destinos |
| Roteador de conteúdo | Selecionar um backend elegível para o tópico solicitado |
| Balanceador de carga | Escolher uma réplica íntegra dentro do backend autorizado |
| Cliente do provedor | Limitar as solicitações; usar credenciais específicas do serviço |

Cabeçalhos de roteamento não são declarações de identidade. Não os use
para contornar a política. Um tópico ou nome de documento seleciona o contexto, não os privilégios.

## Escale a decisão com segurança

Use regras de roteamento explícitas antes de introduzir um classificador baseado em modelo.
Meça o erro, a latência e o custo do classificador em relação a consultas rotuladas. Se um
classificador não puder escolher com confiança, retorne uma solicitação explicitamente não compatível
ou peça esclarecimentos por meio de uma
[solicitação com várias trocas (MRTR)](../mcp-protocol-features/README.md). Em uma
MRTR, o servidor solicita informações e o cliente tenta novamente com a resposta.
Não envie dados confidenciais silenciosamente para outro provedor.

Dentro de um backend autorizado, use a profundidade da fila, a latência e a integridade medidas
para o balanceamento. Limite a concorrência e as novas tentativas; uma invocação de ferramenta com efeitos externos
precisa ser idempotente antes do failover. Os disjuntores devem informar
que o serviço está indisponível, e não retornar resultados inventados.

O MCP não fornece mais uma sessão de protocolo para afinidade. Coloque o estado necessário entre
chamadas em um backend compartilhado autorizado e passe um identificador
[gerado pelo servidor](../mcp-root-contexts/README.md). Os catálogos de descoberta e de ferramentas
não devem variar de acordo com a conexão.

## Exercício

Adicione um terceiro tópico à lista de permissões e teste sua rota e a rejeição de uma
URL arbitrária. Projete um backend com duas réplicas e especifique seu prazo,
limite de concorrência, política de integridade e regras para novas tentativas. O exemplo local não
mede a carga nem exercita o failover distribuído; teste esses aspectos na sua
implantação antes de confiar neles.

## Verifique e recapitule

Um modelo pode selecionar uma URL de backend arbitrária neste exemplo? Não. A ferramenta
aceita apenas os tópicos `weather` e `security` . O roteamento escolhe um
destino após as verificações de política; a própria escolha de roteamento não é autorização.

## O que vem a seguir

**Anterior:** [contexto explícito](../mcp-root-contexts/README.md) ·
**Próximo:** [invocar um modelo diretamente](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->