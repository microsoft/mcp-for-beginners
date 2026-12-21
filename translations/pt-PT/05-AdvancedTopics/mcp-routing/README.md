# Encaminhar pedidos de ferramentas MCP

Esta lição tem como alvo [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilize Python **3.13.17** e `mcp` **2.3.0** do módulo
[requisitos](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Avançado · Estimativa de 60–120 minutos**, excluindo a configuração, as transferências,
e o aprovisionamento na cloud. Conclua [Módulo 09](../../09-CaseStudy/README.md)
e prepare o [ambiente de teste local](../README.md#run-and-validate).
O encaminhamento escolhe o destino que trata um pedido.
O controlo de pressão reduz ou rejeita novo trabalho quando um serviço atinge a sua capacidade.
Uma operação idempotente pode ser repetida sem causar um efeito adicional.

## Objetivos de aprendizagem

- Implementar encaminhamento baseado no conteúdo para serviços conhecidos.
- Distinguir o encaminhamento da aplicação do encaminhamento pelo nome do/método HTTP.
- Planear o balanceamento de carga com prazos, verificações de estado e controlo de pressão.
- Aplicar autorização antes de selecionar um backend.

## Executar o exemplo

O [servidor avançado](../../../../05-AdvancedTopics/samples/advanced_server.py) expõe a
`route_query` ferramenta através do SDK oficial MCP. A enumeração de tópicos seleciona
um de dois backends conhecidos, `weather` ou `security`, e devolve texto e
um identificador de origem. Destinos não suportados falham a validação do esquema.

A partir de `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

O cliente apresenta a descoberta do protocolo e os documentos de exemplo; não
chama `route_query`. O teste chama essa ferramenta com `security` e verifica que
a propriedade do resultado `source` é `security`; também verifica que um URL arbitrário é
rejeitado. Espere o resumo de testes aprovados/e reprovados. Se `mcp` não puder ser importado,
ative o ambiente em [configuração do módulo](../README.md#run-and-validate).

A [ponte Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
mostra um modelo a selecionar esta ferramenta, com uma lista de permissões explícita e aprovação
antes de o anfitrião efetuar a chamada. O modelo não pode fornecer um
URL de destino arbitrário nem alterar as ferramentas permitidas.

## Camadas de encaminhamento

| Camada | Responsabilidade |
| --- | --- |
| Transporte HTTP de MCP | Corresponder `Mcp-Method`/`Mcp-Name` à operação |
| Política da aplicação | Verificar identidade, permissões, entradas e destinos |
| Encaminhador de conteúdo | Selecionar um backend elegível para o tópico pedido |
| Balanceador de carga | Escolher uma réplica saudável dentro do backend autorizado |
| Cliente do fornecedor | Limitar pedidos; utilizar credenciais específicas do serviço |

Os cabeçalhos de encaminhamento não são declarações de identidade. Não utilize cabeçalhos gerados pelo modelo
para contornar a política. Um tópico ou nome de documento seleciona contexto, não privilégios.

## Dimensionar a decisão em segurança

Utilize regras de encaminhamento explícitas antes de introduzir um classificador baseado num modelo.
Meça o erro, a latência e o custo do classificador face a consultas etiquetadas. Se um
classificador não conseguir escolher com confiança, devolva um pedido explicitamente não suportado
ou peça esclarecimentos através de um
[pedido com várias trocas (MRTR)](../mcp-protocol-features/README.md). Num
MRTR, o servidor pede dados e o cliente tenta novamente com a resposta.
Não envie silenciosamente dados sensíveis para outro fornecedor.

Num backend autorizado, utilize a profundidade da fila, a latência e o estado medidos
para o balanceamento. Limite a simultaneidade e as novas tentativas; uma invocação de ferramenta com efeitos
externos requer idempotência antes da comutação por falha. Os disjuntores têm de indicar
o serviço indisponível, não devolver resultados inventados.

O MCP já não fornece uma sessão de protocolo para afinidade. Coloque o estado necessário entre
chamadas num backend partilhado autorizado e passe um
[identificador criado pelo servidor](../mcp-root-contexts/README.md). A descoberta e os catálogos de
ferramentas não devem variar consoante a ligação.

## Exercício

Adicione um terceiro tópico na lista de permissões e, em seguida, teste o respetivo encaminhamento e a rejeição de um
URL arbitrário. Conceba um backend com duas réplicas e especifique o respetivo prazo,
limite de simultaneidade, política de estado e regras de novas tentativas. O exemplo local não
mede a carga nem testa a comutação por falha distribuída; teste esses aspetos na sua
implementação antes de confiar neles.

## Verificar e recapitular

Um modelo pode selecionar um URL de backend arbitrário neste exemplo? Não. A ferramenta
só aceita os tópicos `weather` e `security` . O encaminhamento escolhe um
destino após as verificações da política; a escolha do encaminhamento em si não é autorização.

## O que se segue

**Anterior:** [contexto explícito](../mcp-root-contexts/README.md) ·
**Seguinte:** [chamar um modelo diretamente](../mcp-sampling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->