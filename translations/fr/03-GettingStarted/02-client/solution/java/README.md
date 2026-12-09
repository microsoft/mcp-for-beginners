# Client calculatrice MCP Java

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Elle utilise le SDK Java MCP officiel 2.2.0, géré via Spring AI 2.1.0,
sous Spring Boot 4.1.2.

## Ce que vous allez apprendre

- Découvrir un serveur et lister ses outils.
- Appeler chaque outil de calculatrice avec les générateurs de requêtes typés du SDK.
- Envoyer des requêtes HTTP indépendantes sans session ni négociation au démarrage.

## Prérequis

- Java 25 LTS, par exemple Temurin 25.0.5.1+2.
- Maven 3.9.16, ou le wrapper Maven inclus.
- Le [serveur de calculatrice du chapitre 1](../../../01-first-server/solution/java/README.md)
  en cours d'exécution sur `http://127.0.0.1:8080/mcp` avec `spring.ai.mcp.server.protocol=MODERN`.
- Consultez la [première leçon sur les clients](../../README.md).

## Construire et tester

Depuis ce répertoire :

```powershell
.\mvnw.cmd clean verify
```

Sur macOS ou Linux, utilisez `./mvnw clean verify`.

## Exécuter

Laissez le serveur de calculatrice en cours d'exécution dans un autre terminal :

```powershell
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Le client affiche la découverte, la liste des outils et les résultats de l'addition,
de la soustraction, de la multiplication, de la division, de la puissance, de la racine carrée, du modulo,
de la valeur absolue et de l'aide. Par exemple, l'addition renvoie `5.00 + 3.00 = 8.00`.
Le séparateur décimal dépend de votre environnement local.

## Fonctionnement des requêtes

`SDKClient.java` utilise les packages modernes du SDK officiel :

```java
var transport = HttpClientMcpTransport.builder("http://127.0.0.1:8080/mcp").build();
```

Créez un client synchrone et découvrez le serveur :

```java
var client = McpClient.sync(this.transport).build();
System.out.println("Server = " + client.discover());
```

Appelez un outil :

```java
CallToolResult resultAdd = client.tool("add").arguments(Map.of("a", 5.0, "b", 3.0)).call();
```

Le SDK fournit les métadonnées de version et de capacité par requête, ainsi que les
en-têtes HTTP `MCP-Protocol-Version`, `Mcp-Method` et `Mcp-Name`.
Le serveur renvoie les résultats avec `resultType: "complete"` et les métadonnées de cache
pour la découverte et les listes.

## Dépannage

Si la connexion est refusée, démarrez d'abord le serveur du chapitre 1. Si la découverte
échoue, vérifiez qu'il utilise Spring AI 2.1.0 et `MODERN`, et non le transport hérité basé sur les sessions.
Ce client ne démarre pas de serveur intégré.

## Vérifiez votre compréhension

Pourquoi démarrer le serveur de calculatrice séparément ? Ce client se connecte à son
point de terminaison HTTP diffusable, au lieu de lancer un processus serveur.

## Résumé

Le client découvre un serveur HTTP en cours d'exécution et appelle ses outils de calculatrice.

## Et ensuite

Continuez avec la [leçon sur les clients LLM](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->