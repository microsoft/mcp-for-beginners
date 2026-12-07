# Inventaire de migration MCP 2026-07-28

Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Date de l'inventaire:** 2026-12-04.
**Base de référence:** `752147d06c4577ba597d187625e29159ffa7b783`.
**État:** inventaire avec migration de la couche 1, suppression de la couche 2, et résultats d'échantillons de la couche 3;
ce n'est pas un certificat d'achèvement pour l'ensemble du dépôt.
Les résultats de la couche 1 (migration) sont enregistrés dans
[Résultats de la couche 1](#layer-1-outcomes-migration-pr). Les suppressions réelles sont consignées
dans le [registre des suppressions](#removal-ledger) et
[Résultats de la couche 2](#layer-2-outcomes-removal-pr). De nouveaux exemples exécutables et
les lacunes restantes sont enregistrées dans [Résultats de la couche 3](#layer-3-outcomes-feature-pr).

## Portée et méthode

Avant toute modification d'un fichier du dépôt, les 13 887 chemins suivis ont été énumérés.
Les fichiers texte, y compris chaque traduction suivie, ont été recherchés pour la
version, lifecycle, Roots, Sampling, Logging, transport, Tasks, et les modèles de progress.
Les manifests de dépendances ont été inventoriés indépendamment des occurrences de mots-clés.
L'inventaire a trouvé 77 manifests, 160 README de leçon/échantillon ou module
au format Markdown, 156 fichiers anglais correspondant à d'anciens ou nouveaux termes de protocole, et
2 896 fichiers traduits correspondants dans 55 répertoires de langue.
Ce sont des décomptes de fichiers, pas des décomptes d'exemples cassés.

Les recherches incluaient `2025-11-25`, `protocolVersion`, `MCP-Protocol-Version`,
`initialize`, `notifications/initialized`, `Mcp-Session-Id`, session stores,
sticky routing, `roots/list`, `list_roots`, `listRoots`, roots callbacks/change
notifications, `sampling/createMessage`, `create_message`, `createMessage`,
`sampling_callback`, `logging/setLevel`, `set_logging_level`,
`ctx.log/debug/info/warning/error`, `send_log_message`, `notifications/message`,
`ping`, `send_ping`, resource subscriptions, `Last-Event-ID`, `tasks/result`,
`tasks/list`, `-32002`, and client-to-server progress.
L'ensemble des extensions comprenait également des notebooks, scripts, manifests et lockfiles.

La plupart des exemples ont déjà été portés lors de changements précédents. Un mot correspondant n'est pas
une preuve du comportement du wire hérité. Par exemple, les tests négatifs affirment qu'un en-tête supprimé
est absent; la leçon Apps a un outil ordinaire nommé `ping`; et Java
utilise `initialize` pour un générateur de clés. Aucun n'est un keep-alive du protocole.

## Sources faisant autorité et différences par rapport à la demande

Lire avant de classifier les exemples:

- [Journal des modifications final](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
- [Registre des fonctionnalités dépréciées](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Blog du candidat à la publication](https://blog.modelcontextprotocol.io/posts/2026-07-28-release-candidate/)
- [Dépréciations du SDK Python](https://py.sdk.modelcontextprotocol.io/deprecated/)
- [Leçon de migration existante](../01-CoreConcepts/mcp-2026-07-28.md)
- [Règles de versioning finales](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)
- [Règles finales MRTR](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)
- [Extension Tasks](https://modelcontextprotocol.io/extensions/tasks)

| Groupe de fonctionnalités demandé | Statut vérifié et conséquence pour l'implémentation |
| --- | --- |
| Handshake, protocol session header, protocol keep-alive | Supprimé du noyau moderne ; conserver les tests négatifs et la documentation de compatibilité intentionnelle, pas une utilisation recommandée active. |
| Roots, Sampling, Logging capabilities | Dépréciés, non supprimés ; la suppression la plus précoce éligible est une révision à partir du 2027-07-28. Ne pas les introduire dans de nouveaux exemples. |
| Sampling replacement | Le registre normatif recommande des API de fournisseur direct. MRTR modifie la livraison de la payload Sampling encore dépréciée ; il ne rend pas Sampling une fonctionnalité active et non dépréciée. Préférez les exemples existants de fournisseur direct. |
| Elicitation | Utiliser MRTR. Les valeurs finales `inputRequests` contiennent `method` et `params` ; ne copiez pas la forme obsolète `type`/`schema` du blog RC. |
| Roots replacement | Utiliser des arguments d'outil explicites, des resource URIs, ou la configuration serveur. Une requête Roots intégrée est un support de compatibilité, pas la nouvelle conception privilégiée. |
| Request metadata | La version du protocole et les capacités du client sont requises ; l'identité du client est SHOULD, pas MUST. Envoyez l'identité dans ces exemples. Ce n'est pas une authentification. |
| Discovery and HTTP routing | Implémentez discovery ; répliquez la méthode et la version du protocole dans les en-têtes HTTP. `Mcp-Name` s'applique aux opérations nommées, pas de façon indiscriminée à chaque RPC. |
| Results and cache hints | Les résultats ordinaires du noyau utilisent `complete` ; MRTR utilise `input_required`. Les résultats de discovery/list/read complétés et cacheables requièrent `ttlMs` et `cacheScope` ; tous les résultats ne sont pas cacheables. |
| Tasks | L'extension introduit `resultType: "task"`. Conservez-la plutôt que de forcer chaque réponse à `complete`. Utilisez get/update/cancel ; les opérations list/result supprimées ne sont pas des remplacements. |
| Notifications and streaming | Utilisez des abonnements POST-response opt-in pour les changements. Progress est serveur→client et limité à la requête. Pas de GET autonome ni de reprise/rejeu d'événements. |
| Logs | Préférez la journalisation du langage vers stderr et OpenTelemetry. La journalisation par protocole par requête reste un comportement de compatibilité déprécié, pas un nouvel exemple d'observabilité. |
| Authorization and schemas | Validez un issuer présent avant l'échange de code ; liez les identifiants à l'issuer ; préférez CIMD/pre-registration à DCR. Utilisez le support réel de JSON Schema 2020-12, y compris les références locales et la validation bornée. |
| Literal zero-match audit | Incompatible avec les traductions conservées, le rapport d'historique de migration requis/les mentions, les tests négatifs et les payloads de compatibilité intégrés valides. Signalez les correspondances brutes et classez chaque exception ; ne supprimez pas de tests utiles ni ne réécrivez l'histoire pour fabriquer un zéro. |

La déclaration du registre déprécié selon laquelle aucune fonctionnalité n'a été supprimée *sous
la politique de cycle de vie* n'annule pas les suppressions incompatibles dans le journal des modifications.
La spécification finale, pas le blog historique du candidat à la publication, prévaut.

## Support des SDK

Les notes de version ont été vérifiées plutôt que d'inférer le support du protocole à partir d'un numéro majeur.
Le plancher de support et la cible testée/figée du dépôt sont distincts.
Conserver les cibles actuelles requises par [AGENTS.md](../AGENTS.md), plutôt que
de rétrograder les exemples déjà migrés à une première release supportante.
Aucun exemple n'est LEGACY simplement parce qu'un compilateur local ou un miroir de paquets manque.

| SDK | Preuve de première prise en charge stable par une release | Cible existante du dépôt | Remarques |
| --- | --- | --- | --- |
| Python | [2.0.0](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.0.0) | 2.3.0 | Utilisez `MCPServer` et le moderne `Client` ; inspectez le trafic de discovery réel. |
| SDK modulaire TypeScript/JavaScript | [2.0.0 core](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/%40modelcontextprotocol%2Fcore%402.0.0) et packages modulaires correspondants | 2.4.0; Node adapter 2.1.2 | L'ancien adaptateur monolithique/legacy n'est pas la cible. Les packages ont des versions d'adaptateur indépendantes. |
| C# | [2.0.0](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.0.0) | 2.4.0, net10.0 | Vérifiez discovery/négociation par requête, pas seulement les références de package. |
| Java | [2.2.0](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) | 2.2.0 | Utilisez `io.modelcontextprotocol.modern`. Les notes de version indiquent explicitement que les extensions clients modernes ne sont pas encore prises en charge. |
| Spring AI | [Release de support 2.1.0 vérifiée](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) | 2.1.0 | Le `MODERN` explicite est présent dans les configurations serveur. La première release supportante n'est pas établie indépendamment. |
| Rust | [rmcp 3.0.0](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.0.0) | 3.12.1 | `serve()` seul sélectionne encore le lifecycle legacy ; utilisez le lifecycle de discovery explicite. |
| Inspector | [2.17.0 version stable actuelle](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) | 2.17.0 | La release inclut des correctifs de sécurité. Ne substituez pas un miroir plus ancien par défaut. |

## Inventaire des exemples et décisions

Les chemins avec des accolades énumèrent des dossiers frères, pas des projets supplémentaires non examinés.
`ok` signifie qu'aucune utilisation interdite active n'a été identifiée dans l'inventaire statique ; l'exécution
reste **NON VÉRIFIÉE** jusqu'à son enregistrement ci-dessous. Une version de SDK supportée n'est pas une
affirmation que chaque extension optionnelle est implémentée. Les manifests de test partagés héritent
du SDK de l'exemple propriétaire ; les exemples réservés aux SDK cloud ne sont pas des SDK serveur MCP.

| fichier/dossier | leçon | langue/SDK | fonctionnalités utilisées | statut (supprimé/déprécié/ok) | le SDK prend-il en charge 2026-07-28 ? (O/N + version) | décision (MIGRER / SUPPRIMER / LEGACY / CONSERVER) |
| --- | --- | --- | --- | --- | --- | --- |
| `02-Security/samples/cimd-dcr-auth` | Sécurité | SDK modulaire TypeScript | Modern HTTP, CIMD, vérifications d'issuer, compatibilité DCR explicite | ok | O, 2.4.0 | CONSERVER |
| `03-GettingStarted/01-first-server/solution/{dotnet,java,python,rust,typescript}` | Premier serveur | C#, Spring AI, Python, Rust, TypeScript | Discovery, outils, stdio/HTTP, metadata | ok | O, 2.4.0 / 2.1.0 with Java 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | CONSERVER |
| `03-GettingStarted/02-client/solution/{dotnet,java,python,rust,server,typescript}` | Client | C#, Java, Python, Rust, TypeScript | Discovery moderne et appels calculator | ok | O, 2.4.0 / 2.2.0 / 2.3.0 / 3.12.1 / 2.4.0 | CONSERVER |
| `03-GettingStarted/02-client/client_example_{csharp.cs,java.java,python.py,typescript.ts}` | Listes de clients | C#, Java, Python, TypeScript | Exemples clients modernes couverts par des suites | ok | O, owning suite pins | CONSERVER |
| `03-GettingStarted/02-client/client_example_rust.rs` | Liste de client orpheline | Rust | Legacy `serve()` and nonexistent sibling calculator path | supprimé | O, rmcp 3.12.1 supports replacement | SUPPRIMER : effectué dans la couche 2 ; duplicata de la solution Rust exécutable |
| `03-GettingStarted/03-llm-client/solution/{dotnet,java,python,rust,typescript}` | Client modèle | C#, Java, Python, Rust, TypeScript | Intégration de fournisseur direct et dispatch d'outils | ok | O, owning manifests use current targets | CONSERVER |
| `03-GettingStarted/04-vscode/solution` | VS Code | Configuration hôte | Lancer le calculateur local | ok | O, referenced modern servers; host support separate | CONSERVER |
| `03-GettingStarted/05-stdio-server/solution/{dotnet,python}` | Stdio | C#, Python | Transport local moderne | ok | O, 2.4.0 / 2.3.0 | CONSERVER |
| `03-GettingStarted/05-stdio-server/solution/typescript` | Stdio | TypeScript | Current modular server but obsolete package description | ok | O, 2.4.0 | MIGRER : corriger l'étiquette de spécification et vérifier l'exécutable. **Fait dans la couche 1 :** `package.json` description now says 2026-07-28; build, raw stdio wire and Inspector 2.17.0 vérifiés (voir résultats) |
| `03-GettingStarted/06-http-streaming/solution/{dotnet,python}` | Streamable HTTP | C#, Python | Request-scoped progress and stateless calls | ok | O, 2.4.0 / 2.3.0 | CONSERVER |
| `03-GettingStarted/06-http-streaming/solution/java/{calculator-client,calculator-server}` | Streamable HTTP | Java/Spring AI | Modern client, MODERN server, progress | ok | O, 2.2.0 / Spring AI 2.1.0 | CONSERVER |
| `03-GettingStarted/06-http-streaming/solution/rust/{calculator-httpclient,calculator-httpserver}` | Streamable HTTP | Rust | Explicit discovery, stateless HTTP | ok | O, 3.12.1 | CONSERVER |
| `03-GettingStarted/07-aitk/solution` | Toolkit assignment | Python listing | Calculator square-root tool | ok | O, referenced Python 2.3.0 solution | CONSERVER |
| `03-GettingStarted/10-advanced/code/{python,typescript}` | Advanced server | Python/TypeScript | Schemas and low-level tool handlers | ok | O, 2.3.0 / 2.4.0 | CONSERVER |
| `03-GettingStarted/11-simple-auth/code/basic/{python,typescript}` | Local bearer auth | Python/TypeScript | Protected modern endpoint | ok | O, 2.3.0 / 2.4.0 | CONSERVER |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/{python,typescript}` | JWT lab | JWT libraries, no MCP SDK | Token verification exercises | ok | O via accompanying modern auth samples; no standalone MCP dependency | CONSERVER |
| `03-GettingStarted/11-simple-auth/solution/{python,typescript}` | Scoped authentication | Python/TypeScript | JWT access tokens and modern tools | ok | O, 2.3.0 / 2.4.0 | CONSERVER |
| `03-GettingStarted/14-sampling/code/python` | Client-owned model requests | Python | MRTR embedding deprecated Sampling, provider callback, direct-LLM comparison | deprecated | O, 2.3.0; not an unsupported-SDK exception | SUPPRIMER : effectué dans la couche 2 ; remplacements direct-provider et elicitation liés |
| `03-GettingStarted/14-sampling/solution/python` | Affectation de la description du produit | Python | La même charge utile Sampling dépréciée via MRTR | déprécié | Y, 2.3.0 | SUPPRIMER : fait dans la couche 2 ; points d'apprentissage utiles conservés dans la note de remplacement |
| `03-GettingStarted/15-mcp-apps/{assignment/typescript/my-app,code/typescript/my-app,ext-apps/examples/basic-host}` | MCP Apps | TypeScript; ext-apps | Ressources UI, hôte sandboxé, appels d'outils d'application | ok | Y, core 2.4.0; ext-apps 2.0.4 | CONSERVER ; distinguer le nom de l'outil de l'application du RPC de base supprimé |
| `03-GettingStarted/15-mcp-apps/code/typescript` | Lanceur d'applications | Wrapper npm | Lancer un projet enfant | ok | Y via le manifeste enfant | CONSERVER |
| `03-GettingStarted/16-foundry-toolbox/python` | Foundry Toolbox | Python/SDK fournisseur | Découverte de la toolbox auprès d'un service externe | ok | Y, MCP 2.3.0; service en direct non vérifié | CONSERVER |
| `03-GettingStarted/samples/{csharp,java/calculator,javascript,python,rust,typescript}` | Calculatrices | Les six principaux langages | Outils, découverte, transports modernes | ok | Y, pins cibles actuels | CONSERVER |
| `03-GettingStarted/tests/{dotnet,javascript,python}` | Vérifications partagées | C#, Node, Python | Comportement moderne positif et assertions négatives sur méthodes supprimées | ok | Y, pins de l'exemple propriétaire | MIGRER uniquement les tests couplés aux exemples modifiés/supprimés ; conserver les assertions négatives |
| `04-PracticalImplementation/samples/csharp/{src/AppHost,src/Calculator,src/ServiceDefaults,tests}` | Déploiement pratique | C#/Aspire | HTTP moderne et paramètres par défaut du service | ok | Y, MCP 2.4.0; les projets d'infrastructure n'ont pas de dépendance MCP | CONSERVER |
| `04-PracticalImplementation/samples/java/containerapp` | Sécurité du contenu | Java/LangChain4j | Appels d'outils modernes et fournisseur de sécurité externe | ok | Y, client moderne configuré ; le fournisseur nécessite des identifiants | CONSERVER |
| `04-PracticalImplementation/samples/{javascript,typescript,python}` | Serveurs pratiques | JavaScript, TypeScript, Python | Outils/ressources/instructions modernes | ok | Y, 2.4.0 / 2.3.0 | CONSERVER |
| `04-PracticalImplementation/pagination` | Pagination | Python | Listing borné et curseurs | ok | Y, suite Python partagée 2.3.0 | CONSERVER |
| `05-AdvancedTopics/samples` and root requirements | Suite avancée partagée | Python | Handles explicites, élicitation MRTR, progression, fournisseur direct, transport par file d'attente | ok | Y, 2.3.0 | CONSERVER ; étendre la couverture linguistique séparément |
| `05-AdvancedTopics/mcp-root-contexts` | Contexte explicite | Suite Python partagée | Arguments/ressources explicites et handles autorisés, pas la capacité Roots | ok | Y, 2.3.0 | CONSERVER : déjà un remplacement utile |
| `05-AdvancedTopics/mcp-sampling` | Génération de fournisseur direct | Suite Python partagée | Provider Responses API, pas Sampling via protocole | ok | Y, 2.3.0 | CONSERVER : remplacement recommandé par le registre |
| `05-AdvancedTopics/mcp-oauth2-demo` | OAuth | Java/Spring AI | Serveur protégé MODERNE | ok | Y, 2.2.0 / 2.1.0 | CONSERVER |
| `05-AdvancedTopics/web-search-mcp` | Recherche Web | Suite Python partagée | Outils de recherche et appels directs au fournisseur | ok | Y, 2.3.0 | CONSERVER |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Intégration d'agent | Python/notebook | Pont MCP local et frontière cloud | ok | Y, pin partagé 2.3.0 ; service en direct non vérifié | CONSERVER |
| `05-AdvancedTopics/mcp-foundry-toolbox/{python,dotnet/Caller,dotnet/HostedAgent,dotnet/tests}` | Agent hébergé | SDKs fournisseur/agent | Approbation de toolbox externe et recherche d'outils | ok | Pas de SDK serveur MCP direct ; protocole externe non vérifié | CONSERVER, conserver explicitement les réserves sur la version du service |
| `06-CommunityContributions/samples/python` | Contribution CSV | Python | Outils modernes et entrée CSV bornée | ok | Y, 2.3.0 | CONSERVER |
| `07-LessonsfromEarlyAdoption/samples/python` | Scénarios d'adoption précoce | Python | Outils modernes et tests isolés du fournisseur | ok | Y, 2.3.0 | CONSERVER |
| `08-BestPractices/samples/python` | Meilleures pratiques | Python | Validation des outils, comportement borné, métadonnées modernes | ok | Y, 2.3.0 | CONSERVER |
| `08-BestPractices/reliability-sidecars/python` | Sidecar de fiabilité | Python, sans dépendance MCP | Reprises au niveau applicatif et idempotence | ok | Pas de SDK wire ; utilisable aux côtés de serveurs modernes | CONSERVER |
| `09-CaseStudy/docs-mcp/solution/python` | Récupération de documentation | Python | Outils modernes de documentation et plans d'étude | ok | Y, 2.3.0 | CONSERVER |
| `09-CaseStudy/docs-mcp/solution/scenario3` | Docs de l'éditeur | Configuration de l'hôte | Serveur externe dans VS Code | ok | Comportement de l'hôte/serveur externe non vérifié | CONSERVER |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/{lab2/code,lab3/code/weather_mcp,lab4/code/github_mcp_server}` and root pyproject | Laboratoires Workflow | Python | Outils navigateur/météo/GitHub, découverte, approbations explicites | ok | Y, 2.3.0 | CONSERVER |
| `11-MCPServerHandsOnLabs/solution` and requirements-test | Laboratoires Database/RAG | Python | Outils modernes, MRTR, appel de journalisation de protocole déprécié | déprécié | Y, 2.3.0 | MIGRER l'émission des logs vers stderr et mettre à jour les contrôles/docs dépendants. **Fait dans la couche 1 :** `sales_summary` journalise vers stderr via `logging` ; test wire, cinq README de laboratoire et `VALIDATION.md` mis à jour (voir résultats) |
| `00-Introduction`, `01-CoreConcepts`, `02-Security`, `03-GettingStarted`, `04-PracticalImplementation`, `05-AdvancedTopics`, `06-CommunityContributions`, `07-LessonsfromEarlyAdoption`, `08-BestPractices`, `09-CaseStudy`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit`, `11-MCPServerHandsOnLabs`, `12-tooling` Prose de leçon d'anglais | Curriculum | Documentation et extraits inline | Explications actuelles plus références historiques/de dépréciation | ok | Appliquer le tableau du SDK propriétaire aux extraits | MIGRER recommandations/navigation résiduelles seulement ; préserver des avertissements précis |
| `01-CoreConcepts/mcp-2026-07-28.md` | Ce qui a changé | Comparaison historique | Exemples volontaires avant/après du wire | ok | Pas un exemple ancien exécutable | CONSERVER ; ne jamais supprimer |
| `AUDIT_REPORT.md`, `REMEDIATION_REPORT.md`, `changelog.md` | Preuves historiques | Documentation | Révisions antérieures et limitations enregistrées | ok | Pas d'exemples exécutables | CONSERVER l'historique ; ajouter les résultats actuels |
| `translations/**`, `translated_images/**` | Curriculum généré | Copies générées | Références de protocole plus anciennes, y compris des leçons d'anglais déjà supprimées | références dépréciées/supprimées | Ne pas déduire le support du SDK à partir de la prose traduite | CONSERVER intact ; régénérer à partir des sources anglaises affectées |

Il n'y a pas d'exemples LEGACY confirmés d'un SDK non pris en charge dans cet inventaire initial.
Ne pas ajouter une bannière héritée fausse à un SDK moderne-capable parce que l'exécution échoue
sur cette machine. Le manque de prise en charge d'une fonctionnalité appartient au tableau des lacunes.

## Registre des suppressions

La couche 2 supprime les fichiers suivants de la base de la couche 1. Les chemins ci-dessous sont
des dossiers historiques, pas des liens vers des fichiers qui n'existent plus. La leçon protégée
what's-changed et les traductions générées restent inchangées.

| Zone réellement supprimée ou conservée | Raison | Ce qui la remplace |
| --- | --- | --- |
| DELETE `03-GettingStarted/02-client/client_example_rust.rs` | Cycle de vie hérité ; duplique le client Rust moderne exécutable et n'a pas d'entrée de manifeste/test indépendante ; référence un serveur frère inexistant | [Modern Rust solution](../03-GettingStarted/02-client/solution/rust/README.md) ; la leçon client conserve ce lien et ajoute une note de remplacement |
| DELETE `03-GettingStarted/14-sampling/code/python/{.env.example,README.md,client.py,provider.py,requirements.txt,server.py,server_direct_llm.py}` | Le transport MRTR est moderne mais Sampling reste déprécié ; la comparaison direct-provider duplique l'enseignement existant sur la génération | [Direct-provider model clients](../03-GettingStarted/03-llm-client/README.md), [direct generation](../05-AdvancedTopics/mcp-sampling/README.md), et [MRTR elicitation](../05-AdvancedTopics/mcp-protocol-features/README.md) |
| DELETE `03-GettingStarted/14-sampling/solution/README.md` and `solution/python/{.env.example,README.md,client.py,requirements.txt,server.py}` | L'affectation produit répète la même capacité dépréciée et dépend de l'aide-fournisseur supprimée | [Lesson replacement note](../03-GettingStarted/14-sampling/README.md) ; pas d'affectation dupliquée ni de lien d'exemple futur cassé |
| REMOVE tutorial sections and snippets from `03-GettingStarted/14-sampling/README.md` | L'ancien texte présentait incorrectement MRTR comme rendant Sampling actuel | Brève note de remplacement à la route existante, avec provider direct/élicitation actuelle et liens normatifs de dépréciation/changelog |
| DELETE `03-GettingStarted/tests/python/test_sampling.py`; replace only capability-independent protection checks | Les contrôles/catalogue spécifiques à l'exemple/fournisseur n'ont plus d'exemple propriétaire ; supprimer la protection de continuation non liée ferait régresser la couverture | [Test-only elicitation fixture](../../../03-GettingStarted/tests/python/mrtr_fixture.py), [MRTR regressions](../../../03-GettingStarted/tests/python/test_mrtr.py), et les [tests direct-provider](../../../03-GettingStarted/tests/python/test_llm.py) existants ; `test_auth.py` conserve le binding du sujet authentifié |
| Standalone Roots/Sampling lesson folder names in Module 05 | Non candidates à la suppression : le contenu enseigne déjà le contexte explicite/API directes | Conserver les remplacements actuels et clarifier les notes de dépréciation |
| Apps application tool named `ping` | Pas un RPC de base supprimé ; les noms ordinaires `tools/call` sont définis par l'application | Conserver la fonctionnalité Apps ; renommer ou clarifier uniquement si nécessaire pour éviter la confusion |

15 fichiers supprimés au total : la liste Rust, 13 fichiers code/documentation de la leçon-14
et le fichier de test Sampling. La route de la leçon reste une note courte.
Aucune version de SDK modifiée ; supprimer deux manifests obsolètes n'est pas un changement de version.

Les réparations de navigation entrantes couvrent la racine `README.md`, `study_guide.md`,
`03-GettingStarted/README.md`, les leçons client et advanced-server, la navigation Apps,
la documentation de test Python partagée, et l'entrée actuelle `changelog.md`.
Les mentions historiques de changelog/chemin d'audit restent comme historique, pas des
liens ou instructions actifs. `.github/samples.json` n'enregistre plus non plus
l'exemple supprimé, les extraits de documentation de vérification n'attendent plus de fences Python
dans la note de remplacement, et les régressions de sélection CI rejettent les roots retirés.

L'intégrité des continuations, l'expiration, le binding requête/appelant, et la relecture identique
restent couverts via l'élicitation SDK réelle. Le fixture réservé aux tests n'est pas un
nouvel exemple de lacune, un système d'approbation de production, ou un remplacement pour la couche 3.

## Carte du cursus

Les langages décrivent le code exécutable ou des extraits démontrés, pas des traductions.
Le Module 03 prend normalement en charge Python, TypeScript, C#, Java et Rust ; son calculateur JavaScript
est également un exemple de première classe. Le Module 05 est principalement Python plus OAuth Java
et agents hébergés Python/C#. Les omissions de langages ci-dessous ne sont pas des échecs de SDK.

| Module/leçon | Concepts | Langages ou forme |
| --- | --- | --- |
| 00 Introduction ; glossaire | Hôtes, clients, serveurs, terminologie | Conceptuel |
| 01 Concepts fondamentaux ; what's changed | Outils/ressources/instructions, métadonnées, découverte, diff historique | Extraits Python, JavaScript, C#, Java ; diagrammes de migration |
| 02 Sécurité ; contrôles de sécurité ; meilleures pratiques et pages de référence rapide | Frontières d'autorisation, injection de prompt, confiance, scopes | Concepts, échantillon TypeScript CIMD |
| 02 Azure Content Safety and implementation guide | Frontière de sécurité du fournisseur | Concepts liés à des exemples pratiques |
| 03.01 Premier serveur | Outils et transports | Python, TypeScript, C#, Java, Rust |
| 03.02 Client | Découverte, listing/appel d'outils | Python, TypeScript, C#, Java, Rust |
| 03.03 Client LLM | Intégration fournisseur directe détenue par le client | Python, TypeScript, C#, Java, Rust |
| 03.04 VS Code | Configuration de l'hôte | JSON et liens de serveur exécutable |
| 03.05 Stdio | Transport de processus local, discipline stderr | Python, TypeScript, C# |
| 03.06 Streaming HTTP | HTTP sans état, progression limitée à la requête | Python, C#, Java, Rust |
| 03.07 Toolkit | Expériences hôte/modèle | Assignment Python et guide hôte |
| 03.08 Testing | Assertions wire et mocks fournisseur | Suites Python, Node, C#, Java, Rust partagées |
| 03.09 Déploiement | Déploiement sans état et autorisation | Conceptuel |
| 03.10 Avancé | Outils bas niveau et validation | Python, TypeScript |
| 03.11 Auth simple | Tokens d'accès Bearer/JWT, scopes | Python, TypeScript |
| 03.12 Hôtes | Configuration spécifique à l'hôte | JSON et guide |
| 03.13 Inspector | Découverte d'outils, exécution, débogage | Commandes Inspector |
| 03.14 Note de remplacement Sampling | Pistes provider direct et élicitation ; tutoriel déprécié supprimé dans la couche 2 | Référence seulement ; pas de démo Sampling exécutable |
| 03.15 Apps | Ressource UI, outils, hôte sandboxé | TypeScript uniquement |
| 03.16 Foundry Toolbox | Outils de toolbox externes | Python ; cloud requis |
| 03.17 Noyau sans état | Découverte, métadonnées, handles explicites, listeners round-robin, indices de cache privé | Python, TypeScript, C# |
| 03.18 Entrée multi-round-trip | Élicitation, décisions utilisateur, état protégé, IDs de retry, limites de relecture | Python, TypeScript, C# |
| 03 Calculators | Implémentations d'outils, erreurs, vérifications wire modernes | Python, TypeScript, JavaScript, C#, Java, Rust |
| 04 Implémentation pratique ; pagination | Outils/ressources/instructions, sécurité du contenu, déploiement, pagination | Python, TypeScript, JavaScript, C#, Java ; pagination en Python |
| 05.01 Intégration | Frontières fournisseur | Python partagé |
| 05.02 Multimodal | Contenu typé image/audio/texte | Python partagé |
| 05.03 OAuth | MCP moderne protégé par OAuth | Java/Spring AI |
| 05.04 Contexte explicite | Arguments allowlistés, URI de ressource, handles expirants | Python partagé |
| 05.05 Routage | Routage d'application ; guide d'en-tête | Python partagé ; pas de passerelle d'en-tête exécutable |
| 05.06 Génération directe | API provider direct, budgets, gestion des échecs | Python partagé |
| 05.07 Scaling | Replicas and application state | Conceptual; no runnable round-robin example |
| 05.08 Security | Per-operation authorization | Python links and guidance |
| 05.09 Web search | Provider-backed tools | Python |
| 05.10 Real-time streaming | Bounded progress/cancellation | Shared Python; no runnable subscription example |
| 05.11 Real-time search | Context-aware queries | Shared Python |
| 05.12 Entra | Identity and authorization | Guidance; cloud boundary |
| 05.13 Foundry agent integration | MCP bridge and provider isolation | Python/notebook |
| 05.14 Context engineering | Context budgets and retrieval | Shared Python |
| 05.15 Custom transport | In-process queue carrying actual MCP messages | Python |
| 05.16 Protocol features | Discovery, MRTR elicitation, progress, cache hints | Shared Python |
| 05.17 Adversarial agents | Shared tools, opposing reasoning roles | Shared Python |
| 05.18 Hosted agent | Toolbox discovery, approvals, tool search | Python, C#; cloud required |
| 06 Community | Contribution design and bounded CSV tools | Python |
| 07 Early adoption; Microsoft servers | Scenario tradeoffs and host/service boundaries | Python scenarios and conceptual guidance |
| 08 Best practices; reliability sidecars | Validation, retries, idempotency, cancellation | Python |
| 09 Case-study index | Production patterns and caveats | Conceptual |
| 09 Azure DevOps/YouTube | External automation and write approval | Conceptual/external |
| 09 API Management | API-to-tool gateway | External/cloud guidance |
| 09 Docs MCP, scenarios 1-3 | Retrieval, study plans, editor integration | Python and host configuration |
| 09 Publora | Remote publishing and authorization | External service guidance |
| 09 Travel agents | Agent orchestration | External sample guidance |
| 10 Lab 1 | Models and hosts | Toolkit configuration |
| 10 Lab 2 | Browser tools and model client | Python |
| 10 Lab 3 | Weather server and Inspector | Python |
| 10 Lab 4 | Authorized GitHub/VS Code automation | Python |
| 11.00 Introduction | Database integration | Python shared retail solution |
| 11.01 Architecture | Repository/provider boundaries | Python shared retail solution |
| 11.02 Security | Store authorization and tenancy | Python shared retail solution |
| 11.03 Setup | Dependencies and local services | Python, SQL, containers |
| 11.04 Database | Schema, row security, vectors | SQL |
| 11.05 MCP server | Modern lifecycle and MRTR | Python |
| 11.06 Tools | Bounded retail queries | Python |
| 11.07 Semantic search | Embedding boundary and retrieval | Python, PostgreSQL/pgvector |
| 11.08 Testing | Protocol and database integration | Python |
| 11.09 VS Code | Local host configuration | JSON |
| 11.10 Deployment | Protected remote boundary | Guidance; local sample is stdio |
| 11.11 Monitoring | Application logs and metrics | Python; protocol logging needs migration |
| 11.12 Best practices | Authorization, failure handling, operations | Python shared solution |
| 12 Tooling; 12.01 Copilot app | Host setup and tool approval | Configuration and guidance |

## Analyse des lacunes

P1 concerne la correction fondamentale serveur/client et le remplacement du contenu pédagogique supprimé.
P2 concerne les extensions optionnelles, la profondeur opérationnelle et la parité linguistique supplémentaire.
P3 est une pédagogie supplémentaire. Les chemins proposés ne sont pas des liens tant qu'ils n'existent pas.
Une recherche dans l'ensemble du dépôt n'a trouvé aucun `subscriptions/listen` exécutable explicite,
`tasks/get`, `tasks/update`, `traceparent`, ou d'exercice JSON Schema `2020-12`.
La prise en charge implicite du SDK n'est pas la même chose qu'une leçon mettant en pratique cette fonctionnalité.

| concept | currently covered? (where) | gap | proposed sample | target module | languages | priority (P1/P2/P3) |
| --- | --- | --- | --- | --- | --- | --- |
| Stateless requests and explicit handles | [03.17](../03-GettingStarted/17-stateless-core/README.md), added in layer 3 | Closed for three languages; distributed persistence remains out of scope | Shared application store, explicit basket handle, two listeners, no affinity | 03 | Python, TypeScript, C# | P1 |
| Discovery and version selection | [03.17](../03-GettingStarted/17-stateless-core/README.md), added in layer 3 | Closed for three languages; exact Python pins verified in CI | Real STDIO discovery, unsupported opening-version errors, HTTP recovery, modern-only SDK clients | 03 | Python, TypeScript, C# | P1 |
| MRTR elicitation | [03.18](../03-GettingStarted/18-multi-round-trip/README.md), added in layer 3 | Closed for three languages; exact Python pins verified in CI | Non-sensitive user input, accept/decline/cancel, protected state, exact echo and fresh IDs | 03 | Python, TypeScript, C# | P1 |
| Roots replacement | [03.17](../03-GettingStarted/17-stateless-core/README.md), added in layer 3 | Closed for three languages | Allowlisted document keys as ordinary arguments; no arbitrary paths or Roots capability | 03 | Python, TypeScript, C# | P1 |
| Sampling replacement | Direct provider clients in 03.03; generation in 05.06; [replacement note](../03-GettingStarted/14-sampling/README.md) | Closed by reuse and new cross-language user-input/context links | No duplicate Sampling payload sample; MRTR doesn't undeprecate Sampling | 03 and 05 | Existing Python, TypeScript, C#, Java, Rust clients | P1 |
| Change subscriptions | Prose in protocol/streaming lessons | No runnable opt-in stream, acknowledgement, notification tagging, disconnect cleanup | `mcp-subscriptions` | 05 | Python, TypeScript, C# after source verification | P2 |
| Tasks extension | Core-concepts and migration lesson prose | No runnable durable task/get/update/cancel lifecycle | `mcp-tasks` with explicit extension negotiation and terminal errors | 05 | Python, TypeScript, C# after source verification; Java 2.2 modern client extension gap confirmed | P2 |
| MCP Apps | Runnable TypeScript server/host in 03.15 | Python/C# parity and host matrix | Extend existing lesson, not another TypeScript copy | 03.15 | Python, C# only if extension SDK APIs verified | P2 |
| Cache scope and routing headers | [03.17](../03-GettingStarted/17-stateless-core/README.md) gateway and wire checks | Header consistency/private zero-TTL hints covered; cache-hit isolation still deferred | No cache implementation or claim of tested cache reuse | 03/05 | Python, TypeScript, C# | P2 |
| OpenTelemetry and stderr | Stderr loggers and monitoring prose | No trace-context propagation exercise; retail still emits deprecated protocol logs | `mcp-observability`, explicit `_meta` context plus stderr capture | 05 | Python, TypeScript, C# after source verification | P2 |
| Authorization hardening | TypeScript CIMD sample and issuer tests | Additional language parity; external auth service cannot be assumed tested | Extend existing auth lesson rather than duplicate it | 02 | Python, C# after verified auth SDK support | P2 |
| Full JSON Schema 2020-12 | Ordinary generated schemas | No focused `$defs`/`$ref`/composition and non-object output demonstration | `mcp-json-schema` with local-only reference resolution and validation bounds | 05 | Python, TypeScript, C# after source verification | P2 |
| Before/after migration | Protected 01 what's-changed lesson | No runnable side-by-side migration diff | Add annotated diff to existing lesson after replacement examples are proven | 01 | Python first; do not revive legacy recommendations | P3 |

## Verification plan and evidence

**Inventory completed:** full tracked-file scan, SDK manifests, English topic map,
official specification comparison, and release-note support checks.
**Layer 1 execution evidence:** recorded in
[Résultats de la couche 1](#layer-1-outcomes-migration-pr). Les échantillons que la couche 1 n'a pas
modifiés n'ont pas été réexécutés, et les précédentes affirmations de tests du dépôt ne sont pas des
preuves récentes.

La découverte initiale de l'environnement n'a trouvé qu'un lanceur Python du Windows Store, pas de
commandes Node/npm/Java/Maven/Rust sur le PATH, et un lanceur .NET sans SDK installé rapporté.
La tentative d'inventaire Python n'a pas démarré un processus Python et
a été arrêtée ; l'inventaire achevé a utilisé PowerShell/.NET à la place.
Essayez le provisionnement d'outils isolés après des échecs concrets d'outils manquants, sans
modifier les paramètres de machine partagée. Ne pas imputer un runtime indisponible à un
sandbox ou étiqueter à tort l'échantillon comme LEGACY.

Pour chaque échantillon modifié/nouveau, consigner : exact SDK/runtime, build/test command,
code de sortie, erreurs protocole/version, métadonnées de requête, `resultType`, indices de cache,
ses fonctionnalités exposées, et résultat d'Inspector 2.17.0. Échouer en cas d'avertissements de dépréciation.
Pour le HTTP brut, valider les en-têtes requis et l'absence d'état de session du protocole.
Simuler les frontières du fournisseur uniquement dans les tests ; rapporter séparément les vérifications sur fournisseurs en direct.
Nettoyer chaque processus démarré pour la vérification.

Exécuter la validation locale des cibles de lien et des fragments pour l'anglais et les traductions,
en séparant les échecs de traduction préexistants des régressions. Les fichiers de traduction
ne peuvent pas être réparés manuellement. La disponibilité des liens externes est une vérification réseau distincte
; un grep Markdown syntaxique uniquement n'est pas un vérificateur de liens.
Ne pas prétendre à zéro liens cassés tant qu'une catégorie reste non vérifiée ou en échec.

## Layer 1 outcomes (migration PR)

Date: 2026-12-04. Branche `leestott-migrate-samples-mcp-2026-07-28`.

### Modifications apportées

| Chemin | Changement | Raison |
| --- | --- | --- |
| `11-MCPServerHandsOnLabs/solution/server.py` | `sales_summary` journalise `sales_summary row_count=<n>` via Python `logging` (stderr) au lieu de `ctx.session.send_log_message` | La capacité Logging du protocole est dépréciée le 2026-07-28 ; l'assistant SDK a levé `MCPDeprecationWarning` (4 avertissements dans l'exécution de référence) |
| `11-MCPServerHandsOnLabs/solution/tests/stdio_server.py` | Appelle `logging.basicConfig(level=logging.INFO)` dans le point d'entrée du serveur de test | Rendre la ligne stderr observable dans le test wire |
| `11-MCPServerHandsOnLabs/solution/tests/test_stdio.py` | Le fixture `wire` capture stderr ; `test_wire_mrtr_and_stderr_logging` affirme l'absence de `notifications/message` même avec `io.modelcontextprotocol/logLevel: info`, affirme la ligne stderr, et affirme que la nouvelle tentative n'envoie aucune notification de log | Remplace l'affirmation selon laquelle une notification de log du protocole arrive |
| `11-MCPServerHandsOnLabs/{README.md,01-Architecture,05-MCP-Server,08-Testing,11-Monitoring}/README.md` | Le texte de la leçon indique désormais que les logs opérateur vont vers stderr et que les notifications de log du protocole ne sont pas émises ; `08-Testing` montre une commande pytest `-W error` | Maintenir les leçons en anglais cohérentes avec le code |
| `11-MCPServerHandsOnLabs/solution/VALIDATION.md` | Lignes mises à jour plus une sous-section "2026-12-04 re-validation" | Consigner l'écart et les preuves |
| `03-GettingStarted/05-stdio-server/solution/typescript/package.json` | `description` indique 2026-07-28 (était 2025-11-25) | Étiquette obsolète ; le code utilisait déjà `serveStdio` avec `legacy: "reject"` |
| `changelog.md` | Nouvelle entrée "4 décembre 2026" | Convention du dépôt pour changements significatifs |

### Mises à jour des versions SDK

Aucune. Chaque manifeste correspond déjà aux verrous cibles d'AGENTS.md (Python `mcp`
2.3.0, TypeScript 2.4.0 avec Node adapter 2.1.2, C# 2.4.0 sur net10.0, Java SDK
2.2.0 avec Spring AI 2.1.0, `rmcp` 3.12.1, Inspector 2.17.0). 
Les planchers de support dans le tableau SDK ci-dessus sont rapportés séparément et rien n'a été rétrogradé.

### Points d'entrée vérifiés (revue statique, pas de changement nécessaire)

| Domaine | Preuve | Résultat |
| --- | --- | --- |
| TypeScript/JavaScript clients | `versionNegotiation` verrouillé au 2026-07-28 | Moderne ; pas de changement |
| TypeScript/JavaScript serveurs stdio | `serveStdio(..., { legacy: "reject" })` | Moderne ; pas de changement |
| TypeScript/JavaScript HTTP servers | `createMcpHandler` transport par requête | Moderne ; pas de changement |
| C# | Chaque client définit `McpClientOptions { ProtocolVersion = "2026-07-28" }` ; les serveurs HTTP utilisent `WithHttpTransport(o => o.Stateless = true)` | Moderne ; pas de changement |
| Java | Chaque import est `io.modelcontextprotocol.modern.*` ; les serveurs Spring AI sélectionnent `MODERN` | Moderne ; pas de changement |
| Rust stdio servers (`01-first-server/solution/rust`, `samples/rust`) | Ils appellent `.serve(stdio())` mais remplacent `supported_protocol_versions()` par `[V_2026_07_28]` uniquement. Dans rmcp 3.12.1 `serve_server_with_ct_inner` répond `server/discover`, accepte la première requête avec le `_meta` inline complet, et rejette `initialize` parce que `negotiate_protocol_version` ne trouve aucune version avec une poignée de main. La mise en garde d'inventaire concernant `serve()` s'applique au côté client. | Moderne d'après la lecture du code source ; **NON VÉRIFIÉ par exécution** (aucune toolchain Rust provisionnée ; aucun fichier Rust changé) |
| Python `docs_client.py` | Par défaut c'est `PROTOCOL_VERSION` avec un vrai `send_discover`; `--legacy-server` est facultatif pour un point de terminaison externe explicite, affiche un avis sur stderr et est rejeté pour la démo fournie | Option de compatibilité intentionnelle ; aucun changement |
| Python `ClientSession(*streams)` in `05-AdvancedTopics/samples/queue_transport.py` | Exécuté avec `python -W error` : discovery lists 2026-07-28, `tools/list` et `tools/call` réussissent, exit 0 | Moderne ; aucun changement |
| Orphelin `client_example_rust.rs`, dossiers d'échantillonnage lesson-14 | Non modifié | Appartiennent à la couche de suppression |

### Preuves de validation

Les environnements d'exécution hôtes ont été provisionnés dans un dossier de session isolé ; aucun
environnement partagé n'a été modifié. Python 3.13.17 (official NuGet package), Node 26.14.0
(SHA-256 vérifié par rapport au `SHASUMS256.txt` officiel) et npm 11.21.3.

| Vérification | Commande (depuis le répertoire indiqué) | Résultat |
| --- | --- | --- |
| État de référence des labs avant la correction | `pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning` dans `11-MCPServerHandsOnLabs/solution` | 39 réussis, 1 ignoré, 4 `MCPDeprecationWarning` de `server.py:99` |
| Le filtre détecte l'ancien code | Même commande avec l'ancien `server.py` restauré | 4 échoués |
| Labs après la correction | Même commande | 39 réussis, 1 ignoré, aucun avertissement (exécution finale 2026-12-04 16:42 UTC) |
| Installation et compilation des labs (`.github/samples.json`) | `pip check`; `python -m compileall -q .` | Aucune dépendance cassée ; sortie 0 |
| Compilation TypeScript stdio | `npm ci` puis `npm run build` dans `03-GettingStarted/05-stdio-server/solution/typescript` | Sortie 0 |
| TypeScript stdio wire | JSON-RPC brut sur stdio | `server/discover` renvoie `resultType: "complete"` avec `supportedVersions: ["2026-07-28"]` ; `tools/list` et `tools/call` réussissent ; `ping` et `initialize` renvoient -32601 ; stdout est du JSON-RPC pur |
| Inspector stdio TypeScript | Inspector 2.17.0 CLI, `--protocol-era modern`, `tools/list` et `tools/call` | Réussi |
| Exemple de transport en file d'attente | `python -W error queue_transport.py` dans `05-AdvancedTopics/samples` | Sortie 0 |
| Lint Markdown | `markdownlint-cli2` sur les 7 fichiers Markdown modifiés, comparé à la base | 351 problèmes avant et après ; pas de nouveaux problèmes (tous préexistants, principalement MD013/MD022/MD032 dans d'anciennes entrées `changelog.md`) |
| Liens locaux et fragments | Script sur les 7 fichiers Markdown modifiés | 80 liens locaux vérifiés, 0 manquants, 0 fragments erronés |

### ÉLÉMENTS NON VÉRIFIÉS et blocages

- **Tests de base de données des labs.** Un test est ignoré parce que `TEST_DATABASE_URL` n'est pas défini. Aucun PostgreSQL/pgvector en direct n'était disponible.
- **Verrou local `httpx2`.** `requirements-test.txt` verrouille sur 2.17.0 ; l'unique index accessible (un proxy de paquets Microsoft obsolète) plafonne à 2.16.2 et `files.pythonhosted.org` échoue lors de la poignée de main TLS depuis cet hôte. La suite locale des labs a été exécutée avec 2.16.2. Aucune option de contournement TLS et aucune installation globale n'ont été utilisées. **Mise à jour CI en amont signalée par le coordinateur :** [tâche labs Linux couche 1](https://github.com/microsoft/mcp-for-beginners/actions/runs/47380283122/job/145206990877) a installé exact `mcp==2.3.0` et `httpx2==2.17.0` ; `python -m pytest -q` a renvoyé `39 passed, 1 skipped in 3.00s` à `2026-12-04T16:51:34.6614726Z`. Cela résout l'exécution hors ligne des labs avec verrou strict dans CI, pas la limitation du miroir local.
- **Inspector pour le serveur des labs.** Non relancé pour ce changement ; l'exécution enregistrée antérieure se trouve dans `VALIDATION.md`. Le test de liaison stdio met en évidence le même comportement.
- **Mode web d'Inspector.** Inspector 2.17.0 utilise par défaut l'ère du protocole legacy, donc les exécutions CLI ad hoc contre des serveurs uniquement modernes sont rejetées à moins que `--protocol-era modern` soit passé. Les scripts `npm run inspector` existants et les README n'ont pas été modifiés ; les utilisateurs sélectionnent l'ère moderne dans l'interface. Enregistré uniquement comme observation.
- **Verrouillage de version stdio TypeScript.** `serveStdio` verrouille la connexion sur la version de la première requête. Un `protocolVersion` invalide en tant que première requête renvoie -32022, mais une version différente après une première requête valide n'est pas rejetée. Cela correspond à la note de migration du TypeScript SDK 2.4.0 et n'est pas un défaut dans l'exemple.
- **Non exécuté dans la couche 1 :** les exemples Java, C# et Rust (aucun JDK/Maven, .NET SDK ou chaîne d'outils Rust provisionné, et aucun de ces codes n'a été modifié), ainsi que les suites d'exemples que la couche 1 n'a pas touchées. Ne considérez pas cela comme des lacunes de prise en charge ou un statut LEGACY.
- **Référence des liens du dépôt (signalée par le coordinateur).** 8,375 tracked Markdown files and 36,470 local-target candidates were examined, with 56 inline-code false positives filtered. Missing local targets: Anglais 0, traductions générées 2,413 (par exemple `translations/ar/01-CoreConcepts/README.md:71` à `./mcp-2026-07-28-release-candidate.md`, et `translations/ar/02-Security/README.md:492` à `./mcp-security-best-practices-2025.md`). These predate this work and cannot be edited by hand. External HTTP links (54,630 occurrences) and 973 fragment-bearing links were not checked, so a repository-wide "zero broken links" claim is not made.

### Exceptions grep classifiées

Un grep à correspondance zéro littérale n'est intentionnellement pas produit. Les occurrences restantes en dehors
de la leçon de migration protégée sont :

- Assertions négatives selon lesquelles `Mcp-Session-Id` est absent : `03-GettingStarted/tests/*`, `02-Security/samples/cimd-dcr-auth/test/server.test.ts`, `05-AdvancedTopics/tests/test_advanced.py`, `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/.../test_protocol.py`, `09-CaseStudy/docs-mcp/.../test_scenarios.py`, et les tests Java et Rust.
- `05-AdvancedTopics/tests/test_advanced.py:195`, qui affirme que `ping` et `logging/setLevel` sont rejetés.
- Texte `2025-11-25` historique ou explicatif dans `01-CoreConcepts/mcp-2026-07-28.md`, `01-CoreConcepts/README.md`, `08-BestPractices/README.md`, `changelog.md`, `AUDIT_REPORT.md` et `05-AdvancedTopics/mcp-foundry-toolbox/README.md`.
- Les `sampling_callback` et `03-GettingStarted/tests/python/test_sampling.py` de la leçon 14 étaient présents à la couche 1 ; tous deux sont supprimés dans la couche 2.
- Tout le contenu `translations/`, qui est régénéré plutôt que modifié.

### Fichiers anglais nécessitant une régénération des traductions

Seul le Markdown est traduit. `translations/` n'a pas été modifié.

- `11-MCPServerHandsOnLabs/README.md`
- `11-MCPServerHandsOnLabs/01-Architecture/README.md`
- `11-MCPServerHandsOnLabs/05-MCP-Server/README.md`
- `11-MCPServerHandsOnLabs/08-Testing/README.md`
- `11-MCPServerHandsOnLabs/11-Monitoring/README.md`
- `11-MCPServerHandsOnLabs/solution/VALIDATION.md`
- `changelog.md`

Modifications non liées au Markdown (`server.py`, `tests/stdio_server.py`, `tests/test_stdio.py`,
`package.json`) et ce rapport de travail n'ont pas besoin d'être régénérés.

## Résultats de la couche 2 (PR de suppression)

Date: 2026-12-04. Branche `leestott-mcp-invalid-sample-removals`.
Base: `leestott-migrate-samples-mcp-2026-07-28` at
`1b97fd49ed6dfffbc6413ac81d1bd95d509f9261`.

Le [registre de suppression](#removal-ledger) enregistre chaque suppression effective et son
remplacement. Pas de mise à jour du SDK, pas de nouvel exemple de curriculum, ni de modification manuelle des traductions.

### Preuves de validation pour les suppressions

Environnement d'exécution local: CPython isolé 3.13.17; MCP 2.3.0, pytest 9.2.0,
PyJWT 2.15.1, python-dotenv 1.2.2, OpenAI **3.60.0**, et httpx2 **2.16.2**.
La version du fournisseur est un substitut de diagnostic, pas la
verrouillage OpenAI 3.61.0 ; voir la limitation ci-dessous. Aucun manifeste n'a été rétrogradé.
Node 26.14.0 exécute directement le lanceur Inspector 2.17.0 mis en cache, avec
`MCP_CATALOG_PATH` limité aux artefacts de session plutôt qu'au répertoire personnel de l'utilisateur.
Toutes les commandes ci-dessous sont exécutées depuis la racine du dépôt sauf indication contraire.

| Vérification | Commande ou preuve | Résultat |
| --- | --- | --- |
| Régressions ciblées de continuation/auth | `python -m pytest -q -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning 03-GettingStarted/tests/python/test_mrtr.py 03-GettingStarted/tests/python/test_auth.py --tb=short` | 11 passés en 4.20s ; aucun avertissement |
| Suite Python survivante du Module 03 | Mêmes indicateurs d'avertissement avec `03-GettingStarted/tests/python 03-GettingStarted/samples/python --tb=short` | 47 passés en 39.72s ; SDK réel stdio/HTTP, frontière direct-provider simulée, aucun avertissement |
| Collecte, dépendances, syntaxe | `python -m pytest -q --collect-only 03-GettingStarted/tests/python 03-GettingStarted/samples/python`; `python -m pip check`; `python -m compileall -q 03-GettingStarted` | 47 collectés ; pas de dépendances cassées ; sortie 0 |
| Sélection de suites et registre | `python -m unittest discover -s .github/scripts -p "test_*.py" -v`; `python .github/scripts/samples_ci.py --full --report <session-artifact>` | 51 passés ; 30 racines de suite exécutables sélectionnées ; aucune racine d'exemple retirée |
| Remplacement MRTR actuel existant | `python -W error 05-AdvancedTopics/samples/advanced_client.py` | Sortie 0 ; `Protocol: 2026-07-28 complete`, sept outils, résultats de ressources/invites, `beginner brief about weather`, trois observations |
| Inspector, fixture réservée aux tests | `node $Inspector --cli --protocol-era modern --transport stdio --method tools/list $Python 03-GettingStarted/tests/python/mrtr_fixture.py`; répéter avec `--method tools/call --tool-name list_records` | Énumère `record` et `list_records` ; renvoie une liste vide, `isError: false` ; sortie 0 |
| Inspector, serveur MRTR survivant | Même commande `tools/list` avec `05-AdvancedTopics/samples/advanced_server.py` | Sept outils actuels ; sortie 0. L'élicitation interactive a été effectuée par le client/tests SDK, pas par cet appel CLI |
| Tous les liens locaux et ancres en anglais | Lecture seule `md_link_audit.py --english` de la session de la couche 1, avec rapport JSON dans cette session | 177 fichiers Markdown en anglais, 1,696 liens locaux, 0 cibles manquantes, 0 fragments erronés ; 1,061 liens externes non récupérés |
| Cibles locales de tout le dépôt | Audit PowerShell en ligne/de référence du coordinateur, après mise en scène des suppressions | 8,372 fichiers Markdown, 36,370 destinations locales candidates, anglais 0 manquants ; traductions générées 2,468 manquantes |
| Fichiers protégés et suppressions | `git diff --cached --exit-code` pour les traductions, les images traduites, la leçon what's-changed, et les deux leçons de remplacement du Module 05 ; vérifications d'existence sur le système de fichiers pour tous les chemins supprimés | Contenu protégé inchangé ; cibles supprimées absentes |

Couverture conservée : les `input_required` intermédiaires et les résultats complets, découverte,
indications de cache, erreurs de version non prises en charge, absence de capacité d'élicitation,
état altéré/expiré, arguments modifiés, réutilisation d'outil inappropriée, authentifié
liaison de sujet, entrée acceptée/refusée/annulée, et rejeu identique.
Les tentatives brutes de réautorisation utilisent désormais de nouveaux IDs JSON-RPC. Les assertions négatives existantes
sur le réseau concernant les en-têtes/méthodes supprimés restent intactes.

### Limites restantes pour les suppressions

- **Le lint Markdown n'est pas propre.** Le `markdownlint-cli2` par défaut sur les dix
  fichiers Markdown modifiés signale 757 problèmes contre 747 à la base de la couche 1.
  Seul MD013 (longueur de ligne de 80 colonnes) apparaît sur les lignes ajoutées, principalement
  dans les tableaux requis d'inventaire/preuves ; aucune nouvelle violation de règle non liée à la longueur.
  Le dépôt demande des longueurs raisonnables, pas une limite stricte. Le formatage existant
  n'a pas été réécrit dans le cadre de cette couche de suppression.
- **Ensemble exact des dépendances locales : NON VÉRIFIÉ.** Le proxy de paquets configuré
  n'inclut OpenAI que jusqu'à 3.60.0, donc l'installation de la
  dépendance `openai==3.61.0` échoue. L'accès direct à PyPI échoue lors de la poignée de main TLS vers
  `files.pythonhosted.org`. La série de 47 tests utilise OpenAI 3.60.0 de diagnostic ;
  elle n'établit pas le verrouillage exact du fournisseur. Aucun contournement TLS non sécurisé,
  changement de paramètre de machine partagée, ni changement du verrouillage du dépôt n'a été utilisé.
- **Les traductions générées nécessitent une régénération.** Les 2,468 cibles locales manquantes
  comprennent la base de 2,413 cibles plus **55 nouveaux liens périmés** :
  `translations/<language>/03-GettingStarted/02-client/README.md` référence encore
  vers `../../../../03-GettingStarted/02-client/client_example_rust.rs`.
  Le code source client anglais pointe désormais vers la solution exécutable. Régénérez
  les 55 homologues plutôt que de les modifier manuellement ou de conserver un faux shim de code.
- **Portée des liens.** L'audit regex de tout le dépôt ne récupère pas ses 54,491
  candidats de liens externes ni ne valide ses 981 candidats contenant des fragments.
  L'audit anglais séparé valide les fragments Markdown locaux, pas tous
  les ancres traduites ni un site rendu complet. Les nombres de candidats diffèrent de
  l'audit initial car les faux positifs d'inline-code sont filtrés plus tôt.
  Il s'agit de zéro référence locale anglaise cassée, pas d'un zéro à l'échelle du dépôt.
- **Environnements d'exécution d'exemples inchangés.** Rust, Java et C# n'ont pas été exécutés localement ;
  aucun SDK correspondant n'est installé et leur source n'a pas été modifiée.
  Les appels au fournisseur en direct et l'autorisation cloud restent **NON VÉRIFIÉS** sans
  identifiants. La nouvelle fixture est réservée aux tests, ce n'est pas une nouvelle leçon déployable.
- **La recherche littérale zero-grep n'est pas revendiquée intentionnellement.** Mots de fonctionnalité supprimés
  survivent dans les tests négatifs, les archives historiques, les explications de dépréciation,
  la leçon protégée what's-changed, les traductions immuables, et le nom de l'outil Apps
  tool name. Les implémentations actives lesson-14 Sampling ont été supprimées ; les noms
  n'ont pas été obscurcis pour fabriquer un compte nul.

### Sources anglaises pour la régénération de la couche 2

Régénérez ces sources anglaises modifiées dans les langues générées listées
below; don't hand-edit translated files:

- `README.md`
- `study_guide.md`
- `changelog.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/02-client/README.md`
- `03-GettingStarted/10-advanced/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/15-mcp-apps/README.md`
- `03-GettingStarted/tests/python/README.md`

Réconciliez ou supprimez les homologues générés obsolètes de ces sources supprimées
through the translation workflow:

- `03-GettingStarted/14-sampling/code/python/README.md`
- `03-GettingStarted/14-sampling/solution/README.md`
- `03-GettingStarted/14-sampling/solution/python/README.md`

Ce rapport de travail et les fichiers de fixture/configuration/test non Markdown ne
need translation regeneration. Existing generated links can remain stale
until that workflow runs; they aren't disguised as fixed in this PR.

### Translation cleanup request: blocked

Un suivi a demandé la suppression des traductions obsolètes. Une vérification des chemins suivis
found **165 genuinely orphaned translated files**: the three deleted English
README paths above each have counterparts in all 55 generated languages.
Les 55 README racine traduits de lesson-14 ont toujours une source anglaise (désormais
the replacement note), as do the 55 client lessons containing stale Rust
links. Those 110 files need regeneration, not whole-file deletion.

Le flux de travail Co-op Translator documenté n'est pas présent sur cette branche :
`.github/workflows/` contient uniquement `samples-ci.yml`. La liste des workflows active du dépôt
workflow list also has no translation/cleanup workflow. Consequently,
le nettoyage automatisé n'a pas pu être exécuté. Aucune modification manuelle de fichiers générés ou
deletion-script workaround was used. Repository maintainers need to restore
le processus de traduction approuvé pour réconcilier les 165 fichiers orphelins et
regenerate the affected sources; this PR doesn't claim that happened.

## Layer 3 outcomes (feature PR)

Date: 2026-12-04. New samples use the existing repository target pins rather
than downgrading to first-support floors. No generated translations are edited.

### Stateless core sample

Added [03.17](../03-GettingStarted/17-stateless-core/README.md) with Python,
TypeScript, and C# servers and SDK clients. Two independent HTTP listeners
share a bounded in-process store; a third listener forwards round-robin.
This proves cross-listener handles, not separate-process durable storage.
All listeners are loopback-only. Public teaching credentials aren't real
authentication, and `clientInfo` never supplies the owner.

| Implémentation | Nouveaux pins | Preuves de build/exécution | Inspector 2.17.0, STDIO moderne |
| --- | --- | --- | --- |
| Python | mcp 2.3.0; uvicorn 0.54.0; httpx2 2.17.0 | Cinq tests ont réussi sur Python 3.13.17 avec `-W error`; httpx2 local était 2.16.2, donc la validation HTTP à pin exact est **NON VÉRIFIÉE** | `tools/list` et `tools/call create_basket` ont réussi dans le même environnement de diagnostic |
| TypeScript | modular client/server/core 2.4.0; node adapter 2.1.2; zod 4.6.7; TypeScript 6.0.3 | `npm run build`; cinq tests ont réussi sur Node 26.14.0 | `tools/list` et `tools/call create_basket` ont réussi |
| C# | ModelContextProtocol / AspNetCore 2.4.0; net10.0 | Build SDK 10.0.404 : zéro avertissement/erreur ; cinq tests réussis | `tools/list` et `tools/call create_basket` ont réussi |

Commands are in each language README. The common standard-library test driver
executes actual SDK implementations and records actual SDK-client HTTP
traffic. It verifies discovery, metadata on every request, matching routing
headers, `complete`, private/zero-TTL tool-list hints, stable tool ordering,
unsupported version (`-32022`), missing metadata (`-32602`), named-header
mismatch (`-32020`), cross-replica continuation, wrong-owner denial, disallowed
document keys, idempotent additions, and local HTTP boundary rejection.
Fresh STDIO processes exercise opening-version rejection independently.

Review identified a TypeScript gateway bug masked by the test recorder's
header normalization. Direct chunked requests reproduced HTTP 500 before
the fix. The gateway now removes the incoming `Transfer-Encoding` header
alongside `Content-Length` before forwarding its buffered body with `fetch`.
The shared cross-replica test sends real chunked creation and continuation
requests directly through all three gateways, without the recorder.

Python exact-pin restore failed against the configured proxy because it stops
at httpx2 2.16.2. A secure retry against PyPI located 2.17.0 but failed the TLS
handshake to files.pythonhosted.org. Pins were not lowered and TLS verification
was not disabled. Exact-pin CI subsequently passed, as recorded below. Inspector's C# shutdown logs
include cancellation of its automatic subscription; commands exit zero.
This isn't a deprecation warning or a tested subscriptions lesson.

### Multi-round-trip sample

Added [03.18](../03-GettingStarted/18-multi-round-trip/README.md) in the same three
languages with the same SDK/runtime pins. The read-only `preview_note` tool
requests a non-sensitive style choice. Python/TypeScript show explicit retries;
C# uses the SDK's input handler. All clients wait for a decision.

| Implémentation | Protection d'état et gestion des capacités | Preuves de build/exécution | Inspector 2.17.0 |
| --- | --- | --- | --- |
| Python | SDK `RequestStateSecurity`, random key, caller/request binding, ten-minute TTL; explicit form-capability gate | Cinq tests ont réussi avec `-W error`; httpx2 local 2.16.2 signifie que la validation exacte 2.17.0 est **NON VÉRIFIÉE** | La découverte STDIO moderne et `tools/list` ont réussi |
| TypeScript | SDK signed codec, random key, caller/method binding, checked tool/topic, TTL; SDK gates each new input request | Build réussi; cinq tests réussis | La découverte STDIO moderne et `tools/list` ont réussi |
| C# | Ephemeral time-limited data protection, caller/method/tool/topic binding; explicit capability exception | Build : zéro avertissement/erreur ; cinq tests réussis | La découverte STDIO moderne et `tools/list` ont réussi |

La couverture inclut les résultats bruts `input_required` et `complete`, la capacité de formulaire manquante/URL uniquement,
form capability, re-prompt capability checks, accept/decline/cancel, invalid
style, missing answer, modified state, expiry, different caller/topic, and
safe replay of the read-only preview. Actual SDK clients are exercised over
STDIO and HTTP, including decline/cancel/unrecognized input. Recorded HTTP
traffic proves fresh retry IDs, exact state echo, unchanged arguments,
`inputResponses`, form capabilities, metadata, and routing headers.
The Inspector runs establish discovery only, **not** interactive completion.

Python and C# reject missing form capability on every tool call. TypeScript
gates a new input request; a complete result after an existing answer doesn't
need another input capability check. No language treats state integrity as
single-use enforcement. TypeScript tokens are signed, not encrypted. All keys
are process-local; no production identity, durable nonce store, distributed
key service, or external provider is claimed tested.

### Remaining gaps and validation boundaries

- P1 implementation and primary-language parity are present. Python exact
  dependency execution remains a local environment blocker, not an SDK gap;
  exact-pin Linux CI for both new Python samples subsequently passed.
  Layer 2's Linux CI separately installed mcp 2.3.0 and passed 47 shared tests
  ([run 47383895934](https://github.com/microsoft/mcp-for-beginners/actions/runs/47383895934));
  that isn't evidence for these new samples or httpx2 2.17.0.
- P2 abonnements, Tasks, propagation OpenTelemetry, advanced JSON Schema
  exercises, cache-hit isolation, and additional Apps/auth language parity
  are deferred. Existing TypeScript Apps/CIMD examples aren't duplicated.
  Java 2.2's modern-client extension limitation remains the separately
  established release-note gap; no new unsupported-SDK claims were inferred.
- Both families are registered in the existing sample CI mechanism. Shared
  driver changes select all six samples; lesson-specific tests select the
  corresponding three language variants. The selector suite passes 53 tests.
- All eight new READMEs pass markdownlint-cli2 0.24.2 with MD013 disabled
  because this repository doesn't impose a hard line limit. Dependencies'
  `node_modules` documentation is excluded.
- English local targets and heading fragments are checked separately from
  external URLs and generated translations. The staged-source audit checked
  185 English files and 1,748 local links: zero missing targets and zero bad
  fragments; 1,087 external links weren't fetched. External HTTP availability and
  generated-translation repair remain **NON VÉRIFIÉE** ici; le blocage de nettoyage de la couche 2
  blocker still applies. No repository-wide zero-broken-link claim is made.
- The repeated tracked-file pattern audit still finds historical explanations,
  negative tests, existing compatibility content, and generated translations.
  New servers don't implement removed operations; absence assertions in the
  shared driver are intentional. The historical inventory isn't erased to
  manufacture a literal zero-match result.

### Security follow-up

The open-issue triage found no ordinary open issue reporting a security defect.
Les alertes Dependabot 1599/1601 identifient `python-dotenv==1.2.1` dans les
model-client and scoped-auth solutions. A separate commit pins both to 1.2.2,
the first patched release for
[GHSA-mf9w-mj56-hr94 / CVE-2026-28684](https://github.com/advisories/GHSA-mf9w-mj56-hr94).
The six focused model-client/auth tests passed with warnings as errors.
These samples load dotenv files; use of the advisory's affected rewrite APIs
wasn't found, so sample exploitability isn't asserted.

Live GitHub checks report 1599/1601 still open until this fix reaches the default
branch and is rescanned. Alerts 1602/1603 are now fixed after the lesson-14
removal reached main; 1310 is already fixed. No alerts were manually dismissed.

The final npm restore also exposed two transitive `cross-spawn` advisories in
both new TypeScript lockfiles: critical
[GHSA-ghv9-86vm-4v8m](https://github.com/advisories/GHSA-ghv9-86vm-4v8m)
and high [GHSA-m6qr-m48x-3xhh](https://github.com/advisories/GHSA-m6qr-m48x-3xhh).
Both affect the resolved 7.0.6 and are patched in 7.1.0. The sample clients
launch fixed executables rather than accepting arbitrary commands; the
dependency finding isn't a claim of a demonstrated sample exploit.

The configured npm mirror lacks 7.1.0 and direct npm registry TLS failed.
Following the existing lesson-3.05 convention, both new manifests now override
`cross-spawn` with the upstream 7.1.0 release archive at immutable commit
`515dc55a97592a3d96745b8ed47d084baff00f1f`. The annotated release tag was checked
through GitHub; its tag isn't GPG-verified. npm generated the lock entries and
SHA-512 integrity values, and `npm ci` verified the archive. `npm ls cross-spawn`
reports only 7.1.0 in each sample. Both builds and all ten TypeScript tests
passed again. MCP SDK pins are unchanged.

A subsequent `npm audit --json` failed with HTTP 429 at the configured audit
proxy. The second sample's duplicate audit wasn't attempted after that rate
limit. Therefore a fresh full npm audit is **NON VÉRIFIÉ**, not a zero-vulnerability
claim; the two specific advisory ranges and patched upstream version were
verified independently with GitHub.

### CI evidence after opening the feature PR

[Run 47389520063](https://github.com/microsoft/mcp-for-beginners/actions/runs/47389520063)
completed successfully at revision `271314b463f09e460101b68ab10130c1373491f5`,
before the separate cross-spawn follow-up. All six new sample jobs passed.
The Python stateless job `145239511138` installed `httpx2==2.17.0` and passed
five tests in 5.978s; MRTR job `145239511018` installed the same exact pin and
passed five tests in 9.536s. This resolves exact-pin execution for those
unchanged Python sources without disguising the local mirror limitation.
The shared Python job `145239515462` installed dotenv 1.2.2 and passed 47 tests.
The subsequent dependency-only TypeScript changes were rebuilt and retested
locally; this earlier CI run isn't evidence for their final lockfiles.

### English sources for layer 3 regeneration

- `README.md`
- `03-GettingStarted/README.md`
- `03-GettingStarted/14-sampling/README.md`
- `03-GettingStarted/17-stateless-core/README.md`
- `03-GettingStarted/17-stateless-core/solution/python/README.md`
- `03-GettingStarted/17-stateless-core/solution/typescript/README.md`
- `03-GettingStarted/17-stateless-core/solution/dotnet/README.md`
- `03-GettingStarted/18-multi-round-trip/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/python/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/typescript/README.md`
- `03-GettingStarted/18-multi-round-trip/solution/dotnet/README.md`
- `study_guide.md`
- `changelog.md`

Le rapport de travail et les fichiers de code/configuration/test ne nécessitent pas de traduction.
La couche de suppression a déjà été fusionnée via la PR 1353 ; la PR de fonctionnalité cible la branche main
sans rebaser ni inclure ces suppressions à nouveau.

## Séparation des PR et régénération des traductions

1. `chore(samples): migrate to MCP spec 2026-07-28`: cet inventaire, résiduel
   migrations résiduelles, tests/docs dépendants, et preuves réelles de validation.
2. `chore(content): remove samples invalid under MCP 2026-07-28`: portée approuvée
   suppressions, notes de remplacement, liens et enregistrements de suite ; énumérer les raisons.
3. `feat(samples): add MCP 2026-07-28 samples`: échantillons P1 d'abord, un commit par
   nouvel échantillon, parité de langues exécutables, puis P2 uniquement là où c'est pris en charge et vérifié.

Chaque PR doit inclure ses tableaux pertinents, les changements de version réels (y compris
"none" si les pins correspondent déjà), preuves d'exécution, lacunes non résolues, et le
fichiers anglais exacts nécessitant la régénération des traductions.
Les PR ultérieures dépendent de la couche précédente ; ne publiez pas de nouveau contenu avant la
couche de suppression soit examinée. Ne fusionnez aucune PR automatiquement.

La liste réelle des sources anglaises de la couche 1 se trouve dans
[Résultats de la couche 1](#english-files-needing-translation-regeneration); la liste de la couche 2
se trouve dans [Résultats de la couche 2](#english-sources-for-layer-2-regeneration).
La couche 3 doit ajouter sa propre liste `git diff --name-only`. Les langues générées correspondantes sont :
ar, bg, bn, cs, da, de, el, en, es, et, fa, fi, fr, he, hi, hr,
hu, id, it, ja, km, kn, ko, lt, ml, mr, ms, my, ne, nl, no, pa, pcm, pl, pt-BR,
pt-PT, ro, ru, sk, sl, sr, sv, sw, ta, te, th, tl, tr, uk, ur, vi, zh-CN,
zh-HK, zh-MO, zh-TW.

La régénération peut également être nécessaire pour les migrations anglaises antérieures à ce snapshot :
2 896 traductions correspondantes contiennent encore une terminologie liée au protocole. Ce nombre est
un indicateur d'inventaire, pas la preuve que toutes ces traductions sont incorrectes.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->