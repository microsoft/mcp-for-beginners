# Notas de referência de Go e Ruby

> Esta lição tem como alvo [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Estas são notas de referência, não uma trilha. O curso não tem uma
solução em Go ou Ruby, então não há nada aqui para executar em relação à transcrição compartilhada. Cada
nota responde a uma pergunta que uma equipe de migração costuma fazer, com um link para a
versão que responde a ela.

> [!NOTE]
> **NÃO VERIFICADO:** Nem Go nem Ruby foram instalados ou executados neste laboratório. Todas as
> afirmações abaixo são citações ou paráfrases do código-fonte identificado pela tag e das notas de versão
> para as quais há links.

## Go 1.9.0: o HTTP com estado negocia silenciosamente uma versão inferior

O Go SDK 1.9.0 é uma versão de correções e reforço de segurança. Suas
[notas de versão](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
dizem que “não adiciona nenhuma nova revisão do protocolo: `2026-07-28` continua sendo a versão mais recente
que o SDK negocia”. O suporte a 2026-07-28 chegou na versão
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
e essa versão indica a configuração a verificar:

> O transporte HTTP streamable aceita solicitações na versão do protocolo
> `2026-07-28` somente quando `StreamableHTTPOptions.Stateless = true`. Se você quiser
> disponibilizar o novo protocolo por HTTP, defina `Stateless = true`; se você quiser
> manter sessões com estado, seus clientes negociarão uma versão inferior, até `2025-11-25`.

O campo é `Stateless bool` em `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 em v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
O comentário associa isso ao MCP sem sessão
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). No
modo sem estado, o handler aceita somente `POST`, e `GET` e `DELETE` obtêm
`405 Method Not Allowed` (L157, L414-423).

**Por que isso importa neste laboratório.** Um servidor Go com estado não falha com um
cliente moderno. Ele responde, e o cliente acaba usando 2025-11-25. O Python SDK 2.3.0 até
tem um comentário para este caso: um servidor que responde `server/discover` mas
não anuncia nenhuma versão moderna (“o padrão streamable com estado do go-sdk faz
isso”) recebe a versão de `initialize` fallback (`mcp/client/_probe.py` L104-111). Esse é o
downgrade silencioso que o `require_modern()` mecanismo de verificação deste laboratório detecta. Se você
migrar um servidor HTTP em Go, defina `Stateless = true` e verifique um trace, não apenas
a compilação.

## Ruby 1.13.0: um barramento de assinaturas para mais de um processo

O SDK Ruby
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
adiciona um barramento de assinaturas conectável
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). O
problema que ele resolve é de escalabilidade: um `subscriptions/listen` stream fica no
processo que o aceitou; assim, uma alteração publicada por outro worker ou
réplica nunca chegava até ele. A PR chama isso de “a única parte restante do
estado entre processos no ciclo de vida moderno”.

- Passe um barramento ao transporte HTTP Streamable usando a `subscription_bus:`
  palavra-chave
  ([`streamable_http_transport.rb` L262 em v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Ele precisa responder a `publish` e `subscribe`, ou o transporte gera
  `ArgumentError` (L380-382).
- O padrão `MCP::Server::SubscriptionBus` é dentro do processo
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- O [guia de assinaturas](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  apresenta um exemplo de barramento baseado em Redis. O SDK não inclui um adaptador para nenhum broker.

**Compare com Python.** A
[lição sobre assinaturas](../../19-subscriptions/README.md) usa o
`InMemorySubscriptionBus` do Python e observa que réplicas atrás de um balanceador de carga precisam de
um `SubscriptionBus` baseado em um serviço de publicação/assinatura compartilhado. A PR do Ruby
diz que adapta o mesmo ponto de extensão do `SubscriptionBus` Python e do TypeScript
`ServerEventBus`. A questão de design é a mesma nos três: qual
processo mantém o stream e como uma alteração feita em outro lugar chega até ele?

## Os níveis não são promessas de recursos

Na [lista de SDKs](https://modelcontextprotocol.io/docs/sdk), Go e Ruby são
ambos Tier 1. A [página sobre os níveis dos SDKs](https://modelcontextprotocol.io/community/sdk-tiers)
diz que extensões do protocolo, como Tasks, “não são obrigatórias para nenhum nível”. Verifique
as notas de cada versão para encontrar o recurso de que você precisa.

Volte para a [visão geral da lição](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Aviso Legal**:
Este documento foi traduzido usando o serviço de tradução por IA [Co-op Translator](https://github.com/Azure/co-op-translator). Embora nos esforcemos pela precisão, por favor, esteja ciente de que traduções automatizadas podem conter erros ou imprecisões. O documento original em seu idioma nativo deve ser considerado a fonte autorizada. Para informações críticas, recomenda-se tradução profissional humana. Não nos responsabilizamos por quaisquer mal-entendidos ou interpretações incorretas decorrentes do uso desta tradução.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->