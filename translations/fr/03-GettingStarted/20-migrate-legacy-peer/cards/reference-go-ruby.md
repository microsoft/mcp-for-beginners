# Notes de référence Go et Ruby

> Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Il s’agit de notes de référence, pas d’un parcours. Le cours ne propose aucune
solution Go ou Ruby, donc rien ici à exécuter contre la transcription partagée. Chaque
note répond à une question que pose souvent une équipe de migration, avec un lien vers la
version qui y répond.

> [!NOTE]
> **NON VÉRIFIÉ :** Go et Ruby n’ont été ni installés ni exécutés pour ce labo. Chaque
> affirmation ci-dessous est citée ou paraphrasée à partir du code source étiqueté et des notes de version
> vers lesquels elle renvoie.

## Go 1.9.0 : le HTTP avec état négocie discrètement une version inférieure

Go SDK 1.9.0 est une version de corrections et de renforcement. Ses
[notes de version](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0)
indiquent qu’elle « n’ajoute aucune nouvelle révision du protocole : `2026-07-28` reste la version la plus récente
que le SDK négocie ». La prise en charge de 2026-07-28 est arrivée dans
[1.7.0](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.7.0),
et cette version indique le paramètre à vérifier :

> Le transport HTTP diffusable accepte les requêtes à la version du protocole
> `2026-07-28` uniquement lorsque `StreamableHTTPOptions.Stateless = true`. Si vous souhaitez
> exposer le nouveau protocole sur HTTP, définissez `Stateless = true` ; si vous souhaitez
> conserver des sessions avec état, vos clients négocieront une version inférieure, jusqu’à `2025-11-25`.

Le champ est `Stateless bool` sur `StreamableHTTPOptions`
([`mcp/streamable.go` L146-163 dans v1.9.0](https://github.com/modelcontextprotocol/go-sdk/blob/v1.9.0/mcp/streamable.go#L146-L163)).
Son commentaire le lie à MCP sans état
([SEP-2567](https://modelcontextprotocol.io/seps/2567-sessionless-mcp)). En
mode sans état, le gestionnaire n’accepte que `POST`, et `GET` et `DELETE` obtiennent
`405 Method Not Allowed` (L157, L414-423).

**Pourquoi c’est important pour ce labo.** Un serveur Go avec état ne fait pas échouer un
client moderne. Il répond, et le client se retrouve sur 2025-11-25. Python SDK 2.3.0
comporte même un commentaire pour ce cas : un serveur qui répond avec `server/discover` mais
n’annonce aucune version moderne (« la valeur par défaut avec état et HTTP diffusable de go-sdk fait
cela ») obtient le repli `initialize` (`mcp/client/_probe.py` L104-111). C’est
la rétrogradation silencieuse détectée par le contrôle `require_modern()` de ce labo. Si vous
migrez un serveur HTTP Go, définissez `Stateless = true` et vérifiez une trace, pas seulement
la compilation.

## Ruby 1.13.0 : un bus d’abonnement pour plusieurs processus

Ruby SDK
[1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/releases/tag/v1.13.0)
ajoute un bus d’abonnement enfichable
([PR #744](https://github.com/modelcontextprotocol/ruby-sdk/pull/744)). Le
problème qu’il résout concerne la mise à l’échelle : un flux `subscriptions/listen` réside dans
le processus qui l’a accepté, de sorte qu’une modification publiée par un autre worker ou
réplica ne lui parvenait jamais. La PR qualifie cela de « dernier élément d’état interprocessus
du cycle de vie moderne ».

- Transmettez un bus au transport HTTP diffusable avec le mot-clé `subscription_bus:`
  keyword
  ([`streamable_http_transport.rb` L262 dans v1.13.0](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/transports/streamable_http_transport.rb#L262)).
  Il doit répondre à `publish` et `subscribe`, sinon le transport déclenche
  `ArgumentError` (L380-382).
- La valeur par défaut `MCP::Server::SubscriptionBus` est en mémoire dans le processus
  ([`subscription_bus.rb` L30-50](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/lib/mcp/server/subscription_bus.rb#L30-L50)).
- Le [guide des abonnements](https://github.com/modelcontextprotocol/ruby-sdk/blob/v1.13.0/docs/_server/subscriptions.md#scaling-past-one-process)
  présente les grandes lignes d’un bus adossé à Redis. Aucun adaptateur de broker n’est fourni avec le SDK.

**Comparaison avec Python.** La
[leçon sur les abonnements](../../19-subscriptions/README.md) utilise le
`InMemorySubscriptionBus` de Python et précise que les réplicas derrière un répartiteur de charge ont besoin
d’un `SubscriptionBus` adossé à un service de publication-abonnement partagé. La PR Ruby
indique qu’elle reprend le même point d’extension que le `SubscriptionBus` de Python et le
`ServerEventBus` de TypeScript. La question de conception est la même dans les trois cas : quel
processus héberge le flux, et comment une modification effectuée ailleurs lui parvient-elle ?

## Les niveaux ne sont pas des promesses de fonctionnalités

Dans la [liste des SDK](https://modelcontextprotocol.io/docs/sdk), Go et Ruby sont
tous deux de niveau 1. La [page sur les niveaux des SDK](https://modelcontextprotocol.io/community/sdk-tiers)
indique que les extensions de protocole comme Tasks « ne sont requises pour aucun niveau ». Consultez
les notes de chaque version pour la fonctionnalité dont vous avez besoin.

Retour à la [présentation de la leçon](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->