# Leçons des premières adoptions

[![Vidéo présentant les leçons tirées des premiers utilisateurs de MCP](../../../translated_images/fr/08.980bb2babbaadd8a.webp)](https://youtu.be/jds7dSmNptE)

Utilisez la source versionnée ci-dessous si la vidéo présente une ancienne syntaxe du SDK.

MCP normalise l'accès aux outils, aux ressources et aux prompts. Il ne choisit pas de
modèle, n'impose pas la conformité sectorielle et ne rend pas à lui seul les actions d'un outil sûres.
Ce module distingue les **scénarios pédagogiques illustratifs** des **projets
externes documentés**, puis transforme ces scénarios en une application locale exécutable.

Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** Intermédiaire, avec des conseils accessibles aux débutants. **Durée :** 20 à 40 minutes
pour la leçon principale et l'exercice local, hors configuration et téléchargements. Les
projets facultatifs prennent plus de temps.

## Avant de commencer

Poursuivez avec le [Module 06 : Communauté et contributions](../06-CommunityContributions/README.md).
Révisez ses concepts et comprenez comment un hôte, un client, un serveur, un outil, une ressource et un
prompt s'articulent.
Si ces éléments ne vous sont pas familiers, revoyez les [concepts fondamentaux](../01-CoreConcepts/README.md).
L'exercice local nécessite Python et un terminal ; ses
[instructions de configuration](samples/python/README.md) indiquent les versions. Aucun compte
cloud ni aucune donnée réelle de client ne sont nécessaires.

Dans cette leçon, un **jeu de données fixe** est un jeu de données de test immuable, le **routage de modèles** consiste à
choisir le fournisseur de modèles qui traite une requête et l'**autorisation** consiste à
vérifier si une identité est autorisée à effectuer une action.
Un **SDK** est un kit de développement logiciel, un **schéma** décrit la structure des
données et un **transport** achemine les messages entre un client et un serveur.
**JSON-RPC** est le format de message utilisé par MCP pour les requêtes, les réponses et
les notifications ; les **métadonnées** sont des informations supplémentaires associées à un message.
Un **cache** stocke temporairement des résultats pour les réutiliser ; un **locataire** est une
organisation ou un autre client isolé.

Suivez cet itinéraire : exécutez le client local, lisez les trois scénarios, vérifiez votre
compréhension, puis choisissez si vous souhaitez explorer le
[guide des serveurs Microsoft](microsoft-mcp-servers.md). Ce guide est une branche facultative
avant de poursuivre avec le [Module 10 : Créer des workflows MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

## Objectifs pédagogiques

À la fin de ce module, vous serez capable de :

- Analyser les exigences d'intégration dans les domaines du support client, de la santé et de la finance.
- Créer et tester une application MCP avec des outils, des ressources et des prompts.
- Distinguer les fonctionnalités du protocole des politiques de l'hôte, du fournisseur et d'autorisation.
- Évaluer une implémentation externe à l'aide de sources et de preuves exécutables.
- Concevoir des expériences pour le routage, la gestion des prompts et la génération soumise à révision.

## Exécuter l'application pédagogique

Commencez par l'[exemple Python](samples/python/README.md). Il utilise le
SDK `mcp==2.3.0` officiel et uniquement des données synthétiques. Aucun compte, clé d'API, téléchargement de modèle,
dossier patient, base de données ou ressource payante n'est nécessaire.

Le [serveur](../../../07-LessonsfromEarlyAdoption/samples/python/server.py) expose trois outils en lecture seule, une ressource
et un prompt. Le [client](../../../07-LessonsfromEarlyAdoption/samples/python/client.py) démarre ce serveur via
l'entrée et la sortie standard (stdio), découvre ses fonctionnalités et appelle chacune d'elles.
Suivez le README de l'exemple pour l'exécuter une fois, puis gardez la sortie JSON
ouverte pendant que vous lisez les scénarios ci-dessous. Si la découverte expire, consultez la
section de dépannage de l'exemple et utilisez les valeurs attendues indiquées pour suivre
les concepts pendant que vous recherchez l'erreur.

Un seul langage exécutable permet de comparer les leçons liées aux domaines. Pour les autres langages,
étudiez les implémentations fonctionnelles des exemples versionnés
[C#](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/csharp)
et [Java](https://github.com/microsoft/mcp-for-beginners/tree/f2b321767b9f6197f950dc3e6ff5dd0b57542803/04-PracticalImplementation/samples/java/containerapp).
Il s'agit d'artefacts distincts du Module 04, et non d'implémentations C#/Java
de ces scénarios du Module 07.

### Nouveautés du protocole

Le [journal des modifications 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
décrit les changements importants pour ces exemples. Le SDK gère les messages du protocole,
afin que le code de l'application puisse se concentrer sur ses outils et ses données.

- Les requêtes modernes sont autonomes ; elles ne nécessitent pas de
  `initialize`/`notifications/initialized` ni de session au niveau du protocole.
- `server/discover` annonce les versions et les fonctionnalités prises en charge.
- Chaque requête contient la version du protocole et les fonctionnalités du client dans `_meta`.
  Les résultats contiennent `resultType` pour en identifier le type. Pour les résultats pouvant être mis en cache,
  `ttlMs` indique la durée de validité en millisecondes et `cacheScope` précise
  si une réponse est destinée à être publique ou privée.
- Les ressources manquantes utilisent `-32602` de JSON-RPC ; les révisions non prises en charge utilisent `-32022`.
- Les requêtes HTTP Streamable nécessitent `Mcp-Method` et, le cas échéant, `Mcp-Name`.
  Cet exemple utilise stdio et **ne teste pas les en-têtes HTTP ni l'autorisation à distance**.
- Les nouvelles applications ne devraient pas adopter Roots, Sampling ou Logging, désormais obsolètes.
  Gérez les appels aux fournisseurs de modèles dans l'application et les diagnostics stdio sur stderr.

Le SDK gère les enveloppes. À lui seul, le mode Python `Client(mode="2026-07-28")` ne constitue pas
une preuve de découverte : ce mode initialise un résultat de découverte local. L'exemple
envoie explicitement la requête de découverte au sous-processus et adopte la réponse validée.
Le SDK peut également prendre en charge des clients plus anciens ; il ne s'agit pas d'un exemple de rejet des anciennes versions.

## Trois scénarios illustratifs

Il s'agit de **scénarios de formation inventés**, et non de témoignages concernant des clients nommés ou anonymes.
Ils ne reposent sur aucune réduction mesurée des coûts, amélioration clinique,
accélération du déploiement ou certification de conformité.

### Scénario 1 : Support client d'entreprise

**Problème :** Différentes équipes d'assistance veulent fournir des réponses cohérentes tout en expérimentant
avec différents fournisseurs de modèles. Les connaissances partagées ne devraient pas dépendre des données d'entraînement d'un modèle
ni autoriser le modèle à mettre à jour les comptes clients.

**Conception de l'application :** Placez les articles d'assistance approuvés derrière un outil en lecture seule,
rendez leurs révisions visibles et exposez un prompt de révision réutilisable. L'hôte
choisit le modèle et présente la réponse proposée à un réviseur. Un outil distinct de création
de tickets, s'il est ajouté ultérieurement, nécessite sa propre politique d'autorisation et de confirmation ;
un prompt demandant une approbation n'est pas un mécanisme d'application des règles.

**Essayez :** Dans la sortie du client, repérez `support`. Le client appelle
`lookup_support_article` avec `topic="billing"`.
Le résultat contient l'article `KB-DEMO-001`, sa révision, des consignes fixes et
`requires_human_review=true`. Le sujet `account_access` déconseille de demander
des mots de passe ou des jetons d'accès. Les sujets inconnus produisent des erreurs d'outil explicites.

Le prompt `review_support_response` inclut l'article sélectionné et sa révision.
La récupération d'un prompt n'exécute pas de modèle et n'envoie pas de réponse à un client. La
ressource `training://scenarios` décrit le jeu de données fixe et les limites des données.

**Leçon :** MCP normalise l'interface permettant d'accéder au contexte approuvé. Le routage des modèles,
le stockage des identifiants, l'isolation du cache, l'application de la révision et les
autorisations du système de tickets restent à la charge de l'application. Les annotations d'outil sont des indications,
pas des contrôles d'accès.

**Exercice de conception :** Proposez une clé de cache contenant le locataire, la révision de l'article,
le contexte d'autorisation et la configuration du modèle. Expliquez comment la révocation de l'accès
invalide les réponses mises en cache. Ne mettez pas en cache le texte des clients simplement parce que deux
requêtes semblent similaires.

**Mesurez avant de prétendre à une amélioration :** Utilisez les mêmes questions synthétiques et
la même grille de révision pour chaque fournisseur. Consignez séparément l'exactitude des réponses, l'attribution des sources,
la latence, les jetons et les données de prix réelles. L'exemple n'effectue aucun appel de modèle,
il ne fournit donc aucune preuve sur les coûts des modèles ou la qualité des réponses.

### Scénario 2 : Références médicales et révision humaine

**Problème :** Une équipe clinique souhaite s'exercer à réviser des résumés générés par l'IA
sans exposer de données patient ni confondre la consultation de références avec le diagnostic.

**Conception de l'application :** Commencez par un cas fictif fixe et une provenance explicite.
Un déploiement réel nécessiterait la vérification des identités, l'autorisation au niveau des dossiers,
l'accès limité au strict nécessaire, des règles de conservation et des événements d'audit protégés de manière appropriée.
Un organisme de santé doit évaluer indépendamment les exigences juridiques,
cliniques et contractuelles applicables ; un paramètre de SDK ne peut pas certifier la
conformité à la loi HIPAA.

**Essayez :** Repérez `healthcare` dans la sortie du client. Le client appelle
`get_training_case` avec `case_id="DEMO-001"` et renvoie un
workflow fictif et trois étapes de révision : confirmer le jeu de données fixe, comparer avec
une source approuvée et demander l'avis d'un professionnel clinique qualifié pour l'interprétation.
Il n'accepte ni symptômes, ni antécédents, ni identifiant de patient, ni requête arbitraire.
Les autres identifiants de cas et les arguments obligatoires manquants entraînent un échec.

**Leçon :** Définissez les limites des données avant d'ajouter un connecteur de dossier médical
électronique (DME). Cet exemple récupère une référence de formation ; il ne
pose pas de diagnostic, ne recommande pas de traitement, ne s'intègre pas à un DME et ne démontre pas
l'efficacité clinique.

**Exercice de conception :** Représentez les limites d'autorisation entre l'hôte, le
serveur MCP et le stockage du DME. Décidez où vérifier l'accès du professionnel à l'origine de la requête
pour **chaque requête**. Décrivez les événements d'audit utiles sans inclure de texte
patient dans les journaux de diagnostic.

**Mesurez avant de prétendre à une amélioration :** Avec des jeux de données synthétiques approuvés par des cliniciens,
évaluez la fidélité aux sources et les informations omises. L'exemple n'établit ni la sécurité clinique,
ni l'efficacité en conditions réelles, ni la conformité juridique : aucune
étude clinique, aucun déploiement réel et aucune évaluation de conformité n'ont été réalisés.

### Scénario 3 : Calcul arithmétique du risque financier

**Problème :** Plusieurs services ont besoin d'un calcul reproductible, avec des
entrées explicites et une formule traçable, plutôt que de chiffres générés par un modèle sans révision.

**Conception de l'application :** Conservez les calculs déterministes dans le code de l'application.
Exposez des entrées limitées et des sorties structurées via MCP. Versionnez la formule
indépendamment du protocole et conservez suffisamment d'informations de provenance pour permettre une révision.

**Essayez :** Repérez `finance` dans la sortie du client. Le client appelle
`estimate_demo_expected_loss` avec les arguments texte suivants :

```json
{
  "exposure_usd": "1000.00",
  "default_probability": "0.02",
  "recovery_rate": "0.40"
}
```

La formule de démonstration multiplie l'exposition par la probabilité de défaut,
puis par un moins le taux de recouvrement. La perte attendue est de `"12.00"` USD.
La sortie inclut les chaînes d'entrée, `formula_version="demo-el-v1"`,
`synthetic=true` et une limite précisant qu'il ne s'agit pas d'un modèle de risque
calibré ni d'un conseil financier.

Les montants sont des chaînes décimales comprises entre zéro et `999999999.99`, avec au plus deux
décimales. Les probabilités et les taux de recouvrement sont compris entre zéro et un, avec
au plus quatre décimales. La notation scientifique, les valeurs non finies et les entrées
hors limites sont rejetées. Le calcul `Decimal` évite la dérive de la virgule flottante binaire ;
le montant final est arrondi aux centimes selon la méthode de l'arrondi à la moitié supérieure.

**Leçon :** Une formule reproductible ne prouve ni le calibrage du modèle,
ni l'équité, l'approbation réglementaire ou l'adéquation au crédit ou à l'investissement.
Ces éléments nécessitent des preuves et une gouvernance indépendantes.

**Exercice de conception :** Ajoutez une deuxième version de la formule à l'aide de jeux de données synthétiques.
Exigez la sélection explicite de la version et des cas de régression aux seuils d'arrondi.
Expliquez comment un auditeur distinguerait un changement de formule d'un changement des entrées.

**Mesurez avant de prétendre à une amélioration :** Vérifiez les résultats connus, les cas limites
et le comportement de rejet. Les tests vérifient l'arithmétique et le comportement du transport,
pas l'exactitude prédictive du risque, la détection des fraudes ou la conformité réglementaire.

## Tirer des enseignements de projets externes documentés

Consultez le [guide des serveurs MCP de Microsoft](microsoft-mcp-servers.md) pour connaître les sources,
les limites de configuration et l'état de compatibilité de chaque serveur. Un dépôt public
ou une page web accessible ne prouve pas la compatibilité filaire de `2026-07-28`.

### Automatisation du navigateur avec Playwright MCP

La [source de Playwright MCP](https://github.com/microsoft/playwright-mcp/blob/1c3292069e5e04b6f206734eaa64464c6fc10cea/README.md)
décrit des outils de navigateur qui utilisent des instantanés d'accessibilité structurés.
Un instantané d'accessibilité représente les éléments accessibles d'une page
et leurs relations sous forme de données structurées.
Utilisez l'implémentation de l'éditeur plutôt que de la reconstruire avec une
API `createServer` inventée.

Pour une expérience pédagogique, utilisez un profil de navigateur isolé et une page locale jetable.
Demandez d'abord la navigation et l'inspection, puis comparez tout test généré à des
assertions explicites. Traitez le contenu des pages comme une entrée non fiable.
L'accès au navigateur peut exposer des identifiants et effectuer des écritures ; MCP ne
isole pas un navigateur et ne rend pas chaque interaction auditable.

Avant de vous fier à Playwright MCP, vérifiez les révisions du protocole prises en charge et
le comportement du navigateur pour la version utilisée ; mesurez séparément
les effets sur la productivité.

### Azure MCP et hébergement : des sujets différents

Le [README d'Azure MCP](https://github.com/microsoft/mcp/blob/8806958dde090bd85d11f4a27c3bb5f2bed37db6/servers/Azure.Mcp.Server/README.md)
décrit les outils pour les services Azure et des options d'hébergement à distance distinctes.
Azure MCP Server n'est pas synonyme d'hébergement géré pour des applications MCP arbitraires.
Utilisez les modèles de déploiement documentés si vous choisissez de déployer ;
cette leçon ne contient aucune ressource personnalisée `mcp.microsoft.com/v1` exécutable.

Pour une expérience, identifiez une opération en lecture seule et le rôle disposant des moindres privilèges
nécessaire avant de connecter un compte. N'activez pas les opérations d'écriture
simplement pour explorer le catalogue.

Vérifiez l'accès aux services Azure, le déploiement, la configuration de l'identité, les limites
des autorisations cloud et les révisions du protocole pour votre propre environnement.

### NLWeb et Foundry

Le [README de NLWeb](https://github.com/nlweb-ai/NLWeb/blob/b423f15d9aeaa023ce75993ac9deed2354597043/README.md)
décrit des interfaces conversationnelles pour les sites web qui utilisent du contenu web structuré et
une fonctionnalité `ask` destinée à MCP. Il présente des implémentations de preuve de concept,
et non une garantie générale pour chaque déploiement.

L'[ancien dépôt expérimental Foundry](https://github.com/microsoft-foundry/mcp-foundry/blob/93bc2600ad0e65f6aac4de319347236be8bed580/README.md)
redirige désormais les utilisateurs vers une version préliminaire distante de Foundry MCP Server. Ne suivez pas les
anciennes instructions de lancement expérimental comme s'il s'agissait du service actuel.

Vérifiez la prise en charge du protocole et la préparation à la production pour un déploiement donné ;
ne supposez pas que l'un ou l'autre projet a mesuré les résultats obtenus par les clients.

## Projets pratiques

Il s'agit de travaux d'extension, et non d'exemples supplémentaires déjà réalisés ou testés.
Commencez en local avec des jeux de données synthétiques et des fournisseurs simulés.

### Projet 1 : Créer un routage multi-fournisseur

**Objectif :** Conserver une interface MCP tout en comparant trois adaptateurs de modèles.

Implémentez une politique de routage côté hôte avec des identifiants explicites de fournisseur et de modèle.
Commencez par trois doublures locales déterministes, puis testez les fournisseurs indisponibles,
les délais d'attente et les formats de réponse différents. Gardez les identifiants des fournisseurs hors
des invites et du contrôle de version. N'ajoutez un cache tenant-aware qu'après avoir défini ses règles
d'invalidation. Consignez les décisions de routage, la latence et les erreurs sans
journaliser les corps des requêtes sensibles.

**Éléments de preuve d'acceptation :** Exécutez le même jeu de cas de test avec chaque adaptateur ; indiquez
quel fournisseur a traité chaque requête, testez la propagation des délais d'attente et démontrez
qu'une entrée de cache ne peut pas franchir les limites d'un tenant ou d'une autorisation. Un tableau de bord
n'est utile que s'il reflète ces mesures plutôt que des économies inventées.

### Projet 2 : Gérer les versions approuvées des invites

**Objectif :** Versionner, réviser et récupérer des invites au moyen d'une API cohérente.

Étendez le scénario d'assistance avec un magasin d'invites versionnées. Séparez les versions brouillon et
approuvées, imposez l'approbation dans le code de l'application, et autorisez les lectures
et les modifications indépendamment. Incluez la version de l'invite dans les enregistrements d'évaluation.
Pour MCP moderne, ne faites pas dépendre le catalogue d'outils des requêtes antérieures
d'une connexion ; contrôlez l'accès aux données protégées au moment de l'exécution.

**Éléments de preuve d'acceptation :** Montrez qu'une modification non autorisée échoue, qu'une version
non approuvée ne peut pas être diffusée comme approuvée et qu'une évaluation peut être reproduite
à partir d'une version spécifiée. Utilisez uniquement un magasin de test local.

### Projet 3 : Générer du contenu avec révision

**Objectif :** Créer un flux de génération avec révision, commentaires et provenance.

Utilisez l'outil et l'invite d'assistance pour préparer le contexte destiné à une doublure de modèle locale.
Gardez le contenu récupéré séparé des instructions de confiance. Stockez la révision de la source,
la configuration du modèle et la décision du réviseur avec chaque brouillon.
Faites de la publication une opération distincte, explicitement autorisée ; n'ajoutez pas de véritables
envois de courriels, de tickets ou de publications sur les réseaux sociaux pour cet exercice.

**Éléments de preuve d'acceptation :** Faites la démonstration de la génération de brouillons, des parcours de révision
rejetée et approuvée, ainsi que d'une entrée contenant des instructions intégrées trompeuses.
Mesurez la concordance factuelle avec les articles fixes, et pas seulement la fluidité du résultat.

## Orientations futures et recherche

Considérez ces éléments comme des questions à examiner, et non comme des garanties du protocole déjà mises en œuvre :

- Comment l'autorisation et la fraîcheur du cache devraient-elles interagir entre les organisations ?
- Quels flux multimodaux tirent profit des ressources MCP plutôt que des entrées d'outil ?
- Comment un hôte peut-il comparer les changements de schéma, d'autorisations et de version avant d'activer
  une version mise à niveau du serveur ?
- Quelles preuves un registre devrait-il exiger au-delà de la description d'un éditeur ?
- Comment un déploiement en périphérie devrait-il arbitrer entre les limites de ressources et la latence des réponses ?

Comparez les propositions avec la
[spécification actuelle](https://modelcontextprotocol.io/specification/2026-07-28/)
et les [extensions](https://modelcontextprotocol.io/extensions/overview).
Ne décrivez pas une extension de conformité proposée ou un processus de certification comme une
fonctionnalité qui existe déjà.

## Vérifiez votre compréhension

1. Dans la sortie du client, quel champ indique que le cas de santé est
   synthétique ? Pourquoi ce résultat ne démontre-t-il pas une efficacité clinique ?
2. Vérifiez que `finance.expected_loss_usd` est `"12.00"`. Calculez
   1,000 × 0.02 × (1 − 0.40) et comparez le résultat.
3. Si une invite demande une approbation humaine, que doit également faire l'application
   avant de publier une réponse ?

**Vérification :** Le champ `synthetic` de l'objet de santé est `true` ; un cas
fictif n'est pas une étude clinique. Le calcul donne 12 USD. L'application
doit elle-même imposer la révision et l'autorisation : le texte de l'invite, à lui seul,
n'empêche pas une écriture.

## Exercices complémentaires

1. Remplacez la politique d'application d'un scénario tout en conservant son interface MCP.
   Déterminez quels tests devraient changer et lesquels devraient rester inchangés.
2. Rédigez une spécification technique pour un projet pratique, comprenant les limites
   des données, le comportement en cas d'échec et des critères d'acceptation exécutables.
3. Choisissez un serveur externe dans le guide complémentaire. Consignez sa version exacte,
   la version de l'hôte, le transport, la réponse de découverte et le résultat d'un outil en lecture seule.
   Notez toute étape que vous ne pouvez pas exécuter et expliquez pourquoi.
4. Proposez une expérience dans un autre secteur. Distinguez les objectifs illustratifs des
   résultats mesurés, et indiquez ce qui réfuterait votre hypothèse.

## Ressources supplémentaires

- [SDK Python officiel v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/2118f14f8a19bc158d8a1cf90af58d85d187f849)
- [Cycle de vie du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Autorisation du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Répertoire de projets MCP de Microsoft](https://github.com/microsoft/mcp)

## Résumé et prochaines étapes

L'exemple utilise MCP pour exposer des références synthétiques et des calculs
déterministes. L'application reste responsable des autorisations, de la révision et de tout
appel de modèle. Les descriptions externes des serveurs ne démontrent ni leur compatibilité
ni leur sécurité.

Vous pouvez explorer le [guide des serveurs Microsoft](microsoft-mcp-servers.md), ou
poursuivre le parcours guidé avec le [Module 10 : Créer des flux de travail MCP](../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->