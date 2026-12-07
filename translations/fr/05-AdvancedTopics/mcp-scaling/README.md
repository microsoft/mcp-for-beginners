# Mettre à l’échelle une application MCP sans état

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Les exemples exécutables utilisent Python **3.13.17**, `mcp` **2.3.0**, et les
[dépendances épinglées](../../../../05-AdvancedTopics/requirements.txt) du module.

**Étape 5 · Avancé · Durée estimée : 60–120 minutes**, hors configuration, téléchargements
et provisionnement cloud. Terminez le [Module 09](../../09-CaseStudy/README.md)
et préparez l’[environnement de test local](../README.md#run-and-validate).
La mise à l’échelle augmente la capacité en ajoutant des ressources ou des copies du service (réplicas).
Par exemple, la latence p95 est le temps de réponse auquel ou en dessous duquel 95 % des
requêtes mesurées ont été traitées.
La durée de vie (TTL) est l’intervalle pendant lequel un résultat mis en cache peut être réutilisé.
Une opération idempotente peut être répétée sans produire d’effet supplémentaire.
Les événements envoyés par le serveur (SSE) transportent des événements du serveur via HTTP. JSON-RPC est le
format de message utilisé pour les requêtes et les réponses.

## Objectifs d’apprentissage

- Mettre à l’échelle les réplicas sans dépendre de l’état des connexions MCP.
- Limiter le CPU, les E/S, la concurrence et le coût des fournisseurs.
- Utiliser des indications de cache sans franchir les limites d’autorisation.
- Concevoir la gestion des défaillances et mesurer le débit et la latence de queue.

## Commencer par le protocole réel

Utilisez [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py). Il expose un outil arithmétique,
utilise Streamable HTTP et
se lie uniquement à l’interface de bouclage avec des vérifications de Host et Origin.

Depuis `05-AdvancedTopics` :

```powershell
python samples\http_server.py
```

Le serveur écoute sur `http://127.0.0.1:8000` et reste actif jusqu’à ce que vous
appuyiez sur Ctrl+C. Un processus en cours d’exécution ne démontre pas à lui seul la mise à l’échelle. Si le
port est déjà utilisé, arrêtez l’autre service local ou choisissez un port libre dans
une copie de l’exemple avant de réessayer.

Il s’agit d’une **configuration locale** utilisant des données publiques, et non d’un déploiement authentifié.
Pour les charges de travail protégées, commencez par l’
[exemple OAuth](../mcp-oauth2-demo/README.md) et les
[exigences de sécurité](../mcp-security/README.md) avant d’exposer un service.

## Mise à l’échelle horizontale et verticale

Chaque requête actuelle transporte la version du protocole et les capacités du client ;
il n’y a pas de poignée de main d’initialisation ni de `Mcp-Session-Id`. Les réplicas sans état
peuvent traiter des requêtes indépendantes. La découverte ne crée pas de session persistante,
et les listes de catalogues ne varient pas selon la connexion.

Conservez l’état de l’application dans un service partagé autorisé, référencé par des
identifiants explicites générés par le serveur. La
[configuration de contexte](../../../../05-AdvancedTopics/samples/advanced_server.py) stocke délibérément ses
identifiants à courte durée de vie dans un seul processus : elle illustre la propriété et l’expiration,
**pas** un stockage distribué. Le placer derrière un répartiteur de charge sans
remplacer ce stockage rendrait les identifiants indisponibles sur les autres réplicas.

Pour la mise à l’échelle verticale, réutilisez les connexions aux fournisseurs, rendez les E/S sensibles à l’annulation,
évitez de bloquer la boucle d’événements et limitez le travail par appel. Le serveur de recherche
réutilise un seul client HTTP ; `stream_observations` n’accepte que 1 à 10 enregistrements.
Utilisez un pool de travailleurs à capacité limitée pour les tâches gourmandes en CPU plutôt que de créer un nombre illimité de
tâches.

## Mise en cache

La découverte, les listes et les lectures de ressources incluent `ttlMs` et `cacheScope`.
Respectez une durée de vie nulle et la distinction entre les données publiques et privées du cache.
Les clés de cache du contenu protégé doivent inclure le contexte d’autorisation et les
paramètres pertinents ; un URI partagé ne suffit pas.

Renvoyez les outils dans un ordre stable et invalidez délibérément les données mises en cache.
Ne mettez jamais en cache un délai d’attente dépassé en amont ou un échec d’autorisation comme s’il s’agissait d’un résultat vide
et réussi. Respectez les exigences de fraîcheur et de licence des fournisseurs.

## Fiabilité et observabilité

Définissez des délais de bout en bout et des délais d’attente par fournisseur. Limitez les tentatives, ajoutez une gigue
si nécessaire et exigez l’idempotence au niveau de l’application pour les effets secondaires réessayés.
Une réponse interrompue ne prouve pas qu’une opération n’a pas été exécutée.
Les identifiants d’événement SSE et la redélivrance de `Last-Event-ID` ne font pas partie du transport
actuel ; relancez une requête appropriée avec un nouvel ID JSON-RPC.

Mesurez le débit de requêtes, le taux d’erreur, la profondeur de la file d’attente, l’utilisation des ressources et la latence p50/p95/p99.
Excluez les jetons et les données privées des outils de la télémétrie. Distinguez
les échecs d’admission, les défaillances des fournisseurs et les erreurs de protocole.

## Exercice et éléments probants

```powershell
python -m pytest tests\test_advanced.py tests\test_search.py -q
```

Il s’agit de vérifications fonctionnelles, pas d’un test de capacité. Concevez un test de charge
avec une charge de travail fixe, une limite de concurrence, une latence cible et un budget d’échec.
Exécutez-le sur deux réplicas protégés et un magasin de contexte partagé. Les vérifications locales
ne démontrent ni une charge distribuée, ni une mise à l’échelle automatique, ni un basculement cloud ; ces éléments
nécessitent un déploiement provisionné et des mesures.

## Vérification et récapitulatif

Deux réplicas peuvent-ils partager en toute sécurité les identifiants de contexte de cette configuration telle quelle ? Non.
Les identifiants résident dans un seul processus. Un déploiement à plusieurs réplicas nécessite un
magasin partagé autorisé, des vérifications à chaque utilisation et des mesures de capacité plutôt que
de supposer que les tests fonctionnels établissent un objectif de débit.

## Et ensuite

**Précédent :** [appeler un modèle directement](../mcp-sampling/README.md) ·
**Suivant :** [sécurité](../mcp-security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->