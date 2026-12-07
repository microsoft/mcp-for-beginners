# Requêtes sans état et poignées explicites

Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Créez un panier sur le serveur A, puis ajoutez un document sur le serveur B. Une passerelle
à répartition cyclique simple alterne les requêtes sans routage persistant. Le panier est une
donnée applicative, et non une session de protocole.

## Objectifs d’apprentissage

- Découvrir un serveur via STDIO et sélectionner une révision de protocole prise en charge.
- Envoyer des métadonnées de requête indépendantes et des en-têtes de routage HTTP correspondants.
- Transmettre entre les appels une poignée créée par le serveur et autoriser chaque utilisation.
- Remplacer Roots par un argument de document sur liste autorisée.
- Observer `resultType`, les indications de cache privées et les erreurs de version sur le réseau.

## Prérequis

Terminez [votre premier serveur](../01-first-server/README.md) et
[votre premier client](../02-client/README.md). Choisissez une implémentation locale :

| Langage | Environnement d’exécution | SDK épinglé | Instructions |
| --- | --- | --- | --- |
| Python | Python 3.13.17 | `mcp==2.3.0` | [Solution Python](solution/python/README.md) |
| TypeScript | Node.js 26.14.0 | Packages modulaires 2.4.0 ; adaptateur Node 2.1.2 | [Solution TypeScript](solution/typescript/README.md) |
| C# | .NET SDK 10.0.404, `net10.0` | `ModelContextProtocol` et intégration ASP.NET Core 2.4.1 | [Solution C#](solution/dotnet/README.md) |
| Java | Temurin JDK 25.0.5.1+2, Maven 3.9.x | `io.modelcontextprotocol.sdk:mcp` 2.2.0 (API moderne) | [Solution Java](solution/java/README.md) |
| Rust | Rust 1.100.1, édition 2024 | `rmcp` 3.12.1 | [Solution Rust](solution/rust/README.md) |

