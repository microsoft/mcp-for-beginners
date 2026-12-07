# Journal des modifications : programme MCP pour débutants

Ce document répertorie toutes les modifications importantes apportées au programme du Model Context Protocol (MCP) pour débutants. Les modifications sont documentées par ordre chronologique inverse (les plus récentes en premier).

## 5 décembre 2026

### Traitement des constats relatifs à la préparation à la publication

- Mise à jour de la surcharge immuable `cross-spawn` vers la version amont 7.1.1
  et son commit, et actualisation des fichiers de verrouillage npm concernés pour
  [GHSA-w3gc-668g-rf8f](https://github.com/advisories/GHSA-w3gc-668g-rf8f).
  Cela remplace l'atténuation antérieure de la version 7.1.0 pour l'avis de sécurité nouvellement publié ;
  l'enregistrement de migration daté reste inchangé.
- Suppression des propriétés superflues non approuvées avant le transfert des requêtes du fournisseur,
  et rejet de plusieurs méthodes d'authentification client aux deux points de terminaison
  de jetons locaux. Des tests de régression Python et TypeScript couvrent ces correctifs.
- Actualisation du modèle de signalement de sécurité Microsoft et exclusion des variantes
  locales d'environnement, des sorties de compilation imbriquées et des caches pytest, tout en conservant
  les modèles d'environnement.
- Suppression de trois fichiers MCP Apps générés du contrôle de code source. Les instructions de l'exemple
  créent désormais son bundle d'interface utilisateur avant le démarrage ; la compilation propre et
  le test de ressource reposant sur le SDK régénèrent les fichiers nécessaires.
- Correction des résumés de conformité actuels, actualisation des éléments de preuve CI de l'exemple du README
  avec la dernière exécution sur la branche principale (37/37), et remplacement de deux destinations incorrectes
  des badges Watch et Star. Les résultats d'audit datés antérieurs restent inchangés.

### Achever le contrôle de conformité client/serveur

- Ajout d'un pilote SDK Python limité à la boucle locale pour les 32 scénarios client amont requis,
  sans référence d'échec, et conservation des enregistrements de protocole par scénario.
- Ajout d'un client négatif qui doit échouer au contrôle précis des métadonnées manquantes.
  Les tests du lanceur rejettent les éléments de preuve manquants, les réussites inattendues et les échecs sans rapport.
- Correction de la passerelle Python canonique qui mettait en tampon les réponses d'abonnement et ajout
  des métadonnées d'identité de réplica. Quatre contrôles réussissent maintenant, réduisant sa référence
  de 34 à 30 ; les lacunes restantes sont explicites, sans prétendre à une conformité totale.
- La réparation ultérieure de l'origine en boucle locale réduit cette référence à 29 contrôles,
  chacun étiqueté `not implemented in lesson scope`. Le dispositif de test de référence distinct
  réussit les 37/37 scénarios de serveur requis sans référence ; son résultat ne certifie
  pas l'exemple de la leçon sur le panier.
- Mise à jour de la [documentation du contrôle](./.github/conformance/README.md), de la leçon
  sur les tests, de la matrice des fonctionnalités et du rapport de mise en œuvre. Cela remplace
  l'affirmation antérieure d'un contrôle côté serveur uniquement ; les résultats historiques restent dans l'historique Git.

### Conserver les éléments de preuve datés sur l'interopérabilité distante

- Ajout des [observations de protocole de Microsoft Learn](./03-GettingStarted/20-migrate-legacy-peer/remote-observations/README.md) :
  une sonde de découverte refusée en juillet et une connexion ancienne distincte et explicite
  qui a négocié la version 2025-06-18 et répertorié les outils. Aucun appel d'outil ni identifiant.
- Ajout d'un observateur facultatif et de cinq tests hors ligne qui rejettent une rétrogradation silencieuse,
  distinguent les échecs d'autorisation et empêchent de présenter un catalogue ancien comme une preuve
  de juillet. La CI de l'exemple les relance également lorsqu'une capture change.
- Mise à jour de la matrice des fonctionnalités et du rapport de mise en œuvre, tout en conservant les
  réserves relatives au point de terminaison hébergé de Foundry et à l'observation du 3 décembre.

## 4 décembre 2026

### Combler les lacunes de production dans la note de décision

- Ajout de travaux pratiques, chacun avec des dispositifs de test locaux et des tests négatifs :
  - [Tâches durables](./05-AdvancedTopics/mcp-tasks/README.md) : activation facultative,
    des identifiants persistés, une entrée `tasks/update`, l'intention d'annulation et le refus d'un
    autre appelant.
  - [Règles de passerelle](./05-AdvancedTopics/mcp-gateway-policy/README.md) :
    vérification du routage et des en-têtes `Mcp-Param-*` par rapport au corps, relèvement de niveau de portée,
    et contexte de trace W3C.
  - [Option d'authentification d'entreprise](./05-AdvancedTopics/mcp-enterprise-auth/README.md) :
    délégation utilisateur, identifiants client et échange EMA ID-JAG, avec
    trois audiences distinctes.
  - [Découvrir ne signifie pas faire confiance](./06-CommunityContributions/discover-vs-trust/README.md) :
    validation locale de `server.json`, extensions bêta étiquetées par étape et une
    option Skills qui compare une compétence approuvée à une version modifiée.
  - [Migrer un pair de novembre](./03-GettingStarted/20-migrate-legacy-peer/README.md) :
    anciennes et nouvelles traces, échec en cas de rétrogradation silencieuse, et une fiche de migration
    par langage. Les solutions Python, TypeScript, C#, Rust et Java pilotent les
    mêmes pairs figés avec leur propre SDK, et chacune prouve qu'une erreur
    d'autorisation ne sélectionne jamais l'ancienne révision.
  - [Deux véritables réplicas](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md)
    et [conception d'outils](./08-BestPractices/tool-design/README.md).
- Extension des leçons existantes :
  - La leçon 3.18 ajoute un flux de consentement en mode URL.
  - La leçon 3.19 ajoute la déduplication au niveau de l'application et un enregistreur de protocole.
  - La leçon 5.4 commence maintenant par les arguments explicites, les URI de ressources et l'autorisation.
  - La leçon 5.6 est renommée « Appeler un modèle directement ».
  - Les phrases sur le cycle de vie des leçons 3.2 et 3.13 ne prétendent plus qu'il existe toujours une première
    requête.
- Portage de la leçon de base sans état vers Java et Rust, et de la leçon à plusieurs allers-retours
  vers Java. Les cinq langages rejouent maintenant une même transcription de protocole dans
  la CI de l'exemple.
- Constatation que `serveStdio` du SDK TypeScript 2.4.0 cesse de vérifier la version du protocole
  après la première requête moderne. L'exemple TypeScript de base sans état ajoute un contrôle étiqueté par requête
  qui renvoie `-32022`, et la
  [fiche de migration TypeScript](./03-GettingStarted/20-migrate-legacy-peer/cards/typescript.md)
  explique pourquoi.
- Mise à jour des exemples et des tests C# de `ModelContextProtocol` 2.4.0 à 2.4.1.
- Ajout d'un flux de travail de conformité amont fixé à
  `@modelcontextprotocol/conformance@0.2.0-alpha.12`. Il exécute le serveur de la leçon 3.17
  avec une référence enregistrée des échecs connus, exige qu'un serveur de dispositif de test
  réussisse chaque scénario requis et qu'un serveur volontairement défectueux
  échoue aux contrôles de version.
- Mise à jour de `AGENTS.md` : la portée 00–12, la matrice datée des SDK et la
  distinction entre Inspector, la restauration de paquets et les résultats de conformité.
- Ajout de portages TypeScript du
  [travail pratique sur la mise en cache](./04-PracticalImplementation/caching/typescript/README.md),
  du [travail pratique sur les règles de passerelle](./05-AdvancedTopics/mcp-gateway-policy/README.md),
  et du contrat de base de l'
  [option d'authentification d'entreprise](./05-AdvancedTopics/mcp-enterprise-auth/solution/typescript/README.md).
  Chacun s'exécute dans la CI de l'exemple.
- Ajout de traces capturées à [la diffusion en temps réel](./05-AdvancedTopics/mcp-realtimestreaming/README.md)
  et aux [modules annexes de fiabilité](./08-BestPractices/reliability-sidecars/README.md) :
  « redemander plus tard », « me prévenir lorsque le catalogue change » et « me dire comment progresse cette
  requête », côte à côte, avec une trace d'échec pour chacune.
- Ajout d'une [matrice des fonctionnalités](./03-GettingStarted/20-migrate-legacy-peer/capability-matrix.md)
  qui indique les éléments de preuve ou une raison NON VÉRIFIÉE pour chaque cellule de langage.

### Ajouter des travaux pratiques sur les abonnements et la mise en cache

- Ajout de la [leçon 3.19](./03-GettingStarted/19-subscriptions/README.md) en
  Python : un flux `subscriptions/listen` avec un filtre de ressource, le
  filtre et l'ID d'abonnement confirmés, l'éviction du cache lors de `ResourceUpdated`,
  une fermeture gracieuse du serveur et une nouvelle écoute avec récupération, car les événements manqués
  ne sont pas rejoués. Huit tests SDK s'exécutent dans la CI, notamment une fin de fichier de transport
  soudaine, une nouvelle connexion, la réconciliation d'un cache obsolète et les mises à jour après récupération.
- Ajout du [travail pratique sur la mise en cache](./04-PracticalImplementation/caching/README.md) au
  module 4 : indications `ttlMs` et `cacheScope`, modes de cache `use`/`refresh`/`bypass`,
  éviction des curseurs obsolètes et magasins partagés partitionnés. Les partitions de cache privé
  incluent les identifiants validés et le contexte d'autorisation effectif,
  et pas seulement un ID utilisateur. Les régressions couvrent la réduction des portées, la rotation des jetons,
  les modifications de règles et les changements de locataire pour un même sujet.
- Correction du journal des messages Inspector (un exemple qui commence par la découverte, et non une
  négociation obligatoire), de `ping` et des notes de découverte de la leçon client, des
  exigences `_meta` et des éléments de renforcement OAuth de la leçon sur la sécurité, ainsi que des
  formulations sur la récupération des abonnements et les étapes des extensions dans le guide 2026-07-28.
  Les bonnes pratiques répertorient maintenant le type de résultat `task` de l'extension Tasks.

### Transférer les requêtes segmentées via la nouvelle passerelle

- Correction de la passerelle TypeScript de la leçon 3.17 qui renvoyait HTTP 500 pour les requêtes segmentées valides
  en supprimant l'en-tête transfer-encoding entrant avant de transférer
  son corps mis en tampon. Les tests inter-réplicas envoient maintenant des requêtes segmentées directement
  via la passerelle de chaque langage, sans l'enregistreur de test.

### Corriger la dépendance de lancement de processus des nouveaux exemples

- Épinglage de la dépendance transitive `cross-spawn` des deux nouveaux exemples TypeScript
  au commit vérifié de la version amont 7.1.0, comme pour les exemples existants.
  Cela corrige [l'injection de commandes dans les fichiers batch Windows](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
  et [l'injection d'arguments Windows](https://github.com/advisories/GHSA-m6qr-m48x-3xhh)
  sans modifier les versions épinglées du SDK MCP.

### Ajouter des exemples d'élicitation à plusieurs allers-retours

- Ajout de la [leçon 3.18](./03-GettingStarted/18-multi-round-trip/README.md) en
  Python, TypeScript et C# : sélection de style non sensible avec décisions explicites de l'utilisateur,
  état protégé, nouveaux ID de nouvelle tentative et écho exact de l'état.
- Ajout de contrôles des fonctionnalités, d'acceptation/refus/annulation, des entrées mal formées, des altérations, de l'expiration,
  de la liaison appelant/argument et de la relecture sur de véritables serveurs et
  clients SDK. L'aperçu est en lecture seule ; la protection de l'état n'impose pas une utilisation unique.
- Ajout de liens vers les nouvelles leçons sur l'élicitation et le contexte explicite depuis la
  [note de remplacement de Sampling](./03-GettingStarted/14-sampling/README.md).
  Les exemples de fournisseurs directs restent le remplacement recommandé pour la génération.

### Ajouter des exemples modernes sans état

- Ajout de la [leçon 3.17](./03-GettingStarted/17-stateless-core/README.md) en Python,
  TypeScript et C# : découverte réelle, métadonnées de requête indépendantes, identifiants de panier explicites
  liés à l'appelant, documents sur liste d'autorisation et deux écouteurs SDK
  derrière une passerelle à tourniquet.
- Ajout de tests du protocole et du client SDK pour la poursuite inter-réplicas, la propriété,
  la cohérence des en-têtes, les erreurs de version et les indications de cache privé. L'exemple utilise
  des identités pédagogiques en boucle locale et un stockage partagé en processus, et non une
  authentification de production ni une persistance distribuée.

### Corriger les dépendances dotenv vulnérables

- Mise à jour des solutions Python de client de modèle et d'authentification à portée limitée de
  `python-dotenv==1.2.1` à `1.2.2`, première version corrigée pour
  [CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
  L'avis concerne le suivi des liens symboliques lors de la réécriture de `.env` ; ces
  exemples chargent des fichiers d'environnement au lieu d'appeler les API d'écriture concernées.
- Les deux autres alertes dotenv faisaient référence aux manifestes de la leçon 3.14, supprimés dans la
  couche de suppression. GitHub indique maintenant que les alertes 1602/1603 sont résolues après que les suppressions
  ont atteint la branche par défaut ; elles n'ont pas été ignorées manuellement.

### Supprimer les exemples MCP autonomes invalides

- Suppression de la liste de clients Rust orpheline : son ancien cycle de vie et son chemin frère inexistant
  sont remplacés par le
  [client Rust moderne](./03-GettingStarted/02-client/solution/rust/README.md) exécutable.
- Suppression du code Sampling autonome de la leçon 3.14, de l'affectation produit et
  de la comparaison redondante avec le fournisseur direct. Sampling reste obsolète même
  au sein de MRTR ; [ce qui l'a remplacé](./03-GettingStarted/14-sampling/README.md)
  renvoie aux clients de fournisseurs directs, à la génération directe et à l'élicitation actuelle.
- Mise à jour de la navigation et de l'appartenance à la suite d'exemples. L'intégrité de la poursuite,
  l'expiration, la liaison requête/appelant et les contrôles de relecture restent dans un
  dispositif de test consacré à l'élicitation ; aucune charge utile Sampling obsolète n'est nécessaire.
- Conservation de la [leçon sur les nouveautés](./01-CoreConcepts/mcp-2026-07-28.md),
  des leçons sur le contexte explicite et la génération directe du module 05, ainsi que des
  entrées historiques ci-dessous. Aucune version de SDK n'a changé et aucun nouvel exemple de programme n'a été ajouté.
- Les fichiers de traduction n'ont pas été modifiés. Les suppressions exactes, les liens de remplacement,
  les limites de validation et les sources de régénération sont consignés dans le
  [registre de migration](./working/mcp-2026-07-28-migration.md#removal-ledger).

### Audit de migration des exemples MCP 2026-07-28

Un audit de chaque exemple par rapport à la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28)
a révélé que le dépôt utilisait déjà les SDK cibles, la migration est donc limitée. L'inventaire
complet et les résultats se trouvent dans
[working/mcp-2026-07-28-migration.md](./working/mcp-2026-07-28-migration.md).

- **Le serveur des travaux pratiques sur les bases de données (`11-MCPServerHandsOnLabs/solution`)** n'appelle plus
  l'assistant de journalisation de protocole obsolète du SDK. L'outil de rapport consigne un
  nombre de lignes assaini sur stderr via le module `logging` de Python, car la fonctionnalité Logging
  est obsolète dans la version 2026-07-28. Les tests de protocole et le texte anglais du travail pratique
  ont été mis à jour en conséquence, et la suite réussit maintenant avec les avertissements de dépréciation
  traités comme des erreurs.
- **Serveur stdio TypeScript (`03-GettingStarted/05-stdio-server/solution/typescript`)**
  la description du paquet indique désormais la spécification 2026-07-28 au lieu de 2025-11-25.
  Le code utilisait déjà le point d’entrée moderne `serveStdio` .
- Aucune version des SDK n’a changé ; les versions actuellement épinglées correspondent déjà aux cibles actuelles.

## 3 décembre 2026

Les entrées de cette date sont classées de la plus récente à la plus ancienne.

### Couverture de Microsoft Foundry Toolbox (phases 1 à 3)

Fusionné le 3 décembre 2026 sous la forme de trois PR successives :
[#1335](https://github.com/microsoft/mcp-for-beginners/pull/1335) (phase 1),
[#1336](https://github.com/microsoft/mcp-for-beginners/pull/1336) (phase 2) et
[#1337](https://github.com/microsoft/mcp-for-beginners/pull/1337) (phase 3),
chacune s’appuyant sur la précédente.

- **Explication des différences entre Foundry Toolkit, Toolbox et le pont MCP** dans la leçon 3.7 et
  la leçon 5.13. Ajout d’entrées de glossaire liées entre elles pour Foundry Toolkit, Foundry
  Toolbox et le pont MCP, portant le
  [glossaire](./00-Introduction/glossary.md) à 45 termes (#1335).
- **Ajout de la leçon facultative 3.16,
  [Qu’est-ce que Foundry Toolbox ?](./03-GettingStarted/16-foundry-toolbox/README.md)**,
  portant la mention *Facultatif – cloud requis*. . Elle répertorie les outils d’une toolbox avec MCP
  Inspector et un client Python, explique que `require_approval=always`
  ne bloque pas un appel au niveau du point de terminaison et comprend des étapes de nettoyage. Les tests hors ligne
  se trouvent dans `03-GettingStarted/tests/python/test_toolbox.py`; les exécutions en conditions réelles
  sur une véritable toolbox n’ont pas été effectuées (#1336).
- **Ajout de la leçon facultative 5.18,
  [Agent hébergé avec Foundry Toolbox](./05-AdvancedTopics/mcp-foundry-toolbox/README.md)**,
  portant la mention *Facultatif – cloud requis*, et ne proposant que des exemples Python et .NET. Un
  appelant interroge l’utilisateur avant d’utiliser tout outil nécessitant une approbation et refuse si
  personne ne peut répondre. La leçon traite également de l’épinglage des versions, de la recherche d’outils et de
  la connexion au nom de l’utilisateur, signale les fonctionnalités en préversion et comprend des
  étapes de nettoyage. Des tests d’approbation hors ligne sont exécutés en CI (pytest pour Python et un
  programme de tests de base .NET); les exécutions en conditions réelles sur une véritable toolbox n’ont pas été effectuées
  (#1337).
- **Les deux leçons portent la mention *Facultatif – cloud requis*** dans le README racine,
  le guide d’étude et les listes de leçons des modules 03 et 05. Chaque entrée
  indique que la leçon nécessite des ressources Azure (payantes). Le registre de validation des exemples
  (`.github/samples.json`) inclut désormais l’exemple Python de la leçon 3.16 et les
  projets .NET de la leçon 5.18, et Dependabot vérifie les paquets NuGet sous
  `05-AdvancedTopics`.
- **Validation de la branche principale:** Sur `main` au commit `8c13e61`, l’
  [exécution de validation des exemples](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199705659)
  a réussi les 31 tâches (une tâche de sélection et 30 tâches de projets d’exemple). Celles-ci
  comprennent les tests Python du module 03, qui couvrent la leçon 3.16, ainsi que les tâches Python et .NET
  de la leçon 5.18. L’
  [exécution de CodeQL](https://github.com/microsoft/mcp-for-beginners/actions/runs/47199704093)
  a réussi les six analyses de langage. Les exécutions de validation des exemples pour les deux commits de fusion précédents
  ont été annulées, car le workflow annule une exécution en cours
  lorsqu’un push plus récent arrive. Les tests des exemples s’exécutent hors ligne ; aucun n’a utilisé de
  toolbox réelle, de ressources Azure ou de modèle déployé.
- La compatibilité de Toolbox avec MCP `2026-07-28` n’a pas été testée dans ce
  cours. L’issue de suivi,
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334), a été
  fermée avec une note indiquant que la validation fait l’objet d’un suivi auprès de l’équipe
  Toolbox. Aucun résultat de test de compatibilité n’est consigné ici.
- Les modifications des sources anglaises nécessitent une nouvelle traduction automatique, y compris pour les README des nouvelles
  leçons et des nouveaux exemples. Les traductions générées et les images traduites
  n’ont pas été modifiées.

### Parcours d’apprentissage pour débutants et état actuel

Fusionné dans les PR [#1318](https://github.com/microsoft/mcp-for-beginners/pull/1318)
à [#1332](https://github.com/microsoft/mcp-for-beginners/pull/1332), à raison
d’une PR par domaine. Il s’agissait principalement d’une modification de la documentation, mais quatre PR ont également
modifié du code, des notebooks ou des tests (énumérés ci-dessous).

- **Recentrage du README racine** sur un démarrage rapide, les objectifs d’apprentissage, un parcours
  en cinq étapes, des estimations de niveau et de durée, ainsi que les connaissances de base essentielles.
  Les informations sur l’état du projet destinées aux responsables ont été retirées du texte pour les apprenants et déplacées dans ce
  journal des modifications et dans le [rapport de remédiation](./REMEDIATION_REPORT.md).
- **Ajout d’un glossaire** de 42 termes essentiels dans
  [`00-Introduction/glossary.md`](./00-Introduction/glossary.md) et mise à jour
  du [guide d’étude](./study_guide.md) avec des parcours d’apprentissage, dont un
  parcours accéléré (00, 01, 03.01, 03.02, 03.13, puis 02) avec des estimations de durée.
- **Révision des 13 modules (00-12)** pour les débutants, avec des objectifs,
  des prérequis et des étapes suivantes plus clairs. La PR de chaque module répertorie les sources
  anglaises modifiées.
- **Modification du code et des tests en parallèle des leçons:**
  - Les appels d’outils suggérés par le modèle nécessitent désormais une approbation dans les solutions client LLM
    pour les cinq langages, et la leçon MCP Apps comporte des libellés pour ses contrôles
    (#1332).
  - La solution TypeScript simple-auth gère les fichiers de jetons dans un module
    dédié et comprend des tests des jetons (#1332).
  - Ajout d’un test de calculatrice Python
    (`03-GettingStarted/samples/python/test_calculator.py`, #1325) et d’un
    test de document du laboratoire de base de données
    (`11-MCPServerHandsOnLabs/solution/tests/test_documents.py`, #1329).
  - Révision de deux notebooks du module 05 (#1323) et mise à jour du
    registre de validation des exemples (`.github/samples.json`) et de ses tests (#1332).
- **Validation de la branche principale:** Sur `main` au commit `5fea3b7`, l’
  [exécution de validation des exemples](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148374840)
  a réussi les 29 tâches (une tâche de sélection et 28 tâches de projets d’exemple), et l’
  [exécution de CodeQL](https://github.com/microsoft/mcp-for-beginners/actions/runs/47148371357)
  a réussi les six analyses de langage. Ces chiffres ne couvrent que ces workflows.
  Ils ne prouvent pas que chaque extrait de leçon fonctionne et ne couvrent pas les
  fournisseurs en conditions réelles, les outils graphiques ou les technologies d’assistance, la confidentialité des fichiers de jetons
  sous Windows, ni la clôture d’une quelconque alerte de sécurité.
- Les modifications des sources anglaises nécessitent une nouvelle traduction automatique. Aucune modification des traductions
  n’a été intégrée depuis le 2 décembre ; les copies traduites peuvent donc ne pas refléter ces
  mises à jour. Les traductions générées et les images traduites n’ont pas été modifiées.

### Migration vers MCP 2026-07-28, couverture CI et mises à jour des dépendances

Fusionné le 3 décembre 2026 dans les PR
[#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) à
[#1302](https://github.com/microsoft/mcp-for-beginners/pull/1302).

- **Migration des leçons et exemples internes des modules 00 à 12** vers MCP
  `2026-07-28`: requêtes sans état, `server/discover`, métadonnées des requêtes,
  `resultType`et recommandations révisées en matière d’autorisation et de sécurité. PR des
  modules : [#1293](https://github.com/microsoft/mcp-for-beginners/pull/1293) (00),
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
  [#1283](https://github.com/microsoft/mcp-for-beginners/pull/1283) (11)et
  [#1288](https://github.com/microsoft/mcp-for-beginners/pull/1288) (12).
- **Remplacement des exemples obsolètes ou non pris en charge** (API inventées, canaux
  auxiliaires hérités et affirmations non étayées sur les statistiques et la conformité) par
  des exemples actuels exécutables.
- **Fusion des mises à jour de dépendances propres aux modules** pour les modules 02, 03, 04 et
  10 ([#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278),
  [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279),
  [#1282](https://github.com/microsoft/mcp-for-beginners/pull/1282)et
  [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277)). La migration complète du module 04
  dans #1301 remplace la mise à jour minimale #1282.
- **Ajout de la validation des exemples et de la couverture des mises à jour** dans la
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281): un
  registre des exemples, une validation native filtrée par chemin, une découverte des manifestes et
  une couverture Dependabot. Elle a également ajouté le [rapport de remédiation](./REMEDIATION_REPORT.md).
  Les commandes manquantes, les codes de sortie non nuls et une découverte de tests vide provoquent un échec au lieu
  d’être ignorés.
- **Fusion des mises à jour des documents historiques** dans la
  [PR #1280](https://github.com/microsoft/mcp-for-beginners/pull/1280).
- **Fusion des mises à jour courantes de dépendances:** `@modelcontextprotocol/node` 2.1.0 dans
  l’exemple d’authentification CIMD/DCR (#1304), Spring Boot starter parent 4.2.0 (#1313),
  et pydantic, httpx et python-dotenv (#1314 à #1317).
- La fusion des correctifs ne prouve pas que les alertes de sécurité GitHub sont closes.
  Les responsables doivent confirmer l’état des alertes, l’analyse des secrets et les paramètres
  CodeQL effectifs avec un accès autorisé à l’onglet Security. Les détails ne figurent pas dans ce
  fichier public.

### Référence historique et navigation pour la remédiation

- Le [rapport d’audit](./AUDIT_REPORT.md) a été désigné comme référence historique du 2 décembre
  sans réécriture de ses chiffres ni des résultats originaux des exemples.
- Ajout d’un lien vers le [rapport de remédiation](./REMEDIATION_REPORT.md) pour les
  modifications ultérieures, la couverture actuelle des vérifications et les blocages restants. Ce
  document complémentaire a été fusionné dans la
  [PR #1281](https://github.com/microsoft/mcp-for-beginners/pull/1281).
- Clarification des responsabilités de l’hôte, du client, du serveur et du modèle dans le
  README racine et le guide d’étude. Les seules versions des SDK ne suffisent pas à établir la conformité.
- Consignation de l’instantané paginé des alertes Dependabot relevé tôt le 3 décembre (185
  enregistrements retournés, dont un déjà corrigé) comme état historique et non comme état actuel des
  alertes. Les correctifs ouverts ne correspondent pas à des clôtures effectives ; les paramètres d’analyse des secrets
  et de sécurité inaccessibles restent non vérifiés.

## 2 décembre 2026

### Audit de validation et clarifications du protocole

- Ajout d’un [rapport d’audit](./AUDIT_REPORT.md) daté, comprenant une référence
  fondée sur des sources officielles, un inventaire des exemples, les résultats observés des commandes, les lacunes de couverture et
  les travaux de suivi classés par priorité. Il s’agit d’un audit partiel, et non d’une validation de sécurité
  ni d’une affirmation selon laquelle tous les exemples fonctionnent.
- Correction de l’exemple MRTR `2026-07-28` , des champs obligatoires de résultat et de cache,
  des suppressions de transports, des exigences de découverte et des vérifications de l’émetteur
  des réponses d’autorisation. Clarification de la protection de l’intégrité et de la liaison à l’appelant pour l’état renvoyé.
- Distinction entre les exemples de SDK hérités conservés intentionnellement et la disponibilité des SDK
  actuels, et correction des libellés Tasks et SSE du guide d’étude.
- Préparation de correctifs distincts pour les dépendances propres aux modules et la calculatrice ; leur
  état de vérification et de fusion est consigné dans le rapport d’audit et, pour la
  migration ultérieure, dans le [rapport de remédiation](./REMEDIATION_REPORT.md).
- Également fusionné le 2 décembre : le client Python suit désormais la
  pagination du catalogue d’outils ([#1270](https://github.com/microsoft/mcp-for-beginners/pull/1270)),
  les liens rompus vers les ressources de sécurité avancée ont été corrigés
  ([#1271](https://github.com/microsoft/mcp-for-beginners/pull/1271)), les exemples Python
  ont été alignés sur les versions prises en charge du SDK MCP
  ([#1272](https://github.com/microsoft/mcp-for-beginners/pull/1272)), et
  des mises à jour courantes de dépendances ont été intégrées (#1257 à #1269 et #1273 à
  #1276).
- Les modifications des sources anglaises nécessitent une nouvelle traduction automatique. Les traductions générées
  et les images traduites n’ont pas été modifiées.

## 9 septembre 2026

### Alignement sur la spécification finale MCP 2026-07-28

Mise à jour du programme d’enseignement en anglais, des recommandations fondées sur la version candidate et `2025-11-25`
la référence précédente vers la spécification MCP `2026-07-28` finale.

- **Mise à jour**: des références à la version actuelle, des liens vers la spécification, des recommandations sur les
  requêtes sans état, de `server/discover`, des en-têtes Streamable HTTP et du cycle de vie de l’extension Tasks
  dans 38 fichiers de documentation en anglais.
- **Correction**: Elicitation utilise désormais `elicitation/create`, Sampling utilise
  `sampling/createMessage`et `InputRequiredResult.resultType` utilise
  `"input_required"`.
- **Remplacé**: La leçon inexacte sur l’état des conversations dans Root Context par une
  leçon sur Roots conforme au protocole, couvrant les indications informatives sur le système de fichiers, le
  flux actuel à plusieurs allers-retours, les limites de sécurité et les options de migration.
- **Clarifié**: Roots, Sampling, Logging et Dynamic Client Registration sont
  obsolètes dans `2026-07-28`, avec leurs solutions de remplacement recommandées et leur première
  date de suppression possible documentées.
- **Identifié**: Les exemples qui dépendent encore de MCP `2025-11-25`, HTTP+SSE,
  des négociations d’initialisation ou des sessions de protocole sont conservés comme exemples
  de compatibilité héritée plutôt que présentés comme des implémentations actuelles.
- **Consignes de sécurité**: Mise à jour des guides de sécurité autonomes pour utiliser
  une autorisation par requête et des références explicites à l’état de l’application plutôt que les
  identifiants de session du protocole supprimés. Les Client ID Metadata Documents constituent désormais la
  méthode d’enregistrement privilégiée, DCR étant documenté uniquement à des fins de compatibilité.
- **Documents complémentaires**: Mise à jour du guide d’étude, de la liste de contrôle des contributeurs,
  de l’étude de cas Publora et de l’étude de cas APIM. Le tutoriel APIM recommande désormais
  son point de terminaison Streamable HTTP actuel `/mcp` plutôt que le point de terminaison obsolète `/sse`.
- **Liens canoniques**: Remplacement des URL de spécifications retirées ou provisoires dans les
  sources Markdown anglaises par des liens `2026-07-28` versionnés, tout en conservant des
  liens explicites vers les anciennes versions lorsqu’un exemple reste associé à des outils plus anciens.
- **Noms de fichiers stables**: Renommage du guide de la spécification finale et de deux guides de
  sécurité pour supprimer les suffixes de version candidate et d’année, puis mise à jour de tous les
  hyperliens anglais vers leurs chemins stables.
- **Nouvel exemple d’autorisation**: Ajout d’un exemple testé de
  [serveur de ressources MCP `2026-07-28` en TypeScript](./02-Security/samples/cimd-dcr-auth/README.md)
  qui compare les Client ID Metadata Documents privilégiés à la solution de repli obsolète Dynamic
  Client Registration. L’exemple comprend la découverte RFC 9728, la validation JWKS,
  des portées par outil, douze tests et un tutoriel de configuration Auth0.
- **Périmètre de traduction**: Seuls les fichiers sources anglais ont été modifiés ; les
  traductions générées et les images traduites restent inchangées, car elles sont traduites automatiquement.

## 29 juillet 2026

### Nouveau complément du module 08 : sidecars de fiabilité et nouvelles tentatives sûres

Ajout d’une leçon complémentaire indépendante des fournisseurs pour les outils MCP qui produisent des
effets dans le monde réel, conforme à la spécification `2026-07-28` finale.

- **Nouveau**: La [leçon complémentaire sur les sidecars de fiabilité][reliability-sidecar]
  utilise une histoire de ticket d’assistance, deux diagrammes Mermaid et un processus de
  décision de nouvelle tentative pour expliquer les clés d’opération stables, l’admission atomique des doublons,
  la réconciliation, les éléments de preuve et la limite de l’extension Tasks.
- **Nouveau**: Un exercice d’injection de défaillances utilisant la bibliothèque standard Python et SQLite
  utilise des stockages distincts pour les opérations et les tickets afin de démontrer la perte d’une réponse
  après la validation d’un effet externe. Six tests déterministes couvrent la
  duplication naïve, la reprise protégée après redémarrage, les conflits de charge utile, les résultats en cache,
  les revendications actives et l’admission simultanée de doublons.
- **Mis à jour**: Le module 08 contient désormais un lien vers la leçon complémentaire, présente le
  modèle de requête sans état de la spécification `2026-07-28` finale, distingue l’observabilité OpenTelemetry
  de la fonctionnalité de journalisation MCP obsolète et limite son
  exemple générique de nouvelle tentative aux opérations en lecture seule.
- **Facultatif**: La leçon fait correspondre ses concepts portables à une implémentation communautaire
  identifiée par une étiquette, sans intégrer le service hébergé ni un appel réseau à
  l’exercice.

[reliability-sidecar]: ./08-BestPractices/reliability-sidecars/README.md

## 2 juillet 2026

### Nouvelle leçon : version candidate de la spécification MCP du 28 juillet 2026

Ajout d’une présentation de la prochaine version candidate `2026-07-28` de la spécification MCP (annoncée le 21 mai 2026 ; version finale prévue le 28 juillet 2026), résumée à partir de [l’annonce officielle sur le blog](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/). La référence du programme reste la **spécification MCP 2025-11-25** jusqu’à la sortie de la nouvelle version ; cette présentation constitue donc une orientation prospective plutôt qu’une réécriture des leçons existantes.

- **Nouveau**: [01-CoreConcepts/mcp-2026-07-28.md](./01-CoreConcepts/mcp-2026-07-28.md) — une leçon complète couvrant le cœur sans état du protocole (suppression de la négociation `initialize` et de `Mcp-Session-Id`), les nouveaux en-têtes de routage `Mcp-Method`/`Mcp-Name` , les métadonnées de mise en cache `ttlMs`/`cacheScope` , W3C Trace Context dans `_meta`, le cadre formel Extensions (MCP Apps et la nouvelle extension Tasks), six SEP de renforcement des autorisations, l’obsolescence de Roots/Sampling/Logging et le passage complet à JSON Schema 2020-12 pour les schémas d’outils.
- **Mis à jour** avec des encadrés prospectifs renvoyant à la nouvelle leçon :
  - [01-CoreConcepts/README.md](./01-CoreConcepts/README.md): note sur la version du protocole, sections Sampling/Roots/Logging/Tasks et « Prochaines étapes »
  - [02-Security/README.md](./02-Security/README.md): encadré sur le renforcement des autorisations
  - [03-GettingStarted/06-http-streaming/README.md](./03-GettingStarted/06-http-streaming/README.md): encadré sur le transport sans état
  - [03-GettingStarted/14-sampling/README.md](./03-GettingStarted/14-sampling/README.md): encadré sur l’obsolescence de Sampling
  - [05-AdvancedTopics/mcp-protocol-features/README.md](./05-AdvancedTopics/mcp-protocol-features/README.md): encadré sur l’obsolescence de Logging et l’extension Tasks
  - [05-AdvancedTopics/mcp-transport/README.md](./05-AdvancedTopics/mcp-transport/README.md): encadré sur le routage sans état/des sessions
  - [README.md](./README.md): note « Perspectives » dans la section consacrée à la spécification et nouvelle entrée `1.1` dans le tableau des modules du programme
  - [study_guide.md](./study_guide.md): point prospectif dans la présentation des concepts fondamentaux et note d’addendum datée
  - [03-GettingStarted/11-simple-auth/README.md](./03-GettingStarted/11-simple-auth/README.md): encadré sur la carte des transports `mcp-session-id` en prévision du modèle de requête sans état
  - [05-AdvancedTopics/README.md](./05-AdvancedTopics/README.md): encadré dans la présentation du module sur l’obsolescence de Root Contexts/et Sampling ainsi que sur l’extension Tasks
  - [05-AdvancedTopics/mcp-security/README.md](./05-AdvancedTopics/mcp-security/README.md): encadré sur le renforcement des autorisations

## 24 juin 2026

### Nouvelle leçon : utiliser MCP dans l’application Copilot

- [Section sur les outils](./12-tooling/README.md) Ajout d’une section sur les outils.
- [MCP dans l’application Copilot](./12-tooling/01-copilot-app/README.md)

## 16 juin 2026

### Alignement sur la spécification MCP et validation des exemples

Validation du programme par rapport à la **spécification MCP 2025-11-25** actuelle et aux derniers SDK officiels, puis correction des références restantes à des spécifications obsolètes et confirmation que les principaux exemples se compilent et s’exécutent toujours.

#### Corrections des versions de la spécification (2025-06-18 / 2025-03-26 → 2025-11-25)

Mise à jour du contenu anglais qui présentait encore une ancienne révision de la spécification comme la norme *actuelle/la plus récente* et redirection des liens vers les chemins canoniques `modelcontextprotocol.io` de la spécification :
- **05-AdvancedTopics/mcp-security/README.md**: Mise à jour de la bannière « Norme actuelle », de l’introduction, des titres des principes fondamentaux de sécurité et des exigences obligatoires, de la section Microsoft Entra ID, des liens de références et ressources et de l’avis de sécurité final (8 références) vers 2025-11-25
- **05-AdvancedTopics/mcp-transport/README.md**: Mise à jour du lien vers la spécification dans les ressources supplémentaires et de la bannière « Norme actuelle » vers 2025-11-25
- **05-AdvancedTopics/mcp-realtimesearch/README.md**: Remplacement du lien obsolète `2025-03-26` sur la sécurité et la confiance par la page actuelle des bonnes pratiques de sécurité 2025-11-25
- **03-GettingStarted/14-sampling/README.md**: Mise à jour du lien vers la documentation officielle de Sampling vers 2025-11-25
- **03-GettingStarted/05-stdio-server/README.md**: Mise à jour de la référence à la « spécification MCP actuelle » au présent et du lien vers la spécification dans les ressources supplémentaires vers 2025-11-25 (notes historiques sur l’obsolescence de SSE conservées pour préserver leur exactitude)

#### Validation des exemples avec les SDK actuels

- **TypeScript (03-GettingStarted/01-first-server/solution/typescript)**: `npm install` résolu `@modelcontextprotocol/sdk@1.29.0`; `tsc --noEmit` réussi sans erreur de type — les API `McpServer`/`StdioServerTransport` existantes restent valides
- **Python (03-GettingStarted/01-first-server/solution/python)**: Validé dans un environnement `.venv` isolé avec `mcp[cli]` (1.27.2); `py_compile` réussi et `FastMCP.list_tools()` a correctement renvoyé les outils `add` et `subtract` prévus
- Confirmation que toutes les plages de versions `@modelcontextprotocol/sdk` des exemples (`>=1.26.0` / `^1.26.0` / `^1.27.0`) se résolvent correctement vers la version actuelle `1.29.0` sans modification incompatible des API

#### Alignement des versions des dépendances (suppression des écarts de versions)

Mise à niveau des versions de SDK épinglées obsolètes pour que chaque exemple suive la version actuelle de MCP, conformément à la convention du dépôt :
- **03-GettingStarted/05-stdio-server/solution/typescript/package.json**: Mise à niveau de `@modelcontextprotocol/sdk` de `^1.8.0` → `>=1.26.0` et mise à jour de la description obsolète du paquet `"updated for MCP 2025-06-18"` vers `"aligned with MCP Specification 2025-11-25"`
- **10-StreamliningAIWorkflows.../lab3/code/weather_mcp/pyproject.toml** et **lab4/code/github_mcp_server/pyproject.toml**: Mise à niveau de la version exacte épinglée `mcp==1.23.0` → `mcp>=1.26.0`; régénération des deux fichiers `uv.lock` correspondants (`uv lock`) afin que les fichiers de verrouillage se résolvent vers la version actuelle `mcp 1.27.2` et restent synchronisés avec les manifestes

#### Analyse des lacunes du programme — couverture des fonctionnalités de la dernière spécification

Vérification que le programme couvre déjà toutes les primitives introduites/ou développées dans MCP 2025-11-25, de sorte qu’aucune lacune de contenu ne subsiste :
- **Sampling**: Leçon 03-GettingStarted/14-sampling ainsi que 05-AdvancedTopics/mcp-sampling
- **Elicitation (y compris le mode URL)**: Documenté dans 01-CoreConcepts et 05-AdvancedTopics/mcp-protocol-features
- **Roots**: Documenté dans 00-Introduction, 01-CoreConcepts et 05-AdvancedTopics/mcp-root-contexts
- **Tasks (opérations expérimentales de longue durée)**: Documenté dans 01-CoreConcepts et 05-AdvancedTopics/mcp-protocol-features
- **Annotations d’outils** (`readOnlyHint` / `destructiveHint`): documentées dans 01-CoreConcepts et 05-AdvancedTopics/mcp-protocol-features

### Renforcement de la sécurité et correction des vulnérabilités des dépendances

Réalisation d’un examen complet de la sécurité de tous les manifestes de dépendances et du code source des exemples, puis correction de tous les avis npm signalés et d’un problème au niveau du code. Après correction, `npm audit` indique **0 vulnérabilité** dans chaque répertoire audité.

#### Vulnérabilités des dépendances npm (transitives) — corrigées

Audit des 15 fichiers `package-lock.json` commités. Les vulnérabilités se limitaient aux dépendances transitives introduites par l’outil de développement MCP Inspector, le client OpenAI et le SDK MCP ; elles sont toutes résolues sans perturber les exemples :
- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/inspector** et **lab3/code/weather_mcp/inspector**: Mise à niveau de `@modelcontextprotocol/inspector` (`0.16.6` / `0.14.1` → `0.22.0`), ce qui a résolu les avis associés à `ajv`, `brace-expansion`, `diff`, `path-to-regexp` et `ws` . Ajout d’une entrée npm `overrides` imposant la version corrigée de `shell-quote@1.8.4` pour éliminer le dernier avis critique lié à `concurrently`; régénération des deux fichiers de verrouillage (désormais 0 vulnérabilité)
- **03-GettingStarted/samples/typescript**: `npm audit fix` mise à jour de la dépendance transitive `qs` (modérée) vers une version corrigée
- **03-GettingStarted/samples/javascript**: `npm audit fix` mise à jour de la dépendance transitive `hono` (modérée) vers une version corrigée
- **03-GettingStarted/03-llm-client/solution/typescript**: `npm audit fix` mise à jour de la dépendance transitive `form-data` (élevée) vers une version corrigée
- **03-GettingStarted/11-simple-auth/solution/typescript**: Génération du fichier manquant `package-lock.json` pour rendre le projet reproductible et auditable (0 vulnérabilité)

#### Correction de sécurité au niveau du code (OWASP A03 : injection)

- **10-StreamliningAIWorkflows.../lab4/code/github_mcp_server/src/server.py** : Suppression de `shell=True` de l’outil `open_in_vscode`. L’ancien `subprocess.run(["start", "", vscode_path, folder_path], shell=True)` permettait aux métacaractères du shell dans un chemin de dossier d’être interprétés par `cmd.exe` (vecteur d’injection de commandes). Il lance désormais directement le `Code.exe` résolu en lui passant le dossier comme argument — sans shell —, ce qui est fonctionnellement équivalent et sûr

#### Audit des dépendances Python

- Audit de tous les ensembles de dépendances Python avec `pip-audit`. `05-AdvancedTopics` et `03-GettingStarted/samples/python` n’ont signalé **aucune vulnérabilité connue** (leurs plages `mcp` / `httpx` / `pydantic` / `python-dotenv` correspondent aux versions corrigées actuelles)
- **09-CaseStudy/docs-mcp/solution/python/requirements.txt** : `pip-audit` a signalé la dépendance transitive **`werkzeug` 3.1.1** avec trois avis `safe_join` concernant une attaque par déni de service liée aux noms de périphériques Windows — `CVE-2025-66221`, `CVE-2026-21860` et `CVE-2026-27199` (tous corrigés dans la version 3.1.6). Ajout d’une contrainte de sécurité explicite `werkzeug>=3.1.6` pour garantir l’utilisation de la version corrigée ; vérification de la résolution correcte de la contrainte avec la pile `chainlit` / `mcp` / `semantic-kernel`

### Renommage des produits

Mise à jour de l’ensemble du contenu du programme pour tenir compte du changement de marque des produits Microsoft :

#### Azure AI Foundry → Microsoft Foundry
- **SUPPORT.md** : Mise à jour du lien vers la communauté Discord
- **AGENTS.md** : Mise à jour de la référence au serveur Discord
- **README.md** : Mise à jour des références à l’écosystème technologique
- **study_guide.md** : Mise à jour des références aux études de cas
- **05-AdvancedTopics/README.md** : Mise à jour du titre et de la description du module 5.13
- **05-AdvancedTopics/mcp-integration/README.md** : Mise à jour de l’en-tête et de la description de la section
- **05-AdvancedTopics/mcp-foundry-agent-integration/README.md** : Mise à jour complète du titre et du contenu du module
- **05-AdvancedTopics/mcp-security-entra/README.md** : Mise à jour du lien de référence croisée
- **07-LessonsfromEarlyAdoption/README.md** : Mise à jour des références aux études de cas
- **07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md** : Mise à jour de l’en-tête de la section 9, des badges et des fonctionnalités
- **08-BestPractices/README.md** : Mise à jour du lien vers la communauté Discord
- **09-CaseStudy/docs-mcp/solution/scenario3/README.md** : Mise à jour de la référence au canal Discord
- **09-CaseStudy/docs-mcp/solution/python/README.md** : Mise à jour de la référence au déploiement du modèle
- **11-MCPServerHandsOnLabs/00-Introduction/README.md** : Mise à jour du tableau des services d’IA
- **11-MCPServerHandsOnLabs/03-Setup/README.md** : Mise à jour des références aux ressources

#### AI Toolkit / AITK → Extension Microsoft Foundry Toolkit pour VS Code
- **README.md** : Mise à jour des références principales au programme
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md** : Mise à jour du titre du module, de la présentation et de tous les en-têtes de module
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md** : Mise à jour du titre, des objectifs d’apprentissage, des instructions de configuration et des ressources
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md** : Mise à jour du titre, des objectifs d’apprentissage, du tableau des hôtes MCP et des références croisées
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md** : Mise à jour du titre, des badges, des prérequis et des ressources
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md** : Mise à jour des références à Agent Builder et du lien de commentaires
- **10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md** : Mise à jour des prérequis et des références à l’extension

---

## 11 avril 2026

### Nouvelle leçon, corrections de documentation et mises à jour des dépendances

#### Ajout de nouveau contenu au programme

**Module 05 - Sujets avancés**
- **Leçon 5.17 : Raisonnement adversarial multi-agents avec MCP** (`05-AdvancedTopics/mcp-adversarial-agents/README.md`) : Nouveau guide complet sur le modèle de débat contradictoire pour les systèmes multi-agents
  - Diagramme d’architecture Mermaid : deux agents → serveur MCP partagé → transcription du débat → juge → verdict
  - Serveur d’outils MCP partagé (`web_search` + `run_python`) implémenté en Python et TypeScript
  - Instructions système opposées (POUR / CONTRE / Juge) avec exigences explicites concernant l’utilisation des outils
  - Orchestrateur de débat en Python, TypeScript et C#, qui gère les tours et achemine les arguments
  - Branchement de MCP `ClientSession` permettant à l’orchestrateur d’effectuer de vrais appels d’outils
  - Tableau des cas d’utilisation (détection des hallucinations, modélisation des menaces, revue de conception d’API, vérification des faits, sélection des technologies)
  - Considérations de sécurité : exécution en bac à sable, validation des appels d’outils, limitation du débit, journalisation d’audit
  - Exercice structuré avec trois scénarios pratiques (revue de code, décision d’architecture, modération de contenu)

#### Corrections de la documentation

**Module 03 - Pour commencer**
- **05-stdio-server/README.md** : Correction de l’exemple incomplet de serveur stdio TypeScript — ajout de l’instanciation de transport manquante (`new StdioServerTransport()`) et de l’appel `server.connect(transport)` pour correspondre aux exemples Python et .NET de la même section
- **14-sampling/README.md** : Correction d’une faute de frappe — remplacement de `"Sampling is an davanced features"` par `"Sampling is an advanced feature"`

#### Mises à jour du programme

**README.md principal**
- Ajout de l’entrée 5.17 (Raisonnement adversarial multi-agents avec MCP) au tableau du programme, avec un lien direct vers la nouvelle leçon

**05-AdvancedTopics/README.md**
- Ajout de la ligne de la leçon 5.17 au tableau des leçons

**study_guide.md**
- Ajout du sujet du raisonnement adversarial multi-agents à la carte heuristique et à la description textuelle des sujets avancés

#### Corrections du code et de la sécurité

**Module 05 - Agents adversariaux (`mcp-adversarial-agents`)**
- **Correctif de sécurité — injection de commandes** : Remplacement de l’interpolation shell `execSync` par `execFile` + `promisify` dans l’outil TypeScript `run_python`, éliminant ainsi la surface d’injection de commandes (le code contrôlé par le LLM est maintenant transmis comme élément argv littéral, sans intervention du shell)
- **Branchement de la boucle d’outils MCP** : Mise à jour de l’orchestrateur de débat Python pour utiliser le client `AsyncAnthropic` (à la place de `Anthropic` synchrone bloquant), transmettre directement un `ClientSession` actif à chaque tour d’agent, récupérer les définitions des outils via `session.list_tools()` à chaque tour et distribuer les blocs `tool_use` via `session.call_tool()` dans une boucle jusqu’à ce que le modèle produise une réponse textuelle finale

#### Mises à jour des dépendances

- Mise à niveau de `hono` vers la version 4.12.12 dans plusieurs packages (03-GettingStarted, 04-PracticalImplementation, 10-StreamliningAIWorkflows)
- Mise à niveau de `@hono/node-server` de la version 1.19.11 vers la version 1.19.13 dans les packages TypeScript
- Mise à niveau de `cryptography` de la version 46.0.5 vers la version 46.0.7 dans les packages Python (laboratoires 3 et 4 de 10-StreamliningAIWorkflows)
- Mise à niveau de `lodash` de la version 4.17.23 vers la version 4.18.1 dans l’inspecteur 10-StreamliningAIWorkflows

#### Traductions

- Synchronisation des traductions dans plus de 48 langues avec les dernières modifications des sources (mise à jour i18n)

---

## 5 février 2026

### Validation à l’échelle du dépôt et améliorations de la navigation

#### Ajout de nouveau contenu au programme

**Module 03 - Pour commencer**
- **12-mcp-hosts/README.md** : Nouveau guide complet pour configurer des hôtes MCP
  - Exemples de configuration pour Claude Desktop, VS Code, Cursor, Cline et Windsurf
  - Modèles de configuration JSON pour tous les principaux hôtes
  - Tableau comparatif des types de transport (stdio, SSE/HTTP, WebSocket)
  - Résolution des problèmes de connexion courants
  - Bonnes pratiques de sécurité pour la configuration des hôtes

- **13-mcp-inspector/README.md** : Nouveau guide de débogage pour MCP Inspector
  - Méthodes d’installation (npx, npm global, depuis les sources)
  - Connexion aux serveurs via stdio et HTTP/SSE
  - Flux de travail de test des outils, des ressources et des invites
  - Intégration de VS Code avec MCP Inspector
  - Scénarios de débogage courants et solutions

**Module 04 - Mise en pratique**
- **pagination/README.md** : Nouveau guide d’implémentation de la pagination
  - Modèles de pagination par curseur en Python, TypeScript et Java
  - Gestion de la pagination côté client
  - Stratégies de conception des curseurs (opaques ou structurés)
  - Recommandations d’optimisation des performances

**Module 05 - Sujets avancés**
- **mcp-protocol-features/README.md** : Nouvelle étude approfondie des fonctionnalités du protocole
  - Implémentation des notifications de progression
  - Modèles d’annulation des requêtes
  - Modèles de ressources avec motifs d’URI
  - Gestion du cycle de vie du serveur
  - Contrôle du niveau de journalisation
  - Modèles de gestion des erreurs avec codes JSON-RPC

#### Corrections de navigation (plus de 24 fichiers mis à jour)

**README des modules principaux**
Contient désormais des liens vers la première leçon ET le module suivant

**Sous-fichiers de 02-Security**
- Les 5 documents de sécurité supplémentaires comportent désormais une navigation « Suite » :

**Fichiers de 09-CaseStudy**
- Tous les fichiers d’étude de cas disposent désormais d’une navigation séquentielle :

**Laboratoires de 10-StreamliningAI**
Ajout d’une section « Suite » à la présentation du module 10 et au module 11

#### Corrections de code et de contenu

**Mises à jour du SDK et des dépendances**
Remplacement de la version vide d’openai par `^4.95.0`
Mise à jour du SDK de `^1.8.0` vers `>=1.26.0`
Mise à jour des versions épinglées de mcp vers `>=1.26.0`

**Corrections du code**
Remplacement du modèle non valide `gpt-4o-mini` par `gpt-4.1-mini`

**Corrections du contenu**
Correction du lien brisé `READMEmd` → `README.md`, correction de l’en-tête du programme `Module 1-3` → `Module 0-3`, correction d’un chemin sensible à la casse
Suppression du contenu dupliqué corrompu de l’étude de cas 5

**Améliorations des conseils pour les débutants**
Ajout d’une introduction adaptée, d’objectifs d’apprentissage et de prérequis pour les débutants

#### Mises à jour du programme

**README.md principal**
- Ajout des entrées 3.12 (Hôtes MCP), 3.13 (MCP Inspector), 4.1 (Pagination) et 5.16 (Fonctionnalités du protocole) au tableau du programme

**README des modules**
Ajout des leçons 12 et 13 à la liste des leçons
Ajout d’une section Guides pratiques avec un lien vers la pagination
Ajout des leçons 5.15 (Transport personnalisé) et 5.16 (Fonctionnalités du protocole)

**study_guide.md**
- Mise à jour de la carte heuristique avec tous les nouveaux sujets : configuration des hôtes MCP, MCP Inspector, stratégies de pagination, étude approfondie des fonctionnalités du protocole

## 28 janv. 2026

### Revue de conformité à la spécification MCP 2025-11-25

#### Amélioration des concepts fondamentaux (01-CoreConcepts/)
- **Nouvelle primitive client - Roots** : Ajout d’une documentation complète sur la primitive client Roots, qui permet aux serveurs de comprendre les limites du système de fichiers et les autorisations d’accès
- **Annotations des outils** : Ajout de documentation sur les annotations comportementales des outils (`readOnlyHint`, `destructiveHint`) afin d’améliorer les décisions d’exécution des outils
- **Appels d’outils dans l’échantillonnage** : Mise à jour de la documentation sur l’échantillonnage pour inclure les paramètres `tools` et `toolChoice`, permettant l’invocation d’outils pilotée par le modèle lors des requêtes d’échantillonnage
- **Élicitation en mode URL** : Ajout de documentation sur l’élicitation fondée sur une URL pour les interactions web externes initiées par le serveur
- **Tâches (expérimental)** : Ajout d’une nouvelle section documentant la fonctionnalité expérimentale Tâches pour les enveloppes d’exécution persistantes et la récupération différée des résultats
- **Prise en charge des icônes** : Précision que les outils, les ressources, les modèles de ressources et les invites peuvent désormais inclure des icônes comme métadonnées supplémentaires

#### Mises à jour de la documentation
- **README.md** : Ajout d’une référence à la version de la spécification MCP 2025-11-25 et d’une explication de la gestion des versions par date
- **study_guide.md** : Mise à jour de la carte du programme pour inclure les tâches et les annotations des outils dans la section Concepts fondamentaux ; mise à jour de l’horodatage du document

#### Vérification de la conformité aux spécifications
- **Version du protocole** : Vérification que toutes les références de la documentation correspondent à la spécification MCP actuelle 2025-11-25
- **Conformité de l’architecture** : Confirmation de l’exactitude de la documentation sur l’architecture à deux couches (couche de données + couche de transport)
- **Documentation des primitives** : Validation des primitives serveur (ressources, invites, outils) et des primitives client (échantillonnage, élicitation, journalisation, Roots)
- **Mécanismes de transport** : Vérification de l’exactitude de la documentation sur les transports STDIO et HTTP avec flux
- **Conseils de sécurité** : Confirmation de la conformité à la documentation actuelle des bonnes pratiques de sécurité MCP

#### Principales fonctionnalités de MCP 2025-11-25 documentées
- **Découverte OpenID Connect** : Découverte du serveur d’authentification via OIDC
- **Documents de métadonnées d’ID client OAuth** : Mécanisme d’enregistrement des clients recommandé
- **JSON Schema 2020-12** : Dialecte par défaut pour les définitions de schéma MCP
- **Système de niveaux des SDK** : Formalisation des exigences de prise en charge des fonctionnalités et de maintenance des SDK
- **Structure de gouvernance** : Formalisation des groupes de travail et des groupes d’intérêt dans la gouvernance MCP

### Mise à jour majeure de la documentation de sécurité (02-Security/)

#### Intégration de l’atelier MCP Security Summit (Sherpa)
- **Nouvelle ressource de formation pratique** : Ajout d’une intégration complète avec l’[atelier MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/) dans l’ensemble de la documentation sur la sécurité
- **Couverture de l’itinéraire de l’expédition** : Documentation de la progression complète de camp en camp, du camp de base au sommet
- **Alignement sur OWASP** : Toutes les recommandations de sécurité correspondent désormais aux risques du guide OWASP MCP Azure Security Guide

#### Intégration de l’OWASP MCP Top 10
- **Nouvelle section** : Ajout au README principal sur la sécurité d’un tableau des 10 principaux risques de sécurité OWASP MCP, avec des mesures d’atténuation Azure
- **Documentation fondée sur les risques** : Mise à jour de mcp-security-controls-2025.md avec des références aux risques OWASP MCP pour chaque domaine de sécurité
- **Architecture de référence** : Ajout d’un lien vers l’architecture de référence et les modèles de mise en œuvre du guide OWASP MCP Azure Security Guide

#### Fichiers de sécurité mis à jour
- **README.md** : Ajout d’une présentation de l’atelier Sherpa, d’un tableau de l’itinéraire de l’expédition, d’un résumé des 10 principaux risques OWASP MCP et d’une section sur la formation pratique
- **mcp-security-controls-2025.md** : Mise à jour de l’en-tête au mois de février 2026, ajout de références aux risques OWASP (MCP01-MCP08), correction d’une incohérence dans la version de la spécification
- **mcp-security-best-practices-2025.md** : Ajout d’une section sur les ressources Sherpa et OWASP, mise à jour de l’horodatage
- **mcp-best-practices.md** : Ajout d’une section sur la formation pratique avec des liens vers Sherpa et OWASP
- **azure-content-safety-implementation.md** : Ajout d’une référence à OWASP MCP06, alignement sur le camp 3 de Sherpa et ajout d’une section sur les ressources complémentaires

#### Nouveaux liens vers les ressources ajoutés
- [Atelier MCP Security Summit (Sherpa)](https://azure-samples.github.io/sherpa/)
- [Guide de sécurité OWASP MCP Azure](https://microsoft.github.io/mcp-azure-security-guide/)
- [OWASP MCP Top 10](https://owasp.org/www-project-mcp-top-10/)
- Pages individuelles sur les risques OWASP MCP (MCP01-MCP10)

### Alignement de l’ensemble du programme sur la spécification MCP 2025-11-25

#### Module 03 - Bien démarrer
- **Documentation des SDK** : Ajout du SDK Go à la liste officielle des SDK ; mise à jour de toutes les références aux SDK pour les aligner sur la spécification MCP 2025-11-25
- **Précisions sur le transport** : Mise à jour des descriptions des transports STDIO et HTTP Streaming avec des références explicites à la spécification

#### Module 04 - Mise en œuvre pratique
- **Mises à jour des SDK** : Ajout du SDK Go ; mise à jour de la liste des SDK avec une référence à la version de la spécification
- **Spécification d’autorisation** : Mise à jour du lien vers la spécification d’autorisation MCP pour pointer vers la version actuelle 2025-11-25

#### Module 05 - Sujets avancés
- **Nouvelles fonctionnalités** : Ajout d’une note sur les nouvelles fonctionnalités de la spécification MCP 2025-11-25 (Tasks, Tool Annotations, URL Mode Elicitation, Roots)
- **Ressources de sécurité** : Ajout de liens vers OWASP MCP Top 10 et l’atelier Sherpa dans les références complémentaires

#### Module 06 - Contributions de la communauté
- **Liste des SDK** : Ajout des SDK Swift et Rust ; mise à jour du lien vers la spécification vers la version 2025-11-25
- **Référence à la spécification** : Mise à jour du lien vers la spécification MCP pour pointer directement vers l’URL de la spécification

#### Module 07 - Leçons tirées des premières adoptions
- **Mise à jour des ressources** : Ajout du lien vers la spécification MCP 2025-11-25 et d’OWASP MCP Top 10 aux ressources complémentaires

#### Module 08 - Bonnes pratiques
- **Version de la spécification** : Mise à jour de la référence à la spécification MCP vers la version 2025-11-25
- **Ressources de sécurité** : Ajout d’OWASP MCP Top 10 et de l’atelier Sherpa aux références complémentaires

#### Module 10 - Rationalisation des flux de travail de l’IA
- **Mise à jour du badge** : Remplacement de la version du SDK MCP (1.9.3) par la version de la spécification (2025-11-25) dans le badge
- **Liens vers les ressources** : Mise à jour du lien vers la spécification MCP ; ajout d’OWASP MCP Top 10

#### Module 11 - Ateliers pratiques sur les serveurs MCP
- **Référence à la spécification** : Mise à jour du lien vers la spécification MCP pour pointer vers la version 2025-11-25
- **Ressources de sécurité** : Ajout d’OWASP MCP Top 10 aux ressources officielles

## 18 décembre 2025

### Mise à jour de la documentation sur la sécurité - Spécification MCP 2025-11-25

#### Bonnes pratiques de sécurité MCP (02-Security/mcp-best-practices.md) - Mise à jour de la version de la spécification
- **Mise à jour de la version du protocole** : Mise à jour pour faire référence à la dernière spécification MCP 2025-11-25 (publiée le 25 novembre 2025)
  - Mise à jour de toutes les références à la version de la spécification, de 2025-06-18 à 2025-11-25
  - Mise à jour des dates du document, du 18 août 2025 au 18 décembre 2025
  - Vérification que toutes les URL de spécification pointent vers la documentation actuelle
- **Validation du contenu** : Validation complète des bonnes pratiques de sécurité par rapport aux dernières normes
  - **Solutions de sécurité Microsoft** : Vérification de la terminologie et des liens à jour pour Prompt Shields (anciennement « détection des risques de jailbreak »), Azure Content Safety, Microsoft Entra ID et Azure Key Vault
  - **Sécurité OAuth 2.1** : Confirmation de l’alignement sur les dernières bonnes pratiques de sécurité OAuth
  - **Normes OWASP** : Validation de l’actualité des références à OWASP Top 10 for LLMs
  - **Services Azure** : Vérification de tous les liens vers la documentation Microsoft Azure et de toutes les bonnes pratiques
- **Alignement sur les normes** : Confirmation que toutes les normes de sécurité référencées sont à jour
  - Cadre de gestion des risques liés à l’IA du NIST
  - ISO 27001:2022
  - Bonnes pratiques de sécurité OAuth 2.1
  - Cadres de sécurité et de conformité Azure
- **Ressources de mise en œuvre** : Validation de tous les liens et ressources des guides de mise en œuvre
  - Modèles d’authentification d’Azure API Management
  - Guides d’intégration de Microsoft Entra ID
  - Gestion des secrets d’Azure Key Vault
  - Pipelines DevSecOps et solutions de surveillance

### Assurance qualité de la documentation
- **Conformité à la spécification** : Vérification de l’alignement de toutes les exigences de sécurité MCP obligatoires (MUST/MUST NOT) sur la dernière spécification
- **Actualité des ressources** : Vérification de tous les liens externes vers la documentation Microsoft, les normes de sécurité et les guides de mise en œuvre
- **Couverture des bonnes pratiques** : Confirmation de la couverture complète de l’authentification, de l’autorisation, des menaces propres à l’IA, de la sécurité de la chaîne d’approvisionnement et des modèles d’entreprise

## 6 octobre 2025

### Développement de la section Bien démarrer – Utilisation avancée des serveurs et authentification simple

#### Utilisation avancée des serveurs (03-GettingStarted/10-advanced)
- **Nouveau chapitre ajouté** : Présentation d’un guide complet sur l’utilisation avancée des serveurs MCP, couvrant les architectures de serveurs classiques et de bas niveau.
  - **Serveurs classiques et de bas niveau** : Comparaison détaillée et exemples de code en Python et TypeScript pour les deux approches.
  - **Conception fondée sur des gestionnaires** : Explication de la gestion des outils/ressources/prompts fondée sur des gestionnaires pour des implémentations de serveurs évolutives et flexibles.
  - **Modèles pratiques** : Scénarios réels où les modèles de serveurs de bas niveau sont utiles pour les fonctionnalités et les architectures avancées.

#### Authentification simple (03-GettingStarted/11-simple-auth)
- **Nouveau chapitre ajouté** : Guide étape par étape pour mettre en œuvre une authentification simple dans les serveurs MCP.
  - **Concepts d’authentification** : Explication claire de la différence entre authentification et autorisation, ainsi que de la gestion des identifiants.
  - **Mise en œuvre de l’authentification de base** : Modèles d’authentification fondés sur des intergiciels en Python (Starlette) et TypeScript (Express), accompagnés d’exemples de code.
  - **Évolution vers une sécurité avancée** : Conseils pour commencer par une authentification simple et passer à OAuth 2.1 et au RBAC, avec des références aux modules de sécurité avancée.

Ces ajouts fournissent des conseils pratiques et concrets pour créer des implémentations de serveurs MCP plus robustes, sécurisées et flexibles, en faisant le lien entre les concepts fondamentaux et les modèles avancés destinés à la production.

## 29 septembre 2025

### Ateliers d’intégration de bases de données pour serveurs MCP - Parcours d’apprentissage pratique complet

#### 11-MCPServerHandsOnLabs - Nouveau programme complet d’intégration de bases de données
- **Parcours d’apprentissage complet de 13 ateliers** : Ajout d’un programme pratique complet pour créer des serveurs MCP prêts pour la production avec une intégration de bases de données PostgreSQL
  - **Mise en œuvre en conditions réelles** : Cas d’usage d’analyse de Zava Retail illustrant des modèles de niveau entreprise
  - **Progression pédagogique structurée** :
    - **Ateliers 00-03 : Fondements** - Introduction, architecture centrale, sécurité et multi-location, configuration de l’environnement
    - **Ateliers 04-06 : Création du serveur MCP** - Conception et schéma de la base de données, mise en œuvre du serveur MCP, développement d’outils  
    - **Ateliers 07-09 : Fonctionnalités avancées** - Intégration de la recherche sémantique, tests et débogage, intégration à VS Code
    - **Ateliers 10-12 : Production et bonnes pratiques** - Stratégies de déploiement, surveillance et observabilité, bonnes pratiques et optimisation
  - **Technologies d’entreprise** : Framework FastMCP, PostgreSQL avec pgvector, embeddings Azure OpenAI, Azure Container Apps, Application Insights
  - **Fonctionnalités avancées** : Sécurité au niveau des lignes (RLS), recherche sémantique, accès aux données multi-locataire, embeddings vectoriels, surveillance en temps réel

#### Normalisation de la terminologie - Remplacement de Module par Atelier
- **Mise à jour complète de la documentation** : Mise à jour systématique de tous les fichiers README dans 11-MCPServerHandsOnLabs pour employer le terme « Atelier » plutôt que « Module »
  - **En-têtes de section** : Remplacement de « Contenu de ce module » par « Contenu de cet atelier » dans les 13 ateliers
  - **Description du contenu** : Remplacement de « Ce module fournit… » par « Cet atelier fournit… » dans l’ensemble de la documentation
  - **Objectifs d’apprentissage** : Remplacement de « À la fin de ce module… » par « À la fin de cet atelier… » 
  - **Liens de navigation** : Remplacement de toutes les références « Module XX : » par « Atelier XX : » dans les renvois et la navigation
  - **Suivi de la progression** : Remplacement de « Après avoir terminé ce module… » par « Après avoir terminé cet atelier… »
  - **Références techniques conservées** : Maintien des références aux modules Python dans les fichiers de configuration (par ex., `"module": "mcp_server.main"`)

#### Amélioration du guide d’étude (study_guide.md)
- **Carte visuelle du programme** : Ajout d’une nouvelle section « 11. Ateliers d’intégration de bases de données » avec une visualisation complète de la structure des ateliers
- **Structure du dépôt** : Passage de dix à onze sections principales, avec une description détaillée de 11-MCPServerHandsOnLabs
- **Conseils sur le parcours d’apprentissage** : Amélioration des instructions de navigation pour couvrir les sections 00-11
- **Technologies abordées** : Ajout de détails sur l’intégration de FastMCP, PostgreSQL et des services Azure
- **Résultats d’apprentissage** : Accent mis sur le développement de serveurs prêts pour la production, les modèles d’intégration de bases de données et la sécurité d’entreprise

#### Amélioration de la structure du README principal
- **Terminologie fondée sur les ateliers** : Mise à jour du README.md principal dans 11-MCPServerHandsOnLabs pour employer systématiquement la structure « Atelier »
- **Organisation du parcours d’apprentissage** : Progression claire des concepts fondamentaux à la mise en œuvre avancée, puis au déploiement en production
- **Approche axée sur des cas réels** : Accent mis sur l’apprentissage pratique et concret, avec des modèles et des technologies de niveau entreprise

### Améliorations de la qualité et de la cohérence de la documentation
- **Accent sur l’apprentissage pratique** : Renforcement de l’approche pratique fondée sur des ateliers dans l’ensemble de la documentation
- **Priorité aux modèles d’entreprise** : Mise en évidence des mises en œuvre prêtes pour la production et des enjeux de sécurité d’entreprise
- **Intégration des technologies** : Couverture complète des services Azure modernes et des modèles d’intégration de l’IA
- **Progression de l’apprentissage** : Parcours clair et structuré, des concepts de base au déploiement en production

## 26 septembre 2025

### Amélioration des études de cas - Intégration au registre MCP de GitHub

#### Études de cas (09-CaseStudy/) - Priorité au développement de l’écosystème
- **README.md** : Extension majeure avec une étude de cas complète sur le registre MCP de GitHub
  - **Étude de cas sur le registre MCP de GitHub** : Nouvelle étude de cas complète portant sur le lancement du registre MCP de GitHub en septembre 2025
    - **Analyse du problème** : Examen détaillé des difficultés liées à la découverte et au déploiement fragmentés des serveurs MCP
    - **Architecture de la solution** : Approche de registre centralisé de GitHub, avec installation de VS Code en un clic
    - **Impact commercial** : Améliorations mesurables de l’intégration et de la productivité des développeurs
    - **Valeur stratégique** : Accent mis sur le déploiement modulaire d’agents et l’interopérabilité entre outils
    - **Développement de l’écosystème** : Positionnement comme plateforme fondamentale pour l’intégration agentique
  - **Structure améliorée des études de cas** : Mise à jour des sept études de cas avec une mise en forme cohérente et des descriptions complètes
    - Agents de voyage Azure AI : Accent mis sur l’orchestration multi-agent
    - Intégration à Azure DevOps : Priorité à l’automatisation des flux de travail
    - Récupération de documentation en temps réel : Mise en œuvre d’un client console Python
    - Générateur interactif de plans d’étude : Application Web conversationnelle Chainlit
    - Documentation dans l’éditeur : Intégration de VS Code et GitHub Copilot
    - Azure API Management : Modèles d’intégration d’API d’entreprise
    - Registre MCP de GitHub : Développement de l’écosystème et plateforme communautaire
  - **Conclusion complète** : Réécriture de la conclusion pour mettre en évidence sept études de cas couvrant plusieurs dimensions de la mise en œuvre de MCP
    - Intégration d’entreprise, orchestration multi-agent, productivité des développeurs
    - Catégories : développement de l’écosystème et applications éducatives
    - Analyses approfondies des modèles architecturaux, des stratégies de mise en œuvre et des bonnes pratiques
    - Accent mis sur MCP en tant que protocole mature, prêt pour la production

#### Mises à jour du guide d’étude (study_guide.md)
- **Carte visuelle du programme** : Mise à jour de la carte mentale pour inclure le registre MCP de GitHub dans la section Études de cas
- **Description des études de cas** : Remplacement des descriptions génériques par une présentation détaillée de sept études de cas complètes
- **Structure du dépôt** : Mise à jour de la section 10 pour refléter la couverture complète des études de cas, avec des détails précis sur leur mise en œuvre
- **Intégration au journal des modifications** : Ajout d’une entrée datée du 26 septembre 2025 documentant l’ajout du registre MCP de GitHub et les améliorations apportées aux études de cas
- **Mise à jour des dates** : Mise à jour de l’horodatage de pied de page pour indiquer la dernière révision (26 septembre 2025)

### Améliorations de la qualité de la documentation
- **Amélioration de la cohérence** : Harmonisation de la mise en forme et de la structure des sept études de cas
- **Couverture complète** : Les études de cas couvrent désormais des scénarios d’entreprise, de productivité des développeurs et de développement de l’écosystème
- **Positionnement stratégique** : Accent renforcé sur MCP en tant que plateforme fondamentale pour le déploiement de systèmes agentiques
- **Intégration des ressources** : Mise à jour des ressources complémentaires pour inclure un lien vers le registre MCP de GitHub

## 15 septembre 2025

### Extension des sujets avancés - Transports personnalisés et ingénierie du contexte

#### Transports MCP personnalisés (05-AdvancedTopics/mcp-transport/) - Nouveau guide d’implémentation avancée
- **README.md**: Guide complet d’implémentation de mécanismes de transport MCP personnalisés
  - **Transport Azure Event Grid**: Implémentation complète d’un transport événementiel sans serveur
    - C#, exemples TypeScript et Python avec intégration Azure Functions
    - Modèles d’architecture événementielle pour des solutions MCP évolutives
    - Récepteurs de webhooks et gestion des messages en mode push
  - **Transport Azure Event Hubs**: Implémentation d’un transport de diffusion en continu à haut débit
    - Capacités de diffusion en temps réel pour les scénarios à faible latence
    - Stratégies de partitionnement et gestion des points de contrôle
    - Regroupement des messages et optimisation des performances
  - **Modèles d’intégration d’entreprise**: Exemples d’architecture prêts pour la production
    - Traitement MCP distribué sur plusieurs Azure Functions
    - Architectures de transport hybrides combinant plusieurs types de transport
    - Stratégies de durabilité, de fiabilité et de gestion des erreurs des messages
  - **Sécurité et surveillance**: Intégration d’Azure Key Vault et modèles d’observabilité
    - Authentification par identité managée et accès selon le principe du moindre privilège
    - Télémétrie Application Insights et surveillance des performances
    - Disjoncteurs et modèles de tolérance aux pannes
  - **Cadres de test**: Stratégies de test complètes pour les transports personnalisés
    - Tests unitaires avec doublures de test et frameworks de simulation
    - Tests d’intégration avec Azure Test Containers
    - Considérations relatives aux tests de performance et de charge

#### Ingénierie du contexte (05-AdvancedTopics/mcp-contextengineering/) - Discipline émergente
- **README.md**: Exploration approfondie de l’ingénierie du contexte en tant que domaine émergent
  - **Principes fondamentaux**: Partage complet du contexte, prise en compte des décisions d’action et gestion de la fenêtre de contexte
  - **Alignement sur le protocole MCP**: Comment la conception de MCP répond aux défis de l’ingénierie du contexte
    - Limites de la fenêtre de contexte et stratégies de chargement progressif
    - Détermination de la pertinence et récupération dynamique du contexte
    - Gestion du contexte multimodal et considérations de sécurité
  - **Approches d’implémentation**: Architectures à un seul fil d’exécution ou multi-agents
    - Techniques de segmentation et de hiérarchisation du contexte
    - Stratégies de chargement progressif et de compression du contexte
    - Approches de contexte à plusieurs niveaux et optimisation de la récupération
  - **Cadre de mesure**: Mesures émergentes pour évaluer l’efficacité du contexte
    - Considérations relatives à l’efficacité des entrées, aux performances, à la qualité et à l’expérience utilisateur
    - Approches expérimentales d’optimisation du contexte
    - Méthodes d’analyse des échecs et d’amélioration

#### Mises à jour de la navigation du programme (README.md)
- **Structure des modules enrichie**: Tableau du programme mis à jour pour inclure les nouveaux sujets avancés
  - Ajout de l’ingénierie du contexte (5.14) et des transports personnalisés (5.15) entrées
  - Formatage et liens de navigation uniformes dans tous les modules
  - Descriptions mises à jour pour refléter la portée actuelle du contenu

### Améliorations de la structure des répertoires
- **Normalisation des noms**: Renommage de « mcp transport » en « mcp-transport » pour assurer la cohérence avec les autres dossiers de sujets avancés
- **Organisation du contenu**: Tous les dossiers 05-AdvancedTopics suivent désormais une convention de nommage uniforme (mcp-[topic])

### Améliorations de la qualité de la documentation
- **Alignement sur les spécifications MCP**: Tout le nouveau contenu fait référence aux spécifications MCP actuelles, version 2025-06-18
- **Exemples multilingues**: Exemples de code complets en C#, TypeScript et Python
- **Orientation entreprise**: Modèles prêts pour la production et intégration au cloud Azure dans l’ensemble du contenu
- **Documentation visuelle**: Diagrammes Mermaid pour visualiser l’architecture et les flux

## 18 août 2025

### Mise à jour complète de la documentation - Normes MCP 2025-06-18

#### Bonnes pratiques de sécurité MCP (02-Security/) - Modernisation complète
- **MCP-SECURITY-BEST-PRACTICES-2025.md**: Réécriture complète alignée sur les spécifications MCP 2025-06-18
  - **Exigences obligatoires**: Ajout explicite des exigences MUST/et MUST NOT des spécifications officielles, avec des repères visuels clairs
  - **12 pratiques fondamentales de sécurité**: Réorganisation de la liste de 15 éléments en domaines de sécurité complets
    - Sécurité des jetons et authentification avec intégration à un fournisseur d’identité externe
    - Gestion des sessions et sécurité des transports avec exigences cryptographiques
    - Protection contre les menaces propres à l’IA avec intégration de Microsoft Prompt Shields
    - Contrôle d’accès et autorisations selon le principe du moindre privilège
    - Sécurité et surveillance du contenu avec intégration d’Azure Content Safety
    - Sécurité de la chaîne d’approvisionnement avec vérification complète des composants
    - Sécurité OAuth et prévention du problème du député confus avec implémentation de PKCE
    - Réponse aux incidents et récupération avec capacités automatisées
    - Conformité et gouvernance alignées sur la réglementation
    - Contrôles de sécurité avancés avec architecture Zero Trust
    - Intégration de l’écosystème de sécurité Microsoft avec des solutions complètes
    - Évolution continue de la sécurité grâce à des pratiques adaptatives
  - **Solutions de sécurité Microsoft**: Conseils d’intégration enrichis pour Prompt Shields, Azure Content Safety, Entra ID et GitHub Advanced Security
  - **Ressources d’implémentation**: Liens vers des ressources complètes classés par documentation MCP officielle, solutions de sécurité Microsoft, normes de sécurité et guides d’implémentation

#### Contrôles de sécurité avancés (02-Security/) - Implémentation d’entreprise
- **MCP-SECURITY-CONTROLS-2025.md**: Refonte complète avec un cadre de sécurité de niveau entreprise
  - **9 domaines de sécurité complets**: Passage de contrôles élémentaires à un cadre détaillé de niveau entreprise
    - Authentification et autorisation avancées avec intégration de Microsoft Entra ID
    - Sécurité des jetons et contrôles anti-transfert avec validation complète
    - Contrôles de sécurité des sessions avec prévention du détournement
    - Contrôles de sécurité propres à l’IA avec prévention des injections de prompt et de l’empoisonnement des outils
    - Prévention des attaques par député confus avec sécurité des proxys OAuth
    - Sécurité de l’exécution des outils avec bac à sable et isolation
    - Contrôles de sécurité de la chaîne d’approvisionnement avec vérification des dépendances
    - Contrôles de surveillance et de détection avec intégration SIEM
    - Réponse aux incidents et récupération avec capacités automatisées
  - **Exemples d’implémentation**: Ajout de blocs de configuration YAML détaillés et d’exemples de code
  - **Intégration des solutions Microsoft**: Présentation complète des services de sécurité Azure, de GitHub Advanced Security et de la gestion des identités d’entreprise

#### Sécurité des sujets avancés (05-AdvancedTopics/mcp-security/) - Implémentation prête pour la production
- **README.md**: Réécriture complète pour une implémentation de la sécurité en entreprise
  - **Alignement sur les spécifications actuelles**: Mise à jour vers les spécifications MCP 2025-06-18 avec exigences de sécurité obligatoires
  - **Authentification renforcée**: Intégration de Microsoft Entra ID avec des exemples complets en .NET et Java Spring Security
  - **Intégration de la sécurité de l’IA**: Implémentation de Microsoft Prompt Shields et d’Azure Content Safety avec des exemples Python détaillés
  - **Atténuation avancée des menaces**: Exemples complets d’implémentation pour
    - Prévention des attaques par député confus avec PKCE et validation du consentement de l’utilisateur
    - Prévention du transfert des jetons avec validation de l’audience et gestion sécurisée des jetons
    - Prévention du détournement de session avec liaison cryptographique et analyse comportementale
  - **Intégration de la sécurité d’entreprise**: Surveillance Azure Application Insights, pipelines de détection des menaces et sécurité de la chaîne d’approvisionnement
  - **Liste de vérification de l’implémentation**: Distinction claire entre contrôles de sécurité obligatoires et recommandés, avec les avantages de l’écosystème de sécurité Microsoft

### Qualité de la documentation et alignement sur les normes
- **Références aux spécifications**: Toutes les références ont été mises à jour vers les spécifications MCP actuelles, version 2025-06-18
- **Écosystème de sécurité Microsoft**: Conseils d’intégration enrichis dans toute la documentation de sécurité
- **Implémentation pratique**: Ajout d’exemples de code détaillés en .NET, Java et Python avec des modèles d’entreprise
- **Organisation des ressources**: Classement complet de la documentation officielle, des normes de sécurité et des guides d’implémentation
- **Repères visuels**: Distinction claire entre exigences obligatoires et pratiques recommandées


#### Concepts fondamentaux (01-CoreConcepts/) - Modernisation complète
- **Mise à jour de la version du protocole**: Mise à jour des références aux spécifications MCP actuelles, version 2025-06-18, avec gestion des versions par date (format AAAA-MM-JJ)
- **Perfectionnement de l’architecture**: Descriptions des hôtes, clients et serveurs enrichies pour refléter les modèles d’architecture MCP actuels
  - Les hôtes sont désormais clairement définis comme des applications d’IA qui coordonnent plusieurs connexions clientes MCP
  - Les clients sont décrits comme des connecteurs de protocole maintenant une relation individuelle avec les serveurs
  - Les serveurs sont enrichis par des scénarios de déploiement locaux et distants
- **Restructuration des primitives**: Refonte complète des primitives des serveurs et des clients
  - Primitives du serveur : ressources (sources de données), invites (modèles), outils (fonctions exécutables) avec des explications détaillées et des exemples
  - Primitives du client : échantillonnage (complétions LLM), élicitation (saisie utilisateur), journalisation (débogage/surveillance)
  - Mise à jour avec les méthodes actuelles de découverte (`*/list`), de récupération (`*/get`)et d’exécution (`*/call`) des modèles
- **Architecture du protocole**: Présentation d’un modèle d’architecture à deux couches
  - Couche de données : fondation JSON-RPC 2.0 avec gestion du cycle de vie et primitives
  - Couche de transport : STDIO (local) et HTTP Streamable avec SSE (distant) mécanismes de transport
- **Cadre de sécurité**: Principes de sécurité complets, notamment le consentement explicite de l’utilisateur, la protection de la confidentialité des données, la sécurité de l’exécution des outils et la sécurité de la couche de transport
- **Modèles de communication**: Mise à jour des messages de protocole pour illustrer les flux d’initialisation, de découverte, d’exécution et de notification
- **Exemples de code**: Exemples multilingues actualisés (.NET, Java, Python, JavaScript) pour refléter les modèles actuels des SDK MCP

#### Sécurité (02-Security/) - Refonte complète de la sécurité  
- **Alignement sur les normes**: Alignement complet sur les exigences de sécurité des spécifications MCP 2025-06-18
- **Évolution de l’authentification**: Évolution documentée, des serveurs OAuth personnalisés à la délégation à un fournisseur d’identité externe (Microsoft Entra ID)
- **Analyse des menaces propres à l’IA**: Couverture enrichie des vecteurs d’attaque modernes contre l’IA
  - Scénarios détaillés d’attaques par injection de prompt, avec des exemples concrets
  - Mécanismes d’empoisonnement des outils et modèles d’attaque de type « rug pull »
  - Empoisonnement de la fenêtre de contexte et attaques visant à désorienter le modèle
- **Solutions de sécurité de l’IA Microsoft**: Présentation complète de l’écosystème de sécurité Microsoft
  - AI Prompt Shields : techniques avancées de détection, de mise en évidence et de délimitation
  - Modèles d’intégration d’Azure Content Safety
  - GitHub Advanced Security pour la protection de la chaîne d’approvisionnement
- **Atténuation avancée des menaces**: Contrôles de sécurité détaillés pour
  - le détournement de session, avec scénarios d’attaque propres à MCP et exigences cryptographiques concernant les ID de session
  - les problèmes de député confus dans les scénarios de proxy MCP, avec exigences explicites en matière de consentement
  - les vulnérabilités de transfert de jetons, avec contrôles de validation obligatoires
- **Sécurité de la chaîne d’approvisionnement**: Couverture élargie de la chaîne d’approvisionnement de l’IA, notamment des modèles de fondation, des services d’embeddings, des fournisseurs de contexte et des API tierces
- **Sécurité fondamentale**: Intégration enrichie aux modèles de sécurité d’entreprise, notamment l’architecture Zero Trust et l’écosystème de sécurité Microsoft
- **Organisation des ressources**: Liens complets vers des ressources classées par type (Documentation officielle, normes, recherche, solutions Microsoft, guides d’implémentation)

### Améliorations de la qualité de la documentation
- **Objectifs d’apprentissage structurés**: Objectifs d’apprentissage enrichis, avec des résultats précis et concrets 
- **Références croisées**: Ajout de liens entre les sujets connexes portant sur la sécurité et les concepts fondamentaux
- **Informations à jour**: Mise à jour de toutes les dates et références aux spécifications pour les aligner sur les normes actuelles
- **Conseils d’implémentation**: Ajout de directives d’implémentation précises et concrètes dans les deux sections

## 16 juillet 2025

### Améliorations du README et de la navigation
- Refonte complète de la navigation du programme dans README.md
- Remplacement des balises `<details>` par un format de tableau plus accessible
- Création d’options de mise en page alternatives dans le nouveau dossier «alternative_layouts»
- Ajout d’exemples de navigation sous forme de cartes, d’onglets et d’accordéons
- Mise à jour de la section sur la structure du dépôt pour inclure tous les fichiers les plus récents
- Amélioration de la section « Comment utiliser ce programme » avec des recommandations claires
- Mise à jour des liens vers les spécifications MCP pour pointer vers les URL correctes
- Ajout de la section Ingénierie du contexte (5.14) à la structure du programme

### Mises à jour du guide d’étude
- Révision complète du guide d’étude pour l’aligner sur la structure actuelle du dépôt
- Ajout de nouvelles sections sur les clients et outils MCP et sur les serveurs MCP populaires
- Mise à jour de la carte visuelle du programme pour représenter fidèlement tous les sujets
- Descriptions des sujets avancés enrichies pour couvrir tous les domaines spécialisés
- Mise à jour de la section Études de cas pour refléter les exemples réels
- Ajout de ce journal des modifications complet

### Contributions de la communauté (06-CommunityContributions/)
- Ajout d’informations détaillées sur les serveurs MCP de génération d’images
- Ajout d’une section complète sur l’utilisation de Claude dans VSCode
- Ajout d’instructions de configuration et d’utilisation du client de terminal Cline
- Mise à jour de la section sur les clients MCP pour inclure toutes les options populaires
- Exemples de contribution enrichis avec des échantillons de code plus précis

### Sujets avancés (05-AdvancedTopics/)
- Organisation de tous les dossiers de sujets spécialisés avec une convention de nommage uniforme
- Ajout de ressources et d’exemples sur l’ingénierie du contexte
- Ajout de la documentation sur l’intégration des agents Foundry
- Documentation sur l’intégration de sécurité d’Entra ID enrichie

## 11 juin 2025

### Création initiale
- Publication de la première version du programme MCP pour débutants
- Création de la structure de base des 10 sections principales
- Mise en place de la carte visuelle du programme pour la navigation
- Ajout des premiers projets d’exemple dans plusieurs langages de programmation

### Pour commencer (03-GettingStarted/)
- Création des premiers exemples d’implémentation de serveur
- Ajout de conseils pour le développement de clients
- Ajout d’instructions d’intégration de clients LLM
- Ajout de la documentation sur l’intégration de VS Code
- Implémentation des événements envoyés par le serveur (SSE) exemples de serveurs

### Concepts fondamentaux (01-CoreConcepts/)
- Ajout d’explications détaillées sur l’architecture client-serveur
- Création de la documentation sur les principaux composants du protocole
- Documentation des modèles de messagerie dans MCP

## 23 mai 2025

### Structure du dépôt
- Initialisation du dépôt avec une structure de dossiers de base
- Création de fichiers README pour chaque section principale
- Mise en place de l’infrastructure de traduction
- Ajout de ressources graphiques et de diagrammes

### Documentation
- Création du premier README.md présentant le programme
- Ajout de CODE_OF_CONDUCT.md et de SECURITY.md
- Mise en place de SUPPORT.md avec des conseils pour obtenir de l’aide
- Création d’une structure préliminaire pour le guide d’étude

## 15 avril 2025

### Planification et cadre
- Planification initiale du programme MCP pour débutants
- Définition des objectifs d’apprentissage et du public cible
- Ébauche de la structure du programme en 10 sections
- Élaboration du cadre conceptuel des exemples et des études de cas
- Création des premiers exemples prototypes pour les concepts clés

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->