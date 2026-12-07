# Communauté et contributions

Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** intermédiaire. **Durée estimée :** 20–40 minutes, sans compter la configuration.
L'[exercice pratique facultatif sur les CSV](samples/python/README.md) demande
environ 45–90 minutes, sans compter la configuration.

**Avant de commencer :** terminez les [sujets avancés du module 05](../05-AdvancedTopics/README.md),
ou consultez ses leçons selon vos besoins. Vous devez savoir comment un client MCP appelle un outil
du serveur et être à l'aise avec la lecture de fonctions Python et de JSON. Pour
l'exercice facultatif, vous aurez également besoin d'un terminal et de Python ; le fichier README
de l'exemple fournit des instructions de configuration.

[![Comment contribuer à MCP : outils, documentation, code et plus encore](../../../translated_images/fr/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Sélectionnez l'image pour regarder la leçon. Utilisez la source versionnée ci-dessous lorsque
la vidéo présente une ancienne syntaxe du SDK ou d'anciennes procédures de contribution.

## Présentation

Contribuez au Model Context Protocol (MCP) en apportant des améliorations à la documentation, en signalant des problèmes,
en corrigeant des kits de développement logiciel (SDK) et en développant des serveurs indépendamment maintenus.
Cette leçon associe des conseils pour la communauté à un outil exécutable pour
les valeurs séparées par des virgules (CSV), un format texte pour les données tabulaires.

Un SDK est une bibliothèque qui vous aide à implémenter le protocole. L'exemple utilise
le SDK Python `mcp==2.3.0` et CPython `3.13.17`. Sa version de paquet et la
révision du protocole sont des identifiants différents.

## Objectifs pédagogiques

À la fin de cette leçon, vous serez capable de :

- Trouver la communauté MCP et le canal de contribution appropriés.
- Distinguer les modifications de la spécification des contributions aux SDK et aux serveurs.
- Exécuter et explorer un outil MCP personnalisé.
- Préparer une contribution ciblée avec des éléments reproductibles.
- Expliquer comment partager un serveur sans inventer d'API de paquet au niveau du protocole.

## L'écosystème de la communauté MCP

Les responsables du protocole, les responsables des SDK, les auteurs de serveurs, les fournisseurs d'intégrations
et les utilisateurs contribuent dans différents dépôts. Commencez par consulter le guide de contribution
du projet plutôt que de supposer qu'une seule procédure s'applique partout.
Un **issue** décrit un problème ou une proposition ; une **pull request (PR)** propose
une modification précise à examiner. Un serveur expose des opérations appelées
**outils**, et un client demande ces opérations pour le compte de son hôte.

### Canaux et ressources officiels

- [Organisation GitHub de MCP](https://github.com/modelcontextprotocol)
- [Documentation de MCP](https://modelcontextprotocol.io/)
- [Spécification MCP](https://modelcontextprotocol.io/specification/2026-07-28/)
- [Canaux de communication MCP](https://modelcontextprotocol.io/community/communication)
- [Groupes de travail et groupes d'intérêt](https://modelcontextprotocol.io/community/working-interest-groups)
- [Serveurs de référence](https://github.com/modelcontextprotocol/servers)
- [Présentation officielle des SDK](https://modelcontextprotocol.io/docs/sdk)
- [Registre MCP](https://modelcontextprotocol.io/registry/about)

### Ressources communautaires

Les répertoires maintenus par la communauté, tels que
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) et
[PulseMCP](https://www.pulsemcp.com/), vous aident à découvrir des projets. Ils ne
prouvent pas qu'un serveur est sûr, maintenu ou compatible avec votre hôte.
Examinez son code source, l'historique des versions, les autorisations demandées et les preuves de test.
Consultez la page officielle des communications pour trouver les canaux de discussion actuels
au lieu de vous fier à une invitation ou à un identifiant non vérifié.

## Contribuer à MCP

### Choisir la bonne contribution

Un **schéma** décrit la structure des données. Un **test de régression** détecte un
problème précédemment observé s'il réapparaît.

| Contribution | Éléments à inclure |
| --- | --- |
| Spécification ou schéma | Problème, révision, discussion de groupe, prototype |
| Correction de bogue du SDK | Version exacte, reproduction, test de régression en échec |
| Documentation | Correction étayée par les sources, liens, exemples exécutables |
| Nouvel outil ou serveur | Versions, schémas, limites, tests, installation |
| Soutien communautaire | Détails de reproduction sans données privées |

Utilisez le guide de contribution à la spécification pour les modifications du protocole, le suivi des problèmes du
SDK concerné pour les bogues du SDK et le guide du dépôt de documentation
pour les corrections de documentation. Les nouveaux serveurs peuvent être hébergés dans leurs propres dépôts.

La documentation, le triage des problèmes, les tests, le mentorat et les améliorations de l'accessibilité
sont également des contributions précieuses. Respectez le code de conduite, la licence, les exigences de contribution
et la politique de divulgation de l'assistance de l'IA de chaque dépôt.

### Procédure de contribution à la spécification

Le [guide officiel de contribution](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
exige des preuves concrètes d'implémentation et oriente les propositions vers le
[processus de proposition d'amélioration de la spécification (SEP)](https://modelcontextprotocol.io/community/sep-guidelines).
Discutez d'une proposition avec le groupe de travail concerné avant de la rédiger, et
obtenez un parrainage avant de marquer une pull request SEP comme prête à être examinée.

À la date de vérification, seuls les membres de l'organisation GitHub `modelcontextprotocol`
peuvent ouvrir des pull requests dans le dépôt de la spécification.
Les non-membres doivent utiliser les modèles d'issue ou les groupes de travail du dépôt pour faire
examiner une modification. Cette restriction ne s'applique pas de manière générale aux SDK ni aux dépôts
de serveurs indépendants ; consultez leurs propres guides.

### Configurer le dépôt cible

Pour les travaux sur la spécification, suivez les
[instructions de configuration actuelles](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Utilisez son `.nvmrc` (version de Node) et son fichier de verrouillage (versions des dépendances), et non les
exigences d'exécution d'un SDK sans rapport. Les noms de scripts ci-dessous ont été vérifiés par rapport à
[`package.json` à `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json) :

| Tâche | Script en amont |
| --- | --- |
| Valider la source du schéma TypeScript | `npm run check:schema:ts` |
| Régénérer les artefacts du schéma | `npm run generate:schema` |
| Vérifier la documentation | `npm run check:docs` |
| Mettre en forme le code source et la documentation | `npm run format` |
| Prévisualiser la documentation | `npm run serve:docs` |

L'exercice CSV local n'exécute pas ces commandes en amont. Certaines nécessitent un
shell compatible POSIX, tel que Bash ; consultez le guide en amont pour votre
environnement. Ne modifiez pas manuellement les artefacts de schéma générés.

## Exercice de contribution : un serveur CSV local

Un outil MCP est une opération exposée par un serveur, pas une sous-classe d'une
« bibliothèque standard » définie par le protocole. Cet exemple créé pour le programme pédagogique utilise
les API `MCPServer` et `@mcp.tool()` du SDK Python officiel.

Ouvrez l'[exemple exécutable et les instructions de configuration](samples/python/README.md).
L'exercice est facultatif : vous pouvez lire les conseils de contribution et passer
au module 07 sans rien installer. Il communique par l'entrée et la sortie
standard (stdio), un canal local entre processus.
Les sources complètes sont :

- [Serveur](../../../06-CommunityContributions/samples/python/csv_server.py) : résumer un CSV, filtrer des lignes selon une
  sous-chaîne littérale ou convertir des lignes en enregistrements compatibles avec JSON.
- [Client](../../../06-CommunityContributions/samples/python/client.py) : lancer le serveur via stdio, envoyer
  une requête de découverte, répertorier son outil et tester chaque opération.
- [Tests](../../../06-CommunityContributions/samples/python/test_csv_server.py) : vérifier le comportement CSV, les entrées
  limitées, les erreurs visibles et les requêtes réelles au protocole.

L'exercice accepte uniquement du texte CSV. Il ne récupère pas d'URL, ne lit pas de fichiers locaux,
ne charge pas de modèles et ne nécessite pas pandas. La taille des entrées est limitée à 16 384 octets en UTF-8
(un encodage de caractères), 100 lignes de données et 32 colonnes. Il rejette
les en-têtes vides ou en double et les lignes dont le nombre de colonnes n'est pas cohérent. Les valeurs CSV restent
des chaînes : la conversion ne déduit pas les types
numériques, n'exécute pas de formules et ne modifie pas les fichiers.

### Contribuer à la correction d'un bogue

Imaginons qu'un filtre CSV traite à tort la valeur recherchée par un utilisateur comme une expression
régulière. Un `.` littéral correspondrait alors à presque toutes les lignes au lieu d'un
point. Le
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) de l'exemple illustre le comportement attendu
à l'aide d'un véritable appel d'outil. Il s'agit d'un exercice pédagogique, et non de l'affirmation
qu'un SDK officiel contient ce bogue.

Pour contribuer à un projet existant :

1. Reproduisez le comportement signalé sur une version précise.
2. Ajoutez un test de régression ciblé qui échoue avant la correction.
3. Apportez la correction la plus limitée possible et exécutez les vérifications prescrites par le projet.
4. Décrivez la cause, le comportement attendu et les résultats observés dans votre PR.

### Étendre l'outil

Choisissez une amélioration, comme la sélection d’un sous-ensemble de colonnes. Définissez le
contrat d’entrée/sortie, préservez les limites existantes, rejetez les colonnes inconnues,
et ajoutez un véritable test client avant de modifier l’implémentation. Ne renvoyez pas
de message de réussite pour une opération qui n’a pas été implémentée.

Le serveur implémente déjà le résumé, le filtrage et la conversion. Une opération de
transformation n’est volontairement pas annoncée ; l’ajouter est une tâche d’extension,
et non un chemin inachevé dissimulé derrière une réponse positive.

### Comprendre le comportement actuel du protocole

MCP `2026-07-28` transporte la version, l’identité et les capacités dans chaque requête ;
il n’utilise ni poignée de main d’initialisation ni identifiant de session MCP. Voir
[versionnement et compatibilité](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

Le client d’exemple envoie `server/discover` pour demander au serveur quelles versions
et capacités du protocole il prend en charge. Il valide la réponse et sélectionne la
révision cible. Le client Python épinglé peut sinon utiliser un résultat de découverte
créé localement ; la requête explicite vérifie donc le serveur réel. Il
répertorie ensuite l’outil et effectue de véritables appels via stdio.

Le SDK génère et valide le schéma d’entrée de l’outil (une description des
arguments acceptés) à partir de la signature de sa fonction annotée. La validation
de l’application applique toujours les limites en octets UTF-8 et en nombre de lignes.
Un CSV invalide renvoie un résultat d’outil contenant une erreur, pas des données fabriquées ni une
réponse vide présentée comme une réussite. Les tests vérifient aussi le rejet d’une révision du protocole non prise en charge.

## Créer et partager des serveurs MCP

### Utiliser un SDK officiel

La [présentation du SDK](https://modelcontextprotocol.io/docs/sdk) renvoie vers les implémentations
des différents langages et leurs niveaux de prise en charge. Pour un autre langage, commencez par
ses exemples actuels et ses manifestes de paquets plutôt que de traduire des noms de classes Python
en API supposées.

L’exemple exécutable de ce module est en Python. Pour un autre langage, suivez le
guide de contribution de son SDK et vérifiez la version choisie avant publication.

### Partager du code et des instructions d’installation

Partagez un dépôt de serveur avec une licence, des dépendances épinglées, du code source
exécutable, des tests et un fichier README. Documentez son transport, les révisions du protocole prises en charge,
les schémas d’entrée/sortie, les cas d’erreur, les autorisations et les limites de ressources.
Faites la distinction entre un processus local stdio et un service distant.

Si vous distribuez un paquet Python, suivez le
[Guide de l’utilisateur de l’empaquetage Python](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Utilisez son processus `pyproject.toml` actuel et testez l’installation de l’
artefact construit dans un environnement propre. Ne supposez pas que l’importation d’un paquet fictif
`mcp_tools` ou `mcp_server` implémente le SDK MCP. La dépendance au SDK officiel
utilisée ici est `mcp`.

Cet exercice ne publie pas de paquet, ne soumet pas de fiche au registre et ne déploie pas
de service distant. La publication nécessite votre propre identité de paquet, vos identifiants,
et une validation de la version. Ne mettez jamais d’identifiants dans le code source ou les journaux.

### Utiliser le registre MCP existant

Le [registre MCP officiel](https://modelcontextprotocol.io/registry/about)
fournit déjà la découverte des métadonnées des serveurs. Il renvoie vers des paquets ou des serveurs distants ;
ce n’est ni un hébergeur de paquets ni un registre d’appels d’outils individuels.
Il est actuellement décrit comme une préversion ; vérifiez donc le schéma actuel et le
[guide de publication](https://modelcontextprotocol.io/registry/quickstart)
avant de soumettre des métadonnées.

Pour un projet communautaire, envisagez d’améliorer la documentation ou de créer un
répertoire en lecture seule s’appuyant sur son API documentée. Ne confondez pas une démo CRUD en mémoire
avec un registre de production. La publication et la suppression nécessitent une vérification
d’identité, une autorisation, un stockage durable, des mesures de lutte contre les abus et un
responsable opérationnel. Une fiche dans un registre ne remplace pas l’examen d’un serveur.

### Atelier : découvrir ne signifie pas faire confiance

[Découvrir ne signifie pas faire confiance](discover-vs-trust/README.md) (45 à 60 min,
plus une activité facultative de 15 minutes) compare une fiche du registre, une carte
de serveur, `server/discover` et `tools/list`. Vous validez un `server.json` local
par rapport à un schéma épinglé et à ses métadonnées de paquet, épinglez les définitions d’outils afin qu’une
description modifiée nécessite une nouvelle approbation, et séparez la découverte des
autorisations. La [comparaison des extensions](discover-vs-trust/extensions-comparison.md)
indique l’étape du cycle de vie publiée pour Skills, les cartes de serveur et les événements.
Rien n’est publié dans un véritable registre.

## Bonnes pratiques de collaboration et de partage

Gardez les demandes de tirage ciblées et répondez de manière constructive aux commentaires. Une
revue utile vérifie :

- **Clarté :** un autre contributeur peut-il installer et comprendre l’exemple ?
- **Exactitude :** les tests couvrent-ils le comportement réel du protocole et les cas d’échec ?
- **Compatibilité :** le SDK, l’environnement d’exécution et la révision du protocole sont-ils explicites ?
- **Autorisations :** l’accès aux données, les appels externes et les effets secondaires sont-ils clairs ?
- **Exhaustivité :** les dépendances, les limitations et les commandes sont-elles documentées ?

Signalez les problèmes de sécurité en privé en suivant la politique de sécurité
du projet concerné. Ne publiez pas de détails non divulgués, de jetons, de données CSV privées ni de journaux sensibles
permettant de reproduire le problème dans un ticket ou une demande de tirage public.

## Points clés à retenir

- Choisissez le bon dépôt et suivez son processus de contribution actuel.
- Utilisez les API des SDK officiels et présentez honnêtement les exemples pédagogiques.
- Testez les opérations réussies et les échecs via le transport réel.
- Partagez des preuves reproductibles, plutôt que d’affirmer que des exemples non exécutés fonctionnent.
- Distinguez la distribution de paquets, la découverte de serveurs et l’invocation d’outils.

## Vérifiez votre compréhension

1. Un serveur renvoie les mauvaises lignes pour un filtre littéral. Où signaleriez-vous
   le problème, et quels éléments aideraient un responsable à le reproduire ?
2. Pourquoi une fiche dans un registre ne prouve-t-elle pas qu’un serveur peut être exécuté sans risque ?
3. Pourquoi l’exemple envoie-t-il explicitement `server/discover` ?

<details>
<summary>Réponses suggérées</summary>

1. Utilisez le suivi des problèmes du serveur et indiquez sa version, un petit jeu
   de données non sensible, le résultat attendu, le résultat obtenu et les étapes de reproduction.
2. Une fiche décrit un serveur ; elle ne valide pas indépendamment son code,
   ses autorisations, sa maintenance ou sa compatibilité.
3. La requête vérifie les versions et les capacités annoncées par le serveur réel,
   au lieu de s’appuyer sur le résultat de découverte créé localement par le client.

</details>

Pour vous entraîner, exécutez l’[exercice CSV facultatif](samples/python/README.md), puis
essayez l’amélioration dans [Étendre l’outil](#extend-the-tool). Si vous partagez une
modification, suivez la politique de contribution du projet concerné.

## Ressources supplémentaires

- [Code source du SDK Python `v2.3.0`](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Guide de contribution au SDK Python](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [Projets communautaires MCP](https://github.com/topics/model-context-protocol)

## Et ensuite

Précédent : [Sujets avancés](../05-AdvancedTopics/README.md) |
Pratique facultative : [Exemple CSV local](samples/python/README.md) |
Suivant : [Leçons tirées des premières adoptions](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->