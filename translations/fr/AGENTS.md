# AGENTS.md

## Présentation du projet

**MCP for Beginners** est un programme éducatif open source pour apprendre le Model Context Protocol (MCP) - un cadre normalisé pour les interactions entre les modèles d’IA et les applications clientes. Ce dépôt fournit des ressources pédagogiques complètes, accompagnées d’exemples de code pratiques dans plusieurs langages de programmation.

### Technologies clés

- **Langages de programmation** : C#, Java, JavaScript, TypeScript, Python, Rust
- **Frameworks et SDK** : 
  - SDK MCP modulaire (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - SDK MCP Python 2.x (`MCPServer`, anciennement FastMCP) pour Python
  - LangChain4j (Java)
- **Bases de données** : PostgreSQL avec l’extension pgvector
- **Plateformes cloud** : Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Outils de build** : npm, Maven, pip, Cargo
- **Documentation** : Markdown avec traduction multilingue automatisée (plus de 48 langues)

### Architecture

- **13 modules du programme (00-12)** : parcours d’apprentissage progressif, des fondamentaux aux sujets avancés
- **Travaux pratiques** : exercices pratiques avec du code de solution complet dans plusieurs langages
- **Projets d’exemple** : implémentations fonctionnelles de serveurs et de clients MCP
- **Système de traduction** : workflow GitHub Actions automatisé pour la prise en charge multilingue
- **Ressources graphiques** : répertoire d’images centralisé avec des versions traduites

## Versions MCP actuelles

Vérifié le **2026-12-04 (UTC)** à partir des sources officielles ci-dessous. Il s’agit de
cibles de migration, et non d’une affirmation selon laquelle tous les exemples ont déjà été migrés.
La page d’accueil des spécifications et l’historique complet des versions publiées
indiquent tous deux que **2026-07-28** est la dernière révision stable. Ne ciblez pas de
brouillon ni de version candidate.

| Composant | Version cible | Prise en charge du protocole ou politique d’exécution | Source officielle |
|---|---|---|---|
| Spécification MCP | `2026-07-28` | Révision stable actuelle | [Spécification](https://modelcontextprotocol.io/specification/2026-07-28), [versions](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [journal des modifications](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| SDK Python (`mcp`) | `2.3.0` | Utilisez l’API actuelle `MCPServer` et vérifiez le protocole cible | [Version](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| SDK TypeScript/JavaScript | `2.4.0` | Utilisez les packages modulaires client, serveur et core ; n’utilisez pas l’adaptateur hérité pour les nouveaux exemples | [Version](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| Adaptateur Node TypeScript/JavaScript | `2.1.2` | Les versions de l’adaptateur suivent leur propre séquence | [Versions des packages du SDK](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| SDK C# (`ModelContextProtocol`) | `2.4.1` | Vérifiez la découverte moderne et la négociation pour chaque requête, pas seulement la version du package ; la version 2.4.1 (2026-12-04) corrige la sérialisation du contenu annoté, écrit les propriétés définies par l’utilisateur à null et corrige le double encodage base64 dans l’échantillonnage ; l’extension Tasks est le package `ModelContextProtocol.Extensions.Tasks` 2.4.1 distinct (dépendance à version exacte) | [Version](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| SDK Java | `2.2.0` | Utilisez `io.modelcontextprotocol.modern` ; l’API héritée n’est pas la cible | [Version](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Sélectionnez explicitement `MODERN` ; une valeur par défaut héritée ne garantit pas la conformité | [Version](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| SDK Rust (`rmcp`) | `3.12.1` | Vérifiez le comportement avec le protocole cible après la migration de l’API | [Version](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| SDK Go, si un remplacement nécessite Go | `1.9.0` | Prend en charge la révision cible ; n’ajoutez pas un autre langage sans raison propre à la leçon | [Version](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.17.0` | Utilisez cette version stable, et non une valeur par défaut plus ancienne du miroir de packages | [Version](https://github.com/modelcontextprotocol/inspector/releases/tag/2.17.0) |
| Suite de conformité en amont | `0.2.0-alpha.12` (commit `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Épinglée dans [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml) ; les échecs attendus sont établis comme référence dans [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Épinglage sur une préversion : la balise npm `latest` (`0.1.16`) est antérieure à `2026-07-28` et ne comporte aucun ensemble d’exigences pour cette version. Réépinglez sur une version stable lorsqu’une version couvrant `2026-07-28` sera disponible | [Dépôt de conformité](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Dernière version LTS vérifiée ; utilisez la même cible dans les instructions des exemples et dans l’intégration continue | [Index des versions](https://nodejs.org/dist/index.json) |
| SDK / runtime .NET | `10.0.404` / `10.0.15` | Canal LTS actif actuel ; cible `net10.0` | [Métadonnées des versions](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | La dernière famille Java LTS est la 25 | [Familles LTS](https://api.adoptium.net/v3/info/available_releases), [version](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Version CPython prise en charge, choisie pour permettre une validation reproductible des exemples ; cela ne signifie pas que 3.13 est la dernière version mineure | [Versions Windows](https://www.python.org/downloads/windows/), [version](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Compilateur stable actuel vérifié | [Manifeste du canal stable](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Chaque leçon et fichier README d’exemple actuel doit indiquer :

> Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez le [journal des modifications de la révision](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
comme liste de contrôle pour la migration. Une mise à niveau du SDK seule ne suffit pas : testez
`server/discover`, les métadonnées de requête, `resultType`, les erreurs de version et chaque
fonctionnalité exposée par l’exemple. Mettez à niveau ou remplacez les exemples plutôt que de présenter
un comportement de protocole hérité comme étant actuel. Signalez clairement les blocages inévitables et
marquez les vérifications non exécutées comme **NON VÉRIFIÉES**, en indiquant leur raison.

Un appel réussi dans MCP Inspector, une restauration de packages réussie et un scénario de conformité
en amont réussi répondent à trois questions différentes : « ce pair répond-il à cet appel ? », « ces
packages sont-ils résolus ? » et « cette implémentation satisfait-elle aux vérifications de ce
scénario ? ». Ne présentez pas l’un comme preuve d’un autre.


à des fins de traçabilité. Lorsqu’un audit plus récent ou ce tableau contredit un
audit plus ancien, la source datée la plus récente prévaut. Indiquez-le explicitement lorsque vous mettez à jour une
page qui cite un audit plus ancien, au lieu de supprimer l’enregistrement précédent.


## Commandes de configuration

Il s’agit d’un dépôt axé sur la documentation. La plupart des opérations de configuration ont lieu dans les projets d’exemple et les travaux pratiques individuels.

### Configuration du dépôt

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Utilisation des projets d’exemple

Les projets d’exemple se trouvent dans :
- `03-GettingStarted/samples/` - Exemples propres à chaque langage
- `03-GettingStarted/01-first-server/solution/` - Premières implémentations de serveur
- `03-GettingStarted/02-client/solution/` - Implémentations de client
- `11-MCPServerHandsOnLabs/` - Travaux pratiques complets d’intégration de bases de données

Chaque projet d’exemple contient ses propres instructions de configuration :

#### Projets TypeScript/JavaScript
```bash
cd <project-directory>
npm install
npm start
```

#### Projets Python
```bash
cd <project-directory>
pip install -r requirements.txt
# or
pip install -e .
python main.py
```

#### Projets Java
```bash
cd <project-directory>
mvn clean install
mvn spring-boot:run
```

## Workflow de développement

### Préparation pour MCP 7-28

#### Liste de contrôle de préparation du dépôt

- [x] **Clarté pour les nouveaux contributeurs** : ce fichier définit l’objectif du dépôt,
  sa structure, les règles de contribution et les chemins de configuration des exemples.
- [x] **Commandes de build/test/lint avec indicateurs exacts** :
  - Vérification du lint de la documentation du dépôt :
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Audit des liens de la documentation du dépôt :
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Validation des exemples TypeScript :
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Validation des exemples Python :
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Validation des exemples Java :
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Un workflow réaliste pouvant devenir un outil MCP** :
  `validate_curriculum_change`
- [x] **Les entrées/sorties sont explicites** (voir la spécification ci-dessous).
- [x] **Les autorisations et les modes de défaillance sont documentés** (voir la spécification ci-dessous).
- [x] **La testabilité en intégration continue est explicite** (commandes déterministes, codes
  de sortie explicites et sorties lisibles par machine).

#### Workflow candidat pour un outil MCP : `validate_curriculum_change`

##### Objectif

Valider les modifications de la documentation du programme et vérifier la santé du code
d’exemple représentatif avant la fusion.

##### Entrées

- `changed_paths: string[]` (obligatoire) - chemins relatifs modifiés dans la PR.
- `run_docs_lint: boolean` (par défaut `true`)
- `run_links_audit: boolean` (par défaut `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (par défaut, tous les `false`)

##### Sorties

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Autorisations

- Lire les fichiers de l’espace de travail et écrire uniquement les artefacts générés par l’outil (par exemple, les rapports de lint
  et les journaux de test) ; aucune écriture dans `translations/` ni dans
  `translated_images/`.
- Exécuter des commandes shell locales.
- Accès réseau facultatif uniquement pour la restauration des packages (`npm ci`,
  `python -m pip install`, résolution des dépendances `mvn`).
- Aucune autorisation pour pousser, fusionner ou modifier `translations/` ni
  `translated_images/`.

##### Modes de défaillance

- `E_NO_INPUT_PATHS` : `changed_paths` est vide.
- `E_INVALID_PATH` : le chemin d’entrée sort de la racine du dépôt.
- `E_LINT_FAILED` : le lint Markdown renvoie un code différent de zéro.
- `E_LINK_AUDIT_FAILED` : la commande d’audit des liens renvoie un code différent de zéro.
- `E_SAMPLE_TEST_FAILED` : le test/build de l’exemple renvoie un code différent de zéro.
- `E_TIMEOUT` : la commande a dépassé le délai d’expiration configuré.

##### Contrat CI recommandé

Pour automatiser la validation, configurez une tâche CI qui :

- Se déclenche lors des demandes de tirage qui modifient `*.md`, le code d’exemple ou ce fichier.
- Exécute les commandes exactes indiquées ci-dessus.
- Conserve les journaux comme artefacts.
- Fait échouer la tâche avec tout code de sortie différent de zéro.

#### Si vous livrez un serveur MCP depuis ce dépôt

- [ ] Lisez le journal des modifications final de MCP `2026-07-28` :
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Vérifiez que la version du SDK sélectionnée prend en charge MCP `2026-07-28` :
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Supprimez les hypothèses de session et de négociation initiale ; traitez chaque requête comme
  autonome :
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Envoyez les en-têtes `Mcp-Method` et `Mcp-Name` pour les requêtes HTTP brutes :
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Renvoyez Invalid Params (`-32602`) pour une ressource manquante.
- [ ] Migrez Roots, Sampling, Logging et Dynamic Client
  Registration, désormais obsolètes :
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Utilisez l’extension Tasks plutôt que l’ancienne API core expérimentale :
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Examinez l’autorisation pour renforcer OAuth et OpenID Connect :
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Structure de la documentation

- **Modules 00-12** : contenu principal du programme dans l’ordre séquentiel (le module 12 est `12-tooling`)
- **translations/** : versions linguistiques (générées automatiquement, ne pas modifier directement)
- **translated_images/** : versions localisées des images (générées automatiquement)
- **images/** : images et diagrammes sources

### Modifications de la documentation

1. Modifiez uniquement les fichiers Markdown anglais dans les répertoires des modules racine (00-12)
2. Mettez à jour les images dans le répertoire `images/` si nécessaire
3. L’action GitHub co-op-translator générera automatiquement les traductions
4. Les traductions sont régénérées lors d’un push vers la branche main

### Utilisation des traductions

- **Traduction automatisée** : le workflow GitHub Actions gère toutes les traductions
- **Ne modifiez PAS manuellement** les fichiers du répertoire `translations/`
- Les métadonnées de traduction sont intégrées à chaque fichier traduit
- Langues prises en charge : plus de 48 langues, dont l’arabe, le chinois, le français, l’allemand, l’hindi, le japonais, le coréen, le portugais, le russe, l’espagnol et bien d’autres

## Instructions de test

### Validation de la documentation

Comme il s’agit principalement d’un dépôt de documentation, les tests portent sur :

1. **Audit des modèles de liens** : répertorier les liens Markdown à examiner

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Validation des exemples de code** : vérifier que les exemples de code se compilent/s’exécutent

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Lint Markdown** : vérifier la cohérence du formatage

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Tests des projets d’exemple

Chaque exemple propre à un langage comprend sa propre méthode de test :

#### TypeScript/JavaScript
```bash
npm test
npm run build
```

#### Python
```bash
pytest
python -m pytest tests/
```

#### Java
```bash
mvn test
mvn verify
```

## Directives de style du code

### Style de documentation

- Utilisez un langage clair et adapté aux débutants
- Incluez des exemples de code dans plusieurs langages, le cas échéant
- Respectez les bonnes pratiques Markdown :
  - Utilisez des titres de style ATX (syntaxe `#`)
  - Utilisez des blocs de code délimités avec des identifiants de langage
  - Incluez un texte alternatif descriptif pour les images
  - Gardez des longueurs de ligne raisonnables (aucune limite stricte, mais faites preuve de bon sens)

### Style des exemples de code

#### TypeScript/JavaScript
- Utilisez les modules ES (`import`/`export`)
- Respectez les conventions du mode strict de TypeScript
- Incluez des annotations de type
- Ciblez ES2022

#### Python
- Respectez les conventions de style PEP 8
- Utilisez des annotations de type lorsque cela est approprié
- Incluez des docstrings pour les fonctions et les classes
- Utilisez les fonctionnalités modernes de Python (3.10+, version minimale prise en charge par le SDK `mcp`)

#### Java
- Respectez les conventions de Spring Boot
- Utilisez les fonctionnalités de Java 21
- Respectez la structure standard des projets Maven
- Incluez des commentaires Javadoc

### Organisation des fichiers

```
<module-number>-<ModuleName>/
├── README.md              # Main module content
├── samples/               # Code examples (if applicable)
│   ├── typescript/
│   ├── python/
│   ├── java/
│   └── ...
└── solution/              # Complete working solutions
    └── <language>/
```

## Compilation et déploiement

### Déploiement de la documentation

Le dépôt utilise GitHub Pages ou un service similaire pour héberger la documentation (le cas échéant). Les modifications apportées à la branche principale déclenchent :

1. Le processus de traduction (`.github/workflows/co-op-translator.yml`)
2. La traduction automatisée de tous les fichiers Markdown en anglais
3. La localisation des images, au besoin

### Aucun processus de compilation requis

Ce dépôt contient principalement de la documentation Markdown. Aucune étape de compilation ou de génération n'est nécessaire pour le contenu principal du cursus.

### Déploiement de projets d'exemple

Les projets d'exemple individuels peuvent inclure des instructions de déploiement :
- Consultez `03-GettingStarted/09-deployment/` pour obtenir des instructions de déploiement de serveurs MCP
- Exemples de déploiement Azure Container Apps dans `11-MCPServerHandsOnLabs/`

## Directives de contribution

### Processus de demande de tirage

1. **Fork et clonage** : créez un fork du dépôt et clonez-le localement
2. **Créer une branche** : utilisez des noms de branche descriptifs (p. ex., `fix/typo-module-3`, `add/python-example`)
3. **Apporter des modifications** : modifiez uniquement les fichiers Markdown en anglais (pas les traductions)
4. **Tester localement** : vérifiez que le rendu Markdown est correct
5. **Soumettre une PR** : utilisez des titres et des descriptions de PR clairs
6. **CLA** : signez le contrat de licence des contributeurs Microsoft lorsque cela vous est demandé

### Format du titre de PR

Utilisez des titres clairs et descriptifs :
- `[Module XX] Brief description` pour les modifications propres à un module
- `[Samples] Description` pour les modifications apportées aux exemples de code
- `[Docs] Description` pour les mises à jour générales de la documentation

### Contributions possibles

- Corrections de bogues dans la documentation ou les exemples de code
- Nouveaux exemples de code dans d'autres langages
- Clarifications et améliorations du contenu existant
- Nouvelles études de cas ou nouveaux exemples pratiques
- Signalements de problèmes concernant du contenu peu clair ou incorrect

### À NE PAS faire

- Ne modifiez pas directement les fichiers du répertoire `translations/`
- Ne modifiez pas le répertoire `translated_images/`
- N'ajoutez pas de gros fichiers binaires sans en discuter
- Ne modifiez pas les fichiers du processus de traduction sans coordination

## Notes supplémentaires

### Maintenance du dépôt

- **Journal des modifications** : toutes les modifications importantes sont consignées dans `changelog.md`
- **Guide d'étude** : utilisez `study_guide.md` pour avoir un aperçu de la navigation dans le cursus
- **Modèles de problèmes** : utilisez les modèles de problèmes GitHub pour signaler des bogues et demander des fonctionnalités
- **Code de conduite** : tous les contributeurs doivent respecter le Code de conduite Open Source de Microsoft

### Parcours d'apprentissage

Suivez les modules dans l'ordre (00-12) pour un apprentissage optimal :
1. **00-02** : fondamentaux (introduction, concepts de base, sécurité)
2. **03** : prise en main avec une mise en œuvre pratique
3. **04-05** : mise en œuvre pratique et sujets avancés
4. **06-10** : communauté, bonnes pratiques et applications concrètes
5. **11** : ateliers complets d'intégration de bases de données (13 ateliers séquentiels)
6. **12** : outils pour le développement MCP

### Ressources d'assistance

- **Documentation** : https://modelcontextprotocol.io/
- **Spécification** : https://modelcontextprotocol.io/specification/2026-07-28/
- **Communauté** : https://github.com/orgs/modelcontextprotocol/discussions
- **Discord** : serveur Discord Microsoft Foundry
- **Cours connexes** : consultez README.md pour découvrir d'autres parcours d'apprentissage Microsoft

### Dépannage courant

**Q : Ma PR échoue à la vérification de traduction**
A : Assurez-vous de n'avoir modifié que des fichiers Markdown en anglais dans les répertoires de modules à la racine, et non les versions traduites.

**Q : Comment ajouter une nouvelle langue ?**
A : La prise en charge des langues est gérée par le processus co-op-translator. Ouvrez un problème pour discuter de l'ajout de nouvelles langues.

**Q : Les exemples de code ne fonctionnent pas**
A : Assurez-vous d'avoir suivi les instructions de configuration dans le fichier README de l'exemple concerné. Vérifiez que les bonnes versions des dépendances sont installées.

**Q : Les images ne s'affichent pas**
A : Vérifiez que les chemins des images sont relatifs et utilisent des barres obliques. Les images doivent se trouver dans le répertoire `images/` ou dans `translated_images/` pour les versions localisées.

### Considérations relatives aux performances

- Le processus de traduction peut prendre plusieurs minutes
- Les grandes images doivent être optimisées avant la validation
- Veillez à ce que les fichiers Markdown individuels soient ciblés et de taille raisonnable
- Utilisez des liens relatifs pour une meilleure portabilité

### Gouvernance du projet

Ce projet suit les pratiques de Microsoft en matière de logiciels libres :
- Licence MIT pour le code et la documentation
- Code de conduite Open Source de Microsoft
- CLA obligatoire pour les contributions
- Problèmes de sécurité : suivez les directives de SECURITY.md
- Assistance : consultez SUPPORT.md pour obtenir des ressources d'aide

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->