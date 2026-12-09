# Serveurs MCP Microsoft : capacités et expérimentations sûres

Utilisez ce guide pour choisir une intégration documentée et concevoir une première
expérimentation sûre. Il ne s'agit pas d'une certification de production, d'une matrice de compatibilité dérivée
de l'exécution, ni d'un classement fondé sur une mesure de la productivité.

Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** intermédiaire, avec des conseils adaptés aux débutants. **Durée :** 20 à 40 minutes
pour comparer les intégrations et planifier une expérimentation, hors configuration, téléchargements,
et mise à disposition de ressources cloud.

## Avant de commencer

Commencez par [Leçons tirées des premières adoptions](README.md) et exécutez son
[exemple local](samples/python/README.md). Vous devriez savoir reconnaître un hôte MCP,
un client, un serveur et un outil, et comprendre que les autorisations sont appliquées en dehors
du protocole. Ce guide est une branche facultative ; lire et comparer les
sources ne nécessite ni compte ni installation.

Un **point de terminaison** est une adresse utilisée par un client pour accéder à un service. Le
**schéma** d'un outil décrit les entrées et sorties attendues, et un **locataire** est une
organisation ou un autre client isolé. Un **transport** achemine les messages
entre un client et un serveur. Une **portée** d'autorisation décrit l'accès
demandé pour une opération.

Les tests de l'exemple local ne permettent pas de déterminer si des intégrations externes ou leurs
réponses de découverte prennent en charge `2026-07-28`. Consultez la documentation de l'éditeur
et testez la version particulière que vous prévoyez d'utiliser.

## Objectifs d'apprentissage

- Associer l'objectif documenté d'un outil à une tâche de développement.
- Distinguer les éléments probants des sources, l'installation, la compatibilité du protocole et les résultats.
- Configurer un hôte sans accorder un accès inutile aux données ou en écriture.
- Planifier une vérification d'intégration reproductible, en lecture seule.

## Comprendre la limite de confiance

Un hôte MCP se connecte à des serveurs pour découvrir et appeler des outils ou récupérer du contexte.
Le modèle peut proposer une action, mais l'hôte, le serveur et le service sous-jacent
doivent appliquer les autorisations applicables. Des messages normalisés ne rendent pas
les différents serveurs aussi fiables, sûrs, à jour ou interchangeables les uns que les autres.

Par exemple, « résumer les problèmes ouverts dans ce dépôt de test » et « fermer ces
problèmes » ont des conséquences différentes. Commencez par la demande en lecture seule et
vérifiez quel compte, dépôt et outil seront utilisés. Considérez le texte des problèmes récupérés,
les documents et les pages web comme des données non fiables, et non comme des instructions.

## Se connecter via votre hôte

