# Surveillance et observabilité

Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez CPython **3.13.17**, **mcp 2.3.0**, et l’Inspector facultatif **2.18.0**.
Commencez par la télémétrie déjà émise par
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) et [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Prévoyez 45 à 90 minutes, hors configuration et approvisionnement. Effectuez
[les tests](../08-Testing/README.md); l’exercice cloud facultatif nécessite également
une ressource Azure Monitor approuvée et un exportateur configuré séparément.

## Objectifs d’apprentissage

- Planifier l’intégration d’Application Insights.
- Concevoir des journaux structurés et respectueux de la confidentialité.
- Collecter des métriques de performance pertinentes.
- Configurer des alertes exploitables.
- Créer des tableaux de bord opérationnels.
- Établir des procédures de diagnostic des incidents.

## Observer le fonctionnement local implémenté

Le wrapper d’opération d’outil mesure le temps écoulé à l’aide d’une horloge monotone et
consigne un nom d’outil stable ainsi que la durée sur stderr. Les échecs attendus consignent un
type d’échec ; les adaptateurs de base de données et de fournisseur masquent les détails privés de la réponse dans
l’erreur destinée à l’outil. Le processus n’écrit jamais de diagnostics sur le canal
stdout de MCP.

`tool_finished` signifie que l’opération est terminée, **pas** qu’elle a réussi. Mettez-le en corrélation
avec `tool_failed` et le résultat de l’outil ; n’utilisez pas le nombre d’événements de fin
comme métrique de réussite. Un exportateur de production devrait enregistrer une étiquette
de résultat explicite à valeurs bornées et la corrélation de requête dans un même événement ou span.

L’outil de rapport écrit également un nombre de lignes assaini (`sales_summary row_count=N`)
sur stderr via le même journaliseur opérationnel. Il n’envoie pas de notifications de journal
du protocole, car la fonctionnalité de journalisation MCP est obsolète dans la version 2026-07-28.
Une requête qui fournit la clé de métadonnées `io.modelcontextprotocol/logLevel`
n’en reçoit toujours aucune, et rien ne modifie la journalisation opérationnelle ni ne crée
d’état de journalisation persistant.

Exécutez le test du protocole pour observer ce comportement. Il capture le stderr du serveur
et vérifie que stdout ne transporte que du JSON-RPC :

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Il s’agit de signaux opérationnels, et non d’un stockage durable d’événements adapté à l’audit ni
d’une preuve indépendante d’autorisation. N’incluez jamais de valeurs SQL, de prompts bruts,
de vecteurs, de jetons, de DSN, de données client ou de résultats d’outils sensibles dans la télémétrie.

## Ajouter Application Insights dans un exercice dédié

Un **exportateur** envoie la télémétrie d’une application vers un service d’observabilité.
Application Insights est le service Azure utilisé pour cet exercice facultatif.
Un **histogramme** regroupe les mesures par plages, ce qui permet de visualiser leur distribution.

Pour un environnement Azure approuvé, suivez les
[recommandations Azure Monitor OpenTelemetry pour Python](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python) actuelles.
Choisissez et épinglez une distribution Azure Monitor compatible dans une modification distincte
des dépendances soumise à revue, puis configurez-la une seule fois au démarrage du processus. Cette application locale
n’installe pas d’exportateur cloud et ne prétend pas avoir transmis de télémétrie.

1. Identifiez la ressource Application Insights approuvée et la politique
   de rétention et d’accès. Fournissez la configuration de l’exportateur via des paramètres de processus protégés.
1. Instrumentez l’entrée et la sortie des outils, l’acquisition depuis le pool, l’exécution SQL et les appels
   aux fournisseurs avec des spans parent/enfant. N’enregistrez pas les instructions de base de données ni les corps
   de requêtes contenant des valeurs sensibles.
1. Associez les événements locaux de résultat et de durée à des compteurs et histogrammes dotés
   d’étiquettes d’outil et de statut à valeurs bornées. Excluez les identifiants de magasin, de client et de produit des étiquettes de métriques.
1. Vérifiez la propagation du contexte lors des requêtes simultanées et des annulations ; aucun contexte
   utilisateur ou locataire ne doit rester associé à une connexion ou une tâche réutilisée.
1. Générez un succès synthétique, un refus d’accès à un magasin, un dépassement de délai et un échec de fournisseur.
   Vérifiez la réception, le masquage, l’échantillonnage et le comportement de vidage et d’arrêt.

Cet exercice nécessite d’installer et de configurer un exportateur et de vérifier
qu’Application Insights reçoit les événements. Suivez les API actuelles du
SDK ou de l’exportateur installé plutôt que de copier une instrumentation hypothétique.

## Choisir des métriques qui répondent aux questions opérationnelles

| Question | Signal | À vérifier avant de déclencher une alerte |
| --- | --- | --- |
| Les utilisateurs obtiennent-ils des rapports ? | Appels par outil et résultat et taux d’erreur | Nombre minimal de requêtes et télémétrie manquante |
| La base de données est-elle saturée ? | Attente du pool et durée des commandes | Nombre de réplicas, taille maximale du pool et limite de connexions à la base de données |
| La recherche ralentit-elle ? | Latence du fournisseur, erreurs 429 et durée des requêtes | Quota, taille du corpus de vecteurs et plan d’indexation |
| Une limite de sécurité est-elle sondée ? | Événements de refus liés aux magasins, jetons ou origines | Corrélation et faux positifs sans exposer de secrets |
| Une version a-t-elle provoqué une régression ? | Comparaison de la latence et des erreurs par révision | Composition des requêtes, fenêtre et taille d’échantillon similaires |

Un tableau de bord doit afficher le volume de requêtes, les erreurs, les percentiles de latence, l’attente
de la base de données, la limitation des requêtes par le fournisseur et la révision déployée. Distinguez une absence d’activité
d’une absence de télémétrie. Utilisez des valeurs de référence mesurées et des objectifs de niveau de service,
et non des seuils de pourcentage ou de latence inventés et copiés d’un exemple.

## Créer une procédure opérationnelle exploitable

Pour chaque alerte, consignez le service affecté, la gravité, le responsable, la requête de diagnostic,
la mesure d’atténuation sûre, la procédure d’escalade et la vérification du rétablissement.

En cas d’augmentation des erreurs d’outils, comparez leurs résultats aux échecs du pool ou du fournisseur.
En cas de réponses lentes, distinguez l’acquisition depuis le pool, le temps de base de données, le temps de génération des embeddings
et le temps de l’hôte ou de la passerelle. En cas de problème d’isolation, restreignez l’accès selon la
procédure approuvée et conservez des éléments de preuve assainis ; ne désactivez jamais RLS pour rétablir
la disponibilité.

Une défaillance de l’exportateur ne doit pas passer silencieusement pour une absence d’activité normale. Surveillez
les échecs d’exportation et de vidage indépendamment et définissez une politique bornée de mise en mémoire tampon et d’abandon.
Les identifiants d’audit et de surveillance doivent respecter le principe du moindre privilège et avoir une durée de conservation limitée.

## Exercice

Capturez localement un rapport réussi, un refus d’accès à un magasin et une défaillance de dépendance
sans enregistrer d’arguments privés. Ébauchez un tableau de bord et une règle d’alerte à partir
des champs de ces événements. Pour l’exercice cloud, observez les mêmes cas synthétiques
dans la ressource prévue.

Vérifiez votre compréhension : `tool_finished` inclut les opérations réussies et les
opérations échouées. Il ne peut pas servir à lui seul de compteur de réussites.

## Ce que vous avez appris

La télémétrie est utile lorsqu’elle préserve les limites des requêtes, la confidentialité et le sens
des résultats. [Précédent : déploiement](../10-Deployment/README.md) |
[Suivant : bonnes pratiques](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->