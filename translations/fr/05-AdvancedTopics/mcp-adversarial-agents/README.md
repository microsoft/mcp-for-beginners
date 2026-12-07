# Raisonnement contradictoire multi-agents avec MCP

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilisez Python **3.13.17**, `mcp` **2.3.0** et `openai` **3.44.0**, épinglés dans
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Étape 5 · Avancé · Durée estimée : 60–120 minutes**, hors configuration, téléchargements
et mise à disposition des ressources cloud. Terminez le [Module 09](../../09-CaseStudy/README.md)
et préparez l'[environnement de test local](../README.md#run-and-validate).
Ici, contradictoire signifie que les agents examinent délibérément des arguments opposés ;
cela ne leur donne pas la permission de contourner les protections des outils.
Une référence est une approche de comparaison, par exemple répondre aux mêmes questions
avec un seul agent, à laquelle vous comparez le débat.

## Objectifs pédagogiques

- Attribuer à des agents indépendants des rôles de raisonnement opposés sur des éléments MCP partagés.
- Préserver la provenance tout en gardant séparées les conversations de chaque agent.
- Ajouter une étape de jugement limitée qui rend compte de l'incertitude.
- Distinguer l'accord issu du débat de l'exactitude et appliquer la politique des outils de manière centralisée.

## Découvrir l'exemple

La [fonction de débat](../../../../05-AdvancedTopics/samples/debate.py) utilise le SDK actuel du fournisseur et un
`Client` officiel. Elle récupère les mêmes éléments en lecture seule via
`route_query`, puis les envoie à deux appels Responses indépendants :

| Rôle | Instruction |
| --- | --- |
| Pour | Défendre l'affirmation en citant la source et en précisant l'incertitude |
| Contre | Réfuter l'affirmation en utilisant les mêmes éléments |
| Juge | Comparer les deux arguments aux éléments ; un accord n'est pas une preuve |

`asyncio.TaskGroup` limite les deux tâches d'argumentation parallèles et annule la
tâche sœur si l'une échoue. Un troisième appel distinct au fournisseur évalue les résultats.
Chaque argument est limité à 400 jetons en sortie ; le juge, à 500 jetons.
Il n'y a ni création récursive d'agents ni boucle de débat sans limites.

Les éléments proviennent du jeu de données synthétiques explicite dans
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Ils ne sont pas présentés comme
des données météorologiques en direct ni comme solution de remplacement en cas d'échec du fournisseur. Pour un exercice de recherche en direct,
remplacez-les délibérément par le
[serveur de recherche testé](../web-search-mcp/README.md), en conservant les URL et les dates.

## Exécuter et tester

Depuis `05-AdvancedTopics` :

```powershell
python -m pytest tests\test_providers.py -q
```

Le test appelle `debate` avec un client MCP moderne réel et un fournisseur simulé.
Il vérifie les éléments partagés, les rôles opposés, les appels distincts,
les données fournies au juge, les budgets de sortie et la gestion des échecs. Le
[pont Foundry](../mcp-foundry-agent-integration/README.md) fournit le modèle de
déploiement et d'identifiants pour une application hôte en direct.

Pour lancer un débat depuis cet hôte, fournissez le client du fournisseur configuré,
`Client(..., mode="2026-07-28")`, le nom du déploiement et une affirmation délimitée.
Gardez les identifiants du fournisseur en dehors des invites et des arguments des outils.
Les tests locaux ne couvrent pas les débats en direct avec des modèles et n'établissent pas
d'amélioration de la qualité ni le comportement de facturation cloud. Leur évaluation nécessite des identifiants
et un jeu de données d'évaluation.

## Limites et sécurité

Deux agents peuvent partager la même prémisse erronée. Un juge peut préférer une prose fluide
aux éléments probants. Évaluez cette approche par rapport à une référence à agent unique en utilisant
des questions dont les réponses sont connues, des vérifications de citations et une revue humaine. Mesurez aussi
la latence et le coût supplémentaires, ainsi que le taux d'erreur.

L'accès aux outils reste une décision de politique de l'hôte/serveur. Les rôles opposés ne donnent pas
la permission d'exécuter du code, de consulter des ressources privées ou de contourner les approbations.
Cet exemple n'expose délibérément aucun outil d'exécution arbitraire de code.
Le texte récupéré reste une donnée non fiable, même lorsque les deux agents le citent.

MCP ne dispose pas d'une session de protocole qui partage implicitement l'historique des agents. Cette
fonction envoie un ensemble explicite d'éléments à des appels distincts au fournisseur.
Si vous conservez des artefacts de débat, associez les identifiants au principal authentifié,
limitez la durée de conservation et réautorisez les lectures.

## Exercice

Créez un petit jeu d'évaluation contenant des affirmations ambiguës et fausses. Comparez
les résultats d'un agent unique, du débat et de la revue humaine. Ajoutez un cas d'échec du fournisseur
et vérifiez que l'application signale l'échec au lieu de fabriquer un
argument ou de déclarer un consensus.

## Vérification et récapitulatif

Si les deux agents sont d'accord, l'affirmation est-elle prouvée ? Non. Ils peuvent partager une prémisse erronée
ou des éléments trompeurs. Vérifiez les sources de manière indépendante et comparez le débat
à une référence ; l'hôte applique toujours les mêmes autorisations d'outils.

## Étape suivante

**Précédent :** [fonctionnalités du protocole](../mcp-protocol-features/README.md) ·
**Suivant :** retournez à l'[index des sujets avancés](../README.md) pour choisir un autre sujet.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->