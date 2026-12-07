# Lab 2 : Connecter un agent de navigateur aux outils MCP modernes

Créez un agent d’automatisation de navigateur qui découvre des outils, parcourt une page avec
Playwright et envoie éventuellement les résultats des outils à un modèle Microsoft Foundry.
Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Niveau :** Intermédiaire. **Durée :** 45 à 90 minutes, hors installation, téléchargements
et provisionnement cloud.

## Objectifs pédagogiques

- Distinguer l’hôte de l’agent, le client MCP, le serveur et l’API du fournisseur de modèles.
- Découvrir les capacités du serveur sans l’ancienne négociation d’initialisation.
- Parcourir une page et en extraire le contenu visible avec un véritable navigateur sans interface graphique.
- Convertir les schémas et résultats typés des outils MCP en messages destinés au fournisseur de modèles.
- Limiter les autorisations, les coûts et les boucles d’appels d’outils.

## Prérequis

Terminez le [Lab 1](../lab1/README.md), puis installez CPython **3.13.17**.
L’exemple fixe les versions du SDK MCP à **2.3.0**, de Playwright à **1.65.2**, du SDK OpenAI à **3.59.0**,
et de debugpy, facultatif, à **1.8.22**. Les commandes d’installation, les deux transports et les tests
figurent dans l’[exemple exécutable](code/README.md).

## Fonctionnement de l’outil de navigateur

Le [serveur de navigateur](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/browser_server.py) utilise le SDK Python et encapsule
l’API Chromium de Playwright. Playwright contrôle un navigateur depuis Python. Le seul outil du serveur,
`inspect_lesson_page`, charge une page intégrée
grâce à l’interception des requêtes de Playwright ; toutes les autres requêtes du navigateur sont
abandonnées. Aucun compte, aucune extraction de données de site Web, aucun téléversement de fichier ni aucune modification de site réel ne sont
nécessaires. Il s’agit d’un adaptateur de navigateur volontairement limité, et non d’un remplacement
de tous les outils du projet Playwright MCP externe.

## Exécuter et examiner l’agent

1. Suivez les [instructions de configuration de l’exemple](code/README.md#install-and-run) et exécutez `agent.py`
   sans `--model`.
2. Repérez `MCP 2026-07-28` et `"resultType": "complete"` dans la sortie.
   Le résultat structuré a pour titre `MCP browser lesson` et comporte trois
   titres : `Browser automation with MCP`, `Discover` et `Inspect`.
3. Comparez le texte renvoyé avec [lesson.html](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/lesson.html). Modifiez le
   texte dans votre copie locale, relancez l’agent et observez le changement de sortie.
   Rétablissez le texte d’origine ensuite.

Ouvrez [agent.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code/agent.py). La connexion fixe
`mode="2026-07-28"` et envoie explicitement `client.session.send_discover("2026-07-28")`,
puis valide et adopte la réponse. Un résultat de découverte mis en cache ou synthétique ne suffit pas à prouver qu’une réponse du serveur a été reçue.

Le SDK ajoute à chaque requête la version du protocole et les capacités du client ;
il n’y a ni négociation d’initialisation ni session de protocole implicite.

L’intégration du modèle répertorie les outils, transmet chaque `input_schema` au fournisseur,
enregistre les identifiants des appels d’outils de l’assistant, appelle l’outil choisi, puis renvoie le
résultat structuré complet dans un message d’outil correspondant. Les outils inconnus et les
arguments mal formés provoquent une erreur explicite. Huit tours du modèle limitent la boucle.

## Connecter un modèle ou un hôte visuel

Le [parcours facultatif avec modèle](code/README.md#optional-microsoft-foundry-inference)
utilise Azure OpenAI dans l’API `/openai/v1/` de Microsoft Foundry Models. Indiquez votre
propre nom de déploiement via `AZURE_OPENAI_DEPLOYMENT`. L’exécution avec `--model`
implique des frais d’inférence ; l’exécution par défaut n’en entraîne pas.

Pour un hôte visuel de bureau, démarrez `browser_server.py http` et ajoutez un serveur
HTTP Streamable personnalisé à `http://127.0.0.1:3001/mcp`. Utilisez
[Inspector 2.17.0](../inspector/README.md) ou une version de Toolkit compatible
avec le protocole actuel. Ne sélectionnez pas tous les outils d’un catalogue externe simplement
pour établir une connexion. Vérifiez la découverte et activez uniquement l’outil nécessaire
pour cet exercice.

Si l’hôte envoie encore `initialize`, cela ne prouve pas qu’il utilise le parcours actuel du protocole
de ce lab. Utilisez le client Python dont la version est fixée plutôt que de revenir silencieusement à une version antérieure.
Les agents hébergés à distance par Foundry ne peuvent pas accéder à ce point de terminaison de bouclage.

## Tester et réfléchir

Depuis le répertoire du module, utilisez la [commande de test complète](../README.md#install-and-test-the-complete-module).
Le test du navigateur exécute un véritable Chromium sur le jeu de données fourni ; les tests du fournisseur
utilisent le SDK OpenAI réel avec des réponses HTTP typées et un routage réel des outils MCP.
Aucune information d’identification cloud n’est utilisée.

Expliquez quelle limite empêche le contenu de la page de devenir des instructions,
pourquoi cet outil n’a pas de paramètre d’URL arbitraire et en quoi les champs
`resultType`/`structuredContent` diffèrent des messages de conversation du fournisseur.

**Vérification :** Le modèle reçoit le texte de la page en tant que données d’outil non fiables, tandis que le
serveur limite la navigation à sa page intégrée. Le résultat MCP décrit l’appel de l’outil ;
les messages du fournisseur contiennent la conversation et la réponse de l’outil.
Les instructions du modèle ne constituent pas à elles seules une limite d’application.

Si Chromium est manquant, relancez la commande d’installation du navigateur dans l’environnement
de l’exemple. Pour les erreurs de connexion ou de fournisseur, consultez le
[guide de dépannage de l’exemple](code/README.md#troubleshooting).

Vous avez découvert un serveur et examiné une page aux limites contrôlées. Revenez à
la [leçon précédente : Lab 1](../lab1/README.md), ou passez au
[Lab 3 : Créer et déboguer un serveur météo](../lab3/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->