Aucune ressource cloud, API de modèle ou information d’identification privée n’est nécessaire. Les premières
versions stables des SDK compatibles sont documentées dans le
[tableau des versions minimales prises en charge](../../working/mcp-2026-07-28-migration.md#sdk-support).
Ces exemples épinglent les cibles plus récentes du dépôt au lieu de rétrograder vers ces
versions minimales. Les cinq serveurs réussissent les mêmes vérifications réseau `test_protocol.py` et
`test_transcript.py`. Les ports Java et Rust couvrent uniquement l’échange principal :
découverte, `_meta` par requête, `-32022`, `tools/list` ordonnés,
et la poignée de panier. Leurs fichiers README indiquent ce qu’ils ne couvrent pas.

## Exécuter l’exercice

Dans le dossier de la solution choisie, suivez ses commandes de configuration. Lancez d’abord le client :
il démarre un véritable serveur STDIO et sonde la découverte, plutôt que de supposer qu’une
version de package épinglée prouve la compatibilité. En mode HTTP, démarrez le serveur dans un terminal
et lancez le client avec `--url http://127.0.0.1:8017/mcp` dans un autre.

Le programme HTTP démarre deux écouteurs MCP indépendants et une passerelle dans un seul
processus. Les deux écouteurs partagent un magasin applicatif à capacité limitée. Il affiche :

```json
{"url":"http://127.0.0.1:8017/mcp"}
```

Le client crée un panier et transmet son `basket_id` imprévisible à
`add_document` avec `document: "guide"`. Le résultat inclut `guide` ; Python
affiche aussi `Created on A; continued on B` (l’ordre peut être inversé).
Les tests de protocole vérifient que la création et la poursuite atteignent des
réplicas différents dans chaque langage.

Chaque requête HTTP transporte `Mcp-Method`, `MCP-Protocol-Version` et, pour
`tools/call`, `Mcp-Name`. La passerelle préserve ces en-têtes ; le SDK les vérifie
par rapport à l’enveloppe JSON-RPC. Les métadonnées contiennent la version du protocole, les capacités
du client et les informations sur le client lors de **chaque** appel.

## Limites importantes

> [!WARNING]
> Les chaînes publiques `Bearer local-alice` et `Bearer local-bob` sont des identités
> pédagogiques, et non des mécanismes d’authentification de production. Tout utilisateur local qui les connaît peut
> usurper l’une ou l’autre identité. Tous les écouteurs sont liés à l’interface de bouclage, restreignent Host
> et n’acceptent que les en-têtes Origin `http` pour `localhost` ou `127.0.0.1`.
> Les valeurs Origin vides, mal formées et autres sont rejetées. N’exposez pas et ne tunnelisez pas
> ces points de terminaison.

La limite du processus STDIO fournit l’identité fixe `local-process`.
Ni `clientInfo` ni un argument d’outil n’établissent l’identité. Un identifiant d’accès pédagogique HTTP inconnu
est rejeté avant le gestionnaire du SDK.

Un panier appartient à son créateur, expire après cinq minutes et ne contient que des clés de document
sur liste autorisée. Une autre identité ne peut pas l’utiliser. Considérez
`basket_id` comme un ticket de retrait, et non comme une clé donnant accès au panier d’autrui : il indique
au serveur de quel panier il s’agit, mais ne prouve pas que vous êtes autorisé à l’utiliser. Le
serveur vérifie l’identité de l’appelant par rapport au propriétaire du panier à chaque appel.
`../private.txt`
n’est pas un chemin à ouvrir : c’est une clé inconnue. Répéter un ajout ne crée pas
de doublons. Le magasin contient au maximum 100 paniers actifs et disparaît au redémarrage.

Ceci n’est **pas** un exemple de persistance distribuée : des processus distincts auraient
besoin d’une base de données partagée avec des autorisations et des mises à jour atomiques. La création d’une poignée
n’est pas idempotente ; ne la relancez pas aveuglément après une réponse incertaine.

## Observer la compatibilité, la mise en cache et les échecs

Les résultats normaux comportent `resultType: "complete"`. Les résultats de découverte/de liste exposent
les indications de cache du SDK ; cet exercice conserve les listes d’outils à `ttlMs: 0`,
`cacheScope: "private"`. Il n’implémente pas de cache et ne prétend pas isoler les accès au cache.
Ne partagez jamais de données mises en cache propres à un appelant simplement parce que le nom de méthode
correspond.

Les tests envoient une révision non prise en charge dans un nouveau processus STDIO et attendent
`-32022`, puis démontrent une requête HTTP valide après un rejet de version.
Le client Python illustre en outre directement cette récupération en lecture seule.
La négociation automatique TypeScript n’autorise que `2026-07-28` ; C# épingle cette révision.
Aucun ne revient silencieusement à une ancienne négociation.

Les mêmes tests vérifient l’ordre stable des outils, les métadonnées manquantes (`-32602`),
les en-têtes nommés non concordants (`-32020`), la propriété privée, les clés de document non autorisées,
les ajouts répétés et les métadonnées HTTP des véritables clients SDK. Un enregistreur de test
transparent transmet les requêtes aux vrais serveurs SDK ; il ne
remplace pas un serveur MCP simulé. Des requêtes segmentées distinctes passent directement par
la passerelle sans l’enregistreur. Lorsqu’elle met une requête en tampon, la passerelle
TypeScript supprime ses en-têtes de cadrage entrants afin que `fetch` cadre le tronçon suivant.

## Inspector et provenance des sources

Utilisez les commandes Inspector 2.17.0 du fichier README de la langue. Sélectionnez explicitement le mode moderne :
le mode par défaut d’Inspector est l’ancien mode. `tools/list` doit afficher
`create_basket` et `add_document` ; `tools/call create_basket` renvoie une poignée.
Une commande Inspector démarre un nouveau processus STDIO ; une poignée ne survit donc pas
à des invocations CLI distinctes. Utilisez le client SDK ou les tests pour ce flux.

Sources des API :

- `modelcontextprotocol/python-sdk@v2.3.0:src/mcp/client/session.py` et
  `src/mcp/server/mcpserver/server.py`
  ([version](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0)).
- `modelcontextprotocol/typescript-sdk@v2.4.0:docs/migration/support-2026-07-28.md`
  ([source](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.4.0/docs/migration/support-2026-07-28.md)).
- `modelcontextprotocol/csharp-sdk@v2.4.1:docs/concepts/stateless/stateless.md`
  ([source](https://github.com/modelcontextprotocol/csharp-sdk/blob/v2.4.1/docs/concepts/stateless/stateless.md)).

Consultez les [règles de versionnage](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
et le [registre des fonctionnalités obsolètes](https://modelcontextprotocol.io/specification/2026-07-28/deprecated).
Les exécutions consignées et les limitations figurent dans le [rapport de migration](../../working/mcp-2026-07-28-migration.md).

## Et ensuite

Poursuivez avec [les entrées utilisateur sur plusieurs allers-retours](../18-multi-round-trip/README.md),
revenez au [parcours d’apprentissage du module](../README.md#your-learning-path) ou étudiez
les [clients de fournisseurs directs](../03-llm-client/README.md) pour l’intégration de modèles.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->