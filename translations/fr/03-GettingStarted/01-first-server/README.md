# Bien démarrer avec MCP

Cette leçon s'appuie sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** Débutant. **Durée estimée :** 45–90 minutes, hors configuration.
**Prérequis :** [Concepts fondamentaux](../../01-CoreConcepts/README.md) et notions de base en
programmation dans le langage de votre choix.

**Parcours :** [Précédent : Concepts fondamentaux](../../01-CoreConcepts/README.md) |
[Suivant : Créer un client](../02-client/README.md).

Bienvenue dans vos premiers pas avec le Model Context Protocol (MCP) ! Que vous découvriez MCP ou cherchiez à approfondir vos connaissances, ce guide vous accompagne dans les étapes essentielles de configuration et de développement. Vous découvrirez comment MCP permet une intégration fluide entre les modèles d'IA et les applications, et apprendrez à préparer rapidement votre environnement pour créer et tester des solutions basées sur MCP.

> En bref ; si vous créez des applications d'IA, vous savez que vous pouvez ajouter des outils et d'autres ressources à votre LLM (grand modèle de langage) pour le rendre plus informé. Cependant, si vous placez ces outils et ressources sur un serveur, les capacités de l'application et du serveur peuvent être utilisées par n'importe quel client, avec ou sans LLM.

## Présentation

Cette leçon vous guide dans la création et le test d'un serveur MCP de base. La
leçon suivante présente un client qui s'y connecte.

Le Model Context Protocol (MCP) est un protocole ouvert qui standardise la manière dont les applications fournissent du contexte aux LLM. Voyez MCP comme un port USB-C pour les applications d'IA : il offre une manière standardisée de connecter les modèles d'IA à différentes sources de données et à différents outils.

## Objectifs d'apprentissage

À la fin de cette leçon, vous serez capable de :

- Configurer des environnements de développement MCP en C#, Java, Python, TypeScript et Rust
- Créer un serveur MCP local doté d'outils et de ressources propres au langage
- Tester le serveur et résoudre les problèmes de configuration courants

## Configurer votre environnement MCP

Avant de commencer à travailler avec MCP, il est important de préparer votre environnement de développement et de comprendre le déroulement général. Cette section vous guide dans les étapes de configuration initiales pour vous permettre de démarrer sereinement avec MCP.

### Prérequis

Avant de vous lancer dans le développement MCP, assurez-vous de disposer des éléments suivants :

