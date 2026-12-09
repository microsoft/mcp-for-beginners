# Utiliser des serveurs MCP dans l’application GitHub Copilot

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Précédent :** [Présentation du module 12](../README.md)

**Niveau :** intermédiaire. **Durée :** 45 à 90 minutes, sans compter l’installation,
le téléchargement des dépendances et le provisionnement du cloud.

Connectez un serveur de documentation et une calculatrice locale à l’
[application GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
L’application est l’**hôte** : son client MCP se connecte à chaque serveur et met à disposition de l’agent les
outils sélectionnés. Un **outil** est une opération proposée par un serveur, telle
que l’addition de deux nombres. Une invite seule ne prouve pas qu’un outil a été exécuté ; inspectez l’
appel d’outil et son résultat.

Les exercices utilisent deux modes de communication, appelés **transports**. HTTP se connecte
à un point de terminaison réseau, ou URL. Avec **stdio**, l’application démarre un processus de serveur local
et échange des messages par son entrée et sa sortie standard.

## Objectifs d’apprentissage

- Trouver et gérer des serveurs MCP dans l’application.
- Connecter un serveur de documentation hébergé et vérifier les résultats de ses outils.
- Enregistrer un serveur stdio local avec un exécutable et des arguments.
- Distinguer les paramètres de transport, l’authentification et la compatibilité du protocole.

## Avant de commencer

Vous avez besoin de l’[application GitHub Copilot](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
d’un compte connecté autorisé à l’utiliser et de l’autorisation d’ajouter des serveurs MCP.
L’exercice Microsoft Learn nécessite un accès à Internet. L’exercice de calculatrice
nécessite une session locale, un clone de ce dépôt et CPython 3.13.17.
Les ressources cloud et les clés API ne sont pas nécessaires.

Pour l’exercice local, créez un environnement virtuel et installez les
[dépendances de l’exemple de calculatrice](../../03-GettingStarted/samples/python/README.md).
Il se peut que l’application n’hérite pas de l’environnement activé ou du répertoire de travail de votre terminal ;
notez donc les chemins absolus de son exécutable Python et de
`mcp_calculator_server.py`.

Les étapes suivent les [instructions de personnalisation de l’application](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Les captures d’écran montrent une ancienne disposition. L’interface actuelle de l’application et sa connexion
à ces serveurs n’ont pas été testées ici ; les libellés et les invites peuvent donc différer.
Si une règle de votre organisation vous bloque, adressez-vous à votre administrateur.

## Étape 1 : trouver les commandes MCP

1. Dans la barre latérale de l’application, sélectionnez **Personnaliser**, puis **MCP**.
2. Parcourez les serveurs disponibles ou choisissez l’option permettant d’ajouter un serveur personnalisé.
3. Pour gérer un serveur déjà installé, ouvrez **Installés**.

Selon les instructions officielles, les serveurs MCP configurés au niveau du dépôt et de l’interface CLI sont également disponibles pour l’application.
Vérifiez la portée de la configuration avant de la modifier : une installation personnelle et un serveur défini par un dépôt ne sont pas
le même paramètre. Ne copiez pas les paramètres de VS Code dans l’application et ne partez pas du principe que tous les clients
utilisent le même schéma de configuration.


Avant l’installation, examinez l’éditeur du serveur, sa source, les accès demandés et la commande de lancement.
Un serveur local exécute du code sur la machine qui le lance.
N’activez que les outils nécessaires à l’exercice et vérifiez les autorisations des outils avant
d’autoriser leur exécution. Ne supposez pas que l’ajout d’un serveur donne un accès illimité
ni que chaque version de l’application nécessite un redémarrage ; vérifiez son état et les éventuelles instructions
de rechargement.

## Étape 2 : se connecter à Microsoft Learn

Le [serveur MCP Microsoft Learn](https://learn.microsoft.com/en-us/training/support/mcp)
recherche dans la documentation officielle et récupère des articles et des exemples de code. Son
point de terminaison publié utilise Streamable HTTP et ne nécessite aucune authentification.
Streamable HTTP peut renvoyer une réponse sous forme de flux d’événements. Les événements envoyés par le serveur
(SSE) sont le format utilisé pour un tel flux ; l’ancien transport SSE est une
option distincte.

1. Dans **Personnaliser** > **MCP**, recherchez Microsoft Learn. S’il est répertorié, sélectionnez-le et examinez
   les invites d’installation. S’il ne l’est pas, ajoutez un serveur personnalisé
   à l’aide des valeurs suivantes :

   | Paramètre | Valeur |
   | --- | --- |
   | Nom | `Microsoft Learn` |
   | Transport | HTTP (Streamable HTTP), et non l’ancien transport SSE |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Authentification | Aucune ; n’ajoutez pas d’identifiants |

2. Confirmez le point de terminaison et terminez l’installation. Dans **Installés**, vérifiez
   l’état de la connexion et toute erreur signalée.
3. Dans une conversation où le serveur est disponible, envoyez :

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Examinez l’appel d’outil, ses arguments et les liens de documentation renvoyés
   . Une réponse du modèle sans résultat d’outil ne prouve pas que
   cette connexion a fonctionné. Si l’outil n’est pas disponible, vérifiez l’état du serveur,
   les restrictions de stratégie et les erreurs au lieu de considérer la réponse comme une réussite.

Le point de terminaison a renvoyé des résultats avec l’ancienne révision `2025-03-26`.
Sa prise en charge de `2026-07-28` n’a pas été établie ; une recherche réussie
ne permet pas de déterminer quelle révision votre application a utilisée.

Ouvrir le point de terminaison dans un navigateur ne constitue pas un test MCP. La documentation Learn
indique que l’accès par navigateur peut renvoyer une erreur HTTP 405. Un échec de connexion n’est pas non plus une
raison de désactiver la vérification TLS ou d’ajouter des identifiants à ce point de terminaison public.

## Étape 3 : connecter votre propre serveur stdio

Utilisez la [calculatrice Python](../../03-GettingStarted/samples/python/README.md).
Elle expose `add`, `subtract`, `multiply` et `divide`, et ne nécessite ni clé API
ni base de données.

1. Dans un terminal, placez-vous dans `03-GettingStarted/samples/python` dans votre clone,
   activez l’environnement virtuel décrit dans le fichier README de l’exemple, puis exécutez :

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   Les mêmes commandes fonctionnent sur macOS et Linux une fois l’environnement activé.
   Attendez-vous à obtenir `1 passed`. Le test démarre la calculatrice avec l’option `-u` de Python
   pour une sortie non tamponnée. Il vérifie la calculatrice via stdio, et non sa connexion
   à l’application. Résolvez tout problème de dépendance ou échec du test avant de continuer.
2. Dans **Personnaliser** > **MCP**, ajoutez un serveur personnalisé avec les paramètres suivants.
   Les noms exacts des champs dépendent de la version de l’application ; l’ancienne capture d’écran ci-dessous
   appelle le transport stdio **Local**.

   | Paramètre | Valeur |
   | --- | --- |
   | Nom | `Calculator` |
   | Transport | stdio (Local), et non HTTP ou l’ancien SSE |
   | Commande | Chemin absolu de l’exécutable Python de votre environnement virtuel |
   | Arguments | `-u`, puis le chemin absolu de `mcp_calculator_server.py`, sous forme de deux arguments |
   | Variables d’environnement | Aucune n’est requise pour cet exemple |

   Par exemple, sous Windows, la commande peut être
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   et l’argument du script peut être
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Remplacez les deux chemins par vos chemins réels. Si un chemin contient des espaces, séparez l’
   exécutable de ses arguments. Saisissez `-u` avant le chemin du script,
   et indiquez le chemin du script comme un seul argument en respectant les règles de saisie des arguments
   du formulaire. Cela configure le processus serveur de l’application indépendamment du test.

   ![Capture d’écran d’un ancien formulaire de serveur personnalisé affichant le transport Local, la commande, les arguments et les variables d’environnement.](../../../../translated_images/fr/config-stdio.7f605ca4d41a23a1.webp)

   Les paramètres fictifs du serveur de fichiers visibles dans la capture d’écran ne sont pas des valeurs à utiliser pour cet
   exercice de calculatrice. L’hôte démarre le processus stdio ; ne démarrez pas d’écouteur HTTP
   séparé et ne saisissez pas d’URL. En dehors de Windows, sélectionnez l’exécutable Python de votre environnement virtuel
   pour le système d’exploitation concerné.

3. Enregistrez la configuration et vérifiez l’état du serveur et les outils exposés.
4. Dans une conversation où le serveur est disponible, envoyez :

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Confirmez que l’appel `add` a bien été exécuté avec ces arguments et
   a renvoyé `8`. Vous pouvez répéter avec `divide`, en utilisant `a=10` et `b=0`, afin d’
   examiner l’erreur de l’outil au lieu de l’interpréter comme un résultat valide.

Pour stdio, stdout transporte les messages MCP. Les diagnostics du serveur doivent plutôt être envoyés sur stderr.
Un processus en attente d’une entrée MCP dans un terminal ne prouve ni un échec ni
une réussite ; utilisez un client MCP pour vérifier la découverte, la liste et l’appel des outils.

La connexion entre l’application et la calculatrice, ainsi que la présentation des erreurs,
n’ont pas été testées ici. Le test autonome ne permet pas de déterminer quelle révision votre
application installée utilisera.

## Étape 4 : Configurer l’authentification et les variables d’environnement

Pour un serveur HTTP qui nécessite une authentification, suivez les
instructions de son fournisseur. Privilégiez le flux de connexion OAuth pris en charge par l’hôte lorsque le fournisseur
exige OAuth, un protocole permettant d’accorder un accès limité à un service. Un identifiant
client OAuth identifie un client ; ce n’est pas un jeton
d’accès et le saisir seul ne termine pas l’autorisation.

Si un fournisseur exige explicitement un en-tête de clé API, saisissez-le uniquement dans la
configuration prévue du serveur et vérifiez comment l’hôte le stocke. Ne collez pas
de jetons dans des invites, des captures d’écran, du code source ou une configuration partagée. Utilisez
HTTPS pour les points de terminaison distants ; liez tout écouteur HTTP de développement à
l’interface de bouclage sur la machine exécutant le client.

![Capture d’écran d’un ancien formulaire de serveur HTTP présentant l’URL, les en-têtes et un champ facultatif d’identifiant client OAuth.](../../../../translated_images/fr/config-http.b30537274d2c549a.webp)

Cet ancien formulaire illustre des champs propres au transport, et non une prise en charge vérifiée
du flux OAuth de chaque fournisseur. Le stockage des identifiants, l’inscription OAuth,
le renouvellement des jetons et les connexions authentifiées n’ont pas été testés ici.

Pour stdio, fournissez les variables d’environnement requises au processus enfant plutôt
que de placer des secrets dans ses arguments de commande. Ne supposez pas que les variables
arbitraires d’un shell interactif sont héritées. La calculatrice ne nécessite aucun secret.
Examinez les autorisations d’un serveur même lorsqu’aucun identifiant n’est requis.

## Vérifier séparément la compatibilité du protocole

La [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
constitue la référence de base, et non une affirmation générale concernant chaque hôte et service externe.

- [Gestion des versions](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning) :
  chaque requête moderne contient des métadonnées de protocole ; il n’existe pas de `initialize`
  poignée de main. Les serveurs implémentent `server/discover`, que les clients peuvent utiliser pour
  découvrir les versions et capacités prises en charge.
- [HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http) :
  les requêtes utilisent POST, des en-têtes de version et de méthode, ainsi que des métadonnées de requête correspondantes.
  `tools/call` nécessite également `Mcp-Name`. Les sessions de protocole et l’ancien flux GET SSE
  ont été supprimés. La réponse à une requête peut toujours être un flux SSE.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio) :
  un processus enfant local communique par stdin et stdout. Sélectionner stdio
  ne sélectionne pas à lui seul le protocole moderne.

L’option de transport héritée **SSE** n’est pas la même chose qu’une réponse SSE à une
requête HTTP Streamable. Utilisez-la uniquement si vous vous connectez intentionnellement à un service
hérité avec un client compatible. Consignez toute connexion héritée comme héritée,
et non comme preuve de compatibilité moderne.

Le test autonome de la calculatrice vérifie la découverte et les appels modernes ; il ne
prouve pas quelle révision l’application a sélectionnée. Pour votre propre connexion, consignez la version de l’hôte,
la version du serveur, le transport, la révision de protocole observée, les arguments de l’outil,
ainsi que le résultat ou l’erreur. Les versions du SDK et un indicateur de connexion vert ne constituent pas
des preuves au niveau du protocole.

## Dépannage

| Symptôme | Points à vérifier |
| --- | --- |
| Microsoft Learn ne figure pas dans la liste | Ajoutez-le en tant que serveur HTTP personnalisé à l’aide de l’URL ci-dessus ; vérifiez la politique de votre organisation et l’accès réseau. |
| La calculatrice ne démarre pas | Vérifiez les chemins absolus de Python et du script, le transport stdio sélectionné et si les dépendances sont installées dans cet environnement Python. Relancez la commande pytest. |
| Le test de la calculatrice expire sur `server/discover` | Vérifiez vos versions de Python et du SDK, puis répétez le test. Le test démarre le serveur avec `-u` ; si l’échec persiste, consignez l’erreur au lieu de supposer que la connexion fonctionne. |
| La connexion de la calculatrice dans l’application expire | Vérifiez que `-u` précède le chemin du script dans les arguments du serveur de l’application. Si la connexion échoue toujours, examinez l’état et l’erreur du serveur. |
| L’outil n’est pas disponible dans le chat | Vérifiez l’état du serveur et les outils activés dans **Installés**, puis examinez toute demande d’autorisation ou erreur. Confirmez que le chat utilise l’environnement où le serveur est disponible. |
| Une réponse ne comporte aucun appel d’outil | Demandez explicitement l’outil nommé et examinez son invocation. Ne considérez pas une réponse sans assistance comme une connexion réussie. |
| La division par zéro renvoie une erreur | C’est attendu : l’exemple rejette un diviseur nul. Essayez un diviseur non nul pour obtenir un résultat concluant. |

Ne désactivez pas la vérification TLS et ne partagez pas d’identifiants pour contourner une erreur.

## Résumé

Vous avez appris à configurer un serveur HTTP hébergé et un serveur stdio local,
puis à distinguer une véritable invocation d’outil d’une réponse non vérifiée. Gardez
l’authentification, les autorisations des outils et la compatibilité du protocole comme des vérifications distinctes
lorsque vous connectez vos propres services.

Pour finir, expliquez pourquoi un résultat `add` réussi ne prouve pas que l’application
a utilisé `2026-07-28` : une connexion héritée compatible pourrait produire le même résultat.
Lorsque vous avez terminé, désactivez ou supprimez le serveur de calculatrice dans **Personnaliser** >
**Installés** si vous n’en avez plus besoin.

Retournez à la [présentation du module](../README.md#finish-the-journey) pour choisir un
prochain projet ou partager ce que vous avez appris.

## Ressources supplémentaires

- [Personnaliser l’application GitHub Copilot](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Référence de configuration du dépôt de l’application](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Utilise `.github/github-app.yml` pour les paramètres du dépôt de l’application ; ne supposez pas qu’il s’agit
  d’un schéma de configuration de serveur MCP.
- [Serveur MCP Microsoft Learn](https://learn.microsoft.com/en-us/training/support/mcp)
- [Canaux de communication de la communauté MCP](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->