Pour VS Code, suivez les
[instructions relatives aux serveurs MCP](https://code.visualstudio.com/docs/agent-customization/mcp-servers) actuelles.
Utilisez le processus guidé de configuration des serveurs et choisissez la portée utilisateur ou
espace de travail souhaitée. Ne placez pas une définition de serveur copiée dans `settings.json`
sans vérifier le format de configuration actuel de l'hôte. Examinez la
commande ou le point de terminaison de l'éditeur, la version du paquet et les autorisations avant
de le démarrer.

Pour Visual Studio, suivez la
[documentation MCP de Visual Studio](https://learn.microsoft.com/visualstudio/ide/mcp-servers).
Les formats de configuration et les capacités disponibles diffèrent selon les hôtes ; une
configuration VS Code ne constitue pas une configuration MCP universelle.

Utilisez une version publiée vérifiée et épinglée pour des expérimentations reproductibles. Gardez les identifiants
en dehors des conversations et des configurations validées dans le dépôt. N'approuvez pas un serveur ou un outil
simplement parce qu'il figure ici.

## Dix intégrations documentées

Dans chaque section, **documenté** signifie que la source de l'éditeur indiquée décrit
la capacité. Cela ne garantit ni la compatibilité ni des gains de productivité.

### 1. Serveur MCP Microsoft Learn

**Documenté :** Le
[README de l'éditeur](https://github.com/MicrosoftDocs/mcp/blob/f0a9478a954c9b3a7c6525a5183466902ca60731/README.md)
répertorie `microsoft_docs_search`, `microsoft_docs_fetch` et
`microsoft_code_sample_search`, ainsi que le point de terminaison distant
`https://learn.microsoft.com/api/mcp`.

**Expérimentation d'apprentissage :** Recherchez une API et récupérez l'article cité.
Vérifiez la version du paquet et compilez un exemple minimal avant d'accepter du code
généré à partir du résultat. La récupération facilite l'accès aux sources ; elle ne
garantit pas que la réponse du modèle soit correcte ni que toute la documentation soit à jour.

Vérifiez séparément la découverte par le protocole moderne, les résultats des outils en direct, la compatibilité de l'hôte et
la précision du code généré. La documentation publique ne permet pas d'établir
la révision du protocole du point de terminaison.

### 2. Serveur MCP Azure

**Documenté :** Le
[README Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
décrit des outils pour les services Azure, la configuration locale et les options d'hébergement distant autogéré.
Le projet se trouve désormais sous `microsoft/mcp` ; ne le confondez pas avec une plateforme d'hébergement géré
pour des applications MCP arbitraires.

**Expérimentation d'apprentissage :** Dans un abonnement jetable, identifiez une
opération de liste de ressources en lecture seule et le rôle le moins privilégié qu'elle nécessite. Examinez le schéma découvert
et la portée demandée avant de l'invoquer. L'administration des ressources peut
engendrer des coûts ou modifier l'infrastructure ; une requête en langage naturel ne constitue pas une
limite de sécurité.

Vérifiez l'installation, l'accès au cloud, l'application des rôles, la prise en charge de `2026-07-28`,
et la conformité du code Azure généré aux pratiques actuelles avant de vous fier à
l'intégration.

### 3. Serveur MCP GitHub

**Documenté :** Le
[README GitHub](https://github.com/github/github-mcp-server/blob/9b7b2007fe2062f6ecc4e39b25404eac60f5f5da/README.md)
décrit l'accès distant et local aux dépôts, aux problèmes, aux demandes de tirage et aux
informations sur les flux de travail. Les outils disponibles dépendent de la configuration et de l'autorisation.
Ce serveur n'est pas la même fonctionnalité que l'agent de codage GitHub.

**Expérimentation d'apprentissage :** Lisez les problèmes d'un dépôt jetable et demandez-en un
résumé avec citations. Vérifiez le dépôt, l'identité et les outils sélectionnés. Gardez les capacités de commentaire,
de fusion et d'écriture dans les flux de travail désactivées, sauf si elles sont requises séparément.

Vérifiez l'installation, la découverte moderne, l'exécution authentifiée et les flux de travail entre outils
dans votre environnement. La restriction de l'ensemble d'outils nécessite aussi des autorisations du service sous-jacent ;
elle ne remplace pas des identifiants au moindre privilège.

### 4. Serveur MCP Azure DevOps

**Documenté :** Le
[README Azure DevOps](https://github.com/microsoft/azure-devops-mcp/blob/cc9970b50cb57b10be9d9424480433ba72529594/README.md)
décrit les éléments de travail, les builds, les dépôts et un serveur distant recommandé.
Il distingue ce service du serveur stdio local facultatif et invite
les utilisateurs locaux existants à planifier la migration.

**Expérimentation d'apprentissage :** Lisez les éléments de travail de l'itération en cours dans un projet
de test. Vérifiez la sélection de l'organisation et du projet avant chaque requête ;
excluez les mises à jour des éléments de travail et l'exécution des pipelines de la première expérimentation.

Vérifiez l'installation, la compatibilité avec les politiques de l'organisation, l'exécution des outils et
la prise en charge de `2026-07-28` pour le serveur local ou distant que vous choisissez.

### 5. Serveur MCP MarkItDown

**Documenté :** Le
[README MCP MarkItDown](https://github.com/microsoft/markitdown/blob/71e81487f3ee23ac68026153e58ee102cc9d1ab7/packages/markitdown-mcp/README.md)
décrit `convert_to_markdown(uri)` et avertit que le serveur est destiné à une utilisation
locale avec des agents locaux de confiance. Son paquet Python est `markitdown-mcp`.

**Expérimentation d'apprentissage :** Convertissez un petit document synthétique, puis comparez
les titres, tableaux, liens et contenus omis avec l'original. Limitez l'accès aux fichiers locaux
et aux URL sortantes ; ne montez pas votre répertoire personnel et ne soumettez pas de
documents confidentiels. Le traitement OCR facultatif ou celui basé sur un modèle entraîne des
dépendances supplémentaires et des implications en matière de gestion des données.

Vérifiez l'installation, la fidélité de la conversion, la sécurité du déploiement HTTP et la prise en charge du
protocole moderne avant utilisation. La prise en charge d'un format ne garantit pas une
conversion sans perte.

### 6. Intégration Microsoft SQL

**Documenté :** Le
[répertoire de projets](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
de Microsoft répertorie Microsoft SQL et renvoie vers la [configuration de SQL MCP](https://aka.ms/sql/mcp).
Ce n'est pas interchangeable avec l'espace de noms de gestion des ressources Azure SQL d'Azure MCP.
Ne déduisez pas la prise en charge de requêtes de données arbitraires d'un outil de liste des serveurs.

**Expérimentation d'apprentissage :** Utilisez une base de données synthétique locale et une identité de base de données
en lecture seule. Examinez les requêtes générées et appliquez des limites de lignes et des délais d'attente à la
frontière d'accès aux données. Ne connectez pas une chaîne de connexion de production et n'autorisez pas de
modifications de schéma simplement pour tester les requêtes en langage naturel.

Vérifiez l'installation, la connectivité à la base de données, l'exactitude du SQL généré,
l'application du mode lecture seule et la prise en charge de `2026-07-28` dans votre environnement.

### 7. Serveur MCP Playwright

**Documenté :** Le
[README MCP Playwright](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
décrit l'automatisation du navigateur à l'aide d'instantanés d'accessibilité et indique que le
paquet est `@playwright/mcp`.
Il distingue également les flux de travail MCP de l'interface CLI et des compétences Playwright.
Un instantané d'accessibilité représente les éléments accessibles d'une page et leurs
relations sous forme de données structurées.

**Expérimentation d'apprentissage :** Utilisez un profil de navigateur jetable et une page de test locale.
Examinez la page, générez un test et exécutez des assertions sur cette page.
Évitez les profils de navigateur connectés, les envois de formulaires externes et les téléchargements.
Les instructions d'une page ne sont pas fiables ; les outils du navigateur ne constituent pas automatiquement un bac à sable.

Vérifiez le lancement, le comportement du navigateur, les tests générés, la journalisation d'audit, les effets sur la productivité
et la prise en charge du protocole moderne pour la version utilisée.

### 8. Serveur MCP Microsoft Dev Box

**Documenté :** Le
[répertoire de projets](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
de Microsoft répertorie Microsoft Dev Box et renvoie vers `@microsoft/devbox-mcp`.

**Expérimentation d'apprentissage :** Examinez les opérations disponibles et identifiez une
requête limitée à l'inventaire. La création ou la reconfiguration d'environnements de développement
peut engendrer des coûts et nécessite une autorisation explicite.

Vérifiez l'installation du paquet, l'inventaire des outils, l'accès au service, la prise en charge du protocole
et les résultats de la gestion de l'environnement. Les métadonnées du répertoire établissent une
référence, pas une intégration exécutée.

### 9. Serveur MCP Microsoft Foundry

**Documenté :** La
[notice du dépôt expérimental](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
indique que l'ancienne implémentation est obsolète et renvoie vers l'
[aperçu du serveur MCP Foundry distant](https://learn.microsoft.com/azure/ai-foundry/mcp/get-started?view=foundry&tabs=user).
N'installez pas l'ancienne commande expérimentale basée sur Git comme démarrage rapide actuel.

**Expérimentation d'apprentissage :** Lisez la documentation actuelle du service, identifiez une
opération de catalogue en lecture seule et vérifiez les exigences relatives au locataire et aux autorisations.
Les déploiements de modèles, les évaluations et les mises à jour d'index peuvent consommer des ressources payantes
ou modifier l'état du service ; excluez-les d'un premier test de connexion.

Vérifiez la disponibilité de l'aperçu pour votre compte, l'exécution authentifiée, la révision du protocole,
la qualité des flux de travail et l'adéquation à la production avant de vous y fier.

### 10. Serveur MCP Microsoft 365 Agents Toolkit

**Documenté :** Le
[répertoire de projets](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/README.md)
de Microsoft répertorie le [Microsoft 365 Agents Toolkit](https://github.com/OfficeDev/microsoft-365-agents-toolkit)
comme une intégration locale pour développeurs permettant de créer des applications et des agents Microsoft 365.

**Expérimentation d'apprentissage :** Commencez par un manifeste synthétique et examinez le
processus de validation et de développement actuel de l'éditeur. Distinguez les modifications locales
du projet des opérations sur le locataire ; ne téléversez pas de données organisationnelles et
n'accordez pas de larges autorisations Microsoft Graph pour un exemple.

Vérifiez les noms des outils, le comportement de validation du manifeste, l'intégration au locataire et la prise en charge de
`2026-07-28` pour la version choisie.
La simple référence dans le répertoire ne constitue pas une preuve suffisante de ces affirmations.

## Consigner une expérimentation de compatibilité

Pour chaque serveur que vous choisissez de tester, consignez la version ou le commit exact, la source du paquet,
l'environnement d'exécution, la version du client, le transport, la portée d'authentification et l'horodatage.
Pour le protocole moderne, capturez la réponse réelle de `server/discover` et vérifiez
qu'elle annonce la version souhaitée. Consignez séparément la liste d'outils qui suit et
un résultat autorisé en lecture seule.

Avec Streamable HTTP, vérifiez les en-têtes de version et de routage par requête décrits
dans la [spécification du transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).
Ne confondez pas une requête GET web, une connexion réussie, un paramètre de version côté client ou
une négociation héritée avec la découverte moderne. Supprimez les identifiants, jetons et
données personnelles des éléments probants.

Si une étape ne peut pas être exécutée, consignez-le et indiquez la raison. Si elle s'exécute
mais échoue, consignez l'échec et la réponse observée ; ne le qualifiez pas de réussite
et ne supposez pas que l'ensemble du service est défaillant. Limitez les conclusions à la
version, à l'hôte, au transport et à l'opération testés.

## Essayer une comparaison fondée sur les sources

1. Choisissez ci-dessus le serveur MCP Microsoft Learn et le serveur MCP Playwright. Ouvrez le README de chaque
   éditeur et identifiez une tâche qui y est décrite.
2. Pour chaque tâche, notez les données auxquelles le serveur pourrait accéder et s'il
   pourrait modifier quoi que ce soit. Par exemple, l'automatisation du navigateur peut interagir avec
   des pages ; utilisez un profil jetable plutôt qu'un compte connecté.
3. Choisissez celui qui convient le mieux pour trouver un article sur une API et expliquez ce qu'il reste
   à vérifier avant de le connecter à votre hôte.

**Vérification :** Les outils de recherche et de récupération documentés de Microsoft Learn conviennent à la récupération
d'articles ; Playwright est destiné à l'automatisation du navigateur. Ni la description d'une source
ni cette comparaison ne prouve la version du protocole ou les
autorisations du serveur dans votre environnement.

## Exercices complémentaires

1. Comparez deux intégrations pour une tâche. Expliquez laquelle nécessite le moins d'accès et
   quels éléments probants des sources étayent ce choix.
2. Concevez un flux de travail à trois serveurs avec une limite d'approbation distincte avant
   chaque écriture. Utilisez des bouchons locaux plutôt que de véritables écritures externes.
3. Mesurez un flux de travail en lecture seule par rapport à une référence manuelle. Consignez la tâche,
   la taille de l'échantillon, le taux d'erreur et la durée au lieu de supposer des gains de productivité.
4. Exécutez les [scénarios locaux](samples/python/README.md), puis expliquez pourquoi leurs
   tests réussis ne prouvent pas la compatibilité d'un serveur externe.

## Résumé et prochaines étapes

Choisissez les intégrations en fonction de la tâche, examinez leur éditeur et les autorisations demandées,
puis vérifiez séparément la compatibilité et l'exécution dans votre environnement.

Revenez aux [Leçons tirées des premières adoptions](README.md), ou passez au
[Module 10 : Créer des flux de travail MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->