- **Environnement de développement** : pour le langage de votre choix (C#, Java, Python, TypeScript ou Rust)
- **IDE/éditeur** : Visual Studio, Visual Studio Code, IntelliJ, Eclipse, PyCharm ou tout éditeur de code moderne
- **Gestionnaires de paquets** : NuGet, Maven/Gradle, pip, npm/yarn ou Cargo
- **Clés API** : elles ne sont pas nécessaires pour le serveur local. Les exemples qui
  font appel à un service d'IA peuvent nécessiter une clé ; ne la validez jamais dans le contrôle de code source.

## Structure de base d'un serveur MCP

Un serveur MCP comprend généralement :

- **Configuration du serveur** : configuration du port, de l'authentification et d'autres paramètres
- **Ressources** : données et contexte mis à la disposition des LLM
- **Outils** : fonctionnalités que les modèles peuvent appeler
- **Prompts** : modèles permettant de générer ou de structurer du texte

Dans cet exercice, vous allez créer un serveur, enregistrer un outil et le démarrer pour
traiter les requêtes. L'exemple TypeScript enregistre également une ressource de salutation
et un prompt de révision de code.

### À quoi ressemblent une requête et une réponse

Le SDK construit l'enveloppe JSON-RPC pour vous, mais il est utile de savoir la reconnaître
lorsque vous consultez les journaux ou les traces d'Inspector. Voici une requête `tools/call` pour l'outil
`add` que vous allez créer, suivie de son résultat. La structure correspond à la
[transcription partagée sur le fil](../../../../03-GettingStarted/17-stateless-core/wire-transcript.json) du cours.

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "method": "tools/call",
  "params": {
    "name": "add",
    "arguments": { "a": 5, "b": 3 },
    "_meta": {
      "io.modelcontextprotocol/protocolVersion": "2026-07-28",
      "io.modelcontextprotocol/clientCapabilities": {},
      "io.modelcontextprotocol/clientInfo": { "name": "my-client", "version": "1.0.0" }
    }
  }
}
```

```json
{
  "jsonrpc": "2.0",
  "id": 4,
  "result": {
    "resultType": "complete",
    "content": [{ "type": "text", "text": "8" }],
    "_meta": {
      "io.modelcontextprotocol/serverInfo": { "name": "Demo", "version": "1.0.0" }
    }
  }
}
```

| Champ | Signification |
| --- | --- |
| `jsonrpc`, `id` | Encadrement JSON-RPC 2.0. La réponse reprend le `id` de la requête afin que le client puisse les associer. Une nouvelle tentative utilise un nouvel `id`. |
| `method`, `params.name`, `params.arguments` | Action à effectuer : appeler l'outil `add` avec ces arguments. |
| `_meta` › `protocolVersion` | Obligatoire dans chaque requête. Le serveur répond `-32022` s'il ne prend pas en charge cette version. |
| `_meta` › `clientCapabilities` | Obligatoire dans chaque requête, même si la valeur est vide. Les serveurs NE DOIVENT PAS déduire les capacités à partir des requêtes précédentes. |
| `_meta` › `clientInfo` | Facultatif. Les clients DEVRAIENT l'envoyer. Cette information est déclarée par le client et n'est pas vérifiée ; les serveurs NE DEVRAIENT PAS s'en servir pour prendre des décisions de sécurité. Les informations d'identification transitent par le transport, par exemple dans l'en-tête HTTP `Authorization`, et jamais ici. |
| `result.resultType` | Obligatoire dans les résultats de 2026-07-28. `complete` indique qu'il s'agit de la réponse finale. |
| `result.content` | Le résultat de l'outil. Un appel d'outil ayant échoué reste un résultat, avec `isError: true`. |
| `result._meta` › `serverInfo` | Facultatif. Les serveurs DEVRAIENT l'envoyer ; cette information est déclarée par le serveur, comme `clientInfo`. |

Il n'y a pas de négociation `initialize` avant cette requête, ni d'identifiant de session : chaque
requête contient sa propre version et ses propres capacités. Sur HTTP, les mêmes valeurs
sont également reprises dans les en-têtes `Mcp-Method`, `Mcp-Name` et `MCP-Protocol-Version`,
que vous découvrirez dans la section [Diffusion HTTP](../06-http-streaming/README.md).
Pour consulter la liste complète des champs propres à chaque requête, voir
[Champs généraux : `_meta`](https://modelcontextprotocol.io/specification/2026-07-28/basic#_meta).

## Tests et débogage

Avant de commencer à tester votre serveur MCP, il est important de comprendre les outils disponibles et les bonnes pratiques de débogage. Des tests efficaces garantissent le comportement attendu de votre serveur et vous aident à repérer et à résoudre rapidement les problèmes. La section suivante présente les approches recommandées pour vérifier votre implémentation MCP.

MCP fournit des outils pour vous aider à tester et à déboguer vos serveurs :

- **Outil Inspector**, cette interface graphique vous permet de vous connecter à votre serveur et de tester ses outils, ses prompts et ses ressources.
- **curl**, vous pouvez également vous connecter à votre serveur à l'aide d'un outil en ligne de commande comme curl ou d'autres clients capables de créer et d'exécuter des requêtes HTTP.

### Utiliser MCP Inspector

[MCP Inspector](https://github.com/modelcontextprotocol/inspector) est un outil de test visuel qui vous aide à :

1. **Découvrir les capacités du serveur** : détecter automatiquement les ressources, les outils et les prompts disponibles
2. **Tester l'exécution des outils** : essayer différents paramètres et consulter les réponses en temps réel
3. **Afficher les métadonnées du serveur** : examiner les informations, les schémas et les configurations du serveur

```bash
# ex TypeScript, installing and running MCP Inspector
npx @modelcontextprotocol/inspector@2.17.0 node build/index.js
```

Exécutez cette commande à partir de la [solution TypeScript](./solution/typescript/README.md) compilée.
Sélectionnez l'ère de protocole moderne dans Inspector, puis connectez-vous au serveur et
affichez la liste de ses outils. Si la version 2.17.0 n'est pas disponible dans votre registre npm, consultez
la [leçon sur Inspector](../13-mcp-inspector/README.md#installation) pour connaître
l'alternative officielle.

Cette ancienne capture d'écran d'Inspector 0.8.0 montre un serveur stdio connecté :
l'indicateur vert **Connected** est visible. Sa disposition et ses onglets ne constituent pas
une référence pour Inspector 2.17.0.

![Inspector 0.8.0 montrant un serveur stdio connecté et un indicateur vert Connected.](../../../../translated_images/fr/connected.73d1e042c24075d3.webp)

## Problèmes de configuration courants et solutions

| Problème | Solution possible |
|-------|-------------------|
| Connexion refusée | Vérifiez que le serveur est en cours d'exécution et que le port est correct |
| Erreurs d'exécution des outils | Vérifiez la validation des paramètres et la gestion des erreurs |
| Échecs d'authentification | Vérifiez les clés API et les autorisations |
| Erreurs de validation de schéma | Assurez-vous que les paramètres correspondent au schéma défini |
| Le serveur ne démarre pas | Vérifiez la présence de conflits de ports ou de dépendances manquantes |
| Erreurs CORS | Configurez correctement les en-têtes CORS pour les requêtes inter-origines |
| Problèmes d'authentification | Vérifiez la validité du jeton et les autorisations |

## Développement local

En développement local, un client peut démarrer un serveur comme sous-processus et
échanger des messages via l'entrée et la sortie standard (stdio). La
[solution TypeScript](./solution/typescript/README.md) explique comment le créer
et l'exécuter. Il attend les messages MCP sur stdin et n'ouvre pas de port HTTP ;
n'essayez pas de vous y connecter avec une URL de navigateur.

## Créer votre premier serveur MCP

Nous avons abordé les [concepts fondamentaux](../../01-CoreConcepts/README.md) dans une leçon précédente ; il est maintenant temps de mettre ces connaissances en pratique.

### Ce qu'un serveur peut faire

Avant de commencer à écrire du code, rappelons simplement ce qu'un serveur peut faire :

Un serveur MCP peut, par exemple :

- Accéder à des fichiers et bases de données locaux
- Se connecter à des API distantes
- Effectuer des calculs
- S'intégrer à d'autres outils et services
- Fournir une interface utilisateur pour l'interaction

Parfait, maintenant que nous savons ce que nous pouvons lui faire faire, commençons à coder.

## Exercice : créer un serveur

Choisissez un langage et suivez la section correspondante à chaque étape. Pour créer un serveur :

- Installez le SDK MCP.
- Créez un projet et configurez sa structure.
- Écrivez le code du serveur.
- Testez le serveur.

### -1- Créer un projet

#### TypeScript

Utilisez la [solution TypeScript](solution/typescript/README.md) incluse dans le dépôt, ou créez un nouveau projet de module ES :

```sh
mkdir mcp-server
cd mcp-server
npm init -y
npm pkg set type=module
npm pkg set "scripts.build=tsc" "scripts.start=node build/index.js"
```

#### Python

```sh
# Create project dir
mkdir calculator-server
cd calculator-server
# Open the folder in Visual Studio Code - Skip this if you are using a different IDE
code .
```

#### .NET

```sh
dotnet new console -n McpCalculatorServer --framework net10.0
cd McpCalculatorServer
```

#### Java

Pour Java, créez un projet Spring Boot :

```bash
curl https://start.spring.io/starter.zip \
  -d dependencies=web \
  -d javaVersion=25 \
  -d type=maven-project \
  -d groupId=com.example \
  -d artifactId=calculator-server \
  -d name=McpServer \
  -d packageName=com.microsoft.mcp.sample.server \
  -o calculator-server.zip
