# Service MCP de calculatrice de base

> [!NOTE]
> Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Utilisez Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
> Spring AI 2.1.0, MCP Java SDK 2.2.0 et LangChain4j 1.24.1.
> Le transport `MODERN` traite des requêtes POST indépendantes à `/mcp`.

Ce service fournit des opérations de calculatrice de base via le Model Context Protocol (MCP), avec Spring Boot et le transport HTTP Streamable de WebFlux. Il est conçu comme un exemple simple pour les débutants qui découvrent les implémentations MCP.

Pour plus d’informations, consultez la documentation de référence du [starter de serveur MCP](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html).

## Ce que vous allez apprendre

Créez un serveur de calculatrice local, découvrez ses outils et distinguez un
test de protocole hors ligne d’un client reposant sur un modèle.

## Prérequis

Consultez la [leçon sur le premier serveur](../../../01-first-server/README.md) et
installez Java 25. Le wrapper Maven inclus télécharge Maven si nécessaire.
Inspector nécessite Node.js 26.14.0 ; le client de modèle facultatif requiert également un
déploiement Microsoft Foundry et des identifiants.

## Vue d’ensemble

Le service présente :
- La prise en charge du transport HTTP Streamable (point de terminaison `/mcp`)
- L’enregistrement automatique des outils à l’aide de l’annotation `@Tool` de Spring AI
- Les fonctions de calculatrice de base :
  - Addition, soustraction, multiplication, division
  - Calcul de puissance et racine carrée
  - Modulo (reste) et valeur absolue
  - Fonction d’aide décrivant les opérations

## Utiliser le service

Le service expose les points de terminaison d’API suivants via le protocole MCP :

- `add(a, b)` : Additionner deux nombres
- `subtract(a, b)` : Soustraire le deuxième nombre du premier
- `multiply(a, b)` : Multiplier deux nombres
- `divide(a, b)` : Diviser le premier nombre par le deuxième (avec vérification du diviseur nul)
- `power(base, exponent)` : Calculer la puissance d’un nombre
- `squareRoot(number)` : Calculer la racine carrée (avec vérification des nombres négatifs)
- `modulus(a, b)` : Calculer le reste d’une division
- `absolute(number)` : Calculer la valeur absolue
- `help()` : Obtenir des informations sur les opérations disponibles

## Client de test

Le package `com.microsoft.mcp.sample.client` inclut un client de test simple. La classe `SDKClient` présente les opérations disponibles du service de calculatrice.

## Utiliser le client LangChain4j

Le projet inclut un exemple de client LangChain4j dans
`com.microsoft.mcp.sample.client.LangChain4jClient` qui montre comment
intégrer le service de calculatrice à un modèle Microsoft Foundry.

### Prérequis

1. Créez une ressource Microsoft Foundry et déployez un modèle actif, par exemple
   `gpt-5.1`.
2. Définissez le point de terminaison du modèle, la clé API et le nom du déploiement :

   ```bash
   export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
   export AZURE_OPENAI_API_KEY="<api-key>"
   export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
   ```

   Dans PowerShell, utilisez :

   ```powershell
   $env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
   $env:AZURE_OPENAI_API_KEY = "<api-key>"
   $env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
   ```

3. Consultez le
   [calendrier de retrait des modèles Microsoft Foundry](https://learn.microsoft.com/azure/foundry/openai/concepts/model-retirement-schedule)
   avant de sélectionner un déploiement.
4. Assurez-vous que le serveur de calculatrice est en cours d’exécution sur `localhost:8080`.

### Exécuter le client LangChain4j

Cet exemple montre :
- La connexion au serveur MCP de calculatrice via le transport HTTP Streamable (`http://localhost:8080/mcp`)
- L’utilisation de LangChain4j pour créer un robot conversationnel qui exploite les opérations de calculatrice
- L’intégration à un modèle Microsoft Foundry déployé

Le client envoie les requêtes d’exemple suivantes pour illustrer les fonctionnalités :
1. Calculer la somme de deux nombres
2. Trouver la racine carrée d’un nombre
3. Obtenir de l’aide sur les opérations de calculatrice disponibles

Une fois le serveur démarré, ouvrez un deuxième terminal dans le répertoire du projet et
exécutez le client. Le client se trouve dans les sources de test ; il a donc besoin du
classpath de test :

```bash
./mvnw test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java \
  -Dexec.classpathScope=test \
  -Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient
```

Dans PowerShell, utilisez :

```powershell
.\mvnw.cmd test-compile org.codehaus.mojo:exec-maven-plugin:3.6.2:java `
  '-Dexec.classpathScope=test' `
  '-Dexec.mainClass=com.microsoft.mcp.sample.client.LangChain4jClient'
```

Consultez la sortie de la console pour voir comment le modèle utilise les outils de calculatrice.
Les réponses dépendent du modèle déployé. Le client consigne les requêtes et
les réponses ; ne partagez donc pas les journaux qui contiennent des informations sensibles.

### Configuration du modèle Microsoft Foundry

Le client LangChain4j utilise le point de terminaison compatible avec Azure OpenAI v1 fourni par
Microsoft Foundry :

```java
String endpoint = System.getenv("AZURE_OPENAI_ENDPOINT");
ChatModel model = OpenAiOfficialChatModel.builder()
   .baseUrl(endpoint.replaceAll("/+$", "") + "/openai/v1/")
   .apiKey(System.getenv("AZURE_OPENAI_API_KEY"))
   .isMicrosoftFoundry(true)
   .modelName(System.getenv().getOrDefault("AZURE_OPENAI_DEPLOYMENT", "gpt-5.1"))
    .timeout(Duration.ofSeconds(60))
    .build();
```

`AZURE_OPENAI_DEPLOYMENT` doit correspondre au nom attribué lors du déploiement du modèle,
qui peut différer du nom du modèle sous-jacent.

## Dépendances

Le projet nécessite les principales dépendances suivantes :

```xml
<!-- Pinned BOMs manage the Spring AI and LangChain4j module versions -->
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-bom</artifactId>
            <version>2.1.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
        <dependency>
            <groupId>dev.langchain4j</groupId>
            <artifactId>langchain4j-bom</artifactId>
            <version>${langchain4j.version}</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>

<!-- For MCP Server -->
<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>

<!-- For LangChain4j integration (version managed by the BOM) -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-mcp</artifactId>
</dependency>

<!-- For Microsoft Foundry's OpenAI-compatible endpoint -->
<dependency>
    <groupId>dev.langchain4j</groupId>
    <artifactId>langchain4j-open-ai-official</artifactId>
</dependency>
```

Le serveur passe au transport HTTP Streamable dans `src/main/resources/application.properties` :

```properties
spring.ai.mcp.server.protocol=MODERN
```

## Compiler le projet

Compilez le projet avec Maven :
```bash
./mvnw clean verify
```

Sous Windows, exécutez `.\mvnw.cmd clean verify`. Les tests démarrent sur un port de bouclage
aléatoire et utilisent MCP Java SDK 2.2.0 et LangChain4j 1.24.1 pour découvrir et appeler
chaque outil de calculatrice.
Aucun identifiant cloud n’est nécessaire. Les appels en direct à Microsoft Foundry restent une
étape distincte qui nécessite des identifiants.

Le serveur écoute sur `127.0.0.1` et valide les en-têtes Host et Origin à l’aide
de listes d’autorisation de bouclage. Chaque requête transmet sa propre version et ses capacités.

## Exécuter le serveur

### Utiliser Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

### Utiliser MCP Inspector

MCP Inspector est un outil pratique pour interagir avec les services MCP. Pour l’utiliser avec ce service de calculatrice :

1. **Installez et lancez MCP Inspector** dans une nouvelle fenêtre de terminal :
   ```bash
   npx @modelcontextprotocol/inspector@2.17.0
   ```

2. **Accédez à l’interface Web** en cliquant sur l’URL affichée par l’application (généralement http://localhost:6274)

3. **Configurez la connexion** :
   - Définissez le type de transport sur « Streamable HTTP »
   - Définissez l’URL sur le point de terminaison MCP de votre serveur en cours d’exécution : `http://127.0.0.1:8080/mcp`
   - Cliquez sur « Connect »

4. **Utilisez les outils** :
   - Cliquez sur « List Tools » pour afficher les opérations de calculatrice disponibles
   - Sélectionnez un outil et cliquez sur « Run Tool » pour exécuter une opération

La capture d’écran historique suivante d’Inspector v0.10.2 illustre uniquement un résultat `divide`.
Son transport SSE et son URL `/sse` ne correspondent pas à la configuration actuelle ci-dessus.

![Ancienne version d’Inspector montrant la division de 1 par 2 avec un résultat positif de 0.50.](../../../../../../translated_images/fr/tool.c75a0b2380efcf1a.webp)

Pour effectuer une vérification déterministe de la CLI avec le protocole actuel, indiquez explicitement l’époque du protocole :

```powershell
npx @modelcontextprotocol/inspector@2.17.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --method tools/call --tool-name add --tool-arg a=5 b=3
```

L’outil renvoie `5.00 + 3.00 = 8.00`. Sinon, les cibles Inspector ad hoc
utilisent par défaut l’ancienne époque du protocole.

### Utiliser Docker

Le projet inclut un Dockerfile pour le déploiement conteneurisé :

1. **Créez l’image Docker** :
   ```bash
   docker build -t calculator-mcp-service .
   ```

2. **Exécutez le conteneur Docker** :
   ```bash
   docker run --rm -p 127.0.0.1:8080:8080 -e SERVER_ADDRESS=0.0.0.0 calculator-mcp-service
   ```

Cette procédure va :
- Créer une image Docker en plusieurs étapes avec Maven 3.9.16 et Eclipse Temurin 25
- Créer une image de conteneur optimisée
- Exposer le service sur le port 8080
- Démarrer le service MCP de calculatrice dans le conteneur

Une fois le conteneur démarré, vous pouvez accéder au service à l’adresse `http://localhost:8080`.
`SERVER_ADDRESS` autorise le transfert du port du conteneur ; le port publié sur l’hôte
reste limité à l’interface de bouclage. Vérifiez les listes d’autorisation et l’autorisation avant tout
déploiement hors de la machine locale. L’exécution du conteneur est indépendante des tests Maven.

## Dépannage

### Problèmes courants de connexion au modèle

1. **Erreurs d’authentification** : vérifiez que `AZURE_OPENAI_API_KEY` appartient à la
   ressource identifiée par `AZURE_OPENAI_ENDPOINT`.
2. **Déploiement introuvable** : vérifiez que `AZURE_OPENAI_DEPLOYMENT` correspond exactement
   au nom du déploiement dans Microsoft Foundry.
3. **Limitation du débit** : vérifiez le quota du déploiement et réessayez après l’intervalle
   indiqué par le service.
4. **Connexion à la calculatrice refusée** : vérifiez que le serveur s’exécute sur le port
   8080. Le client LangChain4j utilise `localhost`, tandis que le serveur écoute sur
   l’interface de bouclage IPv4 (`127.0.0.1`). Si `localhost` se résout en IPv6 sur votre
   machine, configurez Java pour privilégier IPv4 avant de lancer le client Maven :

   ```powershell
   $env:MAVEN_OPTS = "$env:MAVEN_OPTS -Djava.net.preferIPv4Stack=true"
   ```

   Dans un shell POSIX, utilisez
   `export MAVEN_OPTS="${MAVEN_OPTS} -Djava.net.preferIPv4Stack=true"` à la place.

Pour obtenir de l’aide supplémentaire, consultez la
[documentation LangChain4j](https://github.com/langchain4j/langchain4j) et la
[documentation Microsoft Foundry](https://learn.microsoft.com/azure/ai-foundry/).

## Vérifier votre compréhension

Un test local réussi nécessite-t-il un déploiement de modèle actif ? Non. Les tests Maven
utilisent des fixtures locales ; les appels de modèle en direct nécessitent des identifiants et un déploiement distincts.

## Résumé

La calculatrice expose des outils arithmétiques via HTTP Streamable local. Les tests
hors ligne évaluent le service MCP indépendamment du client de modèle facultatif.

## Étape suivante

Continuez avec [votre premier client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->