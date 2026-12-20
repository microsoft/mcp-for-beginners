# Protocole de contexte de modèle (MCP) pour débutants

![MCP pour débutants](../../translated_images/fr/mcp-beginners.2ce2b317996369ff.webp) 

[![Contributeurs GitHub](https://img.shields.io/github/contributors/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/graphs/contributors)
[![Problèmes GitHub](https://img.shields.io/github/issues/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/issues)
[![Demandes de fusion GitHub](https://img.shields.io/github/issues-pr/microsoft/mcp-for-beginners.svg)](https://GitHub.com/microsoft/mcp-for-beginners/pulls)
[![Les demandes de fusion sont les bienvenues](https://img.shields.io/badge/PRs-welcome-brightgreen.svg?style=flat-square)](http://makeapullrequest.com)
[![Classement MCP](https://mcptoplist.com/badge/mcp.so%2Fmcp-for-beginners%2Fmicrosoft.svg)](https://mcptoplist.com/server/mcp.so%2Fmcp-for-beginners%2Fmicrosoft)

[![Observateurs GitHub](https://img.shields.io/github/watchers/microsoft/mcp-for-beginners.svg?style=social&label=Watch)](https://github.com/microsoft/mcp-for-beginners)
[![Forks GitHub](https://img.shields.io/github/forks/microsoft/mcp-for-beginners.svg?style=social&label=Fork)](https://GitHub.com/microsoft/mcp-for-beginners/fork)
[![Étoiles GitHub](https://img.shields.io/github/stars/microsoft/mcp-for-beginners?style=social&label=Star)](https://github.com/microsoft/mcp-for-beginners)


[![Discord Microsoft Foundry](https://dcbadge.limes.pink/api/server/nTYy5BXMWG)](https://discord.gg/nTYy5BXMWG)

Ce cursus open source présente les principes fondamentaux du protocole de contexte de modèle (MCP) à travers des exemples concrets et multilingues en .NET (C#), Java, TypeScript, JavaScript, Rust et Python. Il est conçu pour les développeurs et met l’accent sur des techniques pratiques permettant de créer des flux de travail d’IA modulaires, évolutifs et sécurisés, de votre premier serveur basé sur les requêtes jusqu’à la découverte, l’autorisation, les tests, le déploiement, le routage et la mise à l’échelle.

## Ce que vous apprendrez

- Expliquer les hôtes, les clients et les serveurs MCP, ainsi que leurs fonctionnalités.
- Expliquer le fonctionnement du modèle MCP sans état et basé sur les requêtes : aucune session n’est à configurer, les serveurs se décrivent à l’aide de `server/discover`, et chaque requête transporte ses propres métadonnées.
- Créer et tester un serveur MCP, puis connecter un client.
- Appliquer les pratiques de sécurité aux applications MCP.
- Utiliser MCP dans des projets pratiques et explorer des modèles avancés.

## Démarrage rapide

Vous devez connaître les bases de la programmation, [Git](https://git-scm.com/downloads), [Visual Studio Code](https://code.visualstudio.com/), et [Node.js 26.14.0 LTS](https://nodejs.org/dist/v26.14.0/), qui inclut npm.

1. Clonez le dépôt et ouvrez-le dans VS Code :

   ```bash
   git clone https://github.com/microsoft/mcp-for-beginners.git
   cd mcp-for-beginners
   code .
   ```

   Pour télécharger sans les traductions, suivez les instructions de sparse-checkout dans [Prise en charge multilingue](#multi-language-support).
2. Installez et compilez l’exemple [de premier serveur TypeScript](./03-GettingStarted/01-first-server/solution/typescript/README.md):

   ```bash
   cd 03-GettingStarted/01-first-server/solution/typescript
   npm ci
   npm run build
   ```

3. Exécutez `npm run inspector` comme indiqué dans l’exemple. Utilisez la version corrigée d’Inspector 2.18.0, sélectionnez le protocole moderne, connectez-vous et lancez `add` avec `1` et `2`; le résultat devrait être `3`. Le [guide d’Inspector](./03-GettingStarted/13-mcp-inspector/README.md) présente l’outil et l’avis de sécurité concernant la version 2.17.0.

   Si le paquet Inspector n’est pas disponible dans votre registre, suivez les [instructions de compilation à partir des sources](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md), puis exécutez cette commande depuis le répertoire de l’exemple, en remplaçant `<inspector-cli-path>` par le chemin de la CLI compilée :

   ```bash
   node "<inspector-cli-path>" node build/index.js stdio --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
   ```
4. Poursuivez avec la [leçon du premier serveur](./03-GettingStarted/01-first-server/README.md) et le [parcours d’apprentissage](#your-learning-journey). Pour utiliser un autre langage, choisissez un [exemple de calculatrice](#basic-mcp-calculator-samples), comme la [calculatrice Python](./03-GettingStarted/samples/python/README.md).

## Version de MCP

Ce cursus cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28). Les versions du protocole MCP sont basées sur des dates ; consultez le [versionnement des spécifications](https://modelcontextprotocol.io/specification/versioning) et [les nouveautés de MCP](./01-CoreConcepts/mcp-2026-07-28.md) pour en savoir plus.

La version `2026-07-28` supprime la `initialize` négociation initiale et la `Mcp-Session-Id` session de protocole. Vous n’ouvrez pas de session avant d’appeler un outil : chaque requête inclut la version du protocole et les capacités du client, et un client peut d’abord appeler `server/discover` pour découvrir ce que prend en charge un serveur. Les applications peuvent toujours conserver leur propre état ; MCP n’exige simplement pas que le protocole le transporte. Les leçons qui conservent délibérément un comportement plus ancien le signalent comme obsolète.

## État actuel

Au 4 décembre 2026, les leçons et les exemples de première partie des modules 00 à 12 ciblent MCP `2026-07-28`. Les serveurs, hôtes et fournisseurs externes mentionnés dans les leçons peuvent prendre en charge d’autres révisions.

- **Vérifications automatisées:** Le [flux de validation des exemples](https://github.com/microsoft/mcp-for-beginners/actions/runs/48531343374) ([de définition](../../.github/workflows/samples-ci.yml)) a réussi 60 tâches sur `main` au commit `7977ad14`; une tâche conditionnelle a été ignorée. Il couvre Rust, Java, JavaScript et TypeScript, .NET et Python. Certaines tâches sont des suites de tests partagées qui couvrent plusieurs exemples. Les modifications ultérieures sont validées dans leurs propres demandes de fusion.
- **Ce que les vérifications ne prouvent pas:** Elles exécutent des compilations et des tests hors ligne. Elles n’exécutent pas tous les extraits de code des leçons et ne testent pas les fournisseurs de modèles ou de services cloud en direct, les flux de connexion ni les outils graphiques. Consultez les prérequis de chaque leçon pour connaître les étapes nécessitant vos propres comptes ou ressources.
- **Détails et historique:** Le [journal des modifications](./changelog.md) répertorie les changements du cursus par date. Le [rapport de remédiation](./REMEDIATION_REPORT.md) consigne le périmètre de vérification et les lacunes restantes, tandis que le [rapport d’audit](./AUDIT_REPORT.md) constitue la référence historique du 2 décembre.
- **Traductions:** Seuls les fichiers anglais sont mis à jour manuellement. Les copies traduites sont générées et peuvent ne pas refléter les dernières modifications apportées à la version anglaise.

## Votre parcours d’apprentissage

Suivez ces étapes dans l’ordre ou utilisez le tableau du cursus pour choisir un sujet.

1. **Comprendre:** Commencez par l’ [introduction](./00-Introduction/README.md) et les [concepts fondamentaux](./01-CoreConcepts/README.md).
2. **Créer:** Créez un [premier serveur](./03-GettingStarted/01-first-server/README.md), [client](./03-GettingStarted/02-client/README.md), et un [client LLM](./03-GettingStarted/03-llm-client/README.md). Explorez ensuite [VS Code](./03-GettingStarted/04-vscode/README.md), [stdio](./03-GettingStarted/05-stdio-server/README.md), [HTTP à flux continu](./03-GettingStarted/06-http-streaming/README.md), ainsi que l’ [Inspector](./03-GettingStarted/13-mcp-inspector/README.md). Vous pouvez aussi essayer le [Foundry Toolkit](./03-GettingStarted/07-aitk/README.md) et d’autres [hôtes MCP](./03-GettingStarted/12-mcp-hosts/README.md).
3. **Sécuriser:** Étudiez la [sécurité](./02-Security/README.md), [l’authentification simple](./03-GettingStarted/11-simple-auth/README.md), [OAuth](./05-AdvancedTopics/mcp-oauth2-demo/README.md)et [Microsoft Entra ID](./05-AdvancedTopics/mcp-security-entra/README.md).
4. **Mettre en pratique:** Explorez les [tests](./03-GettingStarted/08-testing/README.md), [le déploiement](./03-GettingStarted/09-deployment/README.md), [la mise en œuvre pratique](./04-PracticalImplementation/README.md), [les bonnes pratiques](./08-BestPractices/README.md)et les [études de cas](./09-CaseStudy/README.md).
5. **Aller plus loin:** Choisissez parmi les autres [sujets avancés](./05-AdvancedTopics/README.md), [contributions de la communauté](./06-CommunityContributions/README.md), [leçons sur l’adoption précoce](./07-LessonsfromEarlyAdoption/README.md), [atelier](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md), [laboratoires sur les bases de données](./11-MCPServerHandsOnLabs/README.md)et les [outils](./12-tooling/README.md). Vous pouvez aussi explorer l’ [utilisation avancée du serveur](./03-GettingStarted/10-advanced/README.md), [l’élicitation MRTR](./05-AdvancedTopics/mcp-protocol-features/README.md)et les [applications MCP](./03-GettingStarted/15-mcp-apps/README.md).

## Cursus complet

Les durées sont des estimations approximatives destinées à la planification, et non des durées mesurées ; elles excluent la configuration, les téléchargements et le provisionnement du cloud. Les index servent à la navigation et ne correspondent pas à des leçons supplémentaires chronométrées. **débutant** suppose aucune expérience de MCP ; le niveau **intermédiaire** suppose que vous savez créer un outil local ; le niveau **avancé** suppose que vous savez en sécuriser et tester un. Chaque leçon associée indique ses propres prérequis.

| Module | Sujet | Description | Lien | Niveau | Durée estimée |
|--------|-------|-------------|------|-------|----------------|
| 00 | Introduction à MCP | Présentation du protocole de contexte de modèle et de son importance dans les pipelines d’IA | [En savoir plus](./00-Introduction/README.md) | Débutant | 20–40 min |
| 0.1 | Glossaire MCP | Définitions en langage clair des hôtes, clients, serveurs, de la découverte, de l’autorisation et d’autres termes fondamentaux | [Glossaire](./00-Introduction/glossary.md) | Débutant | Référence |
| 01 | Explication des concepts fondamentaux | Exploration approfondie des concepts fondamentaux de MCP | [En savoir plus](./01-CoreConcepts/README.md) | Débutant | 20–40 min |
| 1.1 | Nouveautés de MCP (2026-07-28) | Protocole sans état, framework Extensions et abandons de fonctionnalités dans la spécification actuelle | [Guide](./01-CoreConcepts/mcp-2026-07-28.md) | Débutant | 20–40 min |
| 02 | Sécurité dans MCP | Menaces de sécurité et bonnes pratiques ; les listes de contrôle d’entreprise sont facultatives | [En savoir plus](./02-Security/README.md) | Débutant | 20–40 min |
| 2.1 | Autorisation CIMD et DCR | Comparez l’inscription CIMD recommandée au mécanisme de repli DCR obsolète à l’aide d’un serveur MCP protégé | [Exemple](./02-Security/samples/cimd-dcr-auth/README.md) | Avancé | 60–120 min |
| 03 | Premiers pas avec MCP | Configuration de l’environnement, serveurs de base/clients, intégration | [En savoir plus](./03-GettingStarted/README.md) | Débutant | Navigation |
| 3.1 | Premier serveur | Créez votre premier serveur MCP | [Guide](./03-GettingStarted/01-first-server/README.md) | Débutant | 45–90 min |
| 3.2 | Premier client | Développez un client MCP de base | [Guide](./03-GettingStarted/02-client/README.md) | Débutant | 45–90 min |
| 3.3 | Client avec LLM | Intégrez des grands modèles de langage | [Guide](./03-GettingStarted/03-llm-client/README.md) | Débutant | 45–90 min |
| 3.4 | Intégration à VS Code | Utilisez des serveurs MCP dans VS Code | [Guide](./03-GettingStarted/04-vscode/README.md) | Débutant | 45–90 min |
| 3.5 | Serveur stdio | Créez des serveurs utilisant le transport stdio | [Guide](./03-GettingStarted/05-stdio-server/README.md) | Débutant | 45–90 min |
| 3.6 | Diffusion HTTP | Implémentez la diffusion HTTP dans MCP | [Guide](./03-GettingStarted/06-http-streaming/README.md) | Débutant | 45–90 min |
| 3.7 | Microsoft Foundry Toolkit | Utilisez Microsoft Foundry Toolkit avec MCP | [Guide](./03-GettingStarted/07-aitk/README.md) | Débutant | 45–90 min |
| 3.8 | Tests | Testez votre implémentation de serveur MCP | [Guide](./03-GettingStarted/08-testing/README.md) | Intermédiaire | 45–90 min |
| 3.9 | Déploiement | Déployez des serveurs MCP en production | [Guide](./03-GettingStarted/09-deployment/README.md) | Intermédiaire | 60–120 min |
| 3.10 | Utilisation avancée du serveur | Utilisez des serveurs avancés pour bénéficier de fonctionnalités avancées et d’une architecture améliorée | [Guide](./03-GettingStarted/10-advanced/README.md) | Avancé | 60–120 min |
| 3.11 | Authentification simple | Un chapitre qui vous présente l’authentification depuis les bases et le RBAC | [Guide](./03-GettingStarted/11-simple-auth/README.md) | Intermédiaire | 60–120 min |
| 3.12 | Hôtes MCP | Configurez Claude Desktop, Cursor, Cline et d’autres hôtes MCP | [Guide](./03-GettingStarted/12-mcp-hosts/README.md) | Débutant | 45–90 min |
| 3.13 | MCP Inspector | Déboguez et testez des serveurs MCP avec l’outil Inspector | [Guide](./03-GettingStarted/13-mcp-inspector/README.md) | Débutant | 30–45 min |
| 3.14 | Interroger un utilisateur ou un modèle (déplacé) | Conservé pour les anciens signets : interroger un utilisateur en 3.18, interroger un modèle en 5.6 ou 3.3 | [Et maintenant ?](./03-GettingStarted/14-sampling/README.md) | Référence | 5 min |
| 3.15 | Applications MCP | Créez des applications MCP | [Guide](./03-GettingStarted/15-mcp-apps/README.md) | Avancé | 60–120 min |
| 3.16 | Qu’est-ce que Foundry Toolbox ? | **Facultatif – cloud requis.** Répertoriez les outils d’une boîte à outils Microsoft Foundry avec MCP Inspector et Python ; Azure est nécessaire (ressources payantes) | [Guide](./03-GettingStarted/16-foundry-toolbox/README.md) | Intermédiaire | 30–45 min |
| 3.17 | Requêtes sans état et handles explicites | Découverte, métadonnées, paniers liés à l’appelant et deux réplicas derrière un routage à tour de rôle ; Python, TypeScript, C#, ainsi que des ports Java et Rust de l’échange central | [Guide](./03-GettingStarted/17-stateless-core/README.md) | Intermédiaire | 45–60 min |
| 3.18 | Saisie utilisateur en plusieurs échanges | Élicitation, consentement explicite, état de continuation protégé et nouvelles tentatives sûres ; le mode URL pose la question dans le navigateur sans exposer les identifiants ; Python, TypeScript, C#, ainsi qu’un client Java assurant la parité du mode URL | [Guide](./03-GettingStarted/18-multi-round-trip/README.md) | Intermédiaire | 45–60 min |
| 3.19 | Abonnements et événements de changement | Écouter les changements, accuser réception, filtrer, se réabonner après une interruption du flux et dédupliquer les nouvelles tentatives avec une clé d’opération ; Python | [Guide](./03-GettingStarted/19-subscriptions/README.md) | Intermédiaire | 30–45 min |
| 3.20 | Migrer un pair de novembre | Sonder les anciens et nouveaux pairs, effectuer un repli uniquement lorsque cela est autorisé et jamais en cas d’erreur d’autorisation, puis prouver quelle révision a été exécutée à l’aide d’une trace réseau ; atelier Python avec des fiches de migration pour Python, TypeScript, C#, Java et Rust | [Guide](./03-GettingStarted/20-migrate-legacy-peer/README.md) | Avancé | 60–75 min |
| 04 | Mise en œuvre pratique | SDK, débogage, tests et modèles d’invite réutilisables | [En savoir plus](./04-PracticalImplementation/README.md) | Intermédiaire | 60–120 min |
| 4.1 | Pagination | Gérer de grands ensembles de résultats avec une pagination basée sur un curseur | [Guide](./04-PracticalImplementation/pagination/README.md) | Intermédiaire | 45–90 min |
| 4.2 | Mise en cache | Mettre en cache un catalogue sans partager les données d’un locataire `ttlMs`, `cacheScope`, avec des caches privés pour chaque contexte d’autorisation et une invalidation lors des changements | [Guide](./04-PracticalImplementation/caching/README.md) | Intermédiaire | 30–45 min |
| 05 | Sujets avancés sur MCP | IA multimodale, mise à l’échelle et utilisation en entreprise | [En savoir plus](./05-AdvancedTopics/README.md) | Avancé | Navigation |
| 5.1 | Intégration Azure | Intégration de MCP à Azure | [Guide](./05-AdvancedTopics/mcp-integration/README.md) | Avancé | 60–120 min |
| 5.2 | Multimodalité | Travailler avec plusieurs modalités | [Guide](./05-AdvancedTopics/mcp-multi-modality/README.md) | Avancé | 60–120 min |
| 5.3 | Démo OAuth2 | Mettre en œuvre l’authentification OAuth2 | [Guide](./05-AdvancedTopics/mcp-oauth2-demo/README.md) | Intermédiaire | 60–120 min |
| 5.4 | Contexte explicite | Utiliser des arguments, des URI de ressources et des handles émis par le serveur ; les Roots hérités sont obsolètes dans MCP `2026-07-28` | [Guide](./05-AdvancedTopics/mcp-root-contexts/README.md) | Avancé | 60–120 min |
| 5.5 | Routage | Stratégies de routage MCP | [Guide](./05-AdvancedTopics/mcp-routing/README.md) | Avancé | 60–120 min |
| 5.6 | Appeler directement un modèle | Générer avec un fournisseur de modèles directement, avec des limites de coût et un consentement distinct ; le Sampling hérité est obsolète dans MCP `2026-07-28` | [Guide](./05-AdvancedTopics/mcp-sampling/README.md) | Avancé | 60–120 min |
| 5.7 | Mise à l’échelle | Mettre à l’échelle les implémentations MCP | [Guide](./05-AdvancedTopics/mcp-scaling/README.md) | Avancé | 60–120 min |
| 5.8 | Sécurité | Considérations avancées en matière de sécurité | [Guide](./05-AdvancedTopics/mcp-security/README.md) | Avancé | 60–120 min |
| 5.9 | Recherche Web | Mettre en œuvre des fonctionnalités de recherche Web | [Guide](./05-AdvancedTopics/web-search-mcp/README.md) | Avancé | 60–120 min |
| 5.10 | Diffusion en continu en temps réel | Créer une fonctionnalité de diffusion en continu en temps réel | [Guide](./05-AdvancedTopics/mcp-realtimestreaming/README.md) | Avancé | 60–120 min |
| 5.11 | Recherche en temps réel | Mettre en œuvre la recherche en temps réel | [Guide](./05-AdvancedTopics/mcp-realtimesearch/README.md) | Avancé | 60–120 min |
| 5.12 | Authentification Entra ID | Authentification avec Microsoft Entra ID | [Guide](./05-AdvancedTopics/mcp-security-entra/README.md) | Intermédiaire | 60–120 min |
| 5.13 | Intégration Foundry | Intégration avec Microsoft Foundry | [Guide](./05-AdvancedTopics/mcp-foundry-agent-integration/README.md) | Avancé | 60–120 min |
| 5.14 | Ingénierie du contexte | Techniques pour une ingénierie efficace du contexte | [Guide](./05-AdvancedTopics/mcp-contextengineering/README.md) | Avancé | 60–120 min |
| 5.15 | Transport MCP personnalisé | Implémentations de transports personnalisés | [Guide](./05-AdvancedTopics/mcp-transport/README.md) | Avancé | 60–120 min |
| 5.16 | Fonctionnalités du protocole | Notifications de progression, annulation et modèles de ressources | [Guide](./05-AdvancedTopics/mcp-protocol-features/README.md) | Avancé | 60–120 min |
| 5.17 | Raisonnement multi-agent contradictoire | Deux agents défendent des positions opposées à l’aide d’outils MCP partagés, sous l’évaluation d’un agent arbitre | [Guide](./05-AdvancedTopics/mcp-adversarial-agents/README.md) | Avancé | 60–120 min |
| 5.18 | Agent hébergé avec Foundry Toolbox | **Facultatif – cloud requis.** Agent hébergé en Python ou .NET utilisant une boîte à outils Foundry, avec vérification d’approbation côté appelant, épinglage de version et recherche d’outils ; Azure requis (ressources payantes) | [Guide](./05-AdvancedTopics/mcp-foundry-toolbox/README.md) | Avancé | 60–90 min |
| 5.19 | Extensions bêta | **Option au choix.** Comparer Skills, Server Cards et Events selon leur étape du cycle de vie ; exécuter un scénario Events local en mode interrogation | [Guide](./05-AdvancedTopics/mcp-beta-extensions/README.md) | Avancé | 45–60 min |
| 5.20 | Extension Tasks | Renvoyer une tâche, pas une promesse : activer la participation, interroger, fournir une entrée, annuler et reprendre après un redémarrage (Extension bêta); Python, C# | [Guide](./05-AdvancedTopics/mcp-tasks/README.md) | Avancé | 60–75 min |
| 5.21 | Stratégie de passerelle | Autoriser la requête réellement transmise par une passerelle : vérifier le routage et les `Mcp-Param-*` en-têtes par rapport au corps, autoriser à partir du jeton, renforcer les exigences d’étendue, propager le contexte de trace W3C et réessayer sans risque les écritures perdues ; Python, TypeScript ; stratégie APIM facultative | [Guide](./05-AdvancedTopics/mcp-gateway-policy/README.md) | Avancé | 75–90 min |
| 5.22 | Authentification d’entreprise (option au choix) | Qui a émis ce jeton et à qui est-il destiné ? Comparer la délégation utilisateur et les identifiants client (M2M) ainsi que l’échange ID-JAG d’autorisation gérée par l’entreprise selon l’émetteur et l’audience, avec des émetteurs locaux uniquement ; Python, TypeScript | [Guide](./05-AdvancedTopics/mcp-enterprise-auth/README.md) | Avancé | 60–90 min |
| 06 | Contributions de la communauté | Comment contribuer à l’écosystème MCP | [Guide](./06-CommunityContributions/README.md) | Intermédiaire | 20–40 min |
| 6.1 | La découverte n’est pas synonyme de confiance | Valider une entrée de registre, épingler les définitions d’outils et distinguer la découverte des autorisations | [Guide](./06-CommunityContributions/discover-vs-trust/README.md) | Intermédiaire | 45–60 min |
| 07 | Enseignements des premières adoptions | Récits de mises en œuvre concrètes | [Guide](./07-LessonsfromEarlyAdoption/README.md) | Intermédiaire | 20–40 min |
| 7.1 | Serveurs MCP Microsoft | Découvrir des exemples de serveurs MCP Microsoft | [Guide](./07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md) | Intermédiaire | 20–40 min |
| 08 | Bonnes pratiques pour MCP | Performances, tolérance aux pannes et résilience | [Guide](./08-BestPractices/README.md) | Intermédiaire | 20–40 min |
| 8.1 | Sidecars de fiabilité | Découvrir des modèles de fiabilité | [Guide](./08-BestPractices/reliability-sidecars/README.md) | Intermédiaire | 60–120 min |
| 8.2 | Conception des outils | Concevoir des outils qu’un modèle peut choisir et auxquels un client peut faire confiance : résultats structurés, limites de schéma, définitions épinglées | [Guide](./08-BestPractices/tool-design/README.md) | Intermédiaire | 60–90 min |
| 09 | Études de cas MCP | Exemples de mise en œuvre pratique | [Guide](./09-CaseStudy/README.md) | Intermédiaire | 20–40 min |
| 9.1 | Étude de cas MCP sur la documentation | Découvrir un scénario de serveur de documentation | [Guide](./09-CaseStudy/docs-mcp/README.md) | Intermédiaire | 45–90 min |
| 10 | Atelier pratique | Créer un serveur MCP avec Microsoft Foundry Toolkit | [Atelier](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md) | Intermédiaire | Navigation |
| 10.1 | Modèles et agents | Découvrir les modèles et les agents | [Labo 1](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab1/README.md) | Intermédiaire | 45–90 min |
| 10.2 | Agent de navigateur | Connecter un agent de navigateur | [Labo 2](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md) | Intermédiaire | 45–90 min |
| 10.3 | Serveur météo | Créer un serveur météo | [Labo 3](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md) | Intermédiaire | 45–90 min |
| 10.4 | Flux de travail de développement | Automatiser un flux de travail Git et éditeur | [Labo 4](./10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/README.md) | Intermédiaire | 45–90 min |
| 11 | Intégration de bases de données avec un serveur MCP | Parcours d’apprentissage pratique complet de 13 labos pour l’intégration à PostgreSQL | [Labos](./11-MCPServerHandsOnLabs/README.md) | Avancé | Navigation |
| 11.1 | Introduction | Présentation de MCP avec intégration de bases de données et cas d’usage d’analyse du commerce de détail | [Labo 00](./11-MCPServerHandsOnLabs/00-Introduction/README.md) | Avancé | 45–90 min chacun |
| 11.2 | Architecture de base | Comprendre l’architecture des serveurs MCP, les couches de base de données et les modèles de sécurité | [Labo 01](./11-MCPServerHandsOnLabs/01-Architecture/README.md) | Avancé | 45–90 min chacun |
| 11.3 | Sécurité et mutualisation | Sécurité au niveau des lignes, authentification et accès aux données mutualisées | [Labo 02](./11-MCPServerHandsOnLabs/02-Security/README.md) | Avancé | 45–90 min chacun |
| 11.4 | Configuration de l’environnement | Configuration de l’environnement de développement, de Docker et des ressources Azure | [Labo 03](./11-MCPServerHandsOnLabs/03-Setup/README.md) | Avancé | 45–90 min chacun |
| 11.5 | Conception de la base de données | Configuration de PostgreSQL, conception du schéma de vente au détail et données d’exemple | [Labo 04](./11-MCPServerHandsOnLabs/04-Database/README.md) | Avancé | 45–90 min chacun |
| 11.6 | Implémentation du serveur MCP | Créer un serveur avec intégration de base de données | [Labo 05](./11-MCPServerHandsOnLabs/05-MCP-Server/README.md) | Avancé | 45–90 min chacun |
| 11.7 | Développement des outils | Créer des outils d’interrogation de base de données et d’introspection de schéma | [Labo 06](./11-MCPServerHandsOnLabs/06-Tools/README.md) | Avancé | 45–90 min chacun |
| 11.8 | Recherche sémantique | Mettre en œuvre des plongements vectoriels avec Azure OpenAI et pgvector | [Labo 07](./11-MCPServerHandsOnLabs/07-Semantic-Search/README.md) | Avancé | 45–90 min chacun |
| 11.9 | Tests et débogage | Stratégies de test, outils de débogage et méthodes de validation | [Labo 08](./11-MCPServerHandsOnLabs/08-Testing/README.md) | Avancé | 45–90 min chacun |
| 11.10 | Intégration à VS Code | Configurer l’intégration MCP de VS Code et l’utilisation de l’IA conversationnelle | [Labo 09](./11-MCPServerHandsOnLabs/09-VS-Code/README.md) | Avancé | 45–90 min chacun |
| 11.11 | Stratégies de déploiement | Déploiement Docker, Azure Container Apps et considérations de mise à l’échelle | [Labo 10](./11-MCPServerHandsOnLabs/10-Deployment/README.md) | Avancé | 45–90 min chacun |
| 11.11a | Deux réplicas réels | **Option au choix.** Exécuter le même appel sur deux processus répliqués avec un magasin partagé, en redémarrer un, réessayer sans risque et corréler les traces ; modèle Azure facultatif avec budget plafonné | [Guide](./11-MCPServerHandsOnLabs/10-Deployment/two-replicas/README.md) | Avancé | 45–60 min |
| 11.12 | Surveillance | Application Insights, journalisation et surveillance des performances | [Labo 11](./11-MCPServerHandsOnLabs/11-Monitoring/README.md) | Avancé | 45–90 min chacun |
| 11.13 | Bonnes pratiques | Optimisation des performances, renforcement de la sécurité et conseils pour la production | [Labo 12](./11-MCPServerHandsOnLabs/12-Best-Practices/README.md) | Avancé | 45–90 min chacun |
| 12 | Outils | Connecter des serveurs MCP aux applications hôtes | [Guide](./12-tooling/README.md) | Intermédiaire | 20–40 min |
| 12.1 | Application Copilot | Utiliser des serveurs MCP dans l’application Copilot | [Guide](./12-tooling/01-copilot-app/README.md) | Intermédiaire | 45–90 min |

## Projets de code d’exemple

Choisissez un exemple de calculatrice pour commencer, puis découvrez les mises en œuvre pratiques.

### Exemples de base de calculatrice MCP

| Langue | Description | Lien |
|----------|-------------|------|
| C# | Exemple de serveur MCP | [Voir le code](./03-GettingStarted/samples/csharp/README.md) |
| Java | Calculatrice MCP | [Voir le code](./03-GettingStarted/samples/java/calculator/README.md) |
| JavaScript | Démo MCP | [Voir le code](./03-GettingStarted/samples/javascript/README.md) |
| Python | Serveur MCP | [Voir le code](./03-GettingStarted/samples/python/README.md) |
| TypeScript | Exemple MCP | [Voir le code](./03-GettingStarted/samples/typescript/README.md) |
| Rust | Exemple MCP | [Voir le code](./03-GettingStarted/samples/rust/README.md) |

### Implémentations avancées de MCP

| Langage | Description | Lien |
|----------|-------------|------|
| C# | Exemple avancé | [Voir le code](./04-PracticalImplementation/samples/csharp/README.md) |
| Java avec Spring | Exemple d’application conteneurisée | [Voir le code](./04-PracticalImplementation/samples/java/containerapp/README.md) |
| JavaScript | Exemple avancé | [Voir le code](./04-PracticalImplementation/samples/javascript/README.md) |
| Python | Implémentation complexe | [Voir le code](./04-PracticalImplementation/samples/python/README.md) |
| TypeScript | Exemple de conteneur | [Voir le code](./04-PracticalImplementation/samples/typescript/README.md) |

## Notions essentielles

MCP est un protocole : un ensemble partagé de règles pour échanger des informations. Un MCP **hôte** est une application qui gère les interactions avec un modèle et crée un MCP **client** pour chaque MCP **serveur** auquel il se connecte. Chaque client communique avec un seul serveur. Les serveurs exposent des fonctionnalités telles que des outils, des ressources et des prompts. Le modèle lui-même n’est pas le client MCP.

## Aide et ressources

- Utilisez le [guide d’étude](./study_guide.md) pour une carte visuelle et des parcours d’apprentissage suggérés, le [glossaire](./00-Introduction/glossary.md) pour les termes inconnus et le [journal des modifications](./changelog.md) pour les mises à jour du programme.
- Rejoignez le [serveur Discord Microsoft Foundry](https://discord.gg/nTYy5BXMWG) pour discuter de MCP, ou consultez le [forum des développeurs Microsoft Foundry](https://aka.ms/foundry/forum) pour donner votre avis sur les produits et signaler des erreurs.
- Consultez la [documentation MCP](https://modelcontextprotocol.io/) et la [communauté MCP](https://modelcontextprotocol.io/community/communication).

### Prise en charge multilingue

#### Traductions maintenues avec [Co-op Translator](https://github.com/Azure/co-op-translator)

<!-- CO-OP TRANSLATOR LANGUAGES TABLE START -->
[Arabe](../ar/README.md) | [Bengali](../bn/README.md) | [Bulgare](../bg/README.md) | [Birman (Myanmar)](../my/README.md) | [Chinois (simplifié)](../zh-CN/README.md) | [Chinois (traditionnel, Hong Kong)](../zh-HK/README.md) | [Chinois (traditionnel, Macao)](../zh-MO/README.md) | [Chinois (traditionnel, Taïwan)](../zh-TW/README.md) | [Croate](../hr/README.md) | [Tchèque](../cs/README.md) | [Danois](../da/README.md) | [Néerlandais](../nl/README.md) | [Estonien](../et/README.md) | [Finnois](../fi/README.md) | [Français](./README.md) | [Allemand](../de/README.md) | [Grec](../el/README.md) | [Hébreu](../he/README.md) | [Hindi](../hi/README.md) | [Hongrois](../hu/README.md) | [Indonésien](../id/README.md) | [Italien](../it/README.md) | [Japonais](../ja/README.md) | [Kannada](../kn/README.md) | [Khmer](../km/README.md) | [Coréen](../ko/README.md) | [Lituanien](../lt/README.md) | [Malais](../ms/README.md) | [Malayalam](../ml/README.md) | [Marathi](../mr/README.md) | [Népalais](../ne/README.md) | [Pidgin nigérian](../pcm/README.md) | [Norvégien](../no/README.md) | [Persan (Farsi)](../fa/README.md) | [Polonais](../pl/README.md) | [Portugais (Brésil)](../pt-BR/README.md) | [Portugais (Portugal)](../pt-PT/README.md) | [Pendjabi (Gurmukhi)](../pa/README.md) | [Roumain](../ro/README.md) | [Russe](../ru/README.md) | [Serbe (Cyrillique)](../sr/README.md) | [Slovaque](../sk/README.md) | [Slovène](../sl/README.md) | [Espagnol](../es/README.md) | [Swahili](../sw/README.md) | [Suédois](../sv/README.md) | [Tagalog (Filipino)](../tl/README.md) | [Tamoul](../ta/README.md) | [Télougou](../te/README.md) | [Thaï](../th/README.md) | [Turc](../tr/README.md) | [Ukrainien](../uk/README.md) | [Ourdou](../ur/README.md) | [Vietnamien](../vi/README.md)

> **Préférez cloner le dépôt localement?**
>
> Ce dépôt comprend plus de 50 traductions, ce qui augmente considérablement la taille du téléchargement. Pour le cloner sans les traductions, utilisez un paiement épars :
>
> **Bash / macOS / Linux:**
> ```bash
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone '/*' '!translations' '!translated_images'
> ```
>
> **CMD (Windows):**
> ```cmd
> git clone --filter=blob:none --sparse https://github.com/microsoft/mcp-for-beginners.git
> cd mcp-for-beginners
> git sparse-checkout set --no-cone "/*" "!translations" "!translated_images"
> ```
>
> Vous disposerez ainsi de tout le nécessaire pour suivre le cours, avec un téléchargement bien plus rapide.
<!-- CO-OP TRANSLATOR LANGUAGES TABLE END -->

## 🤝 Contribuer à la communauté d’apprentissage

Ce programme s’enrichit grâce aux contributions d’apprenants comme vous! Que vous corrigiez une faute de frappe, proposiez une explication plus claire ou ajoutiez un nouvel exemple, vos contributions aident les autres débutants à réussir.

Remerciements à Microsoft Valued Professional [Shivam Goyal](https://www.linkedin.com/in/shivam2003/) pour sa contribution d’exemples de code.

Le processus de contribution se veut accueillant et encourageant. La plupart des contributions nécessitent un accord de licence de contributeur (CLA), mais les outils automatisés vous guideront facilement tout au long du processus.

## 📜 Apprentissage open source

L’intégralité de ce programme est publiée sous la licence MIT [LICENCE](../../LICENSE), ce qui signifie que vous pouvez l’utiliser, le modifier et le partager librement. Cela soutient notre mission de rendre les connaissances sur MCP accessibles aux développeurs du monde entier.
## 🤝 Directives de contribution

Ce projet accueille favorablement les contributions et les suggestions. La plupart des contributions nécessitent que vous acceptiez un
Accord de licence de contributeur (CLA) déclarant que vous avez le droit de nous accorder, et que vous nous accordez effectivement
les droits d’utiliser votre contribution. Pour plus de détails, consultez <https://cla.opensource.microsoft.com>.

Lorsque vous soumettez une demande de tirage, un bot CLA déterminera automatiquement si vous devez fournir
un CLA et adaptera la demande de tirage en conséquence (par exemple, vérification d’état, commentaire). Suivez simplement les instructions
fournies par le bot. Vous n’aurez à le faire qu’une seule fois pour tous les dépôts qui utilisent notre CLA.

Ce projet a adopté le [Code de conduite de Microsoft Open Source](https://opensource.microsoft.com/codeofconduct/).
Pour en savoir plus, consultez la [FAQ sur le Code de conduite](https://opensource.microsoft.com/codeofconduct/faq/) ou
contactez [opencode@microsoft.com](mailto:opencode@microsoft.com) pour toute autre question ou remarque.

---

*Prêt à commencer votre parcours MCP ? Commencez par le [Module 00 - Introduction à MCP](./00-Introduction/README.md) et faites vos premiers pas dans le monde du développement avec le protocole de contexte de modèle!*



## 🎒 Autres cours
Notre équipe produit d’autres cours! À découvrir :

<!-- CO-OP TRANSLATOR OTHER COURSES START -->
### LangChain
[![LangChain4j pour les débutants](https://img.shields.io/badge/LangChain4j%20for%20Beginners-22C55E?style=for-the-badge&&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchain4j-for-beginners)
[![LangChain.js pour les débutants](https://img.shields.io/badge/LangChain.js%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://aka.ms/langchainjs-for-beginners?WT.mc_id=m365-94501-dwahlin)
[![LangChain pour les débutants](https://img.shields.io/badge/LangChain%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=0553D6)](https://github.com/microsoft/langchain-for-beginners?WT.mc_id=m365-94501-dwahlin)
---

### Azure / Edge / MCP / Agents
[![AZD pour les débutants](https://img.shields.io/badge/AZD%20for%20Beginners-0078D4?style=for-the-badge&labelColor=E5E7EB&color=0078D4)](https://github.com/microsoft/AZD-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA Edge pour les débutants](https://img.shields.io/badge/Edge%20AI%20for%20Beginners-00B8E4?style=for-the-badge&labelColor=E5E7EB&color=00B8E4)](https://github.com/microsoft/edgeai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![MCP pour les débutants](https://img.shields.io/badge/MCP%20for%20Beginners-009688?style=for-the-badge&labelColor=E5E7EB&color=009688)](https://github.com/microsoft/mcp-for-beginners?WT.mc_id=academic-105485-koreyst)
[![Agents IA pour les débutants](https://img.shields.io/badge/AI%20Agents%20for%20Beginners-00C49A?style=for-the-badge&labelColor=E5E7EB&color=00C49A)](https://github.com/microsoft/ai-agents-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Série sur l’IA générative
[![IA générative pour les débutants](https://img.shields.io/badge/Generative%20AI%20for%20Beginners-8B5CF6?style=for-the-badge&labelColor=E5E7EB&color=8B5CF6)](https://github.com/microsoft/generative-ai-for-beginners?WT.mc_id=academic-105485-koreyst)
[![IA générative (.NET)](https://img.shields.io/badge/Generative%20AI%20(.NET)-9333EA?style=for-the-badge&labelColor=E5E7EB&color=9333EA)](https://github.com/microsoft/Generative-AI-for-beginners-dotnet?WT.mc_id=academic-105485-koreyst)
[![IA générative (Java)](https://img.shields.io/badge/Generative%20AI%20(Java)-C084FC?style=for-the-badge&labelColor=E5E7EB&color=C084FC)](https://github.com/microsoft/generative-ai-for-beginners-java?WT.mc_id=academic-105485-koreyst)
[![IA générative (JavaScript)](https://img.shields.io/badge/Generative%20AI%20(JavaScript)-E879F9?style=for-the-badge&labelColor=E5E7EB&color=E879F9)](https://github.com/microsoft/generative-ai-with-javascript?WT.mc_id=academic-105485-koreyst)

---
 
### Apprentissage fondamental
[![Apprentissage automatique pour les débutants](https://img.shields.io/badge/ML%20for%20Beginners-22C55E?style=for-the-badge&labelColor=E5E7EB&color=22C55E)](https://aka.ms/ml-beginners?WT.mc_id=academic-105485-koreyst)
[![Science des données pour les débutants](https://img.shields.io/badge/Data%20Science%20for%20Beginners-84CC16?style=for-the-badge&labelColor=E5E7EB&color=84CC16)](https://aka.ms/datascience-beginners?WT.mc_id=academic-105485-koreyst)
[![IA pour les débutants](https://img.shields.io/badge/AI%20for%20Beginners-A3E635?style=for-the-badge&labelColor=E5E7EB&color=A3E635)](https://aka.ms/ai-beginners?WT.mc_id=academic-105485-koreyst)
[![Cybersécurité pour les débutants](https://img.shields.io/badge/Cybersecurity%20for%20Beginners-F97316?style=for-the-badge&labelColor=E5E7EB&color=F97316)](https://github.com/microsoft/Security-101?WT.mc_id=academic-96948-sayoung)
[![Développement web pour les débutants](https://img.shields.io/badge/Web%20Dev%20for%20Beginners-EC4899?style=for-the-badge&labelColor=E5E7EB&color=EC4899)](https://aka.ms/webdev-beginners?WT.mc_id=academic-105485-koreyst)
[![IoT pour les débutants](https://img.shields.io/badge/IoT%20for%20Beginners-14B8A6?style=for-the-badge&labelColor=E5E7EB&color=14B8A6)](https://aka.ms/iot-beginners?WT.mc_id=academic-105485-koreyst)
[![Développement XR pour les débutants](https://img.shields.io/badge/XR%20Development%20for%20Beginners-38BDF8?style=for-the-badge&labelColor=E5E7EB&color=38BDF8)](https://github.com/microsoft/xr-development-for-beginners?WT.mc_id=academic-105485-koreyst)

---
 
### Série Copilot
[![Programmation en binôme avec Copilot et l’IA](https://img.shields.io/badge/Copilot%20for%20AI%20Paired%20Programming-FACC15?style=for-the-badge&labelColor=E5E7EB&color=FACC15)](https://aka.ms/GitHubCopilotAI?WT.mc_id=academic-105485-koreyst)
[![Copilot pour C#/.NET](https://img.shields.io/badge/Copilot%20for%20C%23/.NET-FBBF24?style=for-the-badge&labelColor=E5E7EB&color=FBBF24)](https://github.com/microsoft/mastering-github-copilot-for-dotnet-csharp-developers?WT.mc_id=academic-105485-koreyst)
[![L’aventure Copilot](https://img.shields.io/badge/Copilot%20Adventure-FDE68A?style=for-the-badge&labelColor=E5E7EB&color=FDE68A)](https://github.com/microsoft/CopilotAdventures?WT.mc_id=academic-105485-koreyst)
<!-- CO-OP TRANSLATOR OTHER COURSES END -->

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->