```

Extrayez le fichier zip :

```bash
unzip calculator-server.zip -d calculator-server
cd calculator-server
```

Ajoutez la configuration complète suivante à votre fichier *pom.xml* :

```xml
<?xml version="1.0" encoding="UTF-8"?>
<project xmlns="http://maven.apache.org/POM/4.0.0"
    xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
    xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
    <modelVersion>4.0.0</modelVersion>
    
    <!-- Spring Boot parent for dependency management -->
    <parent>
        <groupId>org.springframework.boot</groupId>
        <artifactId>spring-boot-starter-parent</artifactId>
        <version>4.1.2</version>
        <relativePath />
    </parent>

    <!-- Project coordinates -->
    <groupId>com.example</groupId>
    <artifactId>calculator-server</artifactId>
    <version>0.0.1-SNAPSHOT</version>
    <name>Calculator Server</name>
    <description>Basic calculator MCP service for beginners</description>

    <!-- Properties -->
    <properties>
        <java.version>25</java.version>
        <maven.compiler.source>25</maven.compiler.source>
        <maven.compiler.target>25</maven.compiler.target>
    </properties>

    <!-- Spring AI BOM for version management -->
    <dependencyManagement>
        <dependencies>
            <dependency>
                <groupId>org.springframework.ai</groupId>
                <artifactId>spring-ai-bom</artifactId>
                <version>2.1.0</version>
                <type>pom</type>
                <scope>import</scope>
            </dependency>
        </dependencies>
    </dependencyManagement>

    <!-- Dependencies -->
    <dependencies>
        <dependency>
            <groupId>org.springframework.ai</groupId>
            <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
        </dependency>
        <dependency>
            <groupId>org.springframework.boot</groupId>
            <artifactId>spring-boot-starter-actuator</artifactId>
        </dependency>
        <dependency>
         <groupId>org.springframework.boot</groupId>
         <artifactId>spring-boot-starter-test</artifactId>
         <scope>test</scope>
      </dependency>
    </dependencies>

    <!-- Build configuration -->
    <build>
        <plugins>
            <plugin>
                <groupId>org.springframework.boot</groupId>
                <artifactId>spring-boot-maven-plugin</artifactId>
            </plugin>
            <plugin>
                <groupId>org.apache.maven.plugins</groupId>
                <artifactId>maven-compiler-plugin</artifactId>
                <configuration>
                    <release>25</release>
                </configuration>
            </plugin>
        </plugins>
    </build>
</project>
```

L'exemple inclus dans le dépôt utilise Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK
2.2.0 et Java 25. Aucun dépôt de versions instantanées ou jalons n'est nécessaire.

Sélectionnez le protocole moderne autonome, servi à `/mcp`, dans
*src/main/resources/application.properties*. Ne vous fiez pas à une valeur par défaut du transport
et ne la remplacez pas par le mode HTTP diffusé hérité, basé sur les sessions :

```properties
spring.application.name=calculator-server
server.address=127.0.0.1

