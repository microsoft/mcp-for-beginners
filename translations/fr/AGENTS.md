# AGENTS.md

## Présentation du projet

**MCP for Beginners** est un cursus pédagogique open source consacré à l’apprentissage du Model Context Protocol (MCP) - un cadre normalisé pour les interactions entre les modèles d’IA et les applications clientes. Ce dépôt fournit des ressources pédagogiques complètes, accompagnées d’exemples de code pratiques dans plusieurs langages de programmation.

### Technologies clés

- **Langages de programmation**: C#, Java, JavaScript, TypeScript, Python, Rust
- **Frameworks et SDK**: 
  - SDK MCP modulaire (`@modelcontextprotocol/server`, `@modelcontextprotocol/client`)
  - Spring Boot (Java)
  - SDK MCP Python 2.x (`MCPServer`, anciennement FastMCP) pour Python
  - LangChain4j (Java)
- **Bases de données**: PostgreSQL avec l’extension pgvector
- **Plateformes cloud**: Azure (Container Apps, OpenAI, Content Safety, Application Insights)
- **Outils de build**: npm, Maven, pip, Cargo
- **Documentation**: Markdown avec traduction multilingue automatisée (plus de 48 langues)

### Architecture

- **13 modules de formation (00-12)**: Parcours d’apprentissage progressif, des notions fondamentales aux sujets avancés
- **Ateliers pratiques**: Exercices pratiques avec le code complet des solutions dans plusieurs langages
- **Projets exemples**: Implémentations fonctionnelles de serveurs et de clients MCP
- **Système de traduction**: Workflow GitHub Actions automatisé pour la prise en charge multilingue
- **Ressources graphiques**: Répertoire centralisé d’images avec des versions traduites

## Versions actuelles de MCP

Vérifié le **2026-12-04 (UTC)** auprès des sources officielles ci-dessous. Il s’agit de
cibles de migration, et non d’une affirmation selon laquelle tous les exemples ont déjà été migrés.
La page d’accueil de la spécification et l’historique complet des versions publiées
indiquent tous deux que **2026-07-28** est la dernière révision stable. Ne ciblez pas
un brouillon ou une version candidate.

