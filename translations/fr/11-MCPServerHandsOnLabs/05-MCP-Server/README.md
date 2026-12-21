# Implémentation d’un serveur MCP

Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez CPython **3.13.17**, **mcp 2.3.0**, et l’Inspector facultatif **2.18.0**.
La [source partagée](../../../../11-MCPServerHandsOnLabs/solution/server.py) utilise le SDK officiel, avec une fonctionnalité
de haut niveau : `MCPServer` est une classe.
Prévoyez 45 à 90 minutes, hors configuration. Terminez [l’atelier 04](../04-Database/README.md)
et configurez l’identifiant de connexion à la base de données à accès restreint pour exécuter le client réel. Les
tests de protocole hors ligne ne nécessitent que la [configuration locale](../solution/README.md#run-without-external-services).

## Objectifs d’apprentissage

- Créer un serveur MCP organisé avec le SDK officiel actuel.
- Intégrer le regroupement de connexions et une gestion explicite des erreurs.
- Créer des outils d’introspection du schéma et d’exécution de requêtes.
- Limiter le contexte RLS à une seule opération.
- Ajouter des vérifications d’état et de l’observabilité.
- Tester localement et connecter un hôte VS Code compatible.

## Examiner les points de composition

La [fabrique du serveur](../../../../11-MCPServerHandsOnLabs/solution/server.py) accepte un `Repository`, un
`Embedder` et un `Principal` de confiance. Elle enregistre cinq outils dans un ordre stable.
En production, `main` construit ces dépendances pendant la durée de vie du SDK ;
les tests injectent des limites externes, mais utilisent toujours le routeur réel du SDK.

Les deux imports clés, copiés du code source testé, sont :

```python
from mcp import types
from mcp.server.mcpserver import Context, MCPServer
```

`Context` est associé à la requête. Il fournit les métadonnées de protocole actuelles et les réponses d’entrée MRTR.
Ce n’est pas un endroit où conserver une sélection d’utilisateur/de magasin pour de futurs
appels, et ses fonctions d’aide pour les notifications de journal du protocole sont obsolètes depuis le
2026-07-28 ; utilisez plutôt le module `logging` de Python pour journaliser vers stderr.

`dependencies` dans [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) ouvre et ferme le pool asyncpg,
les identifiants Entra et le client HTTP. Au démarrage, le serveur rejette les rôles superutilisateur et
`BYPASSRLS`. Suivez le [TP 04](../04-Database/README.md) pour vous assurer
que le rôle n’est pas non plus propriétaire et qu’il ne possède que les autorisations prévues.

## Découvrir avant d’appeler les outils

Exécutez [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py), et non une séquence d’initialisation obsolète.
Il utilise `Client(..., mode="2026-07-28")` et envoie explicitement
`client.session.send_discover("2026-07-28")` avant `client.call_tool`.
Il valide la réponse avec `types.DiscoverResult.model_validate`, adopte
ce résultat et vérifie que `client.session.protocol_version` est `2026-07-28`.
Dans le SDK 2.3.0, le mode fixe précharge une découverte synthétique : appeler
uniquement `client.session.discover()` peut renvoyer ce cache sans contacter le
serveur. L’envoi explicite de la requête établit la prise en charge réelle par le serveur.

Le SDK construit les métadonnées réservées par requête et sérialise les champs Python
en snake_case vers les noms du protocole. Les réponses réussies sur le réseau contiennent
`resultType: "complete"` ; les réponses MRTR contiennent `resultType: "input_required"`.
Les versions non prises en charge échouent avec `-32022`, comme le montre le test réseau.

N’ajoutez pas d’options d’initialisation de connexion/de session. Les arguments de magasin et de date
appartiennent à chaque requête. L’application utilise délibérément stdio pour un exercice local ;
Streamable HTTP à distance nécessite la
[limite d’autorisation distincte](../02-Security/README.md#design-a-remote-http-authorization-boundary).

## Exécuter l’application

Terminez la [configuration](../solution/README.md) et approvisionnez d’abord une base de données.
Depuis `solution`, avec les valeurs d’environnement de confiance fournies :

```powershell
.\.venv\Scripts\python.exe client.py
```

Cela lance le serveur en tant que processus enfant, le découvre et demande le rapport
de Seattle pour `[2026-01-01, 2027-01-01)`. Avec les données synthétiques d’amorçage,
le rapport contient une veste de pluie, deux unités, et un chiffre d’affaires de `"160.00"`. En cas d’erreur,
le client échoue au lieu d’afficher un résultat « réussi » vide.

Pour permettre à un autre hôte de lancer le processus, configurez-le pour exécuter `server.py`
avec le même environnement virtuel. N’affichez pas manuellement de bannières ni de données
de diagnostic sur stdout ; le transport stdio utilise stdout. La journalisation utilise stderr.

## Examiner l’état et les échecs

`health(store_id)` autorise le magasin et vérifie la base de données en suivant le même
chemin associé à la transaction que les outils de données. Ce n’est pas un point de terminaison
d’administration public et non authentifié. `schema(store_id)` renvoie les métadonnées des tables et des colonnes
visibles par le rôle restreint, et non le contenu des dossiers clients.

Exécutez les tests de protocole hors ligne avant de vous connecter aux services externes :

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py tests\test_stdio.py
```

Les tests exécutent chaque outil via le routage officiel du SDK et vérifient indépendamment le protocole
stdio brut. Ils ne certifient pas que la base de données en direct est prête.

## Exercice

Suivez le décorateur `sales_summary`, le schéma, la validation des arguments, la vérification du
principal, l’appel au dépôt et le résultat sérialisé. Depuis `solution`, exécutez le
test de requête invalide existant :

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_protocol.py -k invalid_or_unauthorized
```

Examinez son cas de plage de dates et confirmez que le test vérifie l’absence d’appels aux dépendances.
Comparez une erreur d’outil à une erreur de protocole pour une révision non prise en charge.

Vérifiez votre compréhension : une plage de dates invalide constitue une erreur d’outil ; une version de protocole
non prise en charge est rejetée à la limite du protocole avec `-32022`.

## Ce que vous avez appris

Le SDK fournit les mécanismes du protocole ; le code de l’application fournit des
opérations limitées et l’autorisation. [Précédent : conception de la base de données](../04-Database/README.md) |
[Suivant : développement d’outils](../06-Tools/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->