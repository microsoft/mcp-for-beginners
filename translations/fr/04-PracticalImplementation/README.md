# Mise en œuvre pratique

[![Générer, tester et déployer des applications MCP](../../../translated_images/fr/05.64bea204e25ca891.webp)](https://youtu.be/vCN9-mKBDfQ)

Utilisez le code source versionné ci-dessous si la vidéo présente une ancienne syntaxe du SDK.

Ce chapitre transforme les concepts MCP en outils, ressources, invites et
clients fonctionnels. Commencez par un exemple local, testez le comportement de son protocole, puis
examinez les contrôles supplémentaires requis pour un déploiement à distance.

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** intermédiaire. **Durée de pratique estimée :** 60–120 minutes,
hors configuration, téléchargements et approvisionnement cloud.

## Avant de commencer

Terminez d'abord les leçons sur les [tests](../03-GettingStarted/08-testing/README.md) et le
[déploiement](../03-GettingStarted/09-deployment/README.md).
Vous devriez être capable d'exécuter un serveur local, d'utiliser un client pour appeler un outil et
d'expliquer pourquoi l'accès à distance nécessite une authentification et une autorisation. Choisissez
un langage que vous savez lire ; vous n'avez pas besoin d'installer tous les environnements d'exécution.

Un **SDK** (kit de développement logiciel) est un ensemble de bibliothèques permettant de créer
des logiciels. **stdio** (entrée/sortie standard) permet à un client d'échanger des messages
avec un processus qu'il démarre. Un **cache** stocke un résultat en vue d'une éventuelle réutilisation ;
les métadonnées du cache indiquent au client si et pendant combien de temps il peut le réutiliser. Une
**passerelle** se trouve entre un client et un serveur et peut vérifier ou acheminer les requêtes
réseau.

## Objectifs d'apprentissage

À la fin de cette leçon, vous serez capable de :

- Mettre en œuvre des fonctionnalités MCP avec un SDK officiel.
- Déboguer et tester des interactions réelles entre client et serveur.
- Créer des outils, des ressources et des invites réutilisables.
- Concevoir un workflow qui combine plusieurs outils.
- Expliquer la pagination, la gestion des échecs et les limites du déploiement à distance.

## Mise en pratique : choisir un exemple

1. Choisissez une ligne et suivez ses instructions de configuration et de test. Python est un
   bon point de départ si vous souhaitez voir un serveur et un client fonctionner ensemble.
2. Repérez un outil enregistré et suivez ses entrées jusqu'à l'appel du client
   et au résultat. Trouvez ensuite une ressource ou une invite, si cet exemple en expose une.
3. Exécutez un test d'entrée invalide dans les tests de l'exemple. Déterminez si l'échec
   est une erreur de validation, une erreur d'outil ou un problème de connexion.
4. Revenez ici pour l'exercice et le questionnaire ci-dessous.

Les fichiers README des exemples utilisent des commandes PowerShell ; exécutez-les depuis les
répertoires indiqués. La configuration et les dépendances varient selon le langage.

| Exemple | Cible du SDK | Cible de l'environnement d'exécution | Sujet |
| --- | --- | --- | --- |
| [C#](samples/csharp/README.md) | `ModelContextProtocol` `2.4.1` | .NET SDK `10.0.404` | Serveur HTTP et orchestration locale Aspire |
| [Java](samples/java/containerapp/README.md) | Java SDK `2.2.0`, Spring AI `2.1.0` | JDK `25.0.5.1+2`, Maven `3.9.16` | Intégration Spring et limites des fournisseurs |
| [JavaScript](samples/javascript/README.md) | Serveur/client modulaire `2.4.0` | Node.js `26.14.0` | Outil de complétion, modèle de ressource, événements |
| [TypeScript](samples/typescript/README.md) | Serveur/client modulaire `2.4.0` | Node.js `26.14.0` | Équivalent typé et tests partagés du protocole |
| [Python](samples/python/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Outils, ressources, invites, client complet |
| [Pagination](pagination/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Pages de catalogue limitées et curseurs validés |
| [Mise en cache](caching/README.md) | `mcp` `2.3.0` | CPython `3.13.17` | Indications `ttlMs` et `cacheScope`, modes de cache, magasins partagés |

Il s'agit de cibles de validation, et non d'une garantie que chaque hôte ou
service externe prend en charge cette révision. Les versions des SDK et les révisions du protocole
sont des numéros différents. Suivez les instructions et les éléments justificatifs propres à chaque exemple.

Les outils de complétion Node et Python utilisent `demo-model` et des réponses simulées.
Ils n'appellent aucun fournisseur et ne démontrent ni la qualité réelle d'un modèle, ni sa latence, ni sa consommation de jetons.
Les tests injectent les limites des fournisseurs, le cas échéant ; les appels cloud
réels font l'objet de vérifications distinctes.

Références officielles :

- [Présentation des SDK](https://modelcontextprotocol.io/docs/sdk)
- [SDK C#](https://github.com/modelcontextprotocol/csharp-sdk)
- [SDK Java](https://github.com/modelcontextprotocol/java-sdk)
- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk)
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk)
- [Spécification actuelle](https://modelcontextprotocol.io/specification/2026-07-28/)

## Mettre en œuvre les primitives du serveur

Les **ressources** exposent du contexte via des URI. Listez les ressources ou les modèles de ressources,
puis lisez une URI spécifique. L'exemple Python expose `models://` et un
modèle `greeting://{name}`. L'accès aux ressources nécessite toujours une autorisation lorsque
les données ne sont pas publiques.

Les **invites** fournissent des messages réutilisables qu'une application peut présenter à un
modèle. L'invite Python `review_code` insère le code fourni dans une demande de révision ;
elle n'exécute pas le code et n'effectue pas elle-même la révision.

Les **outils** exposent des opérations appelables avec des schémas d'entrée. Un modèle peut proposer un
appel, mais l'hôte contrôle l'exécution, l'approbation de l'utilisateur et l'accès. Validez
les arguments, autorisez l'opération demandée et renvoyez une erreur visible en cas
d'échec. La validation du schéma, à elle seule, n'autorise pas une action.

Consultez le code source associé plutôt que de copier d'anciens fragments `.tool(...)`, d'initialisation,
ou de rappels serveur-client. Les exemples Node utilisent l'enregistrement modulaire du SDK
et le point d'entrée moderne `serveStdio`. Le client Python épingle
la révision et envoie explicitement la découverte, évitant ainsi le cache synthétique de découverte épinglée de son SDK.


## Tester le comportement du protocole

Le protocole moderne n'utilise pas `initialize`,
`notifications/initialized` ni `Mcp-Session-Id`. Chaque requête contient sa
version et les métadonnées du client. Les serveurs implémentent `server/discover`, renvoient
les métadonnées du serveur et rejettent les révisions non prises en charge.

Les tests démarrent de vrais clients et serveurs. Certains échangent des messages entre
processus via stdio ; d'autres envoient des requêtes HTTP à une adresse de bouclage, qui
reste sur votre propre machine. Certains tests examinent également les messages d'origine,
notamment le type de résultat et les métadonnées du cache, au lieu de se limiter à l'affichage formaté d'Inspector.


La suite partagée Node installe les deux variantes de langage, génère le code TypeScript
et s'exécute une fois depuis JavaScript. La suite Python lance également les programmes de pagination
et de mise en cache. Suivez les fichiers README pour connaître les commandes exactes.

Gardez les journaux hors de stdout pour les serveurs stdio. Diagnostiquez un échec avant de réessayer ;
réessayer une écriture sans clé d'opération côté application ni rapprochement peut
répéter son effet secondaire. Une clé d'opération est un identifiant que l'application
utilise pour reconnaître les tentatives répétées d'une même écriture ; le serveur doit la vérifier et l'enregistrer
pour que cette protection fonctionne. Le rapprochement consiste à vérifier si l'écriture
a déjà pris effet avant de décider de la suite. Pour les listes plus importantes,
suivez l'[exercice de pagination](pagination/README.md).

## Configuration de l'interface de ligne de commande Inspector

Inspector est un outil facultatif qui permet d'envoyer des requêtes à un serveur MCP. Ces
commandes génèrent son interface de ligne de commande (CLI) à partir du code source officiel `2.17.0` ;
les tests des exemples n'en ont pas besoin.

Dans un répertoire d'outils distinct, avec Node.js `26.14.0` :

```powershell
git clone https://github.com/modelcontextprotocol/inspector.git inspector-source
Set-Location inspector-source
git checkout --detach 2069a1a4d8c777360621f4c90c04017012bd5fae
npm ci --ignore-scripts --no-audit --no-fund
Push-Location clients\cli
npm ci --ignore-scripts --no-audit --no-fund
npm run build
$env:INSPECTOR_CLI = (Resolve-Path .\build\index.js).Path
node $env:INSPECTOR_CLI --version
Pop-Location
```

Retournez au répertoire de l'exemple choisi et exécutez les commandes CLI documentées.
Indiquez toujours `--protocol-era modern` : sinon, les commandes ponctuelles utilisent par défaut
l'ancien protocole. `--connect-timeout 15000` prend des millisecondes. Utilisez une seule option
`--tool-arg` variadique pour plusieurs arguments `key=value`.

Cette commande génère la CLI, pas l'application web interactive. Utilisez uniquement
des données d'exemple non sensibles et vérifiez les dépendances avant d'utiliser des données privées.

## Sécuriser un déploiement à distance

Les exemples locaux stdio reposent sur le lancement de processus de confiance. Placer l'un d'eux derrière un
écouteur réseau n'ajoute pas automatiquement l'authentification ni l'autorisation.
Avec Streamable HTTP, chaque requête doit inclure des en-têtes `Mcp-Method` correspondants et, si
nécessaire, des en-têtes `Mcp-Name`. Une passerelle doit préserver le corps et les métadonnées requises,
valider ou transmettre le défi d'authentification approprié et
ne pas réintroduire le flux supprimé d'ID de session ou de `/sse` hérité.

Azure API Management est un exemple de passerelle. Elle peut appliquer des stratégies et
limiter le débit des requêtes, mais le serveur doit tout de même vérifier qu'un jeton lui a été délivré
et que l'appelant est autorisé à effectuer l'opération demandée. Ne transmettez pas directement à un service en aval
un jeton destiné à une autre ressource.
Supprimez les identifiants et les corps de requête sensibles des journaux.

Suivez cet exercice de déploiement une fois l'exemple local validé :

1. Sélectionnez l'exemple HTTP et consignez son port, son point de terminaison et son environnement d'exécution réels.
2. Empaquetez le code source actuel, et non un ancien modèle externe supposé compatible
   avec le protocole. Conservez les secrets dans le coffre-fort de la plateforme.
3. Configurez HTTPS et l'autorisation avant d'ouvrir l'accès public. Vérifiez que
   le jeton est destiné à ce serveur et n'accorde que les autorisations dont l'appelant
   a besoin.
4. Configurez le traitement des requêtes et des en-têtes de la passerelle, ainsi que des limites de taille
   des requêtes, de durée d'exécution et de débit.
5. Depuis un véritable client SDK, vérifiez la découverte et une opération autorisée via
   la passerelle. Vérifiez également que les jetons manquants, les audiences incorrectes, les autorisations
   insuffisantes et les en-têtes de méthode/nom contradictoires provoquent un échec.
6. Testez le nettoyage, la rotation des identifiants et l'observabilité sans consigner
   de jetons ni de contenu privé brut.

Les exemples locaux ne configurent ni déploiement à distance, ni fournisseur d'identité,
ni stratégie de passerelle. Vérifiez chacun séparément avant d'exposer un service.
L'approvisionnement de ressources peut entraîner des coûts ; utilisez un abonnement de test et nettoyez
les ressources.

Consultez la [spécification d'autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
et les [leçons sur la sécurité](../02-Security/README.md) avant le déploiement.

## Exercice

Concevez un workflow adapté à un problème de votre domaine :

1. Identifiez trois ou quatre opérations utiles et les autorisations requises.
2. Schématisez les interactions entre l'hôte, le fournisseur de modèles, le client MCP et le serveur.
3. Mettez en œuvre une opération en suivant le modèle SDK réel d'un exemple exécutable.
4. Ajoutez une invite qui explique comment l'utiliser sans accorder de pouvoirs supplémentaires.
5. Testez l'exécution réussie, une entrée invalide, un refus et une requête répétée.
6. Déterminez quel état nécessite un identifiant explicite, une expiration ou une clé d'opération.

## Vérifiez votre compréhension

1. Quelle est la différence entre un outil, une ressource et une invite ?
2. Pourquoi la validation du schéma n'autorise-t-elle pas, à elle seule, un appel d'outil ?
3. Que doit faire un client avec un curseur de pagination ?

**Vérification :** Un outil effectue une opération, une ressource fournit du contexte et une
invite fournit des messages réutilisables. L'autorisation détermine séparément si
l'appelant peut effectuer l'opération. Renvoyez le curseur sans le modifier jusqu'à ce que
le serveur ne renvoie plus de curseur suivant.

## Résumé et prochaines étapes

Vous avez suivi une opération MCP locale et examiné les changements à la frontière
réseau. Poursuivez avec la [pagination](pagination/README.md) et la
[mise en cache](caching/README.md) pour des exercices facultatifs ciblés, puis appliquez ce que
vous avez appris dans les
[bonnes pratiques](../08-BestPractices/README.md) et les
[études de cas](../09-CaseStudy/README.md). Pour approfondir avec une branche facultative, consultez les
[sujets avancés](../05-AdvancedTopics/README.md).

**Leçon précédente :** [Déployer des serveurs MCP](../03-GettingStarted/09-deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->