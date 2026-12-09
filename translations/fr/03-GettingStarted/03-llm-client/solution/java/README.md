# Client LLM de calculatrice

> [!NOTE]
> Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Elle utilise LangChain4j 1.24.1 et Spring Boot 4.1.2. Le client sélectionne explicitement
> `2026-07-28`, et ne revient donc jamais silencieusement à une négociation héritée.
> Démarrez le serveur du chapitre 1 avec le transport `MODERN` de Spring AI 2.1.0.

Une application Java qui montre comment utiliser LangChain4j pour se connecter à un service de calculatrice MCP (Model Context Protocol) par l’intermédiaire de l’API compatible OpenAI de MiniMax.
Un LLM est un grand modèle de langage. Une définition d’outil indique au modèle quelles
opérations sont disponibles et quels arguments elles acceptent.

## Ce que vous apprendrez

Connecter un modèle à un serveur de calculatrice et examiner ses réponses.

## Prérequis

- Java 25 LTS (Temurin 25.0.5.1+2)
- Maven 3.9.16 (ou utilisez le wrapper Maven inclus)
- Une clé API MiniMax
- Le [serveur de calculatrice](../../../01-first-server/solution/java/README.md)
  exécuté à `http://127.0.0.1:8080/mcp`

Exécutez les commandes depuis ce répertoire. Les requêtes au fournisseur peuvent entraîner des frais.
Les exemples d’invites et les définitions d’outils sont envoyés à MiniMax ; utilisez
des exemples non sensibles si vous les modifiez.

Pour chaque appel d’outil proposé par le modèle, vérifiez le nom affiché et les arguments.
Saisissez `y` pour l’approuver ; toute autre réponse, ou l’exécution sans console interactive,
refuse l’appel. L’approbation ne garantit pas qu’un outil est sûr.

## Obtenir une clé API

Cette application utilise l’API compatible OpenAI de MiniMax. Suivez ces étapes pour obtenir votre clé et votre point de terminaison :

### 1. Choisir un point de terminaison
1. Utilisez `https://api.minimax.io/v1` pour le point de terminaison mondial
2. Utilisez `https://api.minimaxi.com/v1` pour le point de terminaison chinois

### 2. Créer une clé API
1. Créez une clé API MiniMax à partir de votre compte MiniMax
2. Conservez la clé dans un endroit sûr

### 3. Définir les variables d’environnement

#### Sous Windows (Invite de commandes) :
```cmd
set OPENAI_API_KEY=your_minimax_api_key_here
set OPENAI_BASE_URL=https://api.minimax.io/v1
set MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

#### Sous Windows (PowerShell) :
```powershell
$env:OPENAI_API_KEY="your_minimax_api_key_here"
$env:OPENAI_BASE_URL="https://api.minimax.io/v1"
$env:MINIMAX_MODEL_ID="MiniMax-M3.1-Flash"
```

#### Sous macOS/Linux :
```bash
export OPENAI_API_KEY=your_minimax_api_key_here
export OPENAI_BASE_URL=https://api.minimax.io/v1
export MINIMAX_MODEL_ID=MiniMax-M3.1-Flash
```

## Configuration et installation

1. **Cloner le projet ou accéder à son répertoire**

2. **Installer les dépendances** :
   ```cmd
   mvnw clean install
   ```
   Sous macOS/Linux :
   ```bash
   ./mvnw clean install
   ```
   Ou si Maven est installé globalement :
   ```cmd
   mvn clean install
   ```

3. **Configurer les variables d’environnement** (voir la section « Obtenir une clé API » ci-dessus)

4. **Démarrer le service de calculatrice MCP** :
   Démarrez le serveur de calculatrice associé avant le client. Son point de terminaison Streamable HTTP
   est `http://127.0.0.1:8080/mcp`.

## Exécuter l’application

Sous Windows :