| Composant | Version cible | Prise en charge du protocole ou politique d’exécution | Source officielle |
|---|---|---|---|
| Spécification MCP | `2026-07-28` | Révision stable actuelle | [Spécification](https://modelcontextprotocol.io/specification/2026-07-28), [versions](https://github.com/modelcontextprotocol/modelcontextprotocol/releases), [journal des modifications](https://modelcontextprotocol.io/specification/2026-07-28/changelog) |
| SDK Python (`mcp`) | `2.3.0` | Utilisez l’API actuelle `MCPServer` et vérifiez le protocole cible | [Version](https://github.com/modelcontextprotocol/python-sdk/releases/tag/v2.3.0) |
| TypeScript/SDK JavaScript | `2.4.0` | Utilisez les packages modulaires client, serveur et core ; n’utilisez pas l’adaptateur historique pour les nouveaux exemples | [Version](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| TypeScript/Adaptateur JavaScript Node | `2.1.2` | Les versions de l’adaptateur suivent leur propre séquence | [Versions des packages du SDK](https://github.com/modelcontextprotocol/typescript-sdk/releases/tag/v2.4.0) |
| C# SDK (`ModelContextProtocol`) | `2.4.1` | Vérifiez la découverte moderne et la négociation pour chaque requête, pas seulement la version du package ; la version 2.4.1 (2026-12-04) corrige la sérialisation du contenu annoté, écrit les propriétés définies par l’utilisateur dont la valeur est null et corrige le double encodage base64 dans le sampling ; l’extension Tasks est fournie dans le package distinct `ModelContextProtocol.Extensions.Tasks` 2.4.1 (dépendance à une version exacte) | [Version](https://github.com/modelcontextprotocol/csharp-sdk/releases/tag/v2.4.1) |
| SDK Java | `2.2.0` | Utilisez `io.modelcontextprotocol.modern`; l’API historique n’est pas la cible | [Version](https://github.com/modelcontextprotocol/java-sdk/releases/tag/v2.2.0) |
| Spring AI | `2.1.0` | Sélectionnez `MODERN` explicitement ; une valeur par défaut héritée ne garantit pas la conformité | [Version](https://github.com/spring-projects/spring-ai/releases/tag/v2.1.0) |
| SDK Rust (`rmcp`) | `3.12.1` | Vérifiez le comportement vis-à-vis du protocole cible après la migration de l’API | [Version](https://github.com/modelcontextprotocol/rust-sdk/releases/tag/rmcp-v3.12.1) |
| SDK Go, si un remplacement nécessite Go | `1.9.0` | Prend en charge la révision cible ; n’ajoutez pas un autre langage sans raison propre à une leçon | [Version](https://github.com/modelcontextprotocol/go-sdk/releases/tag/v1.9.0) |
| MCP Inspector | `2.18.0` | Utilisez cette version stable, et non une ancienne version par défaut d’un miroir de packages | [Version](https://github.com/modelcontextprotocol/inspector/releases/tag/2.18.0) |
| Suite de conformité upstream | `0.2.0-alpha.12` (commit `c37eec888e1c6ff140af79987a40008548b7cc5f`) | Version épinglée dans [`.github/workflows/conformance.yml`](../../.github/workflows/conformance.yml); les échecs attendus sont consignés comme référence dans [`.github/conformance/canonical-expected-failures.yml`](../../.github/conformance/canonical-expected-failures.yml). Il s’agit d’un épinglage à une préversion : le tag npm `latest` associé (`0.1.16`) est antérieur à `2026-07-28` et ne comporte aucun ensemble d’exigences pour cette version. Épinglez une version stable dès qu’elle prendra en charge `2026-07-28` | [Dépôt de conformité](https://github.com/modelcontextprotocol/conformance) |
| Node.js | `26.14.0` | Dernière version LTS vérifiée ; utilisez la même cible dans les instructions des exemples et dans la CI | [Index des versions](https://nodejs.org/dist/index.json) |
| SDK .NET / environnement d’exécution | `10.0.404` / `10.0.15` | Canal LTS actif actuel ; ciblez `net10.0` | [Métadonnées des versions](https://builds.dotnet.microsoft.com/dotnet/release-metadata/10.0/releases.json) |
| Java | `25.0.5.1+2` (Temurin) | La dernière famille Java LTS est la version 25 | [Familles LTS](https://api.adoptium.net/v3/info/available_releases), [version](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2) |
| Python | `3.13.17` | Version de CPython prise en charge, choisie pour une validation reproductible des exemples ; cela ne signifie pas que 3.13 est la version mineure la plus récente | [Versions Windows](https://www.python.org/downloads/windows/), [version](https://www.python.org/downloads/release/python-31317/) |
| Rust | `1.100.1` | Compilateur stable actuel vérifié | [Manifeste du canal stable](https://static.rust-lang.org/dist/channel-rust-stable.toml) |

Le README de chaque leçon et exemple actuel doit indiquer :

> Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez le [journal des modifications de la révision](https://modelcontextprotocol.io/specification/2026-07-28/changelog)
comme liste de contrôle pour la migration. Une mise à niveau du SDK ne suffit pas : testez
`server/discover`, les métadonnées des requêtes, `resultType`, les erreurs de version et chaque
fonctionnalité exposée par l’exemple. Mettez à niveau ou remplacez les exemples au lieu de présenter
le comportement d’un ancien protocole comme actuel. Gardez visibles les blocages inévitables et
marquez les vérifications non exécutées comme **NON VÉRIFIÉES** en précisant leur raison.

Un appel réussi dans MCP Inspector, une restauration de packages réussie et un scénario
de conformité upstream réussi répondent à trois questions différentes : « ce
pair répond-il à cet appel ? », « ces packages sont-ils résolus ? » et « cette
implémentation satisfait-elle aux vérifications de ce scénario ? ». Ne présentez pas l’un comme preuve
d’un autre.

**Historique des audits:** Les audits et analyses des écarts antérieurs datés restent dans l’historique
à des fins de traçabilité. Lorsqu’un audit plus récent ou ce tableau contredit un audit
antérieur, la source datée la plus récente prévaut. Indiquez-le explicitement lorsque vous mettez à jour une
page qui cite un ancien audit, au lieu de supprimer l’enregistrement antérieur.

## Commandes de configuration

Ce dépôt est principalement consacré à la documentation. La majeure partie de la configuration s’effectue dans les projets exemples et les ateliers individuels.

### Configuration du dépôt

```bash
# Clone the repository
git clone https://github.com/microsoft/mcp-for-beginners.git
cd mcp-for-beginners
```

### Utilisation des projets exemples

Les projets exemples se trouvent dans :
- `03-GettingStarted/samples/` - Exemples propres à chaque langage
- `03-GettingStarted/01-first-server/solution/` - Premières implémentations de serveurs
- `03-GettingStarted/02-client/solution/` - Implémentations de clients
- `11-MCPServerHandsOnLabs/` - Ateliers complets d’intégration de bases de données

Chaque projet exemple contient ses propres instructions de configuration :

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

### Préparation à MCP 7-28

#### Liste de contrôle de préparation du dépôt

- [x] **Clarté pour les nouveaux contributeurs**: Ce fichier définit l’objectif du dépôt,
  sa structure, les règles de contribution et les chemins de configuration des exemples.
- [x] **Commandes de build/de test/et de lint avec leurs options exactes**:
  - Lint de la documentation du dépôt :
    `npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"`
  - Audit des motifs de liens dans la documentation du dépôt :
    `find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"`
  - Validation des exemples TypeScript :
    `cd 03-GettingStarted/samples/typescript && npm ci && npm test && npm run build`
  - Validation des exemples Python :
    `cd 03-GettingStarted/samples/python && python -m pip install -r requirements.txt "pytest>=9.2.0,<10" && python -m pytest -q`
  - Validation des exemples Java :
    `cd 03-GettingStarted/samples/java/calculator && mvn -B -ntp test verify`
- [x] **Un workflow réaliste pouvant devenir un outil MCP**:
  `validate_curriculum_change`
- [x] **Les entrées/sorties sont explicites** (voir la spécification ci-dessous).
- [x] **Les autorisations et les modes de défaillance sont documentés** (voir la spécification ci-dessous).
- [x] **La possibilité de tester en CI est explicite** (commandes déterministes, codes de sortie
  explicites et sorties lisibles par machine).

#### Workflow candidat pour un outil MCP : `validate_curriculum_change`

##### Objectif

Valider les modifications de la documentation du cursus et le bon fonctionnement
d’exemples de code représentatifs avant la fusion.

##### Entrées

- `changed_paths: string[]` (obligatoire) - chemins relatifs modifiés dans la PR.
- `run_docs_lint: boolean` (valeur par défaut `true`)
- `run_links_audit: boolean` (valeur par défaut `true`)
- `run_samples: { typescript?: boolean, python?: boolean, java?: boolean }`
  (par défaut, tous `false`)

##### Sorties

- `status: "ok" | "failed"`
- `checks: Array<{ name: string, command: string, exit_code: number,
  summary: string }>`
- `artifacts: Array<{ type: "log" | "report", path: string }>`
- `failed_checks: string[]`

##### Autorisations

- Lecture des fichiers de l’espace de travail et écriture des artefacts générés par l’outil (par exemple, rapports
  de lint et journaux de test) uniquement ; aucune écriture dans `translations/` ni dans
  `translated_images/`.
- Exécution de commandes shell locales.
- Accès réseau facultatif uniquement pour la restauration des packages (`npm ci`,
  `python -m pip install`, `mvn` résolution des dépendances).
- Aucune autorisation de pousser, de fusionner ou de modifier `translations/` ni
  `translated_images/`.

##### Modes de défaillance

- `E_NO_INPUT_PATHS`: `changed_paths` vide.
- `E_INVALID_PATH`: le chemin d’entrée sort de la racine du dépôt.
- `E_LINT_FAILED`: le lint Markdown se termine avec un code non nul.
- `E_LINK_AUDIT_FAILED`: la commande d’audit des liens se termine avec un code non nul.
- `E_SAMPLE_TEST_FAILED`: le test/build de l’exemple se termine avec un code non nul.
- `E_TIMEOUT`: la commande a dépassé le délai configuré.

##### Contrat CI recommandé

Pour automatiser la validation, configurez une tâche CI qui :

- Se déclenche pour les pull requests modifiant `*.md`, le code des exemples ou ce fichier.
- Exécute les commandes exactes indiquées ci-dessus.
- Conserve les journaux sous forme d’artefacts.
- Fait échouer la tâche pour tout code de sortie non nul.

#### Si vous distribuez un serveur MCP depuis ce dépôt

- [ ] Consultez le journal des modifications de la version finale de MCP `2026-07-28` :
  <https://modelcontextprotocol.io/specification/2026-07-28/changelog>
- [ ] Vérifiez que la version du SDK sélectionnée prend en charge MCP `2026-07-28`:
  <https://modelcontextprotocol.io/docs/sdk>
- [ ] Supprimez les hypothèses relatives aux sessions et aux négociations initiales ; considérez chaque requête comme
  autonome :
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle>
- [ ] Envoyez les en-têtes `Mcp-Method` et `Mcp-Name` pour les requêtes HTTP brutes :
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http>
- [ ] Renvoyez Invalid Params (`-32602`) pour une ressource manquante.
- [ ] Migrez les fonctionnalités obsolètes Roots, Sampling, Logging et Dynamic Client
  Registration :
  <https://modelcontextprotocol.io/specification/2026-07-28/deprecated>
- [ ] Utilisez l’extension Tasks plutôt que l’ancienne API expérimentale du cœur :
  <https://modelcontextprotocol.io/extensions/tasks>
- [ ] Examinez l’autorisation pour renforcer la sécurité d’OAuth et d’OpenID Connect :
  <https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization>

### Structure de la documentation

- **Modules 00-12**: Contenu principal du cursus en ordre séquentiel (le module 12 est `12-tooling`)
- **translations/**: Versions propres à chaque langue (générées automatiquement, ne pas modifier directement)
- **translated_images/**: Versions localisées des images (générées automatiquement)
- **images/**: Images et diagrammes sources

### Modification de la documentation

1. Modifiez uniquement les fichiers Markdown en anglais dans les répertoires racine des modules (00-12)
2. Mettez à jour les images dans le répertoire `images/` si nécessaire
3. L’action GitHub co-op-translator générera automatiquement les traductions
4. Les traductions sont régénérées lors d’un push vers la branche main

### Utilisation des traductions

- **Traduction automatisée**: Un workflow GitHub Actions gère toutes les traductions
- **Ne modifiez PAS manuellement** les fichiers du répertoire `translations/` concerné
- Les métadonnées de traduction sont intégrées à chaque fichier traduit
- Langues prises en charge : plus de 48 langues, dont l’arabe, le chinois, le français, l’allemand, l’hindi, le japonais, le coréen, le portugais, le russe, l’espagnol et bien d’autres

## Instructions de test

### Validation de la documentation

Ce dépôt étant principalement consacré à la documentation, les tests portent sur :

1. **Audit des motifs de liens**: Lister les liens Markdown pour examen

   ```bash
   # List Markdown links (pattern audit)
   find . -name "*.md" -not -path "*/node_modules/*" -not -path "./translations/*" -not -path "./translated_images/*" -print0 | xargs -0 grep -En "\[.*\]\(.*\)"
   ```

2. **Validation des exemples de code**: Vérifier que les exemples de code se compilent/s’exécutent

   ```bash
   # Navigate to specific sample and run its tests
   cd 03-GettingStarted/samples/typescript
   npm install && npm test
   ```

3. **Lint Markdown**: Vérifier la cohérence du formatage

   ```bash
   # Use markdownlint if needed
   npx --yes markdownlint-cli2 "**/*.md" "#node_modules" "#translations" "#translated_images"
   ```

### Tests des projets exemples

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

## Consignes de style du code

### Style de la documentation

- Utilisez un langage clair, adapté aux débutants
- Incluez des exemples de code dans plusieurs langages, le cas échéant
- Suivez les bonnes pratiques Markdown :
  - Utilisez la syntaxe de titres ATX (`#` syntaxe)
  - Utilisez des blocs de code délimités avec des identifiants de langage
  - Incluez un texte alternatif descriptif pour les images
  - Veillez à ce que les lignes restent d’une longueur raisonnable (pas de limite stricte, mais faites preuve de bon sens)

### Style des exemples de code

#### TypeScript/JavaScript
- Utilisez les modules ES (`import`/`export`)
- Respectez les conventions du mode strict de TypeScript
- Incluez des annotations de type
- Ciblez ES2022

#### Python
- Respectez les conventions de style PEP 8
- Utilisez des indications de type lorsque cela est approprié
- Incluez des docstrings pour les fonctions et les classes
- Utilisez les fonctionnalités modernes de Python (3.10+, la version minimale prise en charge par le `mcp` SDK)

#### Java
- Respectez les conventions Spring Boot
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

## Génération et déploiement

### Déploiement de la documentation

Le dépôt utilise GitHub Pages ou un service similaire pour héberger la documentation (le cas échéant). Les modifications apportées à la branche principale déclenchent :

1. Flux de traduction (`.github/workflows/co-op-translator.yml`)
2. Traduction automatisée de tous les fichiers Markdown en anglais
3. Localisation des images, si nécessaire

### Aucun processus de génération requis

Ce dépôt contient principalement de la documentation Markdown. Aucune compilation ni étape de génération n’est nécessaire pour le contenu principal du programme.

### Déploiement des projets exemples

Les projets exemples individuels peuvent inclure des instructions de déploiement :
- Consultez `03-GettingStarted/09-deployment/` pour obtenir des conseils sur le déploiement du serveur MCP
- Exemples de déploiement Azure Container Apps dans `11-MCPServerHandsOnLabs/`

## Consignes de contribution

### Processus de demande de fusion

1. **Créer un fork et cloner le dépôt**: Forkez le dépôt et clonez votre fork localement
2. **Créer une branche**: Utilisez des noms de branche descriptifs (par ex., `fix/typo-module-3`, `add/python-example`)
3. **Apporter des modifications**: Modifiez uniquement les fichiers Markdown en anglais (pas les traductions)
4. **Tester localement**: Vérifiez que le rendu Markdown est correct
5. **Soumettre une demande de fusion**: Utilisez des titres et des descriptions clairs pour les demandes de fusion
6. **CLA**: Signez le Microsoft Contributor License Agreement lorsque vous y êtes invité

### Format du titre d’une demande de fusion

Utilisez des titres clairs et descriptifs :
- `[Module XX] Brief description` pour les modifications propres à un module
- `[Samples] Description` pour les modifications apportées aux exemples de code
- `[Docs] Description` pour les mises à jour générales de la documentation

### Contributions attendues

- Corrections de bogues dans la documentation ou les exemples de code
- Nouveaux exemples de code dans d’autres langages
- Clarifications et améliorations du contenu existant
- Nouvelles études de cas ou nouveaux exemples pratiques
- Signalements de problèmes concernant du contenu imprécis ou incorrect

### À ne pas faire

- Ne modifiez pas directement les fichiers du `translations/` répertoire
- Ne modifiez pas le `translated_images/` répertoire
- N’ajoutez pas de gros fichiers binaires sans en discuter au préalable
- Ne modifiez pas les fichiers du flux de traduction sans coordination

## Remarques supplémentaires

### Maintenance du dépôt

- **Journal des modifications**: Toutes les modifications importantes sont consignées dans `changelog.md`
- **Guide d’étude**: Utilisez `study_guide.md` pour consulter la vue d’ensemble de la navigation dans le programme
- **Modèles de signalement de problèmes**: Utilisez les modèles de signalement de problèmes GitHub pour les rapports de bogues et les demandes de fonctionnalités
- **Code de conduite**: Tous les contributeurs doivent respecter le Microsoft Open Source Code of Conduct

### Parcours d’apprentissage

Suivez les modules dans l’ordre (00-12) pour un apprentissage optimal :
1. **00-02**: Notions fondamentales (Introduction, concepts fondamentaux, sécurité)
2. **03**: Bien démarrer avec une mise en œuvre pratique
3. **04-05**: Mise en œuvre pratique et sujets avancés
4. **06-10**: Communauté, bonnes pratiques et applications concrètes
5. **11**: Ateliers complets d’intégration de bases de données (13 ateliers à suivre dans l’ordre)
6. **12**: Outils pour le développement MCP

### Ressources d’assistance

- **Documentation**: https://modelcontextprotocol.io/
- **Spécification**: https://modelcontextprotocol.io/specification/2026-07-28/
- **Communauté et discussions**: [Discord Microsoft Foundry](https://aka.ms/foundry/discord)
- **Cours connexes**: Consultez README.md pour découvrir d’autres parcours d’apprentissage Microsoft

### Dépannage courant

**Q : Ma demande de fusion échoue à la vérification des traductions**
R : Assurez-vous de n’avoir modifié que des fichiers Markdown en anglais dans les répertoires de modules à la racine, et non les versions traduites.

**Q : Comment ajouter une nouvelle langue?**
R : La prise en charge des langues est gérée par le flux de travail co-op-translator. Ouvrez un problème pour discuter de l’ajout de nouvelles langues.

**Q : Les exemples de code ne fonctionnent pas**
R : Assurez-vous d’avoir suivi les instructions de configuration du fichier README de l’exemple concerné. Vérifiez que les bonnes versions des dépendances sont installées.

**Q : Les images ne s’affichent pas**
R : Vérifiez que les chemins d’accès aux images sont relatifs et utilisent des barres obliques. Les images doivent se trouver dans le `images/` répertoire ou dans le `translated_images/` pour les versions localisées.

### Considérations relatives aux performances

- L’exécution du flux de traduction peut prendre plusieurs minutes
- Les grandes images doivent être optimisées avant d’être validées
- Veillez à ce que chaque fichier Markdown soit ciblé et d’une taille raisonnable
- Utilisez des liens relatifs pour une meilleure portabilité

### Gouvernance du projet

Ce projet respecte les pratiques de l’open source de Microsoft :
- Licence MIT pour le code et la documentation
- Microsoft Open Source Code of Conduct
- CLA requise pour les contributions
- Problèmes de sécurité : suivez les consignes de SECURITY.md
- Assistance : consultez SUPPORT.md pour obtenir de l’aide

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->