# Serve MCP over the Streamable HTTP transport at http://localhost:8080/mcp
spring.ai.mcp.server.name=calculator-server
spring.ai.mcp.server.version=1.0.0
spring.ai.mcp.server.protocol=MODERN
```

Pour le serveur HTTP local, copiez le fichier
[`TransportSecurityConfig.java`](../../../../03-GettingStarted/01-first-server/solution/java/src/main/java/com/microsoft/mcp/sample/server/config/TransportSecurityConfig.java)
inclus dans le dépôt vers le même chemin de paquet dans votre projet. Il valide les en-têtes Host et Origin
pour les accès en boucle locale. Le serveur est un exemple local, et non un déploiement distant
sécurisé.

#### Rust

```sh
mkdir calculator-server
cd calculator-server
cargo init
```

### -2- Ajouter les dépendances

Maintenant que vous avez créé votre projet, ajoutons les dépendances :

#### TypeScript

Utilisez Node.js 26.14.0 LTS. Installez le SDK modulaire, et non l'ancien paquet monolithique :

```sh
npm install @modelcontextprotocol/server@2.4.0 zod@^4.6.7
npm install --save-dev typescript @types/node
```

#### Python

```sh
# Create a virtual env and install dependencies
python -m venv venv
venv\Scripts\activate
pip install "mcp[cli]>=2.3.0,<3"
```

Sous macOS ou Linux, activez plutôt l'environnement avec `source venv/bin/activate`.


#### Java

```bash
./mvnw clean install -DskipTests
```

#### Rust

```sh
cargo add rmcp@3.12.1 --features server,transport-io
cargo add serde
cargo add tokio --features rt-multi-thread
```

### -3- Créer les fichiers du projet

#### TypeScript

Le [paquet de solution](../../../../03-GettingStarted/01-first-server/solution/typescript/package.json) comprend un fichier de verrouillage reproductible et des scripts de compilation. Utilisez son `tsconfig.json`, créez `src/index.ts` et compilez avec `npm run build`.

#### Python

Créez un fichier nommé *server.py* dans votre éditeur.

#### .NET

Installez les paquets NuGet requis (cette leçon utilise le SDK .NET 10) :

```sh
dotnet add package ModelContextProtocol --version 2.4.1
dotnet add package Microsoft.Extensions.Hosting --version 10.0.15
```

#### Java

Pour les projets Java Spring Boot, la structure du projet est créée automatiquement.

#### Rust

Pour Rust, un fichier *src/main.rs* est créé par défaut lorsque vous exécutez `cargo init`. Ouvrez le fichier et supprimez le code par défaut.

### -4- Créer le code du serveur

#### TypeScript

Importez le serveur moderne et le point d'entrée de service. Placez les enregistrements dans une fabrique ; le point d'entrée de service ajoute la découverte, les métadonnées propres à chaque requête et les champs de résultat du protocole.

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
  const server = new McpServer({ name: "Demo", version: "1.0.0" });
  // Add the registrations from the next step here.
  return server;
}
```

#### Python

```python
# server.py

from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")
```

#### .NET

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

// add features
```

#### Java

Pour Java, créez les composants principaux du serveur. Commencez par modifier la classe principale de l'application :

*src/main/java/com/microsoft/mcp/sample/server/McpServerApplication.java* :

```java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

Créez le service de calculatrice *src/main/java/com/microsoft/mcp/sample/server/service/CalculatorService.java* :

