# Observer un point de terminaison hébergé sans présumer de sa révision

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Le laboratoire de migration local valide le comportement du cours en juillet. Un service hébergé est
une observation distincte, pas une garantie. Ces captures datées montrent le point de terminaison public
[MCP de Microsoft Learn](https://github.com/MicrosoftDocs/mcp) répondant à
un client SDK. Aucun outil n’a été appelé, aucun identifiant n’a été fourni et aucune ressource payante
n’a été utilisée.

## Observé le 5 décembre 2026

Client : Python 3.13.14, `mcp==2.3.0`, Windows. Point de terminaison :
`https://learn.microsoft.com/api/mcp`.

| Début UTC | Mode et éléments probants | Résultat | Ce que cela prouve |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Modern requis](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), une requête `server/discover` avec le `_meta` de juillet | HTTP 200 contenant `-32601` JSON-RPC : `Method 'server/discover' is not available.` Le client se termine avec le code 1 et n’envoie aucun `initialize`. | Cette sonde n’a pas établi la prise en charge de juillet. Une réponse HTTP réussie ne signifie pas à elle seule que l’appel RPC a réussi. L’erreur seule ne permet pas d’identifier une révision plus ancienne. |
| 01:47:56.823829 | [Ancienne version explicite](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), une connexion distincte avec `initialize`, `notifications/initialized` et `tools/list` | La négociation a demandé 2025-11-25 et le serveur a sélectionné **2025-06-18**. L’unique page du catalogue répertoriait `microsoft_docs_search`, `microsoft_code_sample_search` et `microsoft_docs_fetch`, sans curseur suivant. | La connexion capturée a utilisé 2025-06-18. Le listage des outils n’établit pas leur exécution, le comportement de juillet, la livraison des notifications ni la prise en charge des extensions. |

L’échec du mode moderne est un cas non pris en charge attendu pour cette observation datée,
et non une autorisation de rétrograder silencieusement. La seconde commande ci-dessous est un choix de compatibilité
explicite et distinct. Une réponse HTTP 401 ou 403 signale un échec d’autorisation,
et non la preuve d’un protocole plus ancien ; l’observateur lève une exception au lieu d’enregistrer une
observation réussie en mode ancien.

Il s’agit de trames JSON-RPC décodées et d’observations des statuts HTTP, et non d’une capture
de paquets. Les enregistrements `event` sont des notes de l’enregistreur. Le SDK ancien a également tenté son
entretien du transport ; deux enregistrements de statut HTTP 405 n’ont aucune méthode RPC et
n’identifient pas une révision du protocole. Aucune des deux traces n’enregistre d’identifiants HTTP,
de cookies ni de handles de session.
Les instructions du serveur et les descriptions des outils dans la capture sont des données non fiables,
et non des instructions destinées au lecteur ni une autorisation d’appeler des outils.

## Reproduire délibérément

Le laboratoire habituel et la CI restent hors ligne. Après la
[configuration Python](../solution/python/README.md#prerequisites-and-setup), exécutez depuis
`03-GettingStarted/20-migrate-legacy-peer/solution/python` :

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

Pour l’observation ci-dessus, attendez-vous au code de sortie **1**, à `Wire evidence: unproven`,
et à l’erreur de découverte. Ne réessayez pas automatiquement en mode ancien. Pour effectuer délibérément une
observation indépendante en mode ancien :

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Attendez-vous au code de sortie **0** et à
`Wire evidence: legacy (initialize negotiated 2025-06-18)` pour la version du service capturée.
Les réponses futures peuvent différer. Les deux commandes ont une limite globale de 45 secondes
et enregistrent les horodatages UTC, les versions du client et les trames. L’observateur
utilise un point de terminaison public fixe, ne propose aucune option d’identifiant et aucun chemin `tools/call`.
Sans `--live`, il échoue avant de se connecter ou d’écrire une observation.

Conservez un nouveau fichier daté lors d’une nouvelle vérification ; ne remplacez pas les captures historiques
pour faire réussir un test. Classez tout résultat modifié à partir des éléments probants du protocole.

## Vérifier hors ligne

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` utilise des pairs en boucle locale pour vérifier le refus, le listage explicite en mode ancien,
les échecs d’autorisation et l’activation explicite de l’accès en direct. Il lit également les captures validées dans le dépôt
et prouve qu’**aucune des deux** ne satisfait `require_modern`. Ces vérifications s’exécutent
dans la CI des exemples sans envoyer de requête à Microsoft Learn. Elles protègent l’interprétation
des éléments probants datés, et non la disponibilité continue du service en direct.

## Limites

- Les deux exemples hébergés de Foundry Toolbox restent **NON VÉRIFIÉS** : aucun point de terminaison de projet
  ni identifiant réel n’a été utilisé. Voir [la leçon 3.16](../../16-foundry-toolbox/README.md)
  et [la leçon avancée sur Foundry](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- Il s’agit du client Python face à un seul serveur distant public, et non d’une certification d’Inspector,
  de VS Code, d’un navigateur, d’un locataire authentifié ou de plusieurs hôtes.
- La présence de `listChanged` ne prouve pas qu’une notification a été livrée.
  Les tâches, les applications, l’autorisation et l’exécution des outils n’ont pas été testées à distance.
- [L’observation du 3 décembre](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  est conservée à titre d’historique ; ces captures ajoutent des éléments probants reproductibles sans
  modifier la cible de juillet du cours.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->