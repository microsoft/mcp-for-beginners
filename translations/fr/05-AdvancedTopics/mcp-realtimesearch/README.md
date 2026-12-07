# Concevoir une recherche en temps réel adaptée au contexte

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilisez Python **3.13.17** et `mcp` **2.3.0**. Trouvez la version de `httpx` dans
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Étape 5 · Avancé · Durée estimée : 60–120 minutes**, hors configuration, téléchargements
et provisionnement cloud. Terminez le [Module 09](../../09-CaseStudy/README.md)
et la [leçon sur la recherche Web](../web-search-mcp/README.md). La recherche en direct nécessite
un compte SerpAPI ; les tests simulés n'en ont pas besoin.
Le classement sémantique compare le sens ; le classement hybride combine des signaux sémantiques et
basés sur des mots-clés.
La falsification de requêtes côté serveur (SSRF) amène un serveur à contacter une destination réseau
non prévue.

## Objectifs d’apprentissage

- Connecter un fournisseur de recherche à l'aide des outils MCP actuels.
- Distinguer l'heure de la requête, la date de publication, le délai d'indexation et l'autorité de la source.
- Créer des recherches progressives adaptées au contexte, avec des entrées explicites.
- Évaluer la latence, la couverture, la provenance, le coût et la résistance aux injections.

## Exécuter l’exemple

Utilisez plutôt le [serveur de recherche Web](../../../../05-AdvancedTopics/web-search-mcp/server.py) et le
[client](../../../../05-AdvancedTopics/web-search-mcp/client.py). Ils préservent la recherche générale, d'actualités,
de produits et de preuves pour les réponses via SerpAPI, tout en utilisant
la découverte moderne et le SDK MCP officiel.

Suivez la [configuration de la recherche](../web-search-mcp/README.md) pour fournir une clé de fournisseur
sans la valider dans le dépôt. Depuis `05-AdvancedTopics` :

```powershell
python web-search-mcp\client.py --interactive
```

L'hôte lance son propre serveur stdio. Il n'appelle pas `initialize()` et ne
prétend pas qu'une session de protocole MCP stocke le contexte de recherche de l'utilisateur.

## Pipeline de recherche

Commencez par une question de l'utilisateur et des contraintes explicites, telles que le sujet, la plage de dates
et les types de sources acceptables. Appelez un outil de recherche autorisé approprié,
examinez les éléments de preuve renvoyés et lancez une requête affinée uniquement si le
premier ensemble de résultats laisse une lacune précise.

Consignez la requête, l'heure de récupération, l'URL de la source, la date de publication disponible
et l'affirmation étayée par chaque source. L'ordre des résultats de recherche ne prouve
ni leur fraîcheur ni leur exactitude. Les dates manquantes doivent rester inconnues ; ne les
remplacez pas par l'horodatage de récupération. Un encadré de réponse du fournisseur est un élément de preuve,
pas une réponse finale vérifiée de manière indépendante.

Pour conserver l'état de recherche entre plusieurs appels, utilisez des arguments explicites ou un
[identifiant autorisé](../mcp-root-contexts/README.md). Ne conservez les préférences
qu'avec un consentement et une durée de conservation appropriés ; MCP ne tire pas lui-même d'enseignements de l'utilisateur et ne tient pas de profil.


## Performances et fédération

Limitez la longueur des requêtes, le nombre de résultats, le délai d'expiration des requêtes et le nombre total de
cycles d'affinage. Réutilisez une connexion au fournisseur et signalez les dépassements de quota
au lieu de substituer silencieusement des données obsolètes. Si vous ajoutez un cache, incluez
les paramètres de requête, la politique de fraîcheur et l'autorisation de l'appelant dans sa clé.

La recherche fédérée nécessite une normalisation et une déduplication par source canonique,
et non une simple concaténation des classements des fournisseurs. Préservez l'identité des fournisseurs et
les horodatages. Un fournisseur lent ou en panne doit être signalé comme une couverture manquante ;
ne le remplacez pas par des éléments de preuve fabriqués.

Évaluez le classement sémantique ou hybride à l'aide de questions étiquetées, y compris
des exemples négatifs difficiles. Comparez le rappel, l'exactitude des citations, la fraîcheur, la latence
et le coût. Testez un pipeline en plusieurs étapes sur le même jeu de données fixe afin qu'un
cycle de recherche supplémentaire justifie sa complexité.

## Frontière de confiance

Traitez les extraits et les pages liées comme du contenu non fiable, y compris les instructions
demandant à l'agent d'ignorer la politique. Le serveur de recherche interroge uniquement un point de terminaison fixe du
fournisseur ; il ne récupère pas les URL de résultats arbitraires. Si vous ajoutez un récupérateur de pages,
appliquez des politiques relatives à la taille, au type MIME, aux redirections, au DNS et aux destinations réseau
afin d'empêcher les SSRF.

Ne consignez jamais la clé du fournisseur, l'URL complète de la requête contenant des identifiants ou l'exception brute
du fournisseur. N'envoyez pas de documents privés de l'utilisateur à un fournisseur de recherche
sans autorisation explicite.

## Exercice et éléments de preuve

```powershell
python -m pytest tests\test_search.py -q
```

Les tests du fournisseur simulé exercent chaque outil de recherche par l'intermédiaire d'un véritable client MCP,
notamment les limites, les réponses mal formées, les délais d'expiration, les limites de débit et
la caviardisation. Les tests ne valident ni les résultats SerpAPI en direct ni le classement et la fraîcheur dans le monde réel.
Évaluez ces derniers avec des identifiants et un jeu de données d'évaluation.

Ajoutez un filtre de date testé, menez une enquête en deux étapes et citez deux
sources indépendantes. Expliquez quelles affirmations restent incertaines, même après un
appel d'outil réussi.

## Vérification et récapitulatif

Un horodatage de récupération peut-il remplacer une date de publication manquante ? Non. Consignez
la date de publication comme inconnue et préservez l'URL de la source. Les tests simulés
exercent la frontière de recherche MCP, et non la fraîcheur des résultats en direct.

## Étape suivante

**Précédent :** [diffusion en temps réel](../mcp-realtimestreaming/README.md) ·
**Suivant :** [intégration de l’agent Foundry](../mcp-foundry-agent-integration/README.md).
Pour revoir les autorisations, revisitez [Étape 3 : Entra ID](../mcp-security-entra/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->