```java
package com.microsoft.mcp.sample.server.service;

import org.springframework.ai.tool.annotation.Tool;
import org.springframework.stereotype.Service;

/**
 * Service for basic calculator operations.
 * This service provides simple calculator functionality through MCP.
 */
@Service
public class CalculatorService {

    /**
     * Add two numbers
     * @param a The first number
     * @param b The second number
     * @return The sum of the two numbers
     */
    @Tool(description = "Add two numbers together")
    public String add(double a, double b) {
        double result = a + b;
        return formatResult(a, "+", b, result);
    }

    /**
     * Subtract one number from another
     * @param a The number to subtract from
     * @param b The number to subtract
     * @return The result of the subtraction
     */
    @Tool(description = "Subtract the second number from the first number")
    public String subtract(double a, double b) {
        double result = a - b;
        return formatResult(a, "-", b, result);
    }

    /**
     * Multiply two numbers
     * @param a The first number
     * @param b The second number
     * @return The product of the two numbers
     */
    @Tool(description = "Multiply two numbers together")
    public String multiply(double a, double b) {
        double result = a * b;
        return formatResult(a, "*", b, result);
    }

    /**
     * Divide one number by another
     * @param a The numerator
     * @param b The denominator
     * @return The result of the division
     */
    @Tool(description = "Divide the first number by the second number")
    public String divide(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a / b;
        return formatResult(a, "/", b, result);
    }

    /**
     * Calculate the power of a number
     * @param base The base number
     * @param exponent The exponent
     * @return The result of raising the base to the exponent
     */
    @Tool(description = "Calculate the power of a number (base raised to an exponent)")
    public String power(double base, double exponent) {
        double result = Math.pow(base, exponent);
        return formatResult(base, "^", exponent, result);
    }

    /**
     * Calculate the square root of a number
     * @param number The number to find the square root of
     * @return The square root of the number
     */
    @Tool(description = "Calculate the square root of a number")
    public String squareRoot(double number) {
        if (number < 0) {
            return "Error: Cannot calculate square root of a negative number";
        }
        double result = Math.sqrt(number);
        return String.format("√%.2f = %.2f", number, result);
    }

    /**
     * Calculate the modulus (remainder) of division
     * @param a The dividend
     * @param b The divisor
     * @return The remainder of the division
     */
    @Tool(description = "Calculate the remainder when one number is divided by another")
    public String modulus(double a, double b) {
        if (b == 0) {
            return "Error: Cannot divide by zero";
        }
        double result = a % b;
        return formatResult(a, "%", b, result);
    }

    /**
     * Calculate the absolute value of a number
     * @param number The number to find the absolute value of
     * @return The absolute value of the number
     */
    @Tool(description = "Calculate the absolute value of a number")
    public String absolute(double number) {
        double result = Math.abs(number);
        return String.format("|%.2f| = %.2f", number, result);
    }

    /**
     * Get help about available calculator operations
     * @return Information about available operations
     */
    @Tool(description = "Get help about available calculator operations")
    public String help() {
        return "Basic Calculator MCP Service\n\n" +
               "Available operations:\n" +
               "1. add(a, b) - Adds two numbers\n" +
               "2. subtract(a, b) - Subtracts the second number from the first\n" +
               "3. multiply(a, b) - Multiplies two numbers\n" +
               "4. divide(a, b) - Divides the first number by the second\n" +
               "5. power(base, exponent) - Raises a number to a power\n" +
               "6. squareRoot(number) - Calculates the square root\n" + 
               "7. modulus(a, b) - Calculates the remainder of division\n" +
               "8. absolute(number) - Calculates the absolute value\n\n" +
               "Example usage: add(5, 3) will return 5 + 3 = 8";
    }

    /**
     * Format the result of a calculation
     */
    private String formatResult(double a, String operator, double b, double result) {
        return String.format("%.2f %s %.2f = %.2f", a, operator, b, result);
    }
}
```

<details>
<summary>Composants de diagnostic Java facultatifs</summary>

Ces ajouts ne sécurisent pas le serveur
pour la production ; un déploiement distant nécessite des contrôles supplémentaires.

Créez une configuration de démarrage *src/main/java/com/microsoft/mcp/sample/server/config/StartupConfig.java* :

```java
package com.microsoft.mcp.sample.server.config;

import org.springframework.boot.CommandLineRunner;
import org.springframework.context.annotation.Bean;
import org.springframework.context.annotation.Configuration;

@Configuration
public class StartupConfig {
    
    @Bean
    public CommandLineRunner startupInfo() {
        return args -> {
            System.out.println("\n" + "=".repeat(60));
            System.out.println("Calculator MCP Server is starting...");
            System.out.println("MCP endpoint (Streamable HTTP): http://localhost:8080/mcp");
            System.out.println("Health check: http://localhost:8080/actuator/health");
            System.out.println("=".repeat(60) + "\n");
        };
    }
}
```

Créez un contrôleur d'état *src/main/java/com/microsoft/mcp/sample/server/controller/HealthController.java* :

```java
package com.microsoft.mcp.sample.server.controller;

import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.RestController;
import java.time.LocalDateTime;
import java.util.HashMap;
import java.util.Map;

@RestController
public class HealthController {
    
    @GetMapping("/health")
    public ResponseEntity<Map<String, Object>> healthCheck() {
        Map<String, Object> response = new HashMap<>();
        response.put("status", "UP");
        response.put("timestamp", LocalDateTime.now().toString());
        response.put("service", "Calculator MCP Server");
        return ResponseEntity.ok(response);
    }
}
```

Créez un gestionnaire d'exceptions *src/main/java/com/microsoft/mcp/sample/server/exception/GlobalExceptionHandler.java* :

```java
package com.microsoft.mcp.sample.server.exception;

import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.ExceptionHandler;
import org.springframework.web.bind.annotation.RestControllerAdvice;

@RestControllerAdvice
public class GlobalExceptionHandler {

    @ExceptionHandler(IllegalArgumentException.class)
    public ResponseEntity<ErrorResponse> handleIllegalArgumentException(IllegalArgumentException ex) {
        ErrorResponse error = new ErrorResponse(
            "Invalid_Input", 
            "Invalid input parameter: " + ex.getMessage());
        return new ResponseEntity<>(error, HttpStatus.BAD_REQUEST);
    }

    public static class ErrorResponse {
        private String code;
        private String message;

        public ErrorResponse(String code, String message) {
            this.code = code;
            this.message = message;
        }

        // Getters
        public String getCode() { return code; }
        public String getMessage() { return message; }
    }
}
```

Créez une bannière personnalisée *src/main/resources/banner.txt* :

