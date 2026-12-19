# Notas de referência para Go e Ruby

> Esta lição tem como alvo a [especificação MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Estas são notas de referência, não um percurso. O curso não tem uma
solução em Go ou Ruby, por isso não há nada aqui para executar contra a transcrição partilhada. Cada
nota responde a uma pergunta que uma equipa de migração costuma fazer, com uma ligação à
versão que lhe responde.

> [!NOTE]
> **NÃO VERIFICADO:** Nem Go nem Ruby foram instalados ou executados para este laboratório. Todas as
> afirmações abaixo são citações ou paráfrases do código-fonte identificado e das notas de lançamento
> para as quais remetem.

## Go 1.9.0: o HTTP com estado negoceia silenciosamente uma versão inferior

O Go SDK 1.9.0 é uma versão de correções e reforço. As suas
[notas de lançamento](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
dizem que «não acrescenta nenhuma nova revisão do protocolo: `2026-07-28` continua a ser a versão mais recente
que o SDK negoceia». O suporte para 2026-07-28 chegou em
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
e essa versão indica a definição a verificar:

> O transporte HTTP transmitível aceita pedidos na versão do protocolo
> `2026-07-28` apenas quando `StreamableHTTPOptions.Stateless = true`. Se quiser
> expor o novo protocolo por HTTP, defina `Stateless = true`; se quiser
> manter sessões com estado, os seus clientes vão negociar uma versão inferior, até `2025-11-25`.

O campo é `Stateless bool` em `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 na v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
O comentário associa-o ao MCP sem sessão
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). No
modo sem estado, o processador aceita apenas `POST`, e `GET` e `DELETE` obtêm
`405 Method Not Allowed` (L157, L414-423).

**Porque é que isto é importante para este laboratório.** Um servidor Go com estado não falha perante um
cliente moderno. Responde, e o cliente passa a usar 2025-11-25. O Python SDK 2.3.0 até
tem um comentário para este caso: um servidor que responde `server/discover` mas
não anuncia nenhuma versão moderna («a predefinição do streamable com estado do go-sdk faz
isto») recebe a `initialize` versão de recurso (`mcp/client/_probe.py` L104-111). É essa
descida silenciosa de versão que o mecanismo de proteção deste laboratório `require_modern()` deteta. Se
migrar um servidor HTTP Go, defina `Stateless = true` e verifique um registo de execução, não apenas
a compilação.

## Ruby 1.13.0: um barramento de subscrições para mais do que um processo

O Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
acrescenta um barramento de subscrições extensível
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). O
problema que resolve é de escalabilidade: um `subscriptions/listen` fluxo fica
no processo que o aceitou, pelo que uma alteração publicada por outro trabalhador ou
réplica nunca chegava até ele. O PR chama-lhe «a última peça de
estado entre processos no ciclo de vida moderno».

- Passe um barramento ao transporte HTTP transmitível com a palavra-chave `subscription_bus:`
  de
  ([`streamable_http_transport.rb` L262 na v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Tem de responder a `publish` e `subscribe`, caso contrário o transporte gera
  `ArgumentError` (L380-382).
- A predefinição `MCP::Server::SubscriptionBus` é dentro do processo
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- O [guia de subscrições](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  apresenta um exemplo de um barramento com suporte do Redis. O SDK não inclui nenhum adaptador de broker.

**Compare com Python.** A
[lição sobre subscrições](../../19-subscriptions/README.md) usa o
`InMemorySubscriptionBus` de Python e observa que as réplicas atrás de um balanceador de carga precisam de
um `SubscriptionBus` com suporte de um serviço partilhado de publicação/subscrição. O PR do Ruby
diz que transpõe a mesma interface que a do Python `SubscriptionBus` e a do TypeScript
`ServerEventBus`. A questão de conceção é a mesma nos três casos: que
processo mantém o fluxo e como é que uma alteração feita noutro local chega até ele?

## Os níveis não são promessas de funcionalidades

Na [lista de SDKs](https://modelcontextprotocol.io/docs/sdk), Go e Ruby são
ambos de Nível 1. A [página dos níveis dos SDKs](https://modelcontextprotocol.io/community/sdk-tiers)
diz que as extensões do protocolo, como Tasks, «não são obrigatórias em nenhum nível». Consulte
as notas de cada versão para saber se inclui a funcionalidade de que precisa.

Regresse à [visão geral da lição](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido utilizando o serviço de tradução automática [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, esteja ciente de que traduções automáticas podem conter erros ou imprecisões. O documento original na sua língua nativa deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas resultantes da utilização desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->