```cmd
mvnw clean package
java -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Sous macOS/Linux :

```bash
./mvnw clean package
java -jar target/calculator-llm-client-0.0.1-SNAPSHOT.jar
```

## Fonctionnement de l’application

L’application présente trois interactions principales avec le service de calculatrice :

1. **Addition** : calcule la somme de 24.5 et 17.3
2. **Racine carrée** : calcule la racine carrée de 144
3. **Aide** : affiche les fonctions disponibles de la calculatrice

## Résultat attendu

En cas de réussite, vous devriez voir un résultat similaire à celui-ci :
La formulation du modèle et ses choix d’outils peuvent varier.

```text
The sum of 24.5 and 17.3 is 41.8.
The square root of 144 is 12.
The calculator service provides the following functions: add, subtract, multiply, divide, sqrt, power...
```

## Dépannage

### Problèmes courants

1. **« OPENAI_API_KEY environment variable is not set »**
   - Définissez `OPENAI_API_KEY` dans le même terminal que celui où vous exécutez l’application.
   - Si vous ouvrez un nouveau terminal, définissez-la à nouveau avant d’exécuter l’application.

2. **Connexion refusée à `127.0.0.1:8080`**
   - Vérifiez que le service de calculatrice MCP est exécuté sur le port 8080
   - Vérifiez si un autre service utilise le port 8080

3. **« Échec de l’authentification »**
   - Vérifiez que votre clé API est valide
   - Vérifiez que `OPENAI_BASE_URL` correspond au point de terminaison que vous souhaitez utiliser

4. **Erreurs de compilation Maven**
   - Vérifiez que vous utilisez Java 25 LTS : `java -version`
   - Essayez de nettoyer la compilation : `mvnw clean`

### Débogage

Pour activer la journalisation de débogage, ajoutez l’argument JVM suivant lors de l’exécution :
```cmd
java -Dlogging.level.dev.langchain4j=DEBUG -jar target\calculator-llm-client-0.0.1-SNAPSHOT.jar
```

Les journaux peuvent contenir des données de requête ; utilisez des exemples non sensibles et examinez-les
avant de les partager.

## Configuration

L’application est configurée pour :

- Utiliser `MiniMax-M3.1-Flash` par défaut ; définissez `MINIMAX_MODEL_ID=MiniMax-M3` pour
  l’autre modèle actuel
- Conserver les valeurs `MINIMAX_MODEL_ID` héritées ou personnalisées explicitement configurées ;
  leur disponibilité dépend de votre point de terminaison
- Se connecter à `OPENAI_BASE_URL` lorsqu’il est défini ; sinon utiliser `https://api.minimaxi.com/v1` lorsque `MINIMAX_REGION=cn_zh`, ou `https://api.minimax.io/v1` par défaut
- Se connecter au service MCP à `http://127.0.0.1:8080/mcp` (Streamable HTTP)
- Utiliser un délai d’expiration de 60 secondes pour les requêtes

## Dépendances

Principales dépendances utilisées dans ce projet :
- **LangChain4j** : pour l’intégration de l’IA et la gestion des outils
- **LangChain4j MCP** : pour la prise en charge du Model Context Protocol
- **LangChain4j OpenAI official** : pour l’intégration de l’API compatible OpenAI de MiniMax
- **Spring Boot** : pour le framework applicatif et l’injection de dépendances

## Tester sans identifiants cloud

Exécutez `mvn clean verify` pour lancer les tests de requête au modèle avec des simulations locales,
ainsi qu’un test de fixture MCP utilisant le protocole actuel et exerçant la fabrique
du client de production. Aucune requête MiniMax ou Azure n’est effectuée. Les appels au modèle en direct nécessitent vos
propres identifiants et ne sont pas validés par la suite de tests hors ligne.

## Licence

Consultez la [licence](../../../../../../LICENSE) du dépôt pour en savoir plus.

## Vérifiez votre compréhension

Le test hors ligne prouve-t-il que vos identifiants de fournisseur fonctionnent ? Non. Les appels en direct
nécessitent vos propres identifiants et un déploiement disponible.

## Résumé

Le client connecte un modèle aux outils de calculatrice exposés par le serveur MCP.

## Étape suivante

Continuez avec [l’utilisation d’un serveur dans VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->