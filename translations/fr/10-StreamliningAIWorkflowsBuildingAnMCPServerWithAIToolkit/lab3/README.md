# Laboratoire 3 : Créer et déboguer un serveur météo

Publiez un outil météo typé, une ressource et un prompt avec le SDK MCP **2.3.0**,
puis examinez leur comportement via stdio et HTTP Streamable.
Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Niveau :** intermédiaire. **Durée :** 45 à 90 minutes, hors configuration, téléchargements
et mise à disposition des ressources cloud.

## Objectifs pédagogiques

- Déclarer des contraintes d’entrée et des sorties d’outil structurées.
- Distinguer les erreurs d’exécution d’un outil des erreurs de protocole JSON-RPC.
- Exposer une ressource et un prompt en plus d’un outil.
- Déboguer un serveur utilisant le protocole actuel sans la poignée de main héritée.
- Connecter un hôte de bureau compatible sans supposer la présence de fichiers Toolkit générés.

## Prérequis

Terminez le [Laboratoire 2](../lab2/README.md). Utilisez CPython **3.13.17**, éventuellement
debugpy **1.8.22**, et éventuellement Inspector **2.17.0** avec Node.js **26.14.0 LTS**.
Toutes les commandes d’installation et d’exécution figurent dans le [fichier README de l’exemple météo](code/weather_mcp/README.md).

## Examiner le serveur

Un **outil** MCP exécute une opération, une **ressource** fournit des données identifiées par
un URI et un **prompt** est un modèle de message réutilisable. Un schéma décrit
les champs et les contraintes qu’un client peut examiner avant d’appeler un outil.

Ouvrez [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` est la classe de serveur de haut niveau du SDK 2.x ; elle remplace le nom
`FastMCP` de la version 1.x. La fonction `get_weather` accepte un emplacement non vide
et de longueur limitée, et renvoie un modèle Pydantic `Weather`. Le SDK génère les schémas d’entrée
et de sortie et produit `structuredContent`.

L’outil renvoie des données pédagogiques déterministes plutôt qu’une prévision aléatoire.
Son champ `source` précise que le résultat ne correspond pas à la météo en temps réel. Les emplacements vides ou ne contenant que des espaces
déclenchent des erreurs ; une erreur n’est pas renvoyée sous forme de chaîne réussie.

La ressource `weather://guide` décrit cette limite. Le prompt `weather_report`
demande au modèle de la signaler. Répertoriez et appelez les trois types de capacités
avec Inspector ; ne confondez pas un modèle de prompt avec une instruction d’exécuter
automatiquement un outil.

## Exécuter et connecter

Suivez la [configuration de l’exemple](code/weather_mcp/README.md#install-and-run).
Le point d’entrée prend en charge `stdio`, `http` et l’alias `streamable-http`.
HTTP écoute sur `http://127.0.0.1:3001/mcp`, avec des vérifications explicites de Host/Origin,
des réponses JSON et des requêtes sans état.

Dans un Agent Builder Toolkit utilisant le protocole actuel, ajoutez ce point de terminaison en tant que serveur
MCP HTTP Streamable personnalisé et sélectionnez un déploiement de modèle disponible. Demandez :
`What does the Seattle weather fixture say, and is it a live forecast?`
Vérifiez que la réponse indique que les données sont synthétiques.

Si vous ne disposez pas d’un déploiement approuvé, ignorez Agent Builder et utilisez
Inspector ou les tests automatisés ci-dessous. L’exemple ne fournit pas de
profil de lancement Agent Builder automatique.

## Déboguer et vérifier

Utilisez la [configuration du code source d’Inspector et les commandes CLI](../inspector/README.md).
Découvrez le serveur, répertoriez les outils/ressources/prompts, appelez `get_weather`, lisez
`weather://guide` et récupérez `weather_report` avec un argument d’emplacement.
Examinez le contenu structuré de l’outil et les indications de cache disponibles. La
CLI d’Inspector peut omettre `resultType: "complete"` de l’enveloppe sur le fil.
Pour Seattle, attendez-vous à `temperature_c` 21, `condition` `Sunny`, et à un `source`
qui identifie le résultat comme un exemple pédagogique. Ces mêmes valeurs ne constituent pas une
prévision pour une quelconque ville.

Les [instructions de débogage de l’exemple](code/weather_mcp/README.md#debug-and-test)
ne démarrent debugpy que sur l’interface de boucle locale. Définissez un point d’arrêt dans `get_weather`, connectez
VS Code, puis appelez-le depuis votre client. Le démarrage d’un processus de débogueur ne
prouve pas qu’un hôte visuel s’est connecté.

Depuis l’environnement de validation à la racine du module, exécutez :

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Il s’agit de véritables routes du SDK, et non d’appels à la seule fonction Python. Les tests couvrent
les métadonnées actuelles et les en-têtes de routage, les ressources/prompts, les entrées invalides,
l’erreur de ressource manquante `-32602` et les requêtes HTTP indépendantes sans
initialisation ni ID de session.

## Vérifier et résoudre les problèmes

Pourquoi exposer à la fois un outil et une ressource ? L’outil renvoie une observation
structurée pour un emplacement ; la ressource explique comment l’interpréter. Le
prompt est un modèle et n’appelle pas lui-même l’outil. Un emplacement vide est
une erreur, pas une prévision.

Si le port HTTP est occupé ou si Inspector ne peut pas se connecter, arrêtez l’autre processus à l’écoute
et vérifiez l’URL et le transport dans le
[guide de dépannage de l’exemple](code/weather_mcp/README.md#troubleshooting).

Vous avez exploré les trois types de capacités et leurs limites. Revenez à
[la leçon précédente : Laboratoire 2](../lab2/README.md), ou passez au
[Laboratoire 4 : Automatiser un flux de développement](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->