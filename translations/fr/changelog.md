# Journal des modifications : programme MCP pour débutants

Ce document recense toutes les modifications importantes apportées au programme Model Context Protocol (MCP) pour débutants. Les modifications sont présentées par ordre chronologique inverse (les plus récentes en premier).

## 10 décembre 2026

### Actualisation des outils, des exemples de modèles et des dépendances

- Ajout d’un exercice facultatif de recherche de code [local](./03-GettingStarted/02-client/solution/python/code-lookup/README.md)
  utilisant un dépôt jetable ainsi qu’un client et un serveur Python stdio. Il
  explique les autorisations de processus, les caches locaux et l’exposition des données des modèles.
- Mise à jour des recommandations actuelles pour Inspector et des commandes exécutables vers la version corrigée
  [Inspector 2.18.0](./03-GettingStarted/13-mcp-inspector/README.md).
  La version antérieure 2.17.0 est concernée par un
  [avis de sécurité en amont](https://github.com/modelcontextprotocol/inspector/security/advisories/GHSA-2mr9-588x-f57x).
  Les enregistrements de validation historiques conservent les versions qu’ils ont testées.
- Remplacement des exemples utilisant des modèles obsolètes dans la configuration Foundry Toolbox
  et dans la [leçon sur la génération directe](./05-AdvancedTopics/mcp-sampling/README.md)
  par `gpt-5.6-sol`. L’exemple de génération utilise l’effort de raisonnement de l’API Responses
  plutôt que la température et explique les limites de jetons de sortie.
- Mise à jour des dépendances OpenAI, httpx2 et Azure Identity dans les exemples concernés.
  Le module 10 vérifie désormais la cohérence du fichier de verrouillage et valide les installations figées `uv` et
  avec vérification des hachages `pip` dans CI.
- Verrouillage de la version de `httpx2` du module 11 à `2.17.1`, compatible avec son environnement d’exécution documenté
  Python 3.13, et ajout de `aiohttp`, requis par Azure Identity asynchrone.
- Correction des [C# liens de la leçon client vers les exemples officiels d’invites et de ressources.](./03-GettingStarted/02-client/README.md)
  liens vers les exemples officiels d’invites et de ressources.

## 5 décembre 2026

### Traitement des problèmes relevés lors de l’examen de préparation à la publication

- Mise à jour du remplacement immuable `cross-spawn` vers la version amont 7.1.1
  du commit et actualisation des fichiers de verrouillage npm concernés pour
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Cela remplace l’atténuation antérieure de la version 7.1.0 pour le nouvel avis publié ;
  l’enregistrement de migration daté reste inchangé.
- Suppression des propriétés superflues non approuvées avant le transfert des requêtes du fournisseur,
  et rejet de plusieurs méthodes d’authentification client sur les deux points de terminaison locaux
  de jetons. Les tests de régression Python et TypeScript couvrent les correctifs.
- Actualisation du modèle de signalement de sécurité Microsoft et exclusion des variantes
  d’environnement local, des sorties de compilation imbriquées et des caches pytest, tout en conservant
  les modèles d’environnement.
- Suppression du contrôle de version de trois fichiers MCP Apps générés. Les instructions de l’exemple
  compilent maintenant son bundle d’interface avant le démarrage ; la compilation propre et le
  test de ressource reposant sur le SDK régénèrent les fichiers requis.
- Correction des résumés de conformité actuels et actualisation des preuves CI des exemples du README
  avec le dernier résultat 37/37 de l’exécution de la branche principale, et remplacement de deux destinations de badges Watch
  et Star rompues. Les résultats d’audit datés antérieurs restent inchangés.

### Compléter la validation de conformité/client-serveur

- Ajout d’un pilote Python du SDK, limité à la boucle locale, pour les 32 scénarios client amont requis,
  sans référence de défaillance, avec conservation des enregistrements filaires par scénario.
- Ajout d’un client négatif qui doit échouer précisément au contrôle des métadonnées manquantes.
  Les tests du lanceur rejettent les preuves manquantes, les réussites inattendues et les échecs sans rapport.
- Correction de la mise en tampon par la passerelle Python canonique des réponses d’abonnement, avec ajout
  de métadonnées d’identité du réplica. Quatre vérifications réussissent désormais, réduisant la référence
  de 34 à 30 ; les lacunes restantes sont explicites et ne permettent pas de revendiquer une conformité complète.
- La correction ultérieure de l’origine en boucle locale réduit cette référence à 29 vérifications,
  chacune portant la mention `not implemented in lesson scope`. Le jeu de référence distinct
  réussit les 37/37 scénarios serveur requis sans référence de défaillance ; son
  résultat ne certifie pas l’exemple de leçon sur les paniers.
- Mise à jour de la [documentation de validation](./.github/conformance/README.md), des tests de la
  leçon, de la matrice de capacités et du rapport d’implémentation. Cela remplace l’affirmation antérieure
  de validation limitée au serveur ; les résultats historiques restent dans l’historique Git.

### Conservation des preuves datées d’interopérabilité à distance

- Ajout d’ [observations des échanges filaires de Microsoft Learn](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md):
  une sonde de découverte de juillet refusée et une connexion héritée distincte et explicite
  qui a négocié 2025-06-18 et répertorié les outils. Aucun appel d’outil ni identifiant d’accès.
- Ajout d’un observateur facultatif et de cinq tests hors ligne qui rejettent toute rétrogradation silencieuse,
  séparent les échecs d’autorisation et empêchent de présenter un catalogue hérité comme une preuve
  de juillet. CI des exemples les relance également lorsqu’une capture change.
- Mise à jour de la matrice de capacités et du rapport d’implémentation, tout en conservant les réserves
  sur le point de terminaison hébergé Foundry et l’observation du 3 décembre.

## 4 décembre 2026

### Combler les lacunes de production dans la note de décision

- Ajout de travaux pratiques, chacun avec des fixtures locales et des tests négatifs :
  - [Tâches durables](./05-AdvancedTopics/mcp-tasks/README.md): facultatives,
    handles persistants, `tasks/update` entrée, intention d’annulation et refus d’un
    autre appelant.
  - [Politique de passerelle](./05-AdvancedTopics/mcp-gateway-policy/README.md):
    routage et `Mcp-Param-*` en-têtes vérifiés par rapport au corps, élévation de portée,
    et contexte de trace W3C.
  - [Option d’authentification d’entreprise](./05-AdvancedTopics/mcp-enterprise-auth/README.md):
    délégation utilisateur, identifiants client et échange EMA ID-JAG, avec
    trois audiences distinctes.
  - [La découverte n’est pas une preuve de confiance](./06-CommunityContributions/discover-vs-trust/README.md):
    validation `server.json` locale, extensions Beta étiquetées selon leur étape, et une
    option Skills comparant une compétence de confiance à une version modifiée.
  - [Migrer un pair de novembre](./03-GettingStarted/20-migrate-legacy-peer/README.md):
    anciennes et nouvelles traces, échec en cas de rétrogradation silencieuse et fiche de migration
    par langage. Les solutions Python, TypeScript, C#, Rust et Java pilotent les mêmes pairs figés avec leur propre SDK, et chacune prouve qu’une erreur
    d’autorisation ne sélectionne jamais l’ancienne révision.
    Deux réplicas réels
  - [et](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    conception d’outils [Étendue des leçons existantes :](./08-BestPractices/tool-design/README.md).
- La version 3.18 ajoute un flux de consentement en mode URL.
  - La version 3.19 ajoute la déduplication au niveau de l’application et un enregistreur filaire.
  - La version 5.4 met désormais en avant les arguments explicites, les URI de ressources et l’autorisation.
  - La version 5.6 est renommée « Appeler directement un modèle ».
  - Les phrases sur le cycle de vie des versions 3.2 et 3.13 ne prétendent plus qu’une première
  - requête est universelle.
    Portage de la leçon de base sans état vers Java et Rust, et de la leçon à plusieurs allers-retours
- vers Java. Les cinq langages rejouent maintenant une même transcription filaire partagée dans
  la CI des exemples.
  Découverte : le SDK TypeScript 2.4.0
- cesse de vérifier la version du protocole `serveStdio` après la première requête moderne. L’exemple TypeScript de base sans état
  ajoute une vérification étiquetée pour chaque requête, qui renvoie
  , et la `-32022`fiche de migration TypeScript
  [en explique la raison.](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  Mise à jour des exemples et des tests C
- de 2.4.0 à 2.4.1.# Ajout d’un workflow de conformité amont épinglé sur `ModelContextProtocol` . Il exécute le serveur de la leçon 3.17
- avec une référence enregistrée des échecs connus, exige qu’un serveur fixture
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`réussisse tous les scénarios requis et qu’un serveur volontairement défectueux
  échoue aux vérifications de version.
  Mise à jour de
  : portée 00–12, matrice des SDK datée et
- distinction entre Inspector, la restauration des paquets et les résultats de conformité. `AGENTS.md`Ajout de portages TypeScript du
  atelier sur la mise en cache
- de l’
  [atelier sur la politique de passerelle](./04-PracticalImplementation/caching/typescript/README.md),
  et du contrat de base de l’ [option d’authentification d’entreprise](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  . Chacun s’exécute dans la CI des exemples.
  [Ajout de traces capturées à](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  la diffusion en temps réel
- et aux [modules de fiabilité](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  « redemander plus tard », « me prévenir lorsque le catalogue change » et « me dire où en est cette [requête », côte à côte, avec une trace d’échec pour chacun.](./08-BestPractices/reliability-sidecars/README.md):
  Ajout d’une
  matrice de capacités
- qui indique les preuves, ou une raison NON VÉRIFIÉE, pour chaque cellule de langage. [Ajouter des ateliers sur les abonnements et la mise en cache](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  Ajout de la

### leçon 3.19

- en [Python : un](./03-GettingStarted/19-subscriptions/README.md) flux avec un filtre de ressource, le
  filtre confirmé et l’identifiant d’abonnement, l’éviction du cache à la `subscriptions/listen` fermeture normale du serveur et la reprise de l’écoute avec une nouvelle récupération, car les événements manqués
  ne sont pas rejoués. Huit tests du SDK s’exécutent dans CI, dont la fin de fichier de transport brut, `ResourceUpdated`,
  une nouvelle connexion, la réconciliation d’un cache périmé et les mises à jour après récupération.
  Ajout de l’
  atelier sur la mise en cache
- au [module 4 :](./04-PracticalImplementation/caching/README.md) et
  indications, `ttlMs` modes de cache, `cacheScope` éviction des curseurs périmés et magasins partagés partitionnés. Les partitions de cache privé `use`/`refresh`/`bypass` incluent les identifiants validés et le contexte d’autorisation effectif,
  pas seulement un identifiant utilisateur. Les régressions couvrent la réduction des portées, la rotation des jetons,
  les changements de politique et les changements de locataire pour un même sujet.
  Correction du journal des messages d’Inspector
  un exemple privilégiant la découverte, et non une
- négociation obligatoire (, ainsi que des notes sur les
  leçons client et la découverte, les)exigences de la leçon sur la sécurité `ping` et les éléments de renforcement OAuth, ainsi que la formulation sur la reprise des abonnements et les étapes des extensions dans le
  guide du 28/07/2026. `_meta` Les bonnes pratiques répertorient désormais le
  type de résultat de l’extension Tasks.
  Transférer des requêtes segmentées via la nouvelle passerelle `task` Correction de la passerelle TypeScript de la leçon 3.17 qui renvoyait HTTP 500 pour des requêtes segmentées valides,

### en supprimant l’en-tête transfer-encoding entrant avant de transférer son corps mis en tampon. Les tests inter-réplicas envoient désormais directement les requêtes segmentées

- via la passerelle de chaque langage, sans l’enregistreur de test.
  Corriger la dépendance de lancement de processus des nouveaux exemples
  Épinglage de la dépendance transitive des deux nouveaux exemples TypeScript
  sur

### le commit de version amont 7.1.0 vérifié, comme pour les exemples existants.

- Cela corrige l’ `cross-spawn` injection de commandes dans les fichiers batch Windows
  et l’
  injection d’arguments Windows [sans modifier les versions épinglées du SDK MCP.](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  Ajouter des exemples d’élicitation à plusieurs allers-retours [Ajout de la](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  leçon 3.18

### en

- Python, TypeScript et C [: sélection de style non sensible avec](./03-GettingStarted/18-multi-round-trip/README.md) des décisions explicites de l’utilisateur, un état protégé, de nouveaux identifiants de nouvelle tentative et un écho exact de l’état.
  Ajout de vérifications des capacités, de l’acceptation, du#refus, de l’annulation, des entrées mal formées, de la falsification, de l’expiration,
  de l’association des arguments à l’appelant
- et de la relecture, avec de vrais serveurs et clients SDK. L’aperçu est en lecture seule ; la protection de l’état n’impose pas un usage unique./Ajout de liens vers les nouvelles leçons sur l’élicitation et le contexte explicite dans la/note de remplacement de Sampling
  Les exemples utilisant directement un fournisseur restent le remplacement recommandé pour la génération./Ajouter des exemples modernes sans état
  Ajout de la
- leçon 3.17
  [en Python,](./03-GettingStarted/14-sampling/README.md).
  TypeScript et C

### : découverte réelle, métadonnées de requête indépendantes, handles de panier explicitement liés à

- l’appelant, documents autorisés par liste blanche et deux écouteurs SDK [derrière une passerelle à répartition circulaire.](./03-GettingStarted/17-stateless-core/README.md) Ajout de tests filaires et de clients SDK pour la continuation inter-réplicas, la propriété,
  la cohérence des en-têtes, les erreurs de version et les indications de cache privé. L’exemple utilise#des identités pédagogiques en boucle locale et un stockage partagé en processus, et non une
  authentification de production ni une persistance distribuée.
  Corriger les dépendances dotenv vulnérables
- Mise à jour des solutions Python de client de modèle et d’authentification à portée limitée, de
  à
  , première version corrigée pour
  CVE-2026-28684

### L’avis concerne le suivi de liens symboliques lors de la

- réécriture ; ces
  `python-dotenv==1.2.1` exemples chargent des fichiers d’environnement au lieu d’appeler les API d’écriture concernées. `1.2.2`Les deux autres alertes dotenv faisaient référence aux manifestes de la leçon 3.14 supprimés dans la
  [couche de suppression. GitHub indique maintenant que les alertes 1602](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  et 1603 ont été corrigées après que les suppressions `.env` ont atteint la branche par défaut ; elles n’ont pas été ignorées manuellement.
  Supprimer les exemples MCP autonomes invalides
- Suppression de la liste orpheline du client Rust : son cycle de vie hérité et le chemin frère inexistant
  sont remplacés par le client Rust moderne exécutable/Suppression du code Sampling autonome de la leçon 3.14, de l’affectation de produit et de la comparaison directe avec le fournisseur en doublon. Sampling reste déconseillé, même
  dans MRTR ;

### ce qui l’a remplacé

- renvoie vers les clients utilisant directement un fournisseur, la génération directe et l’élicitation actuelle.
  lien vers le client Rust moderne
  [Suppression du code Sampling autonome de la leçon 3.14, de l’affectation de produit et de la comparaison directe avec le fournisseur en doublon. Sampling reste déconseillé, même](./03-GettingStarted/02-client/solution/rust/README.md).
- dans MRTR ;
  ce qui l’a remplacé
  renvoie vers les clients utilisant directement un fournisseur, la génération directe et l’élicitation actuelle. [liens vers les clients utilisant directement un fournisseur, la génération directe et l’élicitation actuelle.](./03-GettingStarted/14-sampling/README.md)
  .
- Navigation mise à jour et composition de la suite d’exemples. Intégrité de la continuation,
  expiration, liaison de l’appelant/et contrôles anti-rejeu restent dans un
  dispositif de test réservé à l’élicitation ; aucune charge utile Sampling obsolète n’est nécessaire.
- Conservation de la [leçon sur les nouveautés](./01-CoreConcepts/mcp-2026-07-28.md),
  des leçons du module 05 sur le contexte explicite et la génération directe, ainsi que des entrées historiques
  ci-dessous. Aucune version du SDK n’a changé et aucun nouvel exemple pédagogique n’a été ajouté.
- Les fichiers de traduction n’ont pas été modifiés. Les suppressions exactes, les liens de remplacement,
  les limites de validation et les sources de régénération sont consignées dans le
  [registre de migration](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Audit de migration des exemples MCP 2026-07-28

Un audit de chaque exemple par rapport à la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
a révélé que le dépôt utilisait déjà les SDK cibles ; la migration est donc limitée. L’
inventaire complet et les résultats figurent dans
[working/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Serveur des travaux pratiques sur les bases de données (`11-MCPServerHandsOnLabs/solution`)** n’utilise
  plus l’utilitaire de journalisation de protocole obsolète du SDK. L’outil de rapport journalise un
  nombre de lignes assaini dans stderr via le module Python `logging` , car la capacité Logging
  est obsolète dans la version 2026-07-28. Les tests sur le protocole et le texte anglais des travaux pratiques
  ont été mis à jour en conséquence, et la suite réussit désormais avec les avertissements d’obsolescence
  traités comme des erreurs.
- **Serveur TypeScript stdio (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  La description du paquet indique maintenant la spécification 2026-07-28 au lieu de 2025-11-25.
  Le code utilisait déjà le `serveStdio` point d’entrée moderne.
- Aucune version du SDK n’a changé ; les versions épinglées existantes correspondent déjà aux cibles actuelles.

## 3 décembre 2026

Les entrées de cette date sont classées de la plus récente à la plus ancienne.

### Couverture de Microsoft Foundry Toolbox (phases 1 à 3)

Fusionné le 3 décembre 2026 sous la forme de trois PR empilées :
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (phase 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (phase 2) et
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (phase 3),
chacune s’appuyant sur la précédente.

- **Explication des différences entre Foundry Toolkit, Toolbox et le pont MCP** dans la leçon 3.7 et la
  leçon 5.13. Ajout d’entrées de glossaire avec liens croisés pour Foundry Toolkit, Foundry
  Toolbox et le pont MCP, portant le nombre de termes du
  [glossaire](./00-Introduction/glossary.md) à 45 (#1335).
- **Ajout de la leçon facultative 3.16,
  [Qu’est-ce que Foundry Toolbox ?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  marquée *Facultative – cloud requis*. Elle répertorie les outils d’une toolbox à l’aide de MCP
  Inspector et d’un client Python, explique que `require_approval=always`
  ne bloque pas un appel au niveau du point de terminaison et comprend des étapes de nettoyage. Les
  tests hors ligne se trouvent dans `03-GettingStarted/tests/python/test_toolbox.py`; les exécutions en direct
  avec une véritable toolbox n’ont pas été effectuées (#1336).
- **Ajout de la leçon facultative 5.18,
  [Agent hébergé avec Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  marquée *Facultative – cloud requis*, avec uniquement des exemples Python et .NET. Un
  appelant demande l’autorisation de l’utilisateur avant tout outil nécessitant une approbation et refuse l’appel lorsqu’aucune
  personne ne peut répondre. La leçon traite également de l’épinglage des versions, de la recherche d’outils et de
  l’authentification au nom de l’utilisateur, signale les fonctionnalités en aperçu et comprend des
  étapes de nettoyage. Les tests d’approbation hors ligne s’exécutent dans CI : (pytest pour Python et un exécuteur de tests élémentaires
  .NET); aucune exécution en direct avec une véritable toolbox n’a été effectuée
  (#1337).
- **Les deux leçons ont été répertoriées comme *Facultative – cloud requis*** dans le README racine,
  le guide d’étude et les listes de leçons des modules 03 et 05. Chaque entrée
  précise que la leçon nécessite des ressources Azure (payantes). Le registre de validation des exemples
  (`.github/samples.json`) comprend maintenant l’exemple Python de la leçon 3.16 et les projets .NET de la
  leçon 5.18, et Dependabot vérifie les paquets NuGet dans la
  `05-AdvancedTopics`.
- **Validation de la branche principale:** Au `main` commit `8c13e61`, l’
  [exécution de validation des exemples](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  a réussi les 31 tâches (une tâche de sélection et 30 tâches de projets d’exemple). Celles-ci
  comprennent les tests Python du module 03, qui couvrent la leçon 3.16, ainsi que les
  tâches Python et .NET de la leçon 5.18. L’
  [exécution CodeQL](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  a réussi les six analyses de langage. Les exécutions de validation des exemples pour les deux commits de fusion
  précédents ont été annulées, car le workflow annule toute exécution en cours
  lorsqu’un nouvel envoi arrive. Les tests des exemples s’exécutent hors ligne ; aucun n’a utilisé de
  toolbox en direct, de ressources Azure ni de modèle déployé.
- La compatibilité de Toolbox avec MCP `2026-07-28` n’a pas été testée dans ce
  cours. Le problème de suivi,
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334), a été
  clos avec une note indiquant que la validation fait l’objet d’un suivi auprès de l’équipe Toolbox. Aucun résultat de test de compatibilité n’est consigné ici.
  Les modifications des sources anglaises nécessitent une retraduction automatique, notamment pour la nouvelle
- leçon et les nouveaux fichiers README d’exemples. Les traductions générées et les images traduites
  n’ont pas été modifiées.
  Parcours d’apprentissage pour débutants et état actuel

### Fusionné dans les PR

à [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
, une [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332)PR par domaine. Il s’agissait principalement de modifications documentaires, mais quatre PR ont également
modifié du code, des notebooks ou des tests, comme indiqué
ci-dessous (Réorientation du README racine).

- **vers une prise en main rapide, des objectifs d’apprentissage, un parcours en cinq étapes,** des estimations de niveau et de durée, ainsi que les connaissances préalables essentielles.
  Les informations destinées aux responsables de maintenance ont été retirées du contenu pour les apprenants et déplacées dans ce
  journal des modifications et le
  rapport de remédiation [Ajout d’un glossaire](./REMEDIATION_REPORT.md).
- **de 42 termes essentiels dans** et mise à jour du
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) guide d’étude
  avec des parcours d’apprentissage, dont un [parcours accéléré](./study_guide.md) 00, 01, 03.01, 03.02, 03.13, puis 02
  avec des estimations de durée. (Révision des 13 modules) pour les débutants, avec des objectifs,
- **des prérequis et des étapes suivantes plus clairs. La PR de chaque module répertorie ses sources anglaises (00-12)** modifiées.
  Modifications du code et des tests en parallèle des leçons
  Les appels d’outils suggérés par le modèle nécessitent désormais une approbation dans les solutions clientes LLM
- **pour les cinq langages, et la leçon MCP Apps nomme ses commandes:**
  - La solution TypeScript simple-auth gère les fichiers de jetons dans un module dédié
    et comprend des tests de jetons
    (#1332).
  - Ajout d’un test Python pour la calculatrice
    et d’un (#1332).
  - test documentaire pour les travaux pratiques sur les bases de données
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) Révision de deux notebooks du module 05
    et mise à jour du registre de validation des exemples
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - et de ses tests (#1323) Validation de la branche principale
    Au (`.github/samples.json`) commit (#1332).
- **, l’:** exécution de validation des exemples `main` a réussi les 29 tâches `5fea3b7`une tâche de sélection et 28 tâches de projets d’exemple
  [, et l’](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  exécution CodeQL (a réussi les six analyses de langage. Ces chiffres concernent uniquement ces workflows.)Ils ne prouvent pas que chaque extrait de leçon s’exécute et ne couvrent pas les fournisseurs en direct,
  [les outils graphiques ou les technologies d’assistance, la confidentialité des fichiers de jetons sous Windows](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  ni la clôture d’alertes de sécurité.
  Les modifications des sources anglaises nécessitent une retraduction automatique. Aucune modification des traductions
  n’a été intégrée depuis le 2 décembre ; les copies traduites peuvent donc ne pas refléter ces
  mises à jour. Les traductions générées et les images traduites n’ont pas été modifiées.
- Migration MCP 2026-07-28, couverture CI et mises à jour des dépendances
  Fusionné le 3 décembre 2026 dans les PR
  à

### Migration des leçons et des exemples de première partie des modules 00 à 12

vers MCP
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) : requêtes sans état,
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **, métadonnées des requêtes,** et consignes révisées sur l’autorisation et la sécurité. PR des modules :
  `2026-07-28`, et `server/discover`Remplacement des exemples obsolètes ou non pris en charge
  `resultType`d’API inventées, de canaux secondaires hérités et d’affirmations non étayées sur les statistiques et la conformité
  par des exemples actuels exécutables. [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
  [#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302) (01),
  [#1284](https://github.com/microsoft/mcp-for-beginners/pull/1284) (02),
  [#1289](https://github.com/microsoft/mcp-for-beginners/pull/1289) (03),
  [#1301](https://github.com/microsoft/mcp-for-beginners/pull/1301) (04),
  [#1285](https://github.com/microsoft/mcp-for-beginners/pull/1285) (05),
  [#1296](https://github.com/microsoft/mcp-for-beginners/pull/1296) (06),
  [#1298](https://github.com/microsoft/mcp-for-beginners/pull/1298) (07),
  [#1297](https://github.com/microsoft/mcp-for-beginners/pull/1297) (08),
  [#1286](https://github.com/microsoft/mcp-for-beginners/pull/1286) (09),
  [#1290](https://github.com/microsoft/mcp-for-beginners/pull/1290) (10),
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)Fusion des mises à jour des dépendances propres aux modules
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **pour les modules 02, 03, 04 et** (, et
  . La migration complète du module 04 dans) 1301 remplace la mise à jour minimale de
  1282.
- **Ajout de la validation des exemples et de la couverture des mises à jour** dans la
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)PR
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277)): registre des exemples, validation native filtrée par chemin, découverte des manifestes et
  couverture Dependabot. Le #rapport de remédiation #a également été ajouté. L’absence de commandes, les codes de sortie non nuls et la découverte de tests vides entraînent un échec au lieu d’un simple
- **saut.** Fusion des mises à jour des documents historiques
  [dans la #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281)PR
  Fusion des mises à jour de dépendances habituelles
  2.1.0 dans [l’exemple d’authentification CIMD](./REMEDIATION_REPORT.md).
  DCR
  , du parent Spring Boot starter 4.2.0
- **et de pydantic, httpx et python-dotenv** 1314 à
  [Les correctifs fusionnés ne prouvent pas que les alertes de sécurité GitHub sont closes. #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **Les responsables de maintenance doivent confirmer l’état des alertes, l’analyse des secrets et les:** `@modelcontextprotocol/node` paramètres CodeQL effectifs au moyen d’un accès autorisé à l’onglet Security. Les détails ne figurent pas dans ce
  fichier public./Référentiel historique et navigation de remédiation (#1304)Le (#1313),
  rapport d’audit (#a été marqué comme référentiel historique du 2 décembre, #1317).
- sans réécriture des chiffres ou des résultats d’exemples d’origine.
  Lien vers le
  rapport de remédiation
  pour les modifications ultérieures, la couverture de vérification actuelle et les obstacles restants. Ce document complémentaire a été fusionné dans la

### PR

- Clarification des responsabilités de l’hôte, du client, du serveur et du modèle dans le README racine [et le guide d’étude. Les versions du SDK ne suffisent pas à établir la conformité.](./AUDIT_REPORT.md) Consignation d’un instantané paginé des alertes Dependabot du début du 3 décembre
  comprenant les enregistrements renvoyés, dont un déjà corrigé,
- à titre historique, et non comme état actuel des alertes. Les correctifs ouverts ne signifient pas que les alertes sont résolues ; l’analyse des secrets et [les paramètres de sécurité inaccessibles restent non vérifiés.](./REMEDIATION_REPORT.md) 2 décembre 2026
  Audit de validation et clarifications du protocole
  Ajout d’un
  [rapport d’audit #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- daté comprenant une référence fondée sur des sources officielles, un inventaire des exemples, les résultats des commandes observés, les lacunes de couverture et
  les travaux de suivi classés par priorité. Il s’agit d’un audit partiel, et non d’une habilitation de sécurité
- ni d’une affirmation selon laquelle tous les exemples fonctionnent. (185
  Correction de l’exemple) MRTR, des champs de résultat et de cache obligatoires,
  des suppressions de transport, des exigences de découverte et des contrôles de l’émetteur de la réponse d’autorisation.
  Clarification de la protection de l’intégrité et de la liaison de l’appelant pour l’état renvoyé.

## Distinguer les exemples de SDK hérités volontairement conservés de la disponibilité des SDK actuels

### et corriger les libellés Tasks et SSE du guide d’étude.

- 2 décembre 2026 [Audit de validation et clarifications du protocole](./AUDIT_REPORT.md) Ajout d’un rapport d’audit daté
  avec une référence fondée sur des sources officielles,
  un inventaire des exemples, les résultats des commandes observés, les lacunes de couverture et
  les travaux de suivi classés par priorité. Il s’agit d’un audit partiel, et non d’une habilitation de sécurité
- ni d’une affirmation selon laquelle tous les exemples fonctionnent. `2026-07-28` Correction de l’
  exemple MRTR, des champs de résultat et de cache obligatoires,
  des suppressions de transport, des exigences de découverte et des contrôles de l’émetteur de la réponse d’autorisation.
- Clarification de la protection de l’intégrité et de la liaison de l’appelant pour l’état renvoyé.
  Distinction entre les exemples de SDK hérités volontairement conservés et la disponibilité des SDK actuels, et correction des libellés Tasks et SSE du guide d’étude.
- Préparé séparément des correctifs de dépendances et de calculatrice à portée de module ; leur
  validation et leur état de fusion sont consignés dans le rapport d’audit et, pour la
  migration ultérieure, le [rapport de remédiation](./REMEDIATION_REPORT.md).
- Également fusionnés le 2 décembre : le client Python suit désormais la pagination du
  catalogue d’outils ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  les liens brisés vers les ressources de sécurité avancée ont été corrigés
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), les exemples Python
  ont été alignés sur les versions prises en charge du SDK MCP
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272)), et
  les mises à jour habituelles des dépendances ont été intégrées (#1257 à #1269 et #1273 à
  #1276).
- Les modifications de la source anglaise nécessitent une nouvelle traduction automatique. Les traductions générées
  et les images traduites n’ont pas été modifiées.

## 9 septembre 2026

### Alignement final sur la spécification MCP du 2026-07-28

Mise à jour du programme pédagogique anglais, qui s’appuyait sur des directives de version candidate et de `2025-11-25`
référence, afin de l’aligner sur la spécification MCP `2026-07-28` finale.

- **Mise à jour**: des références aux versions actuelles, des liens vers les spécifications, des directives sur les requêtes sans état,
  les en-têtes de requête, `server/discover`les en-têtes HTTP Streamable et le cycle de vie de l’extension Tasks dans 38 fichiers de documentation en anglais.
  l’extension Tasks dans 38 fichiers de documentation en anglais.
- **Correction**: Elicitation utilise désormais `elicitation/create`, Sampling utilise
  `sampling/createMessage`, et `InputRequiredResult.resultType` utilise
  `"input_required"`.
- **Remplacement**: de la leçon inexacte sur l’état de conversation Root Context par une leçon Roots conforme au protocole, couvrant les indications informatives du système de fichiers,
  le flux actuel à plusieurs allers-retours, les limites de sécurité et les options de migration.
  le flux actuel à plusieurs allers-retours, les limites de sécurité et les options de migration.
- **Clarification**: Roots, Sampling, Logging et Dynamic Client Registration sont
  obsolètes dans `2026-07-28`, avec leurs remplacements recommandés et la première date de
  retrait documentés.
- **Étiquetage**: Les exemples qui dépendent encore de MCP `2025-11-25`, HTTP+SSE,
  des poignées de main d’initialisation ou des sessions de protocole sont conservés comme exemples de compatibilité héritée plutôt que présentés comme des implémentations actuelles.
  des poignées de main d’initialisation ou des sessions de protocole sont conservés comme exemples de compatibilité héritée plutôt que présentés comme des implémentations actuelles.
- **Directives de sécurité**: Mise à jour des guides de sécurité autonomes afin d’utiliser
  une autorisation par requête et des identifiants explicites d’état de l’application plutôt que
  des ID de session de protocole supprimés. Les documents de métadonnées d’ID client sont désormais la voie d’enregistrement privilégiée, tandis que DCR est documenté uniquement à des fins de compatibilité.
  des ID de session de protocole supprimés. Les documents de métadonnées d’ID client sont désormais la voie d’enregistrement privilégiée, tandis que DCR est documenté uniquement à des fins de compatibilité.
- **Matériel d’accompagnement**: Mise à jour du guide d’étude, de la liste de vérification des contributeurs,
  de l’étude de cas Publora et de l’étude de cas APIM. Le guide APIM recommande désormais
  son point de terminaison HTTP Streamable actuel `/mcp` au lieu du point de terminaison obsolète `/sse`.
- **Liens canoniques**: Remplacement, dans les fichiers Markdown sources en anglais, des URL obsolètes et de brouillon des spécifications par des liens
  versionnés `2026-07-28` , tout en conservant des liens explicites
  vers les versions héritées lorsqu’un exemple reste associé à d’anciens outils.
- **Noms de fichiers stables**: Renommage du guide sur la spécification finale et de deux guides de sécurité afin de supprimer les suffixes de version candidate et d’année, puis mise à jour de tous les
  liens hypertexte anglais vers leurs chemins stables.
  liens hypertexte anglais vers leurs chemins stables.
- **Nouvel exemple d’autorisation**: Ajout d’un serveur de ressources MCP
  [TypeScript `2026-07-28` testé](./02-Security/samples/cimd-dcr-auth/README.md)
  qui compare les documents de métadonnées d’ID client privilégiés au mécanisme de repli Dynamic Client Registration obsolète. L’exemple comprend la découverte RFC 9728, la validation JWKS, des portées par outil, douze tests et un guide de configuration Auth0.
  qui compare les documents de métadonnées d’ID client privilégiés au mécanisme de repli Dynamic Client Registration obsolète. L’exemple comprend la découverte RFC 9728, la validation JWKS, des portées par outil, douze tests et un guide de configuration Auth0.
  qui compare les documents de métadonnées d’ID client privilégiés au mécanisme de repli Dynamic Client Registration obsolète. L’exemple comprend la découverte RFC 9728, la validation JWKS, des portées par outil, douze tests et un guide de configuration Auth0.
- **Périmètre de traduction**: Seuls les fichiers sources anglais ont été modifiés ; les
  traductions générées et les images traduites restent inchangées, car elles sont traduites automatiquement.

## 29 juillet 2026

### Nouveau compagnon du module 08 : sidecars de fiabilité et nouvelles tentatives sûres

Ajout d’une leçon d’accompagnement indépendante des fournisseurs pour les outils MCP qui produisent des effets dans le monde réel, alignée sur la
spécification `2026-07-28` finale.

- **Nouveau**: La leçon complémentaire sur le sidecar de fiabilité [sur le sidecar de fiabilité][reliability-sidecar]
  utilise un récit de ticket d’assistance, deux diagrammes Mermaid et un flux décisionnel sur les nouvelles tentatives pour expliquer les clés d’opération stables, l’admission atomique des doublons,
  la réconciliation, les éléments de preuve et les limites de l’extension Tasks.
  la réconciliation, les éléments de preuve et les limites de l’extension Tasks.
- **Nouveau**: Un exercice Python et SQLite utilisant uniquement la bibliothèque standard et l’injection de pannes
  utilise des magasins distincts pour les opérations et les tickets afin de montrer la perte d’une réponse après la validation d’un effet externe. Six tests déterministes couvrent la duplication naïve,
  la récupération contrôlée après redémarrage, les conflits de charge utile, les résultats mis en cache,
  les revendications actives et l’admission concurrente des doublons.
  les revendications actives et l’admission concurrente des doublons.
- **Mise à jour**: Le module 08 renvoie désormais à la leçon complémentaire, identifie le
  modèle de requête sans état `2026-07-28` final, distingue l’observabilité OpenTelemetry
  de la fonctionnalité de journalisation MCP obsolète et limite son exemple générique de nouvelles tentatives aux opérations en lecture seule.
  de la fonctionnalité de journalisation MCP obsolète et limite son exemple générique de nouvelles tentatives aux opérations en lecture seule.
- **Facultatif**: La leçon relie ses concepts portables à une implémentation communautaire identifiée par une balise,
  sans intégrer le service hébergé ni un appel réseau dans l’exercice.
  sans intégrer le service hébergé ni un appel réseau dans l’exercice.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2 juillet 2026

### Nouvelle leçon : version candidate de la spécification MCP 2026-07-28

Ajout d’un aperçu de la prochaine `2026-07-28` version candidate de la spécification MCP (annoncée le 21 mai 2026 ; sortie finale prévue le 28 juillet 2026), résumé à partir de [l’article officiel d’annonce](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). La référence du programme pédagogique reste **la spécification MCP 2025-11-25** jusqu’à la publication de la nouvelle version ; il s’agit donc de recommandations prospectives, et non d’une réécriture des leçons existantes.

- **Nouveau**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — une leçon complète sur le cœur du protocole sans état (la suppression de la `initialize` poignée de main et `Mcp-Session-Id`), les nouveaux `Mcp-Method`/`Mcp-Name` en-têtes de routage, `ttlMs`/`cacheScope` les métadonnées de mise en cache, le W3C Trace Context dans `_meta`, le cadre formel Extensions (MCP Apps et la nouvelle extension Tasks), six SEP de renforcement de l’autorisation, l’obsolescence de Roots/Sampling/Logging et le passage à JSON Schema 2020-12 intégral pour les schémas d’outils.
- **Mise à jour** avec des encadrés prospectifs renvoyant à la nouvelle leçon :
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): note sur la version du protocole, sections Sampling/Roots/Logging/Tasks et « Et ensuite ? »
  - [02-Security/README.md](./02-Security/README.md): encadré sur le renforcement de l’autorisation
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): encadré sur le transport sans état
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): encadré sur l’obsolescence de Sampling
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): encadré sur l’obsolescence de Logging et l’extension Tasks
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): encadré sur le routage de session/sans état
  - [README.md](./README.md): note « Perspectives » dans la section sur les spécifications et nouvelle `1.1` entrée dans le tableau des modules du programme
  - [study_guide.md](./study_guide.md): puce prospective dans la présentation des concepts de base et note d’addendum datée
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): encadré sur la `mcp-session-id` carte des transports, avant le modèle de requête sans état
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): encadré de présentation du module sur les Root Contexts/l’obsolescence de Sampling et l’extension Tasks
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): encadré sur le renforcement de l’autorisation

## 24 juin 2026

### Nouvelle leçon : utiliser MCP dans l’application Copilot

- [Section Outils](./12-tooling/README.md) Ajout d’une section sur les outils.
- [MCP dans l’application Copilot](./12-tooling/01-copilot-app/README.md)

## 16 juin 2026

### Alignement sur la spécification MCP et validation des exemples

Validation du programme pédagogique au regard de la **spécification MCP 2025-11-25** actuelle et des derniers SDK officiels, puis correction des références obsolètes restantes aux spécifications et confirmation de la compilation et de l’exécution des exemples de base.

#### Corrections des versions de la spécification (2025-06-18 / 2025-03-26 → 2025-11-25)

Mise à jour du contenu anglais qui indiquait encore qu’une révision antérieure de la spécification était la version *actuelle/la plus récente* standard, et redirection des liens vers les chemins canoniques des `modelcontextprotocol.io` spécifications :
- **05-AdvancedTopics/mcp-security/README.md**: Mise à jour de la bannière « Norme actuelle », de l’introduction, du titre des principes fondamentaux de sécurité, du titre des exigences obligatoires, de la section Microsoft Entra ID, des liens Références et ressources et de l’avertissement final sur la sécurité (8 références) vers 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: Mise à jour du lien vers la spécification dans Ressources supplémentaires et de la bannière « Norme actuelle » vers 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: Remplacement du lien obsolète `2025-03-26` vers la page actuelle des bonnes pratiques de sécurité 2025-11-25
- **03-GettingStarted/14-sampling/README.md**: Mise à jour du lien vers la documentation officielle de Sampling vers 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: Mise à jour de la référence au « protocole MCP actuel » au présent et du lien vers la spécification dans Ressources supplémentaires vers 2025-11-25 (les notes historiques sur l’obsolescence de SSE sont conservées par souci d’exactitude)

#### Validation des exemples avec les SDK actuels

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` résolu `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` réussi sans erreur de typage — les `McpServer`/`StdioServerTransport` API existantes restent valides
- **Python (03-GettingStarted/01-first-server/solution/python)**: Validé dans un environnement isolé `.venv` avec `mcp[cli]` (1.27.2); `py_compile` réussis et `FastMCP.list_tools()` a correctement renvoyé les `add` et les `subtract` outils
- Confirmation que toutes les plages de versions des exemples `@modelcontextprotocol/sdk` se résolvent correctement (`>=1.26.0` / `^1.26.0` / `^1.27.0`) vers la version actuelle `1.29.0` sans modification incompatible des API

#### Alignement des versions épinglées des dépendances (combler les écarts de versions)

Mise à niveau des versions épinglées obsolètes des SDK afin que chaque exemple utilise la version actuelle de MCP, conformément à la convention appliquée dans l’ensemble du dépôt :
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Mise à niveau de `@modelcontextprotocol/sdk` depuis `^1.8.0` → `>=1.26.0` et mise à jour de la `"updated for MCP 2025-06-18"` description obsolète du package vers `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** et **lab4/code/github_mcp_server/pyproject.toml**: Mise à niveau de la version exacte épinglée `mcp==1.23.0` → `mcp>=1.26.0`; régénération des deux `uv.lock` fichiers (`uv lock`) afin que les fichiers de verrouillage utilisent la version actuelle `mcp 1.27.2` et restent synchronisés avec les manifestes

#### Analyse des lacunes du programme — couverture des fonctionnalités de la spécification la plus récente

Vérification que le programme couvre déjà tous les éléments primitifs introduits/ou développés dans MCP 2025-11-25 ; il ne reste donc aucune lacune de contenu :
- **Sampling**: Leçon 03-GettingStarted/14-sampling et 05-AdvancedTopics/mcp-sampling
- **Elicitation (y compris le mode URL)**: Documenté dans 01-CoreConcepts et 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Documenté dans 00-Introduction, 01-CoreConcepts et 05-AdvancedTopics/mcp-root-contexts
- **Tasks (opérations expérimentales de longue durée)**: Documenté dans 01-CoreConcepts et 05-AdvancedTopics/mcp-protocol-features
- **Annotations d’outils** (`readOnlyHint` / `destructiveHint`): documentées dans 01-CoreConcepts et 05-AdvancedTopics/mcp-protocol-features

### Renforcement de la sécurité et remédiation des vulnérabilités des dépendances

Réalisation d’un examen complet de sécurité de chaque manifeste de dépendances et du code source des exemples, puis correction de tous les avis npm signalés et d’un problème dans le code. Après la remédiation, `npm audit` les rapports indiquent **0 vulnérabilité** dans chaque répertoire audité.

#### Vulnérabilités des dépendances npm (transitives) — Corrigées

Audit des 15 fichiers `package-lock.json` validés dans le dépôt. Les vulnérabilités provenaient uniquement de dépendances transitives apportées par l’outil de développement MCP Inspector, le client OpenAI et le SDK MCP ; elles sont désormais toutes corrigées sans compromettre les exemples :
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** et **lab3/code/weather_mcp/inspector**: Mis à niveau `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), ce qui a éliminé les vulnérabilités regroupées dans `ajv`, `brace-expansion`, `diff`, `path-to-regexp` et `ws` entrée npm `overrides` pour imposer la version corrigée `shell-quote@1.8.4` afin d’éliminer l’avis critique restant associé à `concurrently`; les deux fichiers de verrouillage ont été régénérés (0 vulnérabilité)
- **03-GettingStarted/samples/typescript**: `npm audit fix` mis à jour la dépendance transitive `qs` (modérée) vers une version corrigée
- **03-GettingStarted/samples/javascript**: `npm audit fix` mis à jour la dépendance transitive `hono` (modérée) vers une version corrigée
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` mis à jour la dépendance transitive `form-data` (élevée) vers une version corrigée
- **03-GettingStarted/11-simple-auth/solution/typescript**: Généré le fichier `package-lock.json` afin que le projet soit reproductible et vérifiable (0 vulnérabilité)

#### Correction de sécurité au niveau du code (OWASP A03 : Injection)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py**: Suppression de `shell=True` de l’outil `open_in_vscode` précédent `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` permettait aux métacaractères shell d’un chemin de dossier d’être interprétés par `cmd.exe` (vecteur d’injection de commandes). Il lance désormais le `Code.exe` directement avec le dossier comme argument — sans shell — ce qui est fonctionnellement équivalent et sûr

#### Audit des dépendances Python

- Audit de tous les ensembles d’exigences Python avec `pip-audit`. `05-AdvancedTopics` et `03-GettingStarted/samples/python` a signalé **aucune vulnérabilité connue** (leurs `mcp` / `httpx` / `pydantic` / `python-dotenv` plages de versions aboutissent aux versions corrigées actuelles)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt**: `pip-audit` a signalé la dépendance transitive **`werkzeug` 3.1.1** avec trois avis de vulnérabilité `safe_join` de déni de service liés aux noms de périphériques Windows — `CVE-2025-66221`, `CVE-2026-21860`, et `CVE-2026-27199` (tous corrigés dans la version 3.1.6). Ajout d’une version de sécurité explicite `werkzeug>=3.1.6` afin que la version corrigée soit sélectionnée ; vérification que la contrainte est résolue correctement avec la `chainlit` / `mcp` / `semantic-kernel` pile

### Renommage des produits

Mise à jour de l’ensemble du contenu pédagogique pour tenir compte du changement de nom des produits de Microsoft :

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md**: Lien mis à jour vers la communauté Discord
- **AGENTS.md**: Référence au serveur Discord mise à jour
- **README.md**: Références à l’écosystème technologique mises à jour
- **study_guide.md**: Références aux études de cas mises à jour
- **05-AdvancedTopics/README.md**: Titre et description du module 5.13 mis à jour
- **05-AdvancedTopics/mcp-integration/README.md**: En-tête de section et description mis à jour
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md**: Titre complet du module et contenu mis à jour
- **05-AdvancedTopics/mcp-security-entra/README.md**: Lien de référence croisée mis à jour
- **07-LessonsfromEarlyAdoption/README.md**: Références aux études de cas mises à jour
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md**: En-tête de la section 9, badges et fonctionnalités mis à jour
- **08-BestPractices/README.md**: Lien mis à jour vers la communauté Discord
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md**: Référence au canal Discord mise à jour
- **09-CaseStudy/docs-mcp/solution/python/README.md**: Référence au déploiement du modèle mise à jour
- **11-MCPServerHandsOnLabs/00-Introduction/README.md**: Table des services d’IA mise à jour
- **11-MCPServerHandsOnLabs/03-Setup/README.md**: Références aux ressources mises à jour

#### AI Toolkit / AITK → Extension Microsoft Foundry Toolkit pour VS Code
- **README.md**: Références principales du programme mises à jour
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md**: Titre du module, aperçu et tous les en-têtes du module mis à jour
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md**: Titre, objectifs d’apprentissage, instructions de configuration et ressources mis à jour
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md**: Titre, objectifs d’apprentissage, tableau des hôtes MCP et références croisées mis à jour
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md**: Titre, badges, prérequis et ressources mis à jour
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md**: Références à Agent Builder et lien de commentaires mis à jour
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md**: Prérequis et références aux extensions mis à jour

---

## 11 avril 2026

### Nouvelle leçon, corrections de la documentation et mises à jour des dépendances

#### Ajout de nouveau contenu pédagogique

**Module 05 - Sujets avancés**
- **Leçon 5.17 : Raisonnement contradictoire multi-agents avec MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`): Nouveau guide complet présentant le modèle de débat contradictoire pour les systèmes multi-agents
  - Diagramme d’architecture Mermaid : deux agents → serveur MCP partagé → transcription du débat → arbitre → verdict
  - Serveur d’outils MCP partagé (`web_search` + `run_python`) implémenté en Python et TypeScript
  - Invites système contradictoires (POUR / CONTRE / Arbitre) avec des exigences explicites concernant l’utilisation des outils
  - Orchestrateur de débat en Python, TypeScript et C# pour gérer les tours et acheminer les arguments
  - MCP `ClientSession` connexion de l’orchestrateur à de véritables appels d’outils
  - Tableau des cas d’utilisation (détection des hallucinations, modélisation des menaces, examen de la conception d’API, vérification factuelle, choix de technologies)
  - Considérations de sécurité : exécution en bac à sable, validation des appels d’outils, limitation du débit, journalisation d’audit
  - Exercice structuré avec trois scénarios pratiques (examen de code, décision d’architecture, modération de contenu)

#### Corrections de la documentation

**Module 03 - Bien démarrer**
- **05-stdio-server/README.md**: Correction de l’exemple incomplet de serveur stdio TypeScript — ajout de l’instanciation de transport manquante (`new StdioServerTransport()`) et `server.connect(transport)` de l’appel, pour correspondre aux exemples Python et .NET de la même section
- **14-sampling/README.md**: Correction d’une faute de frappe — correction de `"Sampling is an davanced features"` → `"Sampling is an advanced feature"`

#### Mises à jour du programme pédagogique

**README.md principal**
- Ajout de l’entrée 5.17 (Raisonnement contradictoire multi-agents avec MCP) au tableau du programme pédagogique, avec un lien direct vers la nouvelle leçon

**05-AdvancedTopics/README.md**
- Ajout de la ligne de la leçon 5.17 au tableau des leçons

**study_guide.md**
- Ajout du sujet sur le raisonnement contradictoire multi-agents à la carte mentale et à la description en prose des sujets avancés

#### Corrections du code et de la sécurité

**Module 05 - Agents contradictoires (`mcp-adversarial-agents`)**
- **Correction de sécurité — injection de commandes**: Remplacement de `execSync` l’interpolation shell par `execFile` + `promisify` dans l’outil TypeScript `run_python` éliminant ainsi la surface d’injection de commandes (Le code contrôlé par le LLM est désormais transmis comme élément littéral de argv, sans intervention du shell)
- **Câblage de la boucle d’outils MCP**: Mise à jour de l’orchestrateur de débat Python pour utiliser le `AsyncAnthropic` client (en remplacement de l’appel synchrone bloquant `Anthropic`), transmettre un `ClientSession` directement à chaque tour de l’agent, récupérer les définitions des outils via `session.list_tools()` à chaque tour, et distribuer les `tool_use` blocs via `session.call_tool()` dans une boucle jusqu’à ce que le modèle émette une réponse textuelle finale

#### Mises à jour des dépendances

- Mise à niveau de `hono` vers la version 4.12.12 dans plusieurs packages (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Mise à niveau de `@hono/node-server` la version 1.19.11 à la version 1.19.13 dans les packages TypeScript
- Mise à niveau de `cryptography` la version 46.0.5 à la version 46.0.7 dans les packages Python (labs 3 et 4 de 10-StreamliningAIWorkflows)
- Mise à niveau de `lodash` la version 4.17.23 à la version 4.18.1 dans l’inspecteur de 10-StreamliningAIWorkflows

#### Traductions

- Synchronisation des traductions dans plus de 48 langues avec les dernières modifications de la source (mise à jour i18n)

---

## 5 février 2026

### Validation à l’échelle du dépôt et améliorations de la navigation

#### Ajout de nouveau contenu pédagogique

**Module 03 - Bien démarrer**
- **12-mcp-hosts/README.md**: Nouveau guide complet pour configurer les hôtes MCP
  - Exemples de configuration pour Claude Desktop, VS Code, Cursor, Cline et Windsurf
  - Modèles de configuration JSON pour tous les principaux hôtes
  - Tableau comparatif des types de transport (stdio, SSE/HTTP, WebSocket)
  - Dépannage des problèmes de connexion courants
  - Bonnes pratiques de sécurité pour la configuration des hôtes

- **13-mcp-inspector/README.md**: Nouveau guide de débogage pour MCP Inspector
  - Méthodes d’installation (npx, installation npm globale, depuis les sources)
  - Connexion aux serveurs via stdio et HTTP/SSE
  - Flux de test des outils, des ressources et des invites
  - Intégration de VS Code avec MCP Inspector
  - Scénarios de débogage courants et solutions

**Module 04 - Mise en pratique**
- **pagination/README.md**: Nouveau guide de mise en œuvre de la pagination
  - Modèles de pagination par curseur en Python, TypeScript et Java
  - Gestion de la pagination côté client
  - Stratégies de conception des curseurs (opaques ou structurés)
  - Recommandations pour l’optimisation des performances

**Module 05 - Sujets avancés**
- **mcp-protocol-features/README.md**: Nouvelle analyse approfondie des fonctionnalités du protocole
  - Mise en œuvre des notifications de progression
  - Modèles d’annulation des requêtes
  - Modèles de ressources avec motifs URI
  - Gestion du cycle de vie du serveur
  - Contrôle du niveau de journalisation
  - Modèles de gestion des erreurs avec les codes JSON-RPC

#### Corrections de la navigation (Plus de 24 fichiers mis à jour)

**Fichiers README principaux des modules**
 Liens désormais vers la première leçon ET le module suivant

**Fichiers secondaires de 02-Security**
- Les cinq documents de sécurité complémentaires comportent désormais une navigation « Et ensuite ? » :

**Fichiers de 09-CaseStudy**
- Tous les fichiers d’études de cas comportent désormais une navigation séquentielle :

**Labs de 10-StreamliningAI**
Ajout d’une section « Et ensuite ? » à l’aperçu du module 10 et au module 11

#### Corrections du code et du contenu

**Mises à jour du SDK et des dépendances**
Correction de la version openai vide en `^4.95.0`
Mise à jour du SDK de `^1.8.0` à `>=1.26.0`
Mise à jour des versions épinglées de mcp vers `>=1.26.0`

**Corrections du code**
Correction du modèle invalide `gpt-4o-mini` en `gpt-4.1-mini`

**Corrections du contenu**
Correction du lien brisé `READMEmd` → `README.md`, correction de l’en-tête du programme pédagogique `Module 1-3` → `Module 0-3`, correction d’un chemin sensible à la casse
Suppression du contenu dupliqué et corrompu de l’étude de cas 5

**Améliorations des conseils pour les débutants**
Ajout d’une introduction adaptée, d’objectifs d’apprentissage et de prérequis pour les débutants

#### Mises à jour du programme pédagogique

**README.md principal**
- Ajout des entrées 3.12 (Hôtes MCP), 3.13 (MCP Inspector), 4.1 (Pagination), 5.16 (Fonctionnalités du protocole) au tableau du programme pédagogique

**Fichiers README des modules**
Ajout des leçons 12 et 13 à la liste des leçons
Ajout d’une section Guides pratiques avec un lien vers la pagination
Ajout des leçons 5.15 (Transport personnalisé) et 5.16 (Fonctionnalités du protocole)

**study_guide.md**
- Mise à jour de la carte mentale avec tous les nouveaux sujets : configuration des hôtes MCP, MCP Inspector, stratégies de pagination, analyse approfondie des fonctionnalités du protocole

## 28 janvier 2026

### Examen de conformité à la spécification MCP 2025-11-25

#### Amélioration des concepts fondamentaux (01-CoreConcepts/)
- **Nouvelle primitive client - Roots**: Ajout d’une documentation complète sur la primitive client Roots, qui permet aux serveurs de comprendre les limites du système de fichiers et les autorisations d’accès
- **Annotations des outils**: Ajout d’une documentation sur les annotations comportementales des outils (`readOnlyHint`, `destructiveHint`) pour améliorer les décisions d’exécution des outils
- **Appel d’outils dans Sampling**: Mise à jour de la documentation Sampling pour inclure `tools` et `toolChoice` les paramètres permettant l’appel d’outils piloté par le modèle pendant les requêtes Sampling
- **Élicitation en mode URL**: Ajout d’une documentation sur l’élicitation par URL pour les interactions Web externes initiées par le serveur
- **Tâches (Expérimental)**: Ajout d’une nouvelle section décrivant la fonctionnalité expérimentale Tasks pour les wrappers d’exécution durable et la récupération différée des résultats
- **Prise en charge des icônes**: Précision que les outils, les ressources, les modèles de ressources et les invites peuvent désormais inclure des icônes comme métadonnées supplémentaires

#### Mises à jour de la documentation
- **README.md**: Ajout d’une référence à la version 2025-11-25 de la spécification MCP et d’une explication de la gestion des versions par date
- **study_guide.md**: Mise à jour de la carte du programme pour inclure Tasks et les annotations d’outils dans la section Concepts fondamentaux ; mise à jour de l’horodatage du document

#### Vérification de la conformité à la spécification
- **Version du protocole**: Vérification de toutes les références à la documentation au regard de la spécification MCP actuelle du 2025-11-25
- **Alignement de l’architecture**: Confirmation de l’architecture à deux couches (Couche de données + couche de transport) exactitude de la documentation
- **Documentation des primitives**: Validation des primitives serveur (Ressources, invites, outils) et des primitives client (Échantillonnage, sollicitation, journalisation, racines)
- **Mécanismes de transport**: Vérification de l’exactitude de la documentation sur les transports STDIO et HTTP avec flux
- **Consignes de sécurité**: Confirmation de l’alignement avec la documentation actuelle sur les bonnes pratiques de sécurité MCP

#### Principales fonctionnalités de MCP 2025-11-25 documentées
- **Découverte OpenID Connect**: Découverte du serveur d’authentification via OIDC
- **Documents de métadonnées d’identifiant client OAuth**: Mécanisme d’enregistrement client recommandé
- **JSON Schema 2020-12**: Dialecte par défaut pour les définitions de schémas MCP
- **Système de niveaux des SDK**: Formalisation des exigences de prise en charge des fonctionnalités et de maintenance des SDK
- **Structure de gouvernance**: Formalisation des groupes de travail et des groupes d’intérêt dans la gouvernance MCP

### Mise à jour majeure de la documentation sur la sécurité (02-Security/)

#### Atelier du sommet sur la sécurité MCP (Sherpa) Intégration
- **Nouvelle ressource de formation pratique**: Ajout d’une intégration complète de l’ [Atelier du sommet sur la sécurité MCP (Sherpa)](https://azure-samples.github.io/sherpa/) dans toute la documentation sur la sécurité
- **Couverture du parcours d’expédition**: Documentation de la progression complète de camp en camp, du camp de base au sommet
- **Alignement sur OWASP**: Toutes les recommandations de sécurité correspondent désormais aux risques du guide de sécurité OWASP MCP Azure

#### Intégration du Top 10 OWASP MCP
- **Nouvelle section**: Ajout au README principal Security d’un tableau des 10 principaux risques de sécurité OWASP MCP et des mesures d’atténuation Azure
- **Documentation fondée sur les risques**: Mise à jour de mcp-security-controls-2025.md avec les références aux risques OWASP MCP pour chaque domaine de sécurité
- **Architecture de référence**: Lien vers l’architecture de référence et les modèles de mise en œuvre du guide de sécurité OWASP MCP Azure

#### Fichiers de sécurité mis à jour
- **README.md**: Ajout d’une présentation de l’atelier Sherpa, d’un tableau du parcours d’expédition, d’un résumé des 10 principaux risques OWASP MCP et d’une section de formation pratique
- **mcp-security-controls-2025.md**: Mise à jour de l’en-tête pour février 2026 et ajout de références aux risques OWASP (MCP01-MCP08), correction de l’incohérence de version de la spécification
- **mcp-security-best-practices-2025.md**: Ajout d’une section sur les ressources Sherpa et OWASP, mise à jour de l’horodatage
- **mcp-best-practices.md**: Ajout d’une section de formation pratique avec des liens vers Sherpa et OWASP
- **azure-content-safety-implementation.md**: Ajout d’une référence OWASP MCP06, alignement sur le camp 3 Sherpa et ajout d’une section sur les ressources supplémentaires

#### Nouveaux liens vers les ressources ajoutés
- [Atelier du sommet sur la sécurité MCP (Sherpa)](https://azure-samples.github.io/sherpa/)
- [Guide de sécurité OWASP MCP Azure](https://microsoft.github.io/mcp-azure-security-guide/)
- [Top 10 OWASP MCP](https://owasp.org/www-project-mcp-top-10/)
- Pages individuelles sur les risques OWASP MCP (MCP01-MCP10)

### Alignement de l’ensemble du programme sur la spécification MCP 2025-11-25

#### Module 03 - Bien démarrer
- **Documentation des SDK**: Ajout du SDK Go à la liste officielle des SDK ; mise à jour de toutes les références aux SDK pour les aligner sur la spécification MCP 2025-11-25
- **Clarification sur les transports**: Mise à jour des descriptions des transports STDIO et HTTP en continu, avec des références explicites à la spécification

#### Module 04 - Mise en œuvre pratique
- **Mises à jour des SDK**: Ajout du SDK Go ; mise à jour de la liste des SDK avec la référence à la version de la spécification
- **Spécification d’autorisation**: Mise à jour du lien vers la spécification d’autorisation MCP pour pointer vers la version actuelle 2025-11-25

#### Module 05 - Sujets avancés
- **Nouvelles fonctionnalités**: Ajout d’une note sur les nouvelles fonctionnalités de la spécification MCP 2025-11-25 (Tasks, annotations d’outils, sollicitation en mode URL, racines)
- **Ressources de sécurité**: Ajout de liens vers le Top 10 OWASP MCP et l’atelier Sherpa dans les références supplémentaires

#### Module 06 - Contributions de la communauté
- **Liste des SDK**: Ajout des SDK Swift et Rust ; mise à jour du lien vers la spécification 2025-11-25
- **Référence à la spécification**: Mise à jour du lien vers la spécification MCP afin qu’il pointe directement vers l’URL de la spécification

#### Module 07 - Leçons tirées des premières adoptions
- **Mises à jour des ressources**: Ajout du lien vers la spécification MCP 2025-11-25 et du Top 10 OWASP MCP aux ressources supplémentaires

#### Module 08 - Bonnes pratiques
- **Version de la spécification**: Mise à jour de la référence à la spécification MCP vers la version 2025-11-25
- **Ressources de sécurité**: Ajout du Top 10 OWASP MCP et de l’atelier Sherpa aux références supplémentaires

#### Module 10 - Rationalisation des workflows d’IA
- **Mise à jour du badge**: Remplacement du badge de version du SDK MCP par celui de la version (1.9.3) de la spécification (2025-11-25)
- **Liens vers les ressources**: Mise à jour du lien vers la spécification MCP ; ajout du Top 10 OWASP MCP

#### Module 11 - Ateliers pratiques sur les serveurs MCP
- **Référence à la spécification**: Mise à jour du lien vers la spécification MCP pour pointer vers la version 2025-11-25
- **Ressources de sécurité**: Ajout du Top 10 OWASP MCP aux ressources officielles

## 18 décembre 2025

### Mise à jour de la documentation sur la sécurité - Spécification MCP 2025-11-25

#### Bonnes pratiques de sécurité MCP (02-Security/mcp-best-practices.md) - Mise à jour de la version de la spécification
- **Mise à jour de la version du protocole**: Mise à jour de la référence vers la dernière spécification MCP 2025-11-25 (publiée le 25 novembre 2025)
  - Mise à jour de toutes les références aux versions de la spécification, de 2025-06-18 à 2025-11-25
  - Mise à jour des dates des documents, du 18 août 2025 au 18 décembre 2025
  - Vérification que toutes les URL de la spécification pointent vers la documentation actuelle
- **Validation du contenu**: Validation complète des bonnes pratiques de sécurité au regard des normes les plus récentes
  - **Solutions de sécurité Microsoft**: Vérification de la terminologie actuelle et des liens vers Prompt Shields (anciennement « Détection des risques de jailbreak »), Azure Content Safety, Microsoft Entra ID et Azure Key Vault
  - **Sécurité OAuth 2.1**: Confirmation de l’alignement avec les bonnes pratiques de sécurité OAuth les plus récentes
  - **Normes OWASP**: Validation de l’actualité des références au Top 10 OWASP pour les LLM
  - **Services Azure**: Vérification de tous les liens vers la documentation Microsoft Azure et des bonnes pratiques
- **Alignement sur les normes**: Confirmation de l’actualité de toutes les normes de sécurité référencées
  - Cadre de gestion des risques liés à l’IA du NIST
  - ISO 27001:2022
  - Bonnes pratiques de sécurité OAuth 2.1
  - Cadres de sécurité et de conformité Azure
- **Ressources de mise en œuvre**: Validation de tous les liens et ressources des guides de mise en œuvre
  - Modèles d’authentification Azure API Management
  - Guides d’intégration Microsoft Entra ID
  - Gestion des secrets avec Azure Key Vault
  - Pipelines DevSecOps et solutions de surveillance

### Assurance qualité de la documentation
- **Conformité à la spécification**: Vérification de l’alignement de toutes les exigences de sécurité MCP obligatoires (DOIT/NE DOIT PAS) sur la dernière spécification
- **Actualité des ressources**: Vérification de tous les liens externes vers la documentation Microsoft, les normes de sécurité et les guides de mise en œuvre
- **Couverture des bonnes pratiques**: Confirmation de la couverture complète de l’authentification, de l’autorisation, des menaces propres à l’IA, de la sécurité de la chaîne d’approvisionnement et des modèles d’entreprise

## 6 octobre 2025

### Élargissement de la section Bien démarrer – Utilisation avancée du serveur et authentification simple

#### Utilisation avancée du serveur (03-GettingStarted/10-advanced)
- **Nouveau chapitre ajouté**: Présentation d’un guide complet sur l’utilisation avancée des serveurs MCP, couvrant les architectures de serveur classiques et de bas niveau.
  - **Serveur classique ou de bas niveau**: Comparaison détaillée et exemples de code en Python et TypeScript pour les deux approches.
  - **Conception fondée sur des gestionnaires**: Explication de la gestion des outils/ressources/et des invites fondée sur des gestionnaires, pour des implémentations de serveurs évolutives et flexibles.
  - **Modèles pratiques**: Scénarios réels dans lesquels les modèles de serveur de bas niveau sont utiles pour les fonctionnalités avancées et l’architecture.

#### Authentification simple (03-GettingStarted/11-simple-auth)
- **Nouveau chapitre ajouté**: Guide étape par étape pour mettre en œuvre une authentification simple dans les serveurs MCP.
  - **Concepts d’authentification**: Explication claire de la différence entre authentification et autorisation, ainsi que de la gestion des identifiants.
  - **Mise en œuvre de l’authentification de base**: Modèles d’authentification fondés sur un middleware en Python (Starlette) et TypeScript (Express), avec des exemples de code.
  - **Évolution vers une sécurité avancée**: Conseils pour commencer par une authentification simple, puis évoluer vers OAuth 2.1 et le RBAC, avec des références aux modules de sécurité avancée.

Ces ajouts fournissent des conseils pratiques et concrets pour créer des implémentations de serveurs MCP plus robustes, sécurisées et flexibles, en faisant le lien entre les concepts fondamentaux et les modèles avancés destinés à la production.

## 29 septembre 2025

### Ateliers d’intégration de bases de données aux serveurs MCP - Parcours d’apprentissage pratique complet

#### 11-MCPServerHandsOnLabs - Nouveau programme complet d’intégration de bases de données
- **Parcours d’apprentissage complet en 13 ateliers**: Ajout d’un programme pratique complet pour créer des serveurs MCP prêts pour la production avec une intégration de bases de données PostgreSQL
  - **Mise en œuvre dans des situations réelles**: Cas d’usage d’analytique de Zava Retail illustrant des modèles de niveau entreprise
  - **Progression pédagogique structurée**:
    - **Ateliers 00-03 : Fondements** - Introduction, architecture de base, sécurité et mutualisation, configuration de l’environnement
    - **Ateliers 04-06 : Création du serveur MCP** - Conception de la base de données et du schéma, mise en œuvre du serveur MCP, développement d’outils  
    - **Ateliers 07-09 : Fonctionnalités avancées** - Intégration de la recherche sémantique, tests et débogage, intégration à VS Code
    - **Ateliers 10-12 : Production et bonnes pratiques** - Stratégies de déploiement, surveillance et observabilité, bonnes pratiques et optimisation
  - **Technologies d’entreprise**: Framework FastMCP, PostgreSQL avec pgvector, embeddings Azure OpenAI, Azure Container Apps, Application Insights
  - **Fonctionnalités avancées**: Sécurité au niveau des lignes (RLS), recherche sémantique, accès aux données mutualisées, embeddings vectoriels, surveillance en temps réel

#### Normalisation de la terminologie - Conversion des modules en ateliers
- **Mise à jour complète de la documentation**: Mise à jour systématique de tous les fichiers README de 11-MCPServerHandsOnLabs pour employer le terme « atelier » plutôt que « module »
  - **En-têtes des sections**: Remplacement de « Contenu de ce module » par « Contenu de cet atelier » dans les 13 ateliers
  - **Description du contenu**: Remplacement de « Ce module fournit… » par « Cet atelier fournit… » dans toute la documentation
  - **Objectifs d’apprentissage**: Remplacement de « À la fin de ce module… » par « À la fin de cet atelier… » 
  - **Liens de navigation**: Remplacement de toutes les références « Module XX : » par « Atelier XX : » dans les références croisées et la navigation
  - **Suivi de la progression**: Remplacement de « Après avoir terminé ce module… » par « Après avoir terminé cet atelier… »
  - **Références techniques conservées**: Conservation des références aux modules Python dans les fichiers de configuration (p. ex., `"module": "mcp_server.main"`)

#### Amélioration du guide d’étude (study_guide.md)
- **Carte visuelle du programme**: Ajout d’une nouvelle section « 11. Ateliers d’intégration de bases de données » avec une visualisation complète de la structure des ateliers
- **Structure du dépôt**: Passage de dix à onze sections principales, avec une description détaillée de 11-MCPServerHandsOnLabs
- **Conseils sur le parcours d’apprentissage**: Amélioration des instructions de navigation pour couvrir les sections 00 à 11
- **Couverture technologique**: Ajout de détails sur l’intégration de FastMCP, PostgreSQL et des services Azure
- **Résultats d’apprentissage**: Mise en avant du développement de serveurs prêts pour la production, des modèles d’intégration de bases de données et de la sécurité d’entreprise

#### Amélioration de la structure du README principal
- **Terminologie fondée sur les ateliers**: Mise à jour du README.md principal de 11-MCPServerHandsOnLabs afin d’employer uniformément une structure fondée sur les ateliers
- **Organisation du parcours d’apprentissage**: Progression claire, des concepts fondamentaux à la mise en production, en passant par la mise en œuvre avancée
- **Ancrage dans des situations réelles**: Accent mis sur l’apprentissage pratique et concret, avec des modèles et des technologies de niveau entreprise

### Améliorations de la qualité et de la cohérence de la documentation
- **Accent sur l’apprentissage pratique**: Renforcement de l’approche pratique fondée sur des ateliers dans toute la documentation
- **Accent sur les modèles d’entreprise**: Mise en évidence des implémentations prêtes pour la production et des considérations de sécurité d’entreprise
- **Intégration technologique**: Couverture complète des services Azure modernes et des modèles d’intégration de l’IA
- **Progression de l’apprentissage**: Parcours clair et structuré, des concepts de base à la mise en production

## 26 septembre 2025

### Amélioration des études de cas - Intégration au registre MCP GitHub

#### Études de cas (09-CaseStudy/) - Accent sur le développement de l’écosystème
- **README.md**: Élargissement majeur avec une étude de cas complète sur le registre MCP GitHub
  - **Étude de cas sur le registre MCP GitHub**: Nouvelle étude de cas complète portant sur le lancement du registre MCP de GitHub en septembre 2025
    - **Analyse du problème**: Examen détaillé de la fragmentation de la découverte et du déploiement des serveurs MCP
    - **Architecture de la solution**: Approche de registre centralisé de GitHub avec installation en un clic dans VS Code
    - **Impact sur l’activité**: Améliorations mesurables de l’intégration et de la productivité des développeurs
    - **Valeur stratégique**: Accent mis sur le déploiement modulaire d’agents et l’interopérabilité entre les outils
    - **Développement de l’écosystème**: Positionnement comme plateforme fondamentale pour l’intégration agentique
  - **Structure des études de cas améliorée**: Mise à jour des sept études de cas avec une mise en forme uniforme et des descriptions complètes
    - Agents de voyage Azure AI : accent mis sur l’orchestration multi-agents
    - Intégration Azure DevOps : accent mis sur l’automatisation des workflows
    - Récupération de documentation en temps réel : mise en œuvre d’un client console Python
    - Générateur interactif de plans d’étude : application Web conversationnelle Chainlit
    - In-Editor Documentation: VS Code and GitHub Copilot integration
    - Azure API Management: Enterprise API integration patterns
    - GitHub MCP Registry: Ecosystem development and community platform
  - **Conclusion générale**: Section de conclusion réécrite, mettant en évidence sept études de cas couvrant plusieurs dimensions de mise en œuvre de MCP
    - Intégration d’entreprise, orchestration multi-agents, productivité des développeurs
    - Développement de l’écosystème, applications éducatives et catégorisation
    - Perspectives approfondies sur les modèles architecturaux, les stratégies de mise en œuvre et les bonnes pratiques
    - Mise en avant de MCP en tant que protocole mature et prêt pour la production

#### Mises à jour du guide d’étude (study_guide.md)
- **Carte visuelle du programme**: Carte mentale mise à jour pour inclure GitHub MCP Registry dans la section Études de cas
- **Description des études de cas**: Descriptions génériques remplacées par une présentation détaillée de sept études de cas complètes
- **Structure du dépôt**: Section 10 mise à jour afin de refléter la couverture complète des études de cas et de fournir des détails précis sur leur mise en œuvre
- **Intégration du journal des modifications**: Entrée du 26 septembre 2025 ajoutée pour documenter l’ajout de GitHub MCP Registry et les améliorations apportées aux études de cas
- **Mise à jour des dates**: Horodatage du pied de page mis à jour pour refléter la dernière révision (26 septembre 2025)

### Améliorations de la qualité de la documentation
- **Amélioration de la cohérence**: Format et structure des études de cas uniformisés dans les sept exemples
- **Couverture complète**: Les études de cas couvrent désormais des scénarios d’entreprise, de productivité des développeurs et de développement de l’écosystème
- **Positionnement stratégique**: Accent renforcé sur MCP en tant que plateforme fondamentale pour le déploiement de systèmes agentiques
- **Intégration des ressources**: Ressources supplémentaires mises à jour pour inclure le lien GitHub MCP Registry

## 15 septembre 2025

### Développement des sujets avancés — Transports personnalisés et ingénierie du contexte

#### Transports personnalisés MCP (05-AdvancedTopics/mcp-transport/) - Nouveau guide avancé de mise en œuvre
- **README.md**: Guide complet de mise en œuvre des mécanismes de transport MCP personnalisés
  - **Transport Azure Event Grid**: Mise en œuvre complète d’un transport événementiel sans serveur
    - Exemples en C#, TypeScript et Python avec intégration à Azure Functions
    - Modèles d’architecture événementielle pour des solutions MCP évolutives
    - Récepteurs de webhooks et gestion des messages par notification push
  - **Transport Azure Event Hubs**: Mise en œuvre d’un transport de flux à haut débit
    - Fonctionnalités de diffusion en continu en temps réel pour les scénarios à faible latence
    - Stratégies de partitionnement et gestion des points de contrôle
    - Traitement par lots des messages et optimisation des performances
  - **Modèles d’intégration d’entreprise**: Exemples d’architecture prêts pour la production
    - Traitement MCP distribué entre plusieurs instances Azure Functions
    - Architectures de transport hybrides combinant plusieurs types de transport
    - Durabilité et fiabilité des messages, et stratégies de gestion des erreurs
  - **Sécurité et surveillance**: Intégration à Azure Key Vault et modèles d’observabilité
    - Authentification par identité managée et accès au moindre privilège
    - Télémétrie Application Insights et surveillance des performances
    - Disjoncteurs et modèles de tolérance aux pannes
  - **Cadres de test**: Stratégies complètes de test des transports personnalisés
    - Tests unitaires avec des doublures de test et des cadres de simulation
    - Tests d’intégration avec Azure Test Containers
    - Considérations relatives aux tests de performance et de charge

#### Ingénierie du contexte (05-AdvancedTopics/mcp-contextengineering/) - Discipline émergente de l’IA
- **README.md**: Étude approfondie de l’ingénierie du contexte en tant que domaine émergent
  - **Principes fondamentaux**: Partage complet du contexte, prise en compte des décisions d’action et gestion de la fenêtre de contexte
  - **Conformité au protocole MCP**: Comment la conception de MCP répond aux défis de l’ingénierie du contexte
    - Limites de la fenêtre de contexte et stratégies de chargement progressif
    - Détermination de la pertinence et récupération dynamique du contexte
    - Gestion du contexte multimodal et considérations de sécurité
  - **Approches de mise en œuvre**: Architectures monothread ou multi-agents
    - Techniques de découpage et de hiérarchisation du contexte
    - Stratégies de chargement progressif et de compression du contexte
    - Approches de contexte en couches et optimisation de la récupération
  - **Cadre de mesure**: Indicateurs émergents pour évaluer l’efficacité du contexte
    - Considérations relatives à l’efficacité des entrées, aux performances, à la qualité et à l’expérience utilisateur
    - Approches expérimentales de l’optimisation du contexte
    - Méthodes d’analyse des défaillances et d’amélioration

#### Mises à jour de la navigation dans le programme (README.md)
- **Structure des modules améliorée**: Tableau du programme mis à jour pour inclure les nouveaux sujets avancés
  - Ajout de l’ingénierie du contexte (5.14) et des transports personnalisés (5.15) entrées
  - Formatage cohérent et liens de navigation dans tous les modules
  - Descriptions mises à jour pour refléter le périmètre actuel du contenu

### Améliorations de la structure des répertoires
- **Normalisation des noms**: « mcp transport » renommé en « mcp-transport » pour assurer la cohérence avec les autres dossiers de sujets avancés
- **Organisation du contenu**: Tous les dossiers 05-AdvancedTopics suivent désormais une convention de nommage cohérente (mcp-[topic])

### Améliorations de la qualité de la documentation
- **Conformité à la spécification MCP**: Tout le nouveau contenu fait référence à la spécification MCP actuelle, datée du 2025-06-18
- **Exemples multilingues**: Exemples de code complets en C#, TypeScript et Python
- **Orientation entreprise**: Modèles prêts pour la production et intégration au cloud Azure dans l’ensemble du contenu
- **Documentation visuelle**: Diagrammes Mermaid pour visualiser l’architecture et les flux

## 18 août 2025

### Mise à jour complète de la documentation — Normes MCP 2025-06-18

#### Bonnes pratiques de sécurité MCP (02-Security/) - Modernisation complète
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Réécriture complète conforme à la spécification MCP 2025-06-18
  - **Exigences obligatoires**: Ajout d’exigences explicites MUST/et MUST NOT de la spécification officielle, avec des indicateurs visuels clairs
  - **12 pratiques fondamentales de sécurité**: Liste de 15 éléments restructurée en domaines de sécurité complets
    - Sécurité des jetons et authentification avec intégration d’un fournisseur d’identité externe
    - Gestion des sessions et sécurité des transports avec exigences cryptographiques
    - Protection contre les menaces spécifiques à l’IA avec intégration de Microsoft Prompt Shields
    - Contrôle d’accès et autorisations selon le principe du moindre privilège
    - Sécurité du contenu et surveillance avec intégration d’Azure Content Safety
    - Sécurité de la chaîne d’approvisionnement avec vérification complète des composants
    - Sécurité OAuth et prévention du problème du député confus avec mise en œuvre de PKCE
    - Réponse aux incidents et reprise avec des fonctionnalités automatisées
    - Conformité et gouvernance en adéquation avec la réglementation
    - Contrôles de sécurité avancés avec une architecture Zero Trust
    - Intégration à l’écosystème de sécurité Microsoft avec des solutions complètes
    - Évolution continue de la sécurité grâce à des pratiques adaptatives
  - **Solutions de sécurité Microsoft**: Conseils d’intégration améliorés pour Prompt Shields, Azure Content Safety, Entra ID et GitHub Advanced Security
  - **Ressources de mise en œuvre**: Liens complets vers les ressources, classés par documentation officielle MCP, solutions de sécurité Microsoft, normes de sécurité et guides de mise en œuvre

#### Contrôles de sécurité avancés (02-Security/) - Mise en œuvre en entreprise
- **MCP-SECURITY-CONTROLS-2025.md**: Refonte complète intégrant un cadre de sécurité de niveau entreprise
  - **9 domaines de sécurité complets**: Évolution des contrôles élémentaires vers un cadre détaillé de niveau entreprise
    - Authentification et autorisation avancées avec intégration de Microsoft Entra ID
    - Sécurité des jetons et contrôles contre leur transmission directe, avec validation complète
    - Contrôles de sécurité des sessions avec prévention du détournement
    - Contrôles de sécurité spécifiques à l’IA avec prévention de l’injection de prompts et de l’empoisonnement des outils
    - Prévention des attaques du député confus grâce à la sécurité des proxys OAuth
    - Sécurité de l’exécution des outils avec mise en bac à sable et isolation
    - Contrôles de sécurité de la chaîne d’approvisionnement avec vérification des dépendances
    - Contrôles de surveillance et de détection avec intégration SIEM
    - Réponse aux incidents et reprise avec des fonctionnalités automatisées
  - **Exemples de mise en œuvre**: Ajout de blocs de configuration YAML détaillés et d’exemples de code
  - **Intégration aux solutions Microsoft**: Couverture complète des services de sécurité Azure, de GitHub Advanced Security et de la gestion des identités d’entreprise

#### Sécurité des sujets avancés (05-AdvancedTopics/mcp-security/) - Mise en œuvre prête pour la production
- **README.md**: Réécriture complète pour une mise en œuvre de la sécurité en entreprise
  - **Conformité à la spécification actuelle**: Mise à jour vers la spécification MCP 2025-06-18 et ses exigences de sécurité obligatoires
  - **Authentification améliorée**: Intégration de Microsoft Entra ID avec des exemples complets pour .NET et Java Spring Security
  - **Intégration de la sécurité de l’IA**: Mise en œuvre de Microsoft Prompt Shields et d’Azure Content Safety, avec des exemples Python détaillés
  - **Atténuation avancée des menaces**: Exemples complets de mise en œuvre pour
    - Prévention des attaques du député confus grâce à PKCE et à la validation du consentement de l’utilisateur
    - Prévention de la transmission directe des jetons grâce à la validation de l’audience et à une gestion sécurisée des jetons
    - Prévention du détournement de session grâce à la liaison cryptographique et à l’analyse comportementale
  - **Intégration de la sécurité d’entreprise**: Surveillance Azure Application Insights, pipelines de détection des menaces et sécurité de la chaîne d’approvisionnement
  - **Liste de contrôle de mise en œuvre**: Distinction claire entre les contrôles de sécurité obligatoires et recommandés, avec les avantages de l’écosystème de sécurité Microsoft

### Qualité de la documentation et conformité aux normes
- **Références à la spécification**: Toutes les références mises à jour vers la spécification MCP actuelle, datée du 2025-06-18
- **Écosystème de sécurité Microsoft**: Conseils d’intégration améliorés dans l’ensemble de la documentation de sécurité
- **Mise en œuvre pratique**: Ajout d’exemples de code détaillés en .NET, Java et Python, avec des modèles d’entreprise
- **Organisation des ressources**: Catégorisation complète de la documentation officielle, des normes de sécurité et des guides de mise en œuvre
- **Indicateurs visuels**: Distinction claire entre les exigences obligatoires et les pratiques recommandées


#### Concepts fondamentaux (01-CoreConcepts/) - Modernisation complète
- **Mise à jour de la version du protocole**: Mise à jour pour faire référence à la spécification MCP actuelle, datée du 2025-06-18, avec une gestion des versions fondée sur la date (format AAAA-MM-JJ)
- **Affinement de l’architecture**: Descriptions améliorées des hôtes, des clients et des serveurs pour refléter les modèles actuels de l’architecture MCP
  - Les hôtes sont désormais clairement définis comme des applications d’IA qui coordonnent plusieurs connexions de clients MCP
  - Les clients sont décrits comme des connecteurs de protocole maintenant une relation un-à-un avec les serveurs
  - Description enrichie des serveurs, avec les scénarios de déploiement local et distant
- **Restructuration des primitives**: Refonte complète des primitives côté serveur et côté client
  - Primitives serveur : ressources (sources de données), prompts (modèles), outils (fonctions exécutables) avec des explications et des exemples détaillés
  - Primitives client : échantillonnage (complétions LLM), élicitation (saisie utilisateur), journalisation (débogage/surveillance)
  - Mise à jour des méthodes actuelles de découverte (`*/list`), de récupération (`*/get`), et d’exécution (`*/call`) des méthodes
- **Architecture du protocole**: Présentation d’un modèle d’architecture à deux couches
  - Couche de données : base JSON-RPC 2.0 avec gestion du cycle de vie et primitives
  - Couche de transport : STDIO (local) et HTTP Streamable avec SSE (distant) mécanismes de transport
- **Cadre de sécurité**: Principes de sécurité complets, notamment le consentement explicite de l’utilisateur, la protection de la confidentialité des données, la sécurité de l’exécution des outils et la sécurité de la couche de transport
- **Modèles de communication**: Mise à jour des messages du protocole pour illustrer les flux d’initialisation, de découverte, d’exécution et de notification
- **Exemples de code**: Exemples multilingues actualisés (.NET, Java, Python, JavaScript) pour refléter les modèles actuels des SDK MCP

#### Sécurité (02-Security/) - Refonte complète de la sécurité  
- **Conformité aux normes**: Conformité complète aux exigences de sécurité de la spécification MCP 2025-06-18
- **Évolution de l’authentification**: Évolution documentée des serveurs OAuth personnalisés vers la délégation à des fournisseurs d’identité externes (Microsoft Entra ID)
- **Analyse des menaces spécifiques à l’IA**: Couverture améliorée des vecteurs d’attaque modernes de l’IA
  - Scénarios détaillés d’attaque par injection de prompts, avec des exemples concrets
  - Mécanismes d’empoisonnement des outils et modèles d’attaque de « rug pull »
  - Empoisonnement de la fenêtre de contexte et attaques visant à perturber le modèle
- **Solutions de sécurité IA Microsoft**: Couverture complète de l’écosystème de sécurité Microsoft
  - AI Prompt Shields avec des techniques avancées de détection, de mise en évidence et de délimitation
  - Modèles d’intégration d’Azure Content Safety
  - GitHub Advanced Security pour la protection de la chaîne d’approvisionnement
- **Atténuation avancée des menaces**: Contrôles de sécurité détaillés pour
  - le détournement de session, avec des scénarios d’attaque spécifiques à MCP et des exigences cryptographiques pour les identifiants de session
  - les problèmes de député confus dans les scénarios de proxy MCP, avec des exigences explicites de consentement
  - les vulnérabilités liées à la transmission directe de jetons, avec des contrôles de validation obligatoires
- **Sécurité de la chaîne d’approvisionnement**: Couverture élargie de la chaîne d’approvisionnement de l’IA, notamment des modèles de fondation, des services d’embeddings, des fournisseurs de contexte et des API tierces
- **Sécurité fondamentale**: Intégration améliorée des modèles de sécurité d’entreprise, notamment de l’architecture Zero Trust et de l’écosystème de sécurité Microsoft
- **Organisation des ressources**: Liens vers des ressources complètes, classés par type (Documentation officielle, normes, recherche, solutions Microsoft, guides de mise en œuvre)

### Améliorations de la qualité de la documentation
- **Objectifs d’apprentissage structurés**: Objectifs d’apprentissage améliorés, avec des résultats précis et concrets 
- **Renvois**: Ajout de liens entre les sujets connexes de sécurité et de concepts fondamentaux
- **Informations à jour**: Toutes les dates et tous les liens vers les spécifications mis à jour pour correspondre aux normes actuelles
- **Conseils de mise en œuvre**: Ajout de directives de mise en œuvre précises et concrètes dans les deux sections

## 16 juillet 2025

### Améliorations du README et de la navigation
- Navigation du programme entièrement repensée dans README.md
- Remplacement des `<details>` balises par un format de tableau plus accessible
- Création de plusieurs options de mise en page dans le nouveau dossier «alternative_layouts»
- Ajout d’exemples de navigation sous forme de cartes, d’onglets et d’accordéons
- Mise à jour de la section sur la structure du dépôt afin d’inclure tous les fichiers les plus récents
- Amélioration de la section « Comment utiliser ce programme » avec des recommandations claires
- Mise à jour des liens vers les spécifications MCP pour pointer vers les URL correctes
- Ajout de la section Ingénierie du contexte (5.14) à la structure du programme

### Mises à jour du guide d’étude
- Guide d’étude entièrement révisé pour correspondre à la structure actuelle du dépôt
- Ajout de nouvelles sections sur les clients et les outils MCP, ainsi que sur les serveurs MCP populaires
- Mise à jour de la carte visuelle du programme pour représenter fidèlement tous les sujets
- Descriptions des sujets avancés enrichies pour couvrir tous les domaines spécialisés
- Section Études de cas mise à jour pour refléter les exemples réels
- Ajout de ce journal des modifications complet

### Contributions de la communauté (06-CommunityContributions/)
- Ajout d’informations détaillées sur les serveurs MCP de génération d’images
- Ajout d’une section complète sur l’utilisation de Claude dans VSCode
- Ajout d’instructions de configuration et d’utilisation du client de terminal Cline
- Mise à jour de la section sur les clients MCP pour inclure toutes les options de client populaires
- Exemples de contribution améliorés avec des exemples de code plus précis

### Sujets avancés (05-AdvancedTopics/)
- Organisation de tous les dossiers de sujets spécialisés selon une convention de nommage cohérente
- Ajout de ressources et d’exemples sur l’ingénierie du contexte
- Ajout de la documentation sur l’intégration des agents Foundry
- Documentation sur l’intégration de sécurité Entra ID enrichie

## 11 juin 2025

### Création initiale
- Publication de la première version du programme MCP pour débutants
- Création de la structure de base des 10 sections principales
- Mise en place d’une carte visuelle du programme pour la navigation
- Ajout de projets d’exemple initiaux dans plusieurs langages de programmation

### Bien démarrer (03-GettingStarted/)
- Création des premiers exemples d’implémentation de serveur
- Ajout de conseils pour le développement de clients
- Ajout d’instructions d’intégration d’un client LLM
- Ajout de la documentation sur l’intégration à VS Code
- Mise en œuvre des événements envoyés par le serveur (SSE) exemples de serveur

### Concepts fondamentaux (01-CoreConcepts/)
- Ajout d’explications détaillées sur l’architecture client-serveur
- Création de documentation sur les principaux composants du protocole
- Documentation des modèles de messagerie dans MCP

## 23 mai 2025

### Structure du dépôt
- Initialisation du dépôt avec une structure de dossiers de base
- Création de fichiers README pour chaque section principale
- Mise en place de l’infrastructure de traduction
- Ajout de ressources visuelles et de diagrammes

### Documentation
- Création du fichier README.md initial avec une présentation du programme
- Ajout de CODE_OF_CONDUCT.md et SECURITY.md
- Mise en place de SUPPORT.md avec des conseils pour obtenir de l’aide
- Création d’une première structure de guide d’étude

## 15 avril 2025

### Planification et cadre
- Planification initiale du programme MCP pour débutants
- Définition des objectifs pédagogiques et du public cible
- Élaboration de la structure du programme en 10 sections
- Élaboration d’un cadre conceptuel pour les exemples et les études de cas
- Création de premiers exemples prototypes pour les concepts clés

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->