```text
_____      _            _       _             
 / ____|    | |          | |     | |            
| |     __ _| | ___ _   _| | __ _| |_ ___  _ __ 
| |    / _` | |/ __| | | | |/ _` | __/ _ \| '__|
| |___| (_| | | (__| |_| | | (_| | || (_) | |   
 \_____\__,_|_|\___|\__,_|_|\__,_|\__\___/|_|   
                                                
Calculator MCP Server v1.0
Spring Boot MCP Application
```

</details>

#### Rust

Ajoutez le code suivant au début du fichier *src/main.rs*. Il importe les bibliothèques et modules nécessaires à votre serveur MCP.

```rust
use rmcp::{
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
    ServerHandler, ServiceExt,
};
use std::error::Error;
```

Le serveur de calculatrice sera simple : il pourra additionner deux nombres. Créons une structure pour représenter la requête de calcul.

```rust
#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}
```

Ensuite, créez une structure pour représenter le serveur de calculatrice. Cette structure contiendra le routeur d’outils, qui sert à enregistrer les outils.

```rust
#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}
```

Nous pouvons maintenant implémenter la structure `Calculator` pour créer une nouvelle instance du serveur et implémenter le gestionnaire du serveur afin de fournir des informations sur le serveur.

```rust
#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}
```

Enfin, nous devons implémenter la fonction principale pour démarrer le serveur. Cette fonction créera une instance de la structure `Calculator` et la servira via l’entrée/sortie standard.

```rust
#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

Le serveur est maintenant configuré pour fournir des informations de base à son sujet. Ensuite, nous ajouterons un outil pour effectuer une addition.

### -5- Ajouter un outil et une ressource

Ajoutez un outil et une ressource en ajoutant le code suivant :

#### TypeScript

Dans la fabrique, enregistrez un outil avec un schéma complet et un modèle de ressource :

```typescript
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);
```

Les résultats des outils contiennent `content` ; les résultats des ressources contiennent `contents`. Le SDK ajoute `resultType: "complete"` à la frontière du protocole.

#### Python

```python
# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"
```

Dans le code précédent, nous avons :

- Défini un outil `add` qui prend les paramètres `a` et `b`, tous deux des entiers.
- Créé une ressource appelée `greeting` qui prend le paramètre `name`.

#### .NET

Ajoutez ceci à votre fichier Program.cs :

```csharp
[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Les outils ont déjà été créés à l’étape précédente.

#### Rust

Ajoutez un nouvel outil dans le bloc `impl Calculator` :

```rust
#[tool(description = "Adds a and b")]
async fn add(
    &self,
    Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
) -> String {
    (a + b).to_string()
}
```

### -6- Code final

Ajoutons le dernier code nécessaire pour démarrer le serveur :

#### TypeScript

Servez la fabrique plutôt que de câbler manuellement une connexion héritée. Complétez `src/index.ts` :

```typescript
import { McpServer, ResourceTemplate } from "@modelcontextprotocol/server";
import { serveStdio } from "@modelcontextprotocol/server/stdio";
import { z } from "zod";

function createServer(): McpServer {
const server = new McpServer({
  name: "Demo",
  version: "1.0.0"
});

// Add an addition tool
server.registerTool("add",
  { inputSchema: z.object({ a: z.number(), b: z.number() }) },
  async ({ a, b }) => ({
    content: [{ type: "text", text: String(a + b) }]
  })
);

// Add a dynamic greeting resource
server.registerResource(
  "greeting",
  new ResourceTemplate("greeting://{name}", { list: undefined }),
  { mimeType: "text/plain" },
  async (uri, { name }) => ({
    contents: [{
      uri: uri.href,
      text: `Hello, ${name}!`
    }]
  })
);

server.registerPrompt(
  "review-code",
  { argsSchema: z.object({ code: z.string() }) },
  ({ code }) => ({
    messages: [{
      role: "user",
      content: {
        type: "text",
        text: `Please review this code:\n\n${code}`
      }
    }]
  })
);

return server;
}

serveStdio(createServer, { legacy: "reject", onerror: console.error });
```

#### Python

```python
# server.py
from mcp.server import MCPServer

# Create an MCP server
mcp = MCPServer("Demo")


# Add an addition tool
@mcp.tool()
def add(a: int, b: int) -> int:
    """Add two numbers"""
    return a + b

@mcp.tool()
def subtract(a: int, b: int) -> int:
    """Subtract two numbers"""
    return a - b

# Add a dynamic greeting resource
@mcp.resource("greeting://{name}")
def get_greeting(name: str) -> str:
    """Get a personalized greeting"""
    return f"Hello, {name}!"


# Main execution block - this is required to run the server
if __name__ == "__main__":
    mcp.run()
```

#### .NET

Créez un fichier Program.cs avec le contenu suivant :

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using Microsoft.Extensions.Logging;
using ModelContextProtocol.Server;
using System.ComponentModel;

var builder = Host.CreateApplicationBuilder(args);
builder.Logging.AddConsole(consoleLogOptions =>
{
    // Configure all logs to go to stderr
    consoleLogOptions.LogToStandardErrorThreshold = LogLevel.Trace;
});

builder.Services
    .AddMcpServer()
    .WithStdioServerTransport()
    .WithToolsFromAssembly();
await builder.Build().RunAsync();

[McpServerToolType]
public static class CalculatorTool
{
    [McpServerTool, Description("Adds two numbers")]
    public static string Add(int a, int b) => $"Sum {a + b}";
}
```

#### Java

Votre classe d’application principale complète devrait ressembler à ceci :

```java
// McpServerApplication.java
package com.microsoft.mcp.sample.server;

import org.springframework.ai.tool.ToolCallbackProvider;
import org.springframework.ai.tool.method.MethodToolCallbackProvider;
import org.springframework.boot.SpringApplication;
import org.springframework.boot.autoconfigure.SpringBootApplication;
import org.springframework.context.annotation.Bean;
import com.microsoft.mcp.sample.server.service.CalculatorService;

@SpringBootApplication
public class McpServerApplication {

    public static void main(String[] args) {
        SpringApplication.run(McpServerApplication.class, args);
    }
    
    @Bean
    public ToolCallbackProvider calculatorTools(CalculatorService calculator) {
        return MethodToolCallbackProvider.builder().toolObjects(calculator).build();
    }
}
```

#### Rust

Le code final du serveur Rust devrait ressembler à ceci :

```rust
use rmcp::{
    ServerHandler, ServiceExt,
    handler::server::{router::tool::ToolRouter, wrapper::Parameters},
    model::{ProtocolVersion, ServerCapabilities, ServerConfig},
    schemars, tool, tool_handler, tool_router,
    transport::stdio,
};
use std::error::Error;

#[derive(Debug, Clone)]
pub struct Calculator {
    tool_router: ToolRouter<Self>,
}

#[derive(Debug, serde::Deserialize, schemars::JsonSchema)]
pub struct CalculatorRequest {
    pub a: f64,
    pub b: f64,
}

impl Default for Calculator {
    fn default() -> Self {
        Self::new()
    }
}

#[tool_router]
impl Calculator {
    pub fn new() -> Self {
        Self {
            tool_router: Self::tool_router(),
        }
    }

    #[tool(description = "Adds a and b")]
    async fn add(
        &self,
        Parameters(CalculatorRequest { a, b }): Parameters<CalculatorRequest>,
    ) -> String {
        (a + b).to_string()
    }
}

#[tool_handler(router = self.tool_router)]
impl ServerHandler for Calculator {
    fn get_info(&self) -> ServerConfig {
        ServerConfig::new(ServerCapabilities::builder().enable_tools().build())
            .with_protocol_version(ProtocolVersion::V_2026_07_28)
            .with_instructions("A simple calculator tool")
    }

    fn supported_protocol_versions(&self) -> std::borrow::Cow<'static, [ProtocolVersion]> {
        std::borrow::Cow::Borrowed(&[ProtocolVersion::V_2026_07_28])
    }
}

