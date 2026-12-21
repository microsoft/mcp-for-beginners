# Vérifier les exemples Python du module 03

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilisez CPython **3.13.17** et le SDK Python MCP **2.3.0**.

## Ce que vous apprendrez

Utilisez cette référence facultative de niveau intermédiaire avec
[Tests et débogage](../../08-testing/README.md).
Elle fait partie de l'estimation de 45 à 90 minutes de cette leçon, hors configuration.
Vous exécuterez les vérifications des exemples Python et distinguerez le trafic MCP réel des
réponses simulées du fournisseur.

## Prérequis

Terminez [Premier serveur Python](../../01-first-server/solution/python/README.md)
et lisez le [Module 02](../../../02-Security/README.md) avant les exemples d'autorisation.
Pour réviser les clients, les outils et les transports, consultez
[Concepts fondamentaux](../../../01-CoreConcepts/README.md). Commencez à la racine du dépôt
avec l'environnement virtuel de la leçon du premier serveur activé. Exécutez
`python --version` pour confirmer l'interpréteur.

## Fonctionnement des vérifications

Un *fixture* prépare un test et effectue le nettoyage ensuite. Ces fixtures démarrent
des serveurs sur la machine locale et génèrent des clés de signature temporaires. Le fournisseur
de modèle est simulé ; les requêtes aux serveurs MCP sont réelles. Vous n'avez pas besoin
d'un compte cloud ni d'un jeton d'accès.

## Exécuter la suite

### Étape 1 : Installer les paquets de test

Dans votre environnement actif, exécutez :

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### Étape 2 : Exécuter les deux ensembles de tests

Passez les deux répertoires à pytest pour vérifier les exemples et la calculatrice :

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

Une exécution réussie se termine par le décompte `passed` de pytest et aucune défaillance. Si
pytest ne peut pas importer un paquet, utilisez `python -m pip --version` pour vérifier
l'environnement avant de répéter l'étape 1. Si un test échoue, relancez l'étape 2 avec
`-x` pour vous arrêter au premier échec et voir son nom.

## Couverture par racine d'exemple

Tous les chemins ci-dessous sont relatifs à `03-GettingStarted`. Pour la terminologie des jetons
(JWT et clés publiques utilisées pour en vérifier un), consultez
[Authentification simple](../../11-simple-auth/README.md).
MRTR signifie [requête à allers-retours multiples][mrtr] : le
serveur peut demander davantage d'informations à son client.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Racine d’exemple | Couverture |
| --- | --- |
| `01-first-server/solution/python` | Découverte, les deux outils et un modèle |
| `02-client/solution/python` | Client lancé depuis un autre répertoire que le sien ; recherche de code facultative via stdio |
| `03-llm-client/solution/python` | Résultat de l’outil renvoyé à un modèle simulé |
| `05-stdio-server/solution/python` | Quatre outils et arguments non valides |
| `06-http-streaming/solution/python` | Progression, routage et en-têtes HTTP |
| `10-advanced/code/python` | Définitions des outils, validation et client |
| `11-simple-auth/code/basic/python` | Vérification du jeton et `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Signature du jeton ; aucun serveur MCP |
| `11-simple-auth/solution/python` | Vérification du jeton et `Admin.Write` |
| `16-foundry-toolbox/python` | En-tête Bearer, liste des outils et métadonnées d’approbation avec un substitut local ; pas d’Azure |
| `samples/python` | Outils de calcul, division par zéro et client |

Certains exemples partagent des fonctions d'aide : les deux exemples d'authentification utilisent les mêmes
vérifications de jeton.
Exécutez les deux chemins à l'étape 2 pour tester le code partagé ainsi que
la calculatrice. La suite compile également des extraits Python de certaines leçons
et exécute hors ligne l'exemple de test et la calculatrice Toolkit.

## Vérifications du protocole et de la sécurité

La découverte demande à un serveur ce qu'il prend en charge. Les clients épinglent `mode="2026-07-28"`,
envoient un véritable `server/discover` avec
`client.session.send_discover("2026-07-28")`, valident `DiscoverResult`, puis
l'adoptent. Dans ce SDK, `session.discover()` seul renvoie le résultat synthétique
mis en cache et installé par le mode épinglé. Le repli automatique vers l'ancien mécanisme et un
résultat synthétique ne prouvent pas la prise en charge de la version moderne.
D'autres tests inspectent directement les messages. Ils vérifient le type de résultat,
la possibilité de réutiliser les résultats, si les listes d'outils répétées conservent le
même ordre et si une version non prise en charge renvoie `-32022`.
Les tests exercent les outils, les ressources et les modèles de ressources. Ces
serveurs ne proposent pas d'invites.

Les vérifications HTTP exigent des POST avec des métadonnées de version/méthode/nom correspondantes et sans
initialisation héritée, en-têtes de session ni flux GET autonome.
Les tests d'autorisation distinguent les identifiants manquants ou non valides (401)
des identifiants sans autorisation pour l'opération (403). Ils vérifient également
les signatures, l'expiration, ainsi que l'émetteur et le destinataire prévu du jeton.
Les tests MRTR utilisent [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), un serveur
d'élucidation réservé aux tests, à la place des exemples d'échantillonnage supprimés. Ils exercent
de vrais appels stdio et HTTP, l'approbation/le refus/l'annulation, la falsification, l'expiration,
la modification des arguments, le rejet de la poursuite entre outils et entre appelants, ainsi que
la relecture identique. Le test du sujet authentifié utilise toujours le véritable vérificateur JWT
de la solution d'authentification.

## Limites

La suite ne vérifie ni un véritable fournisseur de modèle, ni la connexion, ni le déploiement.
Le fixture de test conserve les enregistrements en mémoire ; un redémarrage entraîne la perte de ces données.
L'état scellé n'empêche pas une relecture identique de créer un autre
enregistrement. Les mutations en production nécessitent une idempotence durable liée à l'appelant et
une autorisation par opération. Le fixture n'est pas un exemple de déploiement.

Pour approfondir : [tests officiels du SDK](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
et [autorisation](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Vérifiez votre compréhension

Si un test de client de modèle réussit, quel chemin a-t-il vérifié ? Le modèle simulé
peut demander un outil et recevoir son résultat par l'intermédiaire d'un client et d'un
serveur MCP réels. Il n'a pas testé votre compte de fournisseur en production.

## Résumé et prochaine étape

Vous pouvez utiliser les vérifications locales pour exercer les outils, les transports et l'autorisation
sans envoyer de données à un fournisseur. Retournez à
[Tests et débogage](../../08-testing/README.md) pour concevoir votre propre vérification.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->