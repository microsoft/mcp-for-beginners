# Diffuser la progression d'un calcul MCP sur HTTP

Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Exécutez un serveur et un client Java qui diffusent la progression d'un calcul sur HTTP.

## Prérequis

Utilisez Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring Boot 4.1.2,
Spring AI 2.1.0 et MCP Java SDK 2.2.0.
Consultez d'abord la [leçon sur HTTP diffusible](../../README.md).

## Ce que vous apprendrez

- Exposer des opérations arithmétiques comme un véritable outil MCP sur HTTP diffusible.
- Envoyer des notifications de progression avant la fin d'un calcul.
- Consommer la progression diffusée et le résultat final avec le SDK officiel.
- Renvoyer des erreurs explicites de l'outil pour les opérations non valides.

**Note sur l'ancien système :** La démonstration ad hoc `GET /calculate` SSE précédente a
été remplacée par `POST /mcp`. SSE encadre toujours une réponse POST diffusée ; ce n'est
pas un transport ancien distinct ni une connexion GET reprenable.

## Configuration

Dans le répertoire `calculator-server` :

```powershell
mvn clean verify
java -jar target\calculator-server-0.0.1-SNAPSHOT.jar
```

Le serveur se lie à `127.0.0.1:8080` et n'autorise que les en-têtes Host et Origin
de bouclage. Il ne nécessite ni session ni négociation d'initialisation.
Cet exemple local n'utilise aucune authentification ; ne l'exposez pas publiquement.

Dans un autre terminal, depuis `calculator-client` :

```powershell
mvn clean verify
java -jar target\calculator-client-0.0.1-SNAPSHOT.jar
```

Sur macOS et Linux, utilisez `/` dans les chemins des JAR.

## Fonctionnement de la diffusion

`CalculatorController.calculate` est une méthode `@McpTool`. Son paramètre
`McpSyncNotifier` indique à Spring AI de diffuser la réponse.
`notifier.progress` émet des notifications de progression avant que l'outil ne renvoie un
résultat MCP final. Le SDK gère le cadrage HTTP et les métadonnées de la requête.

Le client découvre le serveur et appelle :

```java
static CallToolResult calculate(McpSyncClient client) {
    return client.tool("calculate")
        .arguments(Map.of("a", 7, "b", 5, "op", "mul"))
        .progress(progress -> System.out.println(progress.message()))
        .call();
}
```

Vous verrez `Calculating: 7.0 mul 5.0`, `Calculation complete`, puis un résultat final
de l'outil contenant `35.0`. Chaque résultat comporte `resultType`.

## Opérations et erreurs

L'outil `calculate` nécessite `a` numérique, `b` numérique et une chaîne `op` :
`add`, `sub`, `mul` ou `div`. La division par zéro et les opérations inconnues produisent
des erreurs de l'outil plutôt qu'un `NaN` réussi.

## Tests

`mvn clean verify` dans le serveur démarre un port local aléatoire et exécute un
client du SDK officiel. Il vérifie la découverte, la liste des outils, les quatre opérations,
l'ordre des événements de progression, les cas d'erreur et les listes vides de ressources et d'invites.
Aucune identifiants ni aucun service externe ne sont nécessaires.

Pendant que le serveur est en cours d'exécution, inspectez l'outil depuis la ligne de commande :

```powershell
npx @modelcontextprotocol/inspector@2.17.0 `
  --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern `
  --connect-timeout 15000 --method tools/call --tool-name calculate `
  --tool-arg a=7 b=5 op=mul
```

L'ère de protocole explicite évite la valeur par défaut plus ancienne de l'Inspector pour les
cibles ad hoc. Le contenu final de l'outil est `35.0`.

Le client utilise `127.0.0.1:8080` comme point de terminaison fixe. Si le port 8080 est
occupé, arrêtez l'autre service si vous en êtes responsable, puis démarrez le serveur. Arrêtez
les applications avec Ctrl+C dans les terminaux où elles sont exécutées.

## Dépannage

Si le client ne parvient pas à se connecter, vérifiez que le serveur s'exécute sur
`127.0.0.1:8080`. Si les commandes Maven sont introuvables, installez Maven 3.9.16 et
vérifiez qu'il est dans votre chemin d'accès.

## Vérifiez votre compréhension

Quand le client reçoit-il les notifications de progression ? Pendant la requête,
avant le résultat final de l'outil.

## Résumé

Le serveur diffuse des notifications de progression avant de renvoyer un résultat d'outil.

## Étape suivante

Continuez avec [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->