#[tokio::main]
async fn main() -> Result<(), Box<dyn Error>> {
    let service = Calculator::new().serve(stdio()).await?;
    service.waiting().await?;
    Ok(())
}
```

### -7- Tester le serveur

Démarrez le serveur avec la commande suivante :

#### TypeScript

Compilez avant de connecter un client :

```sh
npm run build
```

`npm start` attend des messages JSON-RPC sur stdin. Le client ou Inspector lance généralement lui-même ce processus.

#### Python

```sh
mcp run server.py
```

Le serveur attend un client via stdio. Arrêtez-le avec Ctrl+C avant de démarrer
Inspector, qui lance son propre processus serveur.

#### .NET

Depuis le répertoire du projet :

```sh
dotnet run
```

#### Java

```bash
./mvnw clean install -DskipTests
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

#### Rust

Exécutez les commandes suivantes pour formater et lancer le serveur :

```sh
cargo fmt
cargo run
```

### -8- Exécuter avec Inspector

Inspector est un excellent outil qui peut démarrer votre serveur et vous permet d’interagir avec lui afin de vérifier qu’il fonctionne. Démarrons-le :

> [!NOTE]
> le champ « command » peut être différent, car il contient la commande permettant d’exécuter un serveur avec votre environnement d’exécution spécifique/

#### TypeScript

Exécutez Inspector 2.17.0 avec la découverte moderne activée :

```sh
npx @modelcontextprotocol/inspector@2.17.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Sélectionnez également l’ère de protocole **modern** dans l’interface d’Inspector. Un client doit épingler `2026-07-28` ; la valeur par défaut du client SDK est legacy.

#### Python

Depuis le répertoire contenant `server.py`, démarrez la version épinglée d’Inspector :

```sh
npx @modelcontextprotocol/inspector@2.17.0 mcp run server.py
```

Si vous utilisez un outil ou un IDE qui vous permet de configurer les commandes et les arguments pour exécuter des scripts,
veillez à définir `python` dans le champ `Command` et `server.py` comme `Arguments`. Cela garantit que le script s’exécute correctement.

#### .NET

Depuis le répertoire du projet :

```sh
npx @modelcontextprotocol/inspector@2.17.0 dotnet run
```

#### Java

Assurez-vous que votre serveur de calculatrice est en cours d’exécution, puis démarrez Inspector :

```cmd
npx @modelcontextprotocol/inspector@2.17.0
```

Dans l’interface web d’Inspector :

1. Sélectionnez « Streamable HTTP » comme type de transport
2. Définissez l’URL sur : `http://127.0.0.1:8080/mcp`
3. Cliquez sur « Connect »

