# Service MCP de calculatrice de base

> [!NOTE]
> Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
> Elle utilise Spring Boot 4.1.2, Spring AI 2.1.0, MCP Java SDK 2.2.0 et Java 25 LTS.
> Le transport `MODERN` traite des requêtes POST indépendantes à `/mcp`.

Ce service fournit des opérations de calculatrice de base via le Model Context Protocol (MCP), en utilisant Spring Boot avec le transport HTTP Streamable de WebFlux. Il est conçu comme un exemple simple destiné aux débutants qui découvrent les implémentations MCP.

## Ce que vous apprendrez

Créer un serveur HTTP local et découvrir ses outils de calculatrice ou les appeler.

Pour plus d’informations, consultez la documentation de référence [MCP Server Boot Starter](https://docs.spring.io/spring-ai/reference/api/mcp/mcp-server-boot-starter-docs.html).


## Utiliser le service

Le service expose les outils suivants via le protocole MCP :

- `add(a, b)` : Additionner deux nombres
- `subtract(a, b)` : Soustraire le deuxième nombre du premier
- `multiply(a, b)` : Multiplier deux nombres
- `divide(a, b)` : Diviser le premier nombre par le deuxième (avec vérification de la division par zéro)
- `power(base, exponent)` : Calculer la puissance d’un nombre
- `squareRoot(number)` : Calculer la racine carrée (avec vérification des nombres négatifs)
- `modulus(a, b)` : Calculer le reste d’une division
- `absolute(number)` : Calculer la valeur absolue
- `help()` : Lister les opérations de calculatrice disponibles

## Prérequis

- Java 25 LTS (JDK), par exemple [Eclipse Temurin 25.0.5.1+2](https://github.com/adoptium/temurin25-binaries/releases/tag/jdk-25.0.5.1%2B2). Le wrapper Maven fourni télécharge Maven 3.9.16.
- [Node.js 26.14.0 LTS](https://nodejs.org/) pour `npx`, afin de tester le serveur
  avec MCP Inspector.

Exécutez les commandes ci-dessous depuis ce répertoire.

## Dépendances

Le projet nécessite les principales dépendances suivantes :

```xml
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

<dependency>
    <groupId>org.springframework.ai</groupId>
    <artifactId>spring-ai-starter-mcp-server-webflux</artifactId>
</dependency>
```

Le transport est sélectionné dans `src/main/resources/application.properties` :

```properties
spring.ai.mcp.server.protocol=MODERN
```

Le serveur écoute sur `127.0.0.1`. Son validateur d’en-têtes SDK n’accepte que les valeurs Host et Origin locales.
Il ne nécessite ni session ni poignée de main d’initialisation :
chaque requête transporte sa version et ses capacités.
Cet exemple local n’authentifie pas les appelants ; ne l’exposez pas publiquement.

## Construire le projet

Construisez le projet à l’aide du wrapper Maven :

```bash
./mvnw clean verify
```

Sous Windows, utilisez `.\mvnw.cmd clean verify`. Les tests démarrent un port local aléatoire,
utilisent le client SDK officiel pour découvrir et appeler les neuf outils, et vérifient
les types de résultats au niveau du protocole, la politique de cache, l’incompatibilité de version et le rejet de l’en-tête Origin.

## Exécuter le serveur

### Utiliser Java

```bash
java -jar target/calculator-server-0.0.1-SNAPSHOT.jar
```

Le serveur écoute sur `127.0.0.1:8080`. Laissez-le en cours d’exécution pendant que vous le testez,
car Inspector s’y connecte via HTTP. Vérifiez-le avec
`curl http://127.0.0.1:8080/health` ; la réponse inclut `"status":"UP"`.

### Utiliser MCP Inspector

MCP Inspector est un outil utile pour interagir avec les services MCP. Pour l’utiliser avec ce service de calculatrice :

1. **Installez et exécutez MCP Inspector** dans une nouvelle fenêtre de terminal :
   ```bash
   npx @modelcontextprotocol/inspector@2.17.0
   ```

2. **Accédez à l’interface Web** en cliquant sur l’URL affichée par l’application (généralement http://localhost:6274)

3. **Configurez la connexion** :
   - Définissez le type de transport sur « Streamable HTTP »
   - Définissez l’URL sur le point de terminaison MCP du serveur en cours d’exécution :
     `http://127.0.0.1:8080/mcp`
   - Cliquez sur « Connecter »

4. **Utilisez les outils** :
   - Cliquez sur « Lister les outils » pour afficher les opérations de calculatrice disponibles
   - Sélectionnez un outil et cliquez sur « Exécuter l’outil » pour effectuer une opération

Cette image historique d’Inspector 0.10.2 illustre un appel d’outil. Elle montre
le transport HTTP+SSE obsolète, et non les paramètres de connexion actuels ci-dessus.

![Ancienne version d’Inspector montrant des opérandes de division et un résultat réussi de 0.50.](../../../../../../translated_images/fr/tool.40e180a7b0d0fe20.webp)

### Utiliser MCP Inspector en mode CLI

Lorsque le serveur est en cours d’exécution, vous pouvez également le tester depuis la ligne de commande :

```bash
npx @modelcontextprotocol/inspector@2.17.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --connect-timeout 15000 --format json --method tools/call --tool-name add --tool-arg a=5 b=3
```

Le texte du résultat `add` est `5.00 + 3.00 = 8.00`. Les autres champs de la
sortie d’Inspector peuvent varier.

Passez explicitement `--protocol-era modern` : les cibles Inspector ad hoc utilisent autrement
par défaut l’ancienne ère du protocole. Inspector normalise sa sortie CLI ; la
réponse brute du serveur contient aussi `resultType: "complete"`, couvert par les
tests automatisés au niveau du protocole.

## Dépannage

Si le client ne parvient pas à se connecter, vérifiez que le serveur est en cours d’exécution sur le port 8080.
Si le paquet Inspector épinglé ne se trouve pas dans votre registre npm, consultez les
[instructions de compilation depuis les sources](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
pour une solution de remplacement en ligne de commande uniquement.

## Vérifiez votre compréhension

Pourquoi laisser le serveur Java en cours d’exécution lorsque vous utilisez Inspector ? Inspector se connecte
au point de terminaison HTTP existant du serveur plutôt que de démarrer celui-ci.

## Résumé

Le serveur local expose des outils de calculatrice via Streamable HTTP.

## Étape suivante

Continuez avec [votre premier client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->