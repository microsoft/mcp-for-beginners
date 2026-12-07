# Audit de validation du programme MCP

> **Référence historique, 2 décembre 2026:** Ce rapport partiel conserve les
> instantanés d'audit originaux et les résultats d'échantillons ; il ne s'agit pas d'un
> rapport d'état de migration ni d'une habilitation de sécurité. Voir le
> [rapport de remédiation](./REMEDIATION_REPORT.md) pour les modifications ultérieures, en cours
> couverture de vérification, et les blocages restants. Ce complément est en cours
> livré séparément dans [PR n°1281](https://github.com/microsoft/mcp-for-beginners/pull/1281);
> son lien relatif nécessite que cette PR soit intégrée.
>
> **Correction, 3 décembre 2026 :** L'inspection par l'audit coordinateur de
> l'état réel de chaque enregistrement a constaté que les deux exports de 185 enregistrements contenaient
> **184 alertes ouvertes** (21 critiques, 45 élevées, 96 moyennes, 22 faibles) et une alerte moyenne
> déjà corrigée le 23 octobre, avant cet audit. Une requête paginée indépendante
> a confirmé ces états. La bannière de notification indiquant 184 était
> correcte ; le retour de 185 enregistrements n'impliquait pas 185 alertes ouvertes. Aucune clôture en direct
> n'est imputable aux correctifs proposés. Les comptes d'origine ci‑dessous sont conservés
> comme rapport historique, pas comme totaux de l'état actuel corrigés ; voir le
> [rapport de remédiation](./REMEDIATION_REPORT.md) pour la réconciliation finale.
> Alertes Dependabot rejetées
> alertes, alertes de code-scanning ouvertes et avis du dépôt ont tous renvoyé
> zéro ; ces comptes n'établissent pas la couverture des scanners. La détection de secrets
> a renvoyé HTTP 404, et les paramètres de sécurité ont renvoyé HTTP 403/404, donc ceux-ci
> restent **NON VÉRIFIÉS**. Les correctifs présents dans des PR ouvertes ne constituent pas des clôtures d'alerte effectives.

## Résumé exécutif

**Statut : partiel ; pas une habilitation de sécurité.** Cet audit a commencé à partir de
`main` à `216c2875c2d0a25e51d9d7e7b8b3ad262d34559b` le 2 décembre,
2026. Les traductions générées et les images traduites ont été exclues.
Les descriptions des correctifs se réfèrent aux pull requests préparées, pas aux modifications déjà
fusionnées dans `main`.

La spécification actuelle est toujours **2026-07-28**. Plusieurs exemples testés
utilisent cette révision ; huit serveurs JavaScript/TypeScript testés négocient encore
2025-11-25. Il s'agit d'exemples de compatibilité héritée, pas d'implémentations du protocole actuel
implémentations.

Les deux instantanés paginés GitHub contiennent **185 alertes Dependabot ouvertes**.
Aucune alerte n'a été rejetée, aucune pull request n'a été fusionnée, et aucun secret n'a été
renouvelé. La détection de secrets était inaccessible ; une réponse vide d'alertes de code scanning
n'établit pas que CodeQL couvre le dépôt.

| Gravité | En production avant | En production après | Nouvellement hors de la plage originale localement | Déjà résolu dans la branche principale auditée | Toujours affecté ou non mis à niveau localement |
|---|---:|---:|---:|---:|---:|
| Critique | 21 | 21 | 4 | 2 | 15 |
| Élevée | 45 | 45 | 36 | 0 | 9 |
| Moyenne | 97 | 97 | 89 | 1 | 7 |
| Faible | 22 | 22 | 20 | 0 | 2 |
| Total | 185 | 185 | 149 | 3 | 33 |

Il s'agit de **comptes d'instances d'alerte**, pas de vulnérabilités uniques. Les comparaisons de plage locales
ne constituent pas des résolutions GitHub, un nouveau scan complet des avis
, ni une preuve d'exploitabilité. Les comptes GitHub restent inchangés jusqu'à ce que
les mainteneurs fusionnent les modifications applicables et que GitHub recalcule les alertes.

Le rapport compagnon restreint contient le Registre des alertes de 185 lignes, la version originale
et les comparaisons de la version finale, les identifiants des avis, les groupes de correction, les
bloqueurs individuels, et l'inventaire complet. Les exports d'alertes authentifiés bruts et
redacted secret-scan candidates are deliberately **pas incluses dans ce
dépôt public**, conformément à [SECURITY.md](./SECURITY.md).
Les preuves d'accompagnement et de commande sont conservées avec la session d'audit.

## Base de référence

Les sources officielles ont été vérifiées le **2026-12-02 UTC**. Une version de paquet n'est pas une
version de protocole, et une annonce de publication ne garantit pas la compilation d'un exemple.

| Composant | Dernière version stable observée | Source et qualification |
|---|---|---|
| MCP specification | 2026-07-28 | [Spécification](https://modelcontextprotocol.io/specification), [publication](https://github.com/modelcontextprotocol/modelcontextprotocol/releases/tag/2026-07-28), [journal des modifications](https://modelcontextprotocol.io/specification/2026-07-28/changelog). L'historique complet paginé des publications ne contenait aucune version ou RC plus récente ; 2026-07-28-RC précède la publication finale. |
| Python `mcp` | 2.3.0 | [Publication officielle](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0); Python 3.10 ou ultérieur. |
| TypeScript split SDK | 2.4.0 | [Publication officielle](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0); client, server, core et server-legacy ont des paquets séparés. La version de l'adaptateur Node est 2.1.2. |
| TypeScript monolithic `@modelcontextprotocol/sdk` | 1.32.2 | [Publication officielle](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/1.32.2). N'installez pas un SDK monolithique 2.4.0 inexistant. |
| C# `ModelContextProtocol` | 2.4.0 | [Publication officielle](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.0). L'exécution au runtime reste non vérifiée ici. |
| Java SDK | 2.2.0 | [Publication officielle](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0). |
| Spring AI | 2.1.0 | [Publication officielle](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0). Spring AI et le SDK Java sous-jacent ont des numéros de version différents. |
| Rust `rmcp` | 3.12.1 | [Publication officielle](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1). |
| Go | Not present | Aucun manifeste de dépendances Go suivi trouvé dans les modules audités en anglais. |
| MCP Inspector | 2.17.0 release | [Publication officielle](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0). Le miroir npm configuré a rapporté 2.16.0 ; la parité de publication et l'exécution d'Inspector 2.17.0 sont **NON VÉRIFIÉES**. |
| Authorization | 2026-07-28 | [Exigences d'autorisation officielles](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization). |
| Security best practices | 2026-07-28 | [Directives de sécurité officielles](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices). |

## Registre des alertes

Le registre restreint contient une ligne pour chaque alerte active, incluant la source,
le numéro, GHSA/CVE, la gravité et le score CVSS fourni, le paquet, l'écosystème, le manifeste,
le module, la plage affectée, la version corrigée, la relation de dépendance et le périmètre,
la PR Dependabot, l'ancienneté en jours UTC, les versions de référence, les versions finales, et la disposition.
Les champs manquants sont étiquetés **NON VÉRIFIÉS**, non déduits.

L'export inclut toutes les pages des alertes Dependabot ouvertes et rejetées, les
alertes de code-scanning ouvertes et les avis du dépôt. Les deux instantanés ont renvoyé :

| Source | Résultat observé |
|---|---|
| Open Dependabot alerts | 185: 179 npm, 2 pip, 4 Rust |
| Dismissed Dependabot alerts | 0 |
| Open code-scanning alerts | 0; activation du scanner et couverture des langages non vérifiées |
| Open secret-scanning alerts | **NON VÉRIFIÉ : HTTP 404**, désactivées ou inaccessibles |
| Repository security advisories | 0 |
| Open Dependabot PRs | 0; aucune PR Dependabot à examiner ou fusionner |

Trois alertes actives sont obsolètes par rapport aux fichiers de verrouillage `main` audités. Le
registre restreint enregistre les preuves exactes et recommande le recalcul avant
d'envisager un rejet `inaccurate`. Elles ne sont pas attribuées à ces corrections.
Les autres groupes non résolus ont un rôle de propriétaire nommé, un bloqueur explicite, et
une atténuation provisoire ; aucun propriétaire individuel n'a été assigné par le dépôt.

### Pull requests préparées

| Portée | Pull request | Instances d'alerte d'origine nouvellement traitées | Limites |
|---|---|---:|---|
| Module 02 npm | [#1278](https://github.com/microsoft/mcp-for-beginners/pull/1278) | 13 | Les 12 tests d'authentification passent ; ce n'est pas une revendication d'un npm-audit propre. |
| Module 03 npm and calculators | [#1279](https://github.com/microsoft/mcp-for-beginners/pull/1279) | 129 | Deux commandes de test factices échouent ; l'installation propre de basic-host est bloquée ; la migration depuis le SDK hérité est incomplète. |
| Module 10 lab locks | [#1277](https://github.com/microsoft/mcp-for-beginners/pull/1277) | 7 | Deux entrées de lock orphelines déjà corrigées ont également été supprimées ; des actions externes Git/desktop n'ont pas été exécutées. |

La résolution native du gestionnaire de paquets a été utilisée. Les valeurs d'intégrité SHA512 existantes
ont été conservées pour les artefacts npm inchangés. Les locks Python préservent leurs URL d'artefact
publiques et leurs hachages originaux ; leurs graphes de dépendances correspondent à la régénération native `uv`.
Aucune URL de registre spécifique à un miroir n'a été introduite intentionnellement.
Le module 04 n'a pas de changement net de dépendance : la mise à jour tentée n'a pas résolu
ses alertes restantes.

## Inventaire

L'inventaire statique contient **77 racines candidates d'exemples/lab** et **46
manifestes de dépendances** dans les modules 00 à 12. Certaines racines sont des leçons
ou des labs avec code intégré ; il ne s'agit pas d'une affirmation de 77 applications
exécutables indépendamment ni d'une énumération exhaustive de chaque extrait balisé.

<!-- audit:inventory-summary -->

| Type détecté | Racines candidates |
|---|---|
| C# | 10 |
| C#, Java, Python, Rust, TypeScript | 1 |
| Java | 8 |
| JavaScript | 2 |
| Markdown/embedded snippets | 16 |
| Notebook | 1 |
| Python | 19 |
| Rust | 6 |
| TypeScript | 14 |

<!-- /audit:inventory-summary -->

L'inventaire restreint fournit les champs par racine demandés : module, chemin,
langage, runtime déclaré, déclaration MCP SDK et version résolue lorsqu'elle est
disponible, versions de protocole mentionnées et observées, signaux de transport, statut
de revue d'auth, détection des tests, statut de revue README/run-step, et décomptes d'alertes
par gravité. Les correspondances de mots-clés ne constituent explicitement pas une preuve d'une
autorisation correcte ou du comportement de transport.

### Verrous et décisions de compatibilité

- Les paquets TypeScript modulaires actuels dans l'exemple d'auth se résolvent sur le SDK 2.4.0 ;
  leurs plages de manifeste sont compatibles avec cette branche stable.
- Les exemples testés du SDK monolithique 1.x restent hérités. Conservez leurs étiquettes jusqu'à ce que
  les imports, API, manifests, clients et contrôles de protocole migrent ensemble ; une
  simple compilation TypeScript réussie est insuffisante.
- Le plafond Python `<2` de l'étude de cas protège la compatibilité Chainlit/Semantic Kernel.
  Une nouvelle résolution contrainte a réussi `pip-audit`. La suppression
  du plafond sans exercer l'intégration est **NON VÉRIFIÉE**.
- Les déclarations Rust `rmcp` 2.1.0 accusent du retard par rapport à la stable 3.12.1. Les exemples Java utilisant Spring
  AI 2.0.2 accusent du retard sur 2.1.0. La compatibilité et la remédiation sous ces contraintes
  exigent leurs toolchains manquants ; aucune mise à niveau majeure non testée n'a été appliquée.
- Les déclarations C# en 2.4.0 correspondent à la base SDK observée, mais la restauration des paquets,
  les builds, tests et l'exécution du protocole restent **NON VÉRIFIÉS**.
- Les dépendances d'Inspector incluent des composants SDK plus anciens et en pré-version. Le
  écart du miroir empêche d'affirmer que la dernière version d'Inspector a été installée.

L'appendice restreint inclut l'index de verrous par ligne-source et les décisions.
Les mentions en prose ne sont pas automatiquement traitées comme des plafonds de dépendance appliqués.

## Conformité à la spécification

Les statuts ci-dessous s'appliquent aux **preuves citées**, pas à chaque occurrence dans le
dépôt. Une documentation correcte est distincte de la conformité à l'exécution.

<!-- audit:conformance -->

| Exigence | Évaluation | Preuve fichier/ligne | Qualification |
|---|---|---|---|
| Stateless core and request metadata | Correct in guide; legacy code remains | `01-CoreConcepts/mcp-2026-07-28.md:73` | Sept vérifications de découverte Python modernes ont réussi ; huit cibles JS/TS testées utilisent encore la poignée de main héritée. |
| Discovery and version errors | Correct in guide and tested modern subset | `01-CoreConcepts/mcp-2026-07-28.md:73` | Sept cibles ont rejeté une version non prise en charge avec -32022. |
| Routing headers and removed GET/resumability | Correct in guide; other HTTP samples NON VÉRIFIÉ | `01-CoreConcepts/mcp-2026-07-28.md:59`; `01-CoreConcepts/mcp-2026-07-28.md:147` | Les tests HTTP d'auth passent ; aucune affirmation de conformité HTTP à l'échelle du dépôt. |
| MRTR input requests and responses | Wrong example corrected | `01-CoreConcepts/mcp-2026-07-28.md:106` | L'exemple utilise désormais method/params et un schéma d'objet ; InputRequiredResult validé contre les types MCP 2.3.0. |
| Required resultType | Missing explanation added; tested subset correct | `01-CoreConcepts/mcp-2026-07-28.md:135` | Toutes les réponses "smoke" modernes observées et réussies sont complètes. |
| Removed ping and logging/setLevel | Missing explanation added | `01-CoreConcepts/mcp-2026-07-28.md:151` | Le niveau de journalisation par requête est documenté ; l'absence de ces méthodes n'a pas été testée de façon exhaustive. |
| Tasks and extensions | Correct in guide; study-guide labels corrected | `01-CoreConcepts/mcp-2026-07-28.md:170` | Les intégrations expérimentales de Tasks n'ont pas été exécutées entièrement. |
| Cache fields and deterministic lists | Incomplete explanation corrected; tested subset observed | `01-CoreConcepts/mcp-2026-07-28.md:144` | Réponses "smoke" cacheables modernes inspectées ; les listes d'outils répétées ont conservé l'ordre au sein de chaque processus. |
| Missing-resource error -32602 | Correct in guide; runtime error coverage UNVERIFIED | `01-CoreConcepts/mcp-2026-07-28.md:225` | Aucune prétention selon laquelle la branche ressource manquante de chaque serveur a été exercée. |
| 3.14 Échantillonnage | Notification de dépréciation et remplacement corrigés | `03-GettingStarted/14-sampling/README.md:4` | Les appels de remplacement pris en charge par le fournisseur sont NON VÉRIFIÉS sans informations d'identification. |
| 5.4 Racines | Notification de dépréciation et remplacement corrigés | `05-AdvancedTopics/mcp-root-contexts/README.md:4` | Les racines ne sont explicitement pas un mécanisme de contrôle d'accès. |
| 5.6 Échantillonnage | Notification de dépréciation et remplacement corrigés | `05-AdvancedTopics/mcp-sampling/README.md:4` | Les exemples de réglage/fournisseur n'ont pas été exécutés de façon exhaustive. |
| Descripteurs d'appels croisés explicites | Correct dans le guide ; clarification sur l'autorisation ajoutée | `01-CoreConcepts/mcp-2026-07-28.md:93` | Liaison de l'appelant, autorisation par opération, expiration et révocation documentées. |
| Terminologie hôte/client/serveur/modèle | Correct dans les définitions fondamentales échantillonnées ; revue globale NON VÉRIFIÉE | `01-CoreConcepts/README.md:91`; `01-CoreConcepts/README.md:109` | Un hôte crée des composants client ; l'intention du modèle ne constitue pas en elle-même une implémentation de transport MCP. |

<!-- /audit:conformance -->

Sept cibles Python ont accepté la découverte du 2026-07-28 et ont rejeté une version non prise en charge
avec `-32022`; huit cibles JavaScript/TypeScript ont négocié l'équivalent hérité
à la place. Des requêtes `tools/list` répétées avaient un ordre stable au sein de
chaque processus testé. Cela ne prouve pas l'ordonnancement inter-instance ni tous
les scénarios de la suite de conformité.

## Résultats d'échantillonnage

**RÉUSSI** ci‑dessous signifie que la vérification nommée a réussi, pas que chaque
scénario de bout en bout a réussi. **CORRIGÉ** identifie un défaut reproduit et corrigé
. **ÉCHEC** signifie qu'une vérification exécutée a échoué. **BLOQUÉ** signifie que la
couverture requise est incomplète. La matrice complète par racine suit.

<!-- audit:sample-results -->

| Racine | Vérifications exécutées | Statut | Qualification |
|---|---|---|---|
| `02-Security/samples/cimd-dcr-auth` | npm bundle RÉUSSI | BLOQUÉ | Les vérifications de build/installation ont réussi ; la couverture complète des exemples/intégration reste incomplète |
| `03-GettingStarted/01-first-server/solution/dotnet` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/01-first-server/solution/java` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/01-first-server/solution/python` | stdio RÉUSSI (2026-07-28) | BLOQUÉ | Test smoke stdio réussi ; pas une validation complète README/cloud/HTTP |
| `03-GettingStarted/01-first-server/solution/rust` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/01-first-server/solution/typescript` | npm bundle RÉUSSI ; stdio RÉUSSI (2025-11-25) | BLOQUÉ | Test smoke stdio réussi ; pas une validation complète README/cloud/HTTP |
| `03-GettingStarted/02-client` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/02-client/solution/dotnet` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/02-client/solution/java` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/02-client/solution/python` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/02-client/solution/rust` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/02-client/solution/server` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/02-client/solution/typescript` | npm bundle RÉUSSI ; stdio RÉUSSI (2025-11-25) | BLOQUÉ | Test smoke stdio réussi ; pas une validation complète README/cloud/HTTP |
| `03-GettingStarted/03-llm-client/solution/dotnet` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/03-llm-client/solution/java` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/03-llm-client/solution/python` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/03-llm-client/solution/rust` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/03-llm-client/solution/typescript` | npm bundle RÉUSSI ; stdio RÉUSSI (2025-11-25) | BLOQUÉ | Test smoke stdio réussi ; pas une validation complète README/cloud/HTTP |
| `03-GettingStarted/05-stdio-server/solution/dotnet` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/05-stdio-server/solution/python` | stdio RÉUSSI (2026-07-28) | BLOQUÉ | Test smoke stdio réussi ; pas une validation complète README/cloud/HTTP |
| `03-GettingStarted/05-stdio-server/solution/typescript` | npm bundle RÉUSSI ; stdio RÉUSSI (2025-11-25) | BLOQUÉ | Test smoke stdio réussi ; pas une validation complète README/cloud/HTTP |
| `03-GettingStarted/06-http-streaming/solution/dotnet` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-client` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/06-http-streaming/solution/java/calculator-server` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/06-http-streaming/solution/python` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpclient` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/06-http-streaming/solution/rust/calculator-httpserver` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/10-advanced/code/python` | stdio RÉUSSI (2026-07-28) | BLOQUÉ | Test smoke stdio réussi ; pas une validation complète README/cloud/HTTP |
| `03-GettingStarted/10-advanced/code/typescript` | npm bundle ÉCHEC | ÉCHEC | La build a réussi ; le test déclaré est un espace réservé en échec |
| `03-GettingStarted/11-simple-auth/code/basic/python` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/11-simple-auth/code/basic/typescript` | npm bundle RÉUSSI | BLOQUÉ | Les vérifications de build/installation ont réussi ; la couverture complète des exemples/intégration reste incomplète |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/python` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/11-simple-auth/code/jwt-lab/typescript` | npm bundle RÉUSSI | BLOQUÉ | Les vérifications de build/installation ont réussi ; la couverture complète des exemples/intégration reste incomplète |
| `03-GettingStarted/11-simple-auth/solution/python` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/11-simple-auth/solution/typescript` | npm bundle RÉUSSI | BLOQUÉ | Les vérifications de build/installation ont réussi ; la couverture complète des exemples/intégration reste incomplète |
| `03-GettingStarted/14-sampling/code/python` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/14-sampling/solution/python` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/15-mcp-apps/assignment/typescript` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/15-mcp-apps/code/typescript/my-app` | npm bundle ÉCHEC | ÉCHEC | La build a réussi ; le test déclaré est un espace réservé en échec |
| `03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host` | npm bundle ÉCHEC | BLOQUÉ | L'installation propre bloquée par un artefact miroir requis indisponible |
| `03-GettingStarted/samples/csharp/src` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/samples/java/calculator` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/samples/javascript` | npm bundle RÉUSSI ; stdio RÉUSSI (2025-11-25) | CORRIGÉ | Défaillance du protocole stdout reproduite et corrigée ; les régressions d'arithmétique et de division par zéro sont passées |
| `03-GettingStarted/samples/python` | stdio RÉUSSI (2026-07-28); 2 pytest tests and direct protocol/function checks RÉUSSI | RÉUSSI | Les vérifications stdio du calculateur ont réussi ; pas une certification générale de conformité |
| `03-GettingStarted/samples/rust` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `03-GettingStarted/samples/typescript` | npm bundle RÉUSSI ; stdio RÉUSSI (2025-11-25) | CORRIGÉ | Défaillance du protocole stdout reproduite et corrigée ; les régressions d'arithmétique et de division par zéro sont passées |
| `04-PracticalImplementation/samples/csharp/src/AppHost` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `04-PracticalImplementation/samples/csharp/src/Calculator` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `04-PracticalImplementation/samples/csharp/src/ServiceDefaults` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `04-PracticalImplementation/samples/java/containerapp` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `04-PracticalImplementation/samples/javascript` | npm bundle RÉUSSI ; stdio RÉUSSI (2025-11-25) | BLOQUÉ | Test smoke stdio réussi ; pas une validation complète README/cloud/HTTP |
| `04-PracticalImplementation/samples/python` | stdio RÉUSSI (2026-07-28) | BLOQUÉ | Test smoke stdio réussi ; pas une validation complète README/cloud/HTTP |
| `04-PracticalImplementation/samples/typescript` | npm bundle RÉUSSI ; stdio RÉUSSI (2025-11-25) | BLOQUÉ | Test smoke stdio réussi ; pas une validation complète README/cloud/HTTP |
| `05-AdvancedTopics` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `05-AdvancedTopics/mcp-foundry-agent-integration` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `05-AdvancedTopics/mcp-oauth2-demo` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `05-AdvancedTopics/web-search-mcp` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `08-BestPractices/reliability-sidecars/python` | 6 cas unittest RÉUSSI | RÉUSSI | Exercice de fiabilité locale documenté testé ; aucune intégration de service hébergé revendiquée |
| `09-CaseStudy/docs-mcp/solution/python` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/code` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp` | stdio RÉUSSI (2026-07-28) | BLOQUÉ | Test smoke stdio réussi ; pas une validation complète README/cloud/HTTP |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/inspector` | npm bundle RÉUSSI | BLOQUÉ | Les vérifications de build/installation ont réussi ; la couverture complète des exemples/intégration reste incomplète |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server` | stdio BLOQUÉ (2026-07-28) | BLOQUÉ | Découverte/météo simulée réussie ; les outils externes Git et VS Code n'ont pas été invoqués délibérément |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/inspector` | npm bundle RÉUSSI | BLOQUÉ | Les vérifications de build/installation ont réussi ; la couverture complète des exemples/intégration reste incomplète |
| `11-MCPServerHandsOnLabs/00-Introduction` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `11-MCPServerHandsOnLabs/01-Architecture` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `11-MCPServerHandsOnLabs/02-Security` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `11-MCPServerHandsOnLabs/03-Setup` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `11-MCPServerHandsOnLabs/04-Database` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `11-MCPServerHandsOnLabs/05-MCP-Server` | Runtime NON VÉRIFIÉ ; inventaire statique seulement | BLOQUÉ | Nécessite une configuration propre basée uniquement sur le README ; les appels runtime/outils ou les intégrations n'ont pas été entièrement testés |
| `11-MCPServerHandsOnLabs/06-Tools` | Exécution NON VÉRIFIÉE ; inventaire statique uniquement | BLOQUÉ | Nécessite une configuration propre via README uniquement ; les appels d'exécution/outils ou les intégrations n'ont pas été entièrement testés |
| `11-MCPServerHandsOnLabs/07-Semantic-Search` | Exécution NON VÉRIFIÉE ; inventaire statique uniquement | BLOQUÉ | Nécessite une configuration propre via README uniquement ; les appels d'exécution/outils ou les intégrations n'ont pas été entièrement testés |
| `11-MCPServerHandsOnLabs/08-Testing` | Exécution NON VÉRIFIÉE ; inventaire statique uniquement | BLOQUÉ | Nécessite une configuration propre via README uniquement ; les appels d'exécution/outils ou les intégrations n'ont pas été entièrement testés |
| `11-MCPServerHandsOnLabs/09-VS-Code` | Exécution NON VÉRIFIÉE ; inventaire statique uniquement | BLOQUÉ | Nécessite une configuration propre via README uniquement ; les appels d'exécution/outils ou les intégrations n'ont pas été entièrement testés |
| `11-MCPServerHandsOnLabs/10-Deployment` | Exécution NON VÉRIFIÉE ; inventaire statique uniquement | BLOQUÉ | Nécessite une configuration propre via README uniquement ; les appels d'exécution/outils ou les intégrations n'ont pas été entièrement testés |
| `11-MCPServerHandsOnLabs/11-Monitoring` | Exécution NON VÉRIFIÉE ; inventaire statique uniquement | BLOQUÉ | Nécessite une configuration propre via README uniquement ; les appels d'exécution/outils ou les intégrations n'ont pas été entièrement testés |
| `11-MCPServerHandsOnLabs/12-Best-Practices` | Exécution NON VÉRIFIÉE ; inventaire statique uniquement | BLOQUÉ | Nécessite une configuration propre via README uniquement ; les appels d'exécution/outils ou les intégrations n'ont pas été entièrement testés |

<!-- /audit:sample-results -->

### Commandes et sorties observées

| Vérification | Commandes | Preuves observées |
|---|---|---|
| Vérifications des projets npm | Dans chacun des 17 projets : `npm ci --ignore-scripts --no-audit --no-fund`, build déclaré, tests déclarés lorsqu'ils sont présents | 14 lots de commandes réussis, 3 ont échoué. La plupart des projets n'ont pas de tests. Les scripts de cycle de vie ont été délibérément désactivés ; il ne s'agit donc pas d'une exécution littérale de chaque procédure de configuration du README. |
| Régression du calculateur | JavaScript `npm test` ; TypeScript `npm test` construit puis exécute le test partagé | Les deux ont réussi. Avant la correction, le texte de démarrage sur stdout faisait échouer l'analyse JSON. Les quatre outils arithmétiques et la division par zéro ont été vérifiés. |
| Authentification TypeScript | `npm run build` et `npm test` | Compilation et 12 tests réussis. La connexion via un fournisseur d'autorisation externe n'a pas été testée. |
| Calculateur Python | `python -m pytest -q` ; existant `test_calculator.py` | Deux tests pytest et des vérifications directes du protocole/des fonctions ont réussi. |
| Sidecar de fiabilité | `python -m unittest discover` dans son répertoire d'exemple | Six tests ont réussi, incluant des cas d'échec, de redémarrage et de concurrence. |
| Test smoke du protocole Stdio | La session locale `smoke-stdio.py` démarre chaque serveur et envoie JSON-RPC | 14 RÉUSSIS, 1 BLOQUÉ. La découverte ou l'initialisation héritée, l'énumération répétée des outils, l'examen des appels d'outils sûrs, les ressources/modèles exposés et les invites ont été exercés. Les champs `resultType` modernes requis et le cache ont été inspectés. |
| Syntaxe Python | Analyser tous les fichiers Python anglais suivis avec `ast.parse` | 39 fichiers analysés. Cela n'établit pas la correction à l'exécution. |
| Restauration des verrous du laboratoire | `python -m uv sync --project <lab> --frozen --offline --no-dev --python <audit-python>` | Les deux fichiers de verrou canoniques finaux ont été restaurés ; 38 paquets chacun. Les vérifications smoke ont utilisé ces environnements de laboratoire exacts. |

Les projets avancés TypeScript et MCP Apps my-app se compilent, mais leurs
scripts de test déclarés sont des espaces réservés défaillants. Basic-host ne peut pas
terminer une installation propre car le miroir configuré renvoie 404 pour un artefact requis.
Ne supprimez pas silencieusement ces échecs et ne considérez pas les exemples comme totalement testés.

Node 24.23.0 et Python 3.13.14 ont été utilisés dans des outils d'audit isolés. L'hôte
avait un runtime .NET mais pas de SDK .NET, et pas de chaîne d'outils Java/Maven ni Rust/Cargo.
Ces compilations, tests, scanners natifs et vérifications de protocoles en direct sont **NON VÉRIFIÉS**.
Aucun changement global de runtime n'a été effectué sur la machine partagée.

Code hébergé dans le cloud, retrait/disponibilité de déploiement des modèles, Azure
configuration, flux du fournisseur OAuth en direct, isolation RLS de base de données, VS Code
interaction, et le comportement HTTP en dehors des tests d'authentification restent **NON VÉRIFIÉS**.
Aucun identifiant n'a été fourni. Les alias de déploiement ne doivent pas être supposés être
des ID de modèle canoniques. Tous les extraits du README n'ont pas été compilés ni comparés avec
son implémentation, et les tests smoke manquants n'ont pas été ajoutés dans tous les laboratoires.

## Résultats de sécurité

### Revue du contenu

Le [guide de sécurité source](./02-Security/mcp-security-best-practices.md)
couvre déjà la validation de l'audience des jetons, l'absence de passage direct, les références liées à l'appelant,
le moindre privilège, les limites d'entrée, les modifications de définition des outils et le consentement du proxy.
L'[exemple d'authentification](./02-Security/samples/cimd-dcr-auth/README.md) distingue
la validation côté serveur de ressources des responsabilités client/serveur d'autorisation,
privilégie CIMD, documente PKCE et les contrôles SSRF, et a exercé JWT et
tests de portée. Ces observations ne constituent pas une revue complète de chaque extrait de sécurité.

<!-- audit:security-coverage -->

| Sujet | Évaluation | Fichier/ligne de preuve |
|---|---|---|
| OAuth 2.1 / PKCE | Présent dans la configuration d'authentification ; flux du fournisseur en direct NON VÉRIFIÉ | `02-Security/samples/cimd-dcr-auth/README.md:88` |
| Métadonnées de ressources protégées et indicateurs de ressource | Présent dans les directives d'authentification ; interopérabilité entre fournisseurs NON VÉRIFIÉE | `02-Security/samples/cimd-dcr-auth/README.md:25`; `02-Security/samples/cimd-dcr-auth/README.md:160` |
| Validation de l'audience / pas de passage direct | Présent ; les tests JWT/portée passent dans l'exemple d'authentification | `02-Security/mcp-security-best-practices.md:42` |
| Validation de l'émetteur RFC 9207 | Règle conditionnelle d'émetteur manquant corrigée ; flux navigateur client NON VÉRIFIÉ | `01-CoreConcepts/mcp-2026-07-28.md:184` |
| CIMD préféré / DCR déconseillé | Présent ; classification du mécanisme testée | `02-Security/samples/cimd-dcr-auth/README.md:7` |
| Attaque 'confused deputy' | Présent ; implémentation complète du proxy NON VÉRIFIÉE | `02-Security/mcp-security-best-practices.md:124` |
| SSRF | Documenté comme responsabilité du serveur d'autorisation ; l'étendue de l'implémentation NON VÉRIFIÉE | `02-Security/samples/cimd-dcr-auth/README.md:263` |
| Détournement de session et de handles | Présent pour les handles ; toutes les sessions héritées conservées NON VÉRIFIÉES | `02-Security/mcp-security-best-practices.md:56` |
| Injection de prompts, empoisonnement et rug pulls | Contrôles de limites/changement de métadonnées présents ; efficacité NON VÉRIFIÉE | `02-Security/mcp-security-best-practices.md:76` |
| Moindre privilège et validation des entrées | Présent ; pas de preuve que chaque exemple intégré les applique | `02-Security/mcp-security-best-practices.md:83` |
| Loopback / Origin / rebinding DNS | NON VÉRIFIÉ pour tous les exemples HTTP | `03-GettingStarted/11-simple-auth/README.md:235` |
| Gestion des secrets et journalisation des tokens/PII | Couverture partielle du scanner ; l'historique et tous les chemins de journalisation NON VÉRIFIÉS | `02-Security/mcp-security-best-practices.md:45` |
| Entra ID et RLS de base de données | Textes sélectionnés inspectés ; isolation des locataires et flux d'identité en direct NON VÉRIFIÉS | `05-AdvancedTopics/mcp-security-entra/README.md:85`; `11-MCPServerHandsOnLabs/02-Security/README.md:80` |

<!-- /audit:security-coverage -->

Le texte pédagogique corrigé explique le rejet conditionnel en l'absence de `iss`,
l'état MRTR protégé par intégrité, et l'autorisation sur chaque opération de handle.
La base de données, OAuth avancé, Entra ID et autres grands exemples intégrés
nécessitent encore une revue en runtime et une revue sémantique ligne par ligne. Aucune affirmation n'est faite que
toutes les gestions d'autorisation, shell, SQL, chemins de fichiers, Origin, journalisation de tokens, ou gestion des PII
soient sécurisées.

### Couverture de la revue de code

L'outil d'aide à la revue de sécurité disponible dans cet environnement n'a accepté que les fichiers modifiés
et a refusé la revue de base lorsque le diff initial était vide. Par conséquent
sa réponse de diff vide n'est **pas** une évaluation des vulnérabilités de base.
Aucune nouvelle vulnérabilité de source de base confirmée de manière indépendante n'est avancée ici.

| # | Gravité | Fichier | Lignes | Vulnérabilité | Confiance |
|---|----------|------|-------|---------------|------------|

Un tableau vide enregistre une **revue de base incomplète**, pas un risque de dépôt nul.
Les alertes de dépendance connues sont entièrement énumérées dans le Registre d'Alertes restreint.
Les découvertes de code potentiellement sensibles doivent suivre MSRC, et non des issues publiques.

### Scanners de dépendances et secrets

| Scanner | Résultat | Limites de couverture |
|---|---|---|
| `npm audit --package-lock-only --json` | Tenté pour les 17 manifests npm ; largement bloqué par HTTP 429 au service d'audit configuré | Un audit réussi ultérieur du projet d'auth a toujours signalé un avis connu non résolu. L'accès direct au registre a échoué TLS. L'échec n'est pas un résultat zéro vulnérabilité ; la couverture des nouveaux avis reste non vérifiée. |
| `pip-audit` | Aucune vulnérabilité connue dans les cinq cibles manifeste/résolution Python examinées | Environnement du calculateur, exigences avancées, exigences d'étude de cas contraintes, et les deux environnements de laboratoire figés exacts. Le pip initialement obsolète de l'outil a été mis à jour dans l'environnement isolé et ré-audité. Ce sont des résolutions récentes ou des vérifications d'environnement exactes comme identifiées, pas un scan de tous les verrous historiques. |
| NuGet native scan | **NON VÉRIFIÉ** | `dotnet list package --vulnerable --include-transitive` requiert le SDK manquant. |
| OWASP dependency-check | **NON VÉRIFIÉ** | Outils Java/Maven absents. |
| `cargo audit` | **NON VÉRIFIÉ** | Chaîne d'outils Rust/Cargo absente. Quatre alertes Rust restent documentées. |
| `govulncheck` | Non applicable | Aucun manifeste Go détecté. |
| Gitleaks 8.30.1 | Trois candidats du working tree masqués | Le triage privé a identifié une substitution shell non secrète et deux JWT de documentation expirés. La validité de la signature et l'acceptation actuelle de ces tokens restent non vérifiées ; aucun n'est confirmé comme un identifiant actif. Les traductions générées, dépendances et builds exclus. L'historique Git n'a pas été scanné. |

Aucun nouvel avis d'application confirmé n'a été établi au-delà du registre en direct
par les scans supplémentaires complétés. Les scans natifs incomplets signifient que ceci n'est pas
la preuve que GitHub a trouvé tous les problèmes. Si un candidat est un vrai identifiant, traitez
le comme compromis : le propriétaire doit le révoquer et le remplacer immédiatement et décider de la réécriture de l'historique.
Ne copiez pas les valeurs des jetons dans des issues, PRs, ou ce rapport.

### Paramètres de sécurité du dépôt

Les paramètres ont seulement été inspectés ; aucun n'a été modifié.

| Paramètre | Observation | Action recommandée |
|---|---|---|
| Dependabot alerts | Accès en lecture fonctionnel à 185 alertes actives ; point de terminaison des paramètres HTTP 404 | Un administrateur doit confirmer les paramètres et autoriser le recalcul après les merges. |
| Security updates | **NON VÉRIFIÉ : HTTP 404** | Vérification administrateur requise ; l'absence de PR Dependabot ouvertes n'est pas la preuve que les mises à jour sont désactivées. |
| Version updates | Aucun `.github/dependabot.yml` ou `.yaml` suivi trouvé | Ajouter une couverture pour chaque répertoire de manifeste et écosystème après revue du mainteneur. |
| CodeQL default setup/languages | **NON VÉRIFIÉ : HTTP 403**, autorisation admin requise ; aucun workflow CodeQL suivi trouvé | Confirmer la configuration réelle et la couverture pour les langages présents. |
| Secret scanning/push protection | **NON VÉRIFIÉ** : endpoint d'alerte 404, paramètres de sécurité du dépôt absents de la réponse | L'administrateur doit distinguer les fonctionnalités désactivées d'un accès insuffisant. |
| Private vulnerability reporting | L'API a explicitement retourné `enabled: false` | Confirmer la politique avec les mainteneurs ; MSRC est la voie de signalement documentée. N'activez pas un canal de signalement concurrent sans approbation. |

## Problèmes de documentation

Le vérificateur de liens a analysé **158 fichiers Markdown anglais**, trouvant **599 liens locaux
occurrences** et **601 cibles externes uniques** avant le nouveau rapport.
Il a trouvé 583 chemins locaux existants et 16 occurrences de chemins manquants. Les résultats externes
étaient 530 accessibles, 34 candidats HTTP 404/410 confirmés par GET,
27 réponses HTTP non vérifiées, 9 échecs réseau, et 1 URL d'exemple/local ignorée.
Un 404 authentifié ou dépendant du contexte peut ne pas indiquer une ressource retirée.

<!-- audit:links -->

| Source | Cible | Constat |
|---|---|---|
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/tasks.json` | Chemin manquant (4 occurrences) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.vscode/launch.json` | Chemin manquant (2 occurrences) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/README.md` | `.aitk/mcp.json` | Chemin manquant (2 occurrences) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/tasks.json` | Chemin manquant (4 occurrences) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.vscode/launch.json` | Chemin manquant (2 occurrences) |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab4/code/github_mcp_server/README.md` | `.aitk/mcp.json` | Chemin manquant (2 occurrences) |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/prompt-shield | GET 404 ; remplacement NON VÉRIFIÉ |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/rest/api/contentsafety/ | GET 404 ; remplacement NON VÉRIFIÉ |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-csharp | GET 404 ; remplacement NON VÉRIFIÉ |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/quickstart-client-libraries-rest-api | GET 404 ; remplacement NON VÉRIFIÉ |
| `02-Security/azure-content-safety.md` | https://learn.microsoft.com/azure/ai-services/content-safety/concepts/best-practices | GET 404 ; remplacement NON VÉRIFIÉ |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/example-scenario/confidential/end-to-end-encryption | GET 404 ; remplacement NON VÉRIFIÉ |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/azure/architecture/guide/responsible-ai/responsible-ai-overview | GET 404 ; remplacement NON VÉRIFIÉ |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/devsecops | GET 404 ; remplacement NON VÉRIFIÉ |
| `02-Security/mcp-best-practices.md` | https://learn.microsoft.com/security/engineering/infrastructure-security | GET 404 ; remplacement NON VÉRIFIÉ |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/mcp-container-ts/mcp-container-ts/ | GET 404 ; remplacement NON VÉRIFIÉ |
| `03-GettingStarted/01-first-server/README.md`; `03-GettingStarted/README.md` | https://learn.microsoft.com/samples/azure-samples/openai-mcp-agent-dotnet/openai-mcp-agent-dotnet/ | GET 404 ; remplacement NON VÉRIFIÉ |
| `03-GettingStarted/02-client/README.md` | https://github.com/modelcontextprotocol/csharp-sdk/blob/main/src/ModelContextProtocol/Client/ | GET 404 ; remplacement NON VÉRIFIÉ |
| `03-GettingStarted/03-llm-client/README.md` | https://platform.openai.com/docs/libraries/rust#rust | GET 404 ; remplacement NON VÉRIFIÉ |
| `04-PracticalImplementation/README.md` | https://github.com/orgs/modelcontextprotocol/discussions/246 | GET 404 ; remplacement NON VÉRIFIÉ |
| `05-AdvancedTopics/README.md` | https://learn.microsoft.com/en-us/ai-services/ | GET 404; remplacement NON VÉRIFIÉ |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://learn.microsoft.com/en-us/azure/ai-services/openai/concepts/context-window | GET 404; remplacement NON VÉRIFIÉ |
| `05-AdvancedTopics/mcp-contextengineering/README.md` | https://www.microsoft.com/en-us/research/blog/retrieval-augmented-generation-rag-and-frontier-models/ | GET 404; remplacement NON VÉRIFIÉ |
| `06-CommunityContributions/README.md`; `11-MCPServerHandsOnLabs/README.md`; `11-MCPServerHandsOnLabs/README.md`; `12-tooling/README.md`; `12-tooling/README.md`; `README.md` | https://github.com/orgs/modelcontextprotocol/discussions | GET 404; remplacement NON VÉRIFIÉ |
| `07-LessonsfromEarlyAdoption/README.md`; `07-LessonsfromEarlyAdoption/README.md`; `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab2/README.md` | https://github.com/microsoft/files-mcp-server | GET 404; remplacement NON VÉRIFIÉ |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md`; `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://code.visualstudio.com/docs/copilot/copilot-mcp | GET 404; remplacement NON VÉRIFIÉ |
| `07-LessonsfromEarlyAdoption/microsoft-mcp-servers.md` | https://devblogs.microsoft.com/azure-sql/introducing-mssql-mcp-server/ | GET 404; remplacement NON VÉRIFIÉ |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/README.md`; `11-MCPServerHandsOnLabs/09-VS-Code/README.md` | https://modelcontextprotocol.io/docs/best-practices | GET 404; remplacement NON VÉRIFIÉ |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://modelcontextprotocol.io/docs/sdk/python | GET 404; remplacement NON VÉRIFIÉ |
| `10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/README.md` | https://code.visualstudio.com/docs/ai/ai-toolkit | GET 404; remplacement NON VÉRIFIÉ |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md`; `11-MCPServerHandsOnLabs/06-Tools/README.md` | https://www.postgresql.org/docs/current/security.html | GET 404; remplacement NON VÉRIFIÉ |
| `11-MCPServerHandsOnLabs/02-Security/README.md`; `11-MCPServerHandsOnLabs/04-Database/README.md` | https://docs.microsoft.com/azure/architecture/patterns/multitenancy | GET 404; remplacement NON VÉRIFIÉ |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://platform.openai.com/docs/guides/embeddings/what-are-embeddings | GET 404; remplacement NON VÉRIFIÉ |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://www.pinecone.io/learn/vector-search-optimization/ | GET 404; remplacement NON VÉRIFIÉ |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://weaviate.io/blog/vector-search-best-practices | GET 404; remplacement NON VÉRIFIÉ |
| `11-MCPServerHandsOnLabs/07-Semantic-Search/README.md` | https://blog.vespa.ai/hybrid-search/ | GET 404; remplacement NON VÉRIFIÉ |
| `11-MCPServerHandsOnLabs/11-Monitoring/README.md` | https://cloud.google.com/architecture/framework/reliability/monitoring-alerting-logging | GET 404; remplacement NON VÉRIFIÉ |
| `11-MCPServerHandsOnLabs/12-Best-Practices/README.md`; `12-tooling/01-copilot-app/README.md` | https://github.com/microsoft/MCP-Server-and-PostgreSQL-Sample-Retail/discussions | GET 404; remplacement NON VÉRIFIÉ |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/watchers | GET 404; remplacement NON VÉRIFIÉ |
| `README.md` | https://GitHub.com/microsoft/mcp-for-beginners/stargazers | GET 404; remplacement NON VÉRIFIÉ |

<!-- /audit:links -->

Les liens HTML bruts, les ancres de titre, les URL générées dynamiquement, et les URL à l'intérieur
d'exemples en blocs délimités n'ont pas été vérifiés de manière exhaustive. Les preuves restreintes conservent
toutes les correspondances URL/source. Aucune URL de remplacement n'a été devinée simplement pour faire taire une
vérification.

Le README racine et le guide d'étude lient désormais cet audit et distinguent les exemples hérités
des exemples hérités de la disponibilité actuelle du SDK. Le changelog enregistre ces corrections.
Les deux README des calculateurs documentent leur protocole hérité réel, les tests et
les exigences stderr. D'autres extraits et le tableau complet du programme n'ont pas
été réconciliés de manière exhaustive avec chaque dépendance modifiée.

La PR #1279 augmente les minimums des README TypeScript first-server, client et LLM-client
à Node.js 20, correspondant à l'adaptateur Hono verrouillé plutôt qu'à la promesse de
compatibilité Node.js 18. Toutes les plages d'exécution Node verrouillées dans ces projets
acceptent 20.0.0 ; ceci est une vérification des métadonnées, pas l'exécution sur Node.js 20.

## Remédiation prioritaire

| Priority | Action | Owner module/role | Effort |
|---|---|---|---|
| Critique | Examiner et fusionner les trois PR ciblées, puis interroger les alertes à nouveau ; ne pas supposer la fermeture automatique | Mainteneurs des modules 02, 03, 10 | M |
| Critique | Résoudre les groupes d'avis restants et valider chaque chemin affecté ; les blocages sont dans le registre restreint | Mainteneurs des modules 03, 04, 10 et de l'exemple Rust | L |
| Élevé | Effectuer en privé le tri des candidats secrets et des alertes d'analyse de secrets inaccessibles ; faire une rotation seulement lorsqu'un véritable identifiant est identifié | Responsable sécurité du dépôt, propriétaires des identifiants | M |
| Élevé | Compléter la revue de sécurité de base du code source, les analyses de l'écosystème natif, les contrôles HTTP, les contrôles cloud/base de données, et les installations propres guidées uniquement par le README | Tous les propriétaires d'exemples | L |
| Élevé | Migrer les exemples SDK hérités avec des tests de régression au niveau du protocole ; conserver les étiquettes héritées explicites jusqu'à vérification | Modules 03, 04, 09, 10 | L |
| Moyen | Remplacer les tests de substitution échoués et ajouter les tests de fumée manquants ; compléter les preuves d'exécution pour chaque exemple | Module 03 et laboratoires restants | L |
| Moyen | Concilier trois alertes obsolètes avec les graphes de dépendances de la branche par défaut avant toute justification de rejet | Administrateur sécurité du dépôt | S |
| Moyen | Confirmer les paramètres de sécurité et ajouter une couverture des mises à jour de version sous revue du mainteneur | Administrateurs du dépôt | M |
| Faible | Réparer les liens locaux confirmés et vérifier les remplacements pour les candidats externes 404 | Modules 02 à 12 et navigation racine | M |
| Faible | Régénérer les traductions après la fusion des modifications sources anglaises approuvées | Responsables de l'automatisation des traductions | S |

## Décisions humaines

- Assigner des propriétaires responsables aux groupes d'alertes non résolus et à l'exécution d'exemples incomplète
  les rôles de propriétaire dans ce rapport ne sont pas des assignations à des personnes nommées.
- Décider de conserver les leçons héritées ou de financer des migrations SDK entièrement validées.
- Restaurer l'accès aux artefacts corrigés indisponibles, ou choisir des
  remplacements pris en charge après examen de compatibilité. Ne contournez pas les vérifications de certificat.
- Décider des suppressions d'alerte uniquement après inspection de l'applicabilité restreinte
  des preuves ; aucune n'a été effectuée ici.
- Si un candidat secret est authentique, le faire tourner et décider si l'historique nécessite
  une réécriture. Aucune rotation d'identifiants ni opération destructive sur l'historique n'a été tentée.
- Demander à un administrateur de vérifier les paramètres de scanner inaccessibles et de décider si
  la désactivation du rapport privé est intentionnelle selon la politique MSRC.
- Fournir des environnements de test cloud/base de données approuvés et des identifiants via
  des canaux sécurisés pour les validations en direct restantes.

## Preuves et verdict

La session d'audit conserve des exportations d'alertes horodatées avant/après, des erreurs d'API,
les métadonnées de publication officielles, l'inventaire et les JSON de pin, les journaux de commandes npm,
`pip-audit` sorties, résultats exacts des vérifications de requêtes stdio, résultats de liens, et un
rapport Gitleaks expurgé. Le compagnon restreint référence ces artefacts
sans divulguer d'identifiants ni d'enregistrements de sécurité authentifiés bruts.

**À jour avec la dernière spécification MCP : partiellement. Tous les exemples fonctionnent :
non établis. Sécurisé : non établi.** La base de référence est à jour et
les défauts spécifiques d'enseignement et des calculateurs sont corrigés, mais huit serveurs observés
restent sur un protocole hérité et une couverture substantielle de l'exécution/de la sécurité
n'est pas vérifiée. La dernière requête en direct a encore **185 alertes Dependabot ouvertes :
21 critiques, 45 élevées, 97 moyennes et 22 faibles**. Trois PR déplacent désormais 149 instances d'alerte d'origine
en dehors de leurs plages rapportées localement ; trois autres alertes en direct
étaient déjà claires dans main audité, et 33 restent affectées ou non remédiées
localement. Les comptes d'analyse de secrets sont inconnus, pas zéro.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->