La capture d’écran suivante d’Inspector 0.10.2, une version antérieure, illustre un résultat d’outil. Elle
montre le transport HTTP+SSE obsolète, et non la configuration Java actuelle ci-dessus.

![Inspector 0.10.2 montrant un résultat de division via l’ancien transport HTTP+SSE.](../../../../translated_images/fr/tool.163d33e3ee307e20.webp)

Ensuite, interagissez avec le serveur.

Les deux captures d’écran suivantes montrent Inspector 0.8.0 avec un serveur stdio différent.
Elles illustrent uniquement l’état de la connexion, et non la configuration Java ni la
disposition actuelle d’Inspector.

![Inspector 0.8.0 montrant un serveur stdio déconnecté et un bouton Connect.](../../../../translated_images/fr/connect.141db0b2bd05f096.webp)

1. Connectez-vous au serveur. La capture d’écran ci-dessous, plus ancienne, montre l’indicateur vert
   **Connected**.

   ![Inspector 0.8.0 montrant un serveur stdio connecté et un indicateur vert Connected.](../../../../translated_images/fr/connected.73d1e042c24075d3.webp)

1. Sélectionnez **Tools**, affichez la liste des outils, sélectionnez `add` et renseignez les valeurs des paramètres.

   L’ancienne capture d’écran stdio ci-dessous illustre un résultat `add` :

   ![Inspector 0.8.0 montrant les entrées 7 et 9 pour l’addition et le résultat 16.](../../../../translated_images/fr/ran-tool.a5a6ee878c1369ec.webp)

Félicitations, vous avez réussi à créer et à exécuter votre premier serveur !

#### Rust

Pour exécuter le serveur Rust avec l’interface CLI de MCP Inspector, utilisez la commande suivante :

```sh
npx @modelcontextprotocol/inspector@2.17.0 --cli cargo run --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

### SDK officiels

MCP fournit des SDK officiels pour plusieurs langages :

- [SDK C#](https://github.com/modelcontextprotocol/csharp-sdk) - Maintenu en collaboration avec Microsoft
- [SDK Java](https://github.com/modelcontextprotocol/java-sdk) - Maintenu en collaboration avec Spring AI
- [SDK TypeScript](https://github.com/modelcontextprotocol/typescript-sdk) - L’implémentation officielle en TypeScript
- [SDK Python](https://github.com/modelcontextprotocol/python-sdk) - L’implémentation officielle en Python
- [SDK Kotlin](https://github.com/modelcontextprotocol/kotlin-sdk) - L’implémentation officielle en Kotlin
- [SDK Swift](https://github.com/modelcontextprotocol/swift-sdk) - Maintenu en collaboration avec Loopwork AI
- [SDK Rust](https://github.com/modelcontextprotocol/rust-sdk) - L’implémentation officielle en Rust

## Points clés à retenir

- La configuration d’un environnement de développement MCP est simple grâce aux SDK spécifiques aux langages
- La création de serveurs MCP consiste à créer et à enregistrer des outils avec des schémas clairs
- Les tests et le débogage sont essentiels pour des implémentations MCP fiables

## Vérifiez votre compréhension

Que se passe-t-il lorsqu’un client appelle un outil du serveur ? Le serveur exécute le gestionnaire de l’outil
et renvoie son résultat au client. Un gestionnaire sûr doit valider
ses entrées.

## Exemples

- [Calculatrice Java](../samples/java/calculator/README.md)
- [Calculatrice .NET](../../../../03-GettingStarted/samples/csharp)
- [Calculatrice JavaScript](../samples/javascript/README.md)
- [Calculatrice TypeScript](../samples/typescript/README.md)
- [Calculatrice Python](../../../../03-GettingStarted/samples/python)
- [Calculatrice Rust](../../../../03-GettingStarted/samples/rust)

## Exercice

Créez un serveur MCP simple avec un outil de votre choix :

1. Implémentez l’outil dans le langage de votre choix (.NET, Java, Python, TypeScript ou Rust).
2. Définissez les paramètres d’entrée et les valeurs de retour.
3. Exécutez l’outil Inspector pour vérifier que le serveur fonctionne comme prévu.
4. Testez l’implémentation avec différentes entrées.

## Solution

[Solution](./solution/README.md)

## Ressources supplémentaires

- [Créer des agents à l’aide du protocole Model Context sur Azure](https://learn.microsoft.com/azure/developer/ai/intro-agents-mcp)

## Étape suivante

Ensuite : [Premiers pas avec les clients MCP](../02-client/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->