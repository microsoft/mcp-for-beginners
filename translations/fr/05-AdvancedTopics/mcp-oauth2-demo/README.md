# Salutation MCP protégée par OAuth

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilisez Java 25 LTS (Temurin 25.0.5.1+2), Maven 3.9.16, Spring AI 2.1.0,
et le SDK MCP Java 2.2.0. Trouvez la version de Spring Boot dans [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml).

**Étape 3 · Intermédiaire · Durée estimée : 60–120 minutes**, sans compter la configuration,
les téléchargements et le provisionnement cloud. Terminez d'abord [le module 02 sur la sécurité](../../02-Security/README.md)
et [l'authentification simple](../../03-GettingStarted/11-simple-auth/README.md).

OAuth permet à un client d'obtenir un jeton d'accès à une ressource protégée. Ici, la
ressource est le point de terminaison MCP, et l'audience du jeton identifie ce
point de terminaison. Cet exemple utilise le flux d'identifiants du client pour un programme agissant
pour son propre compte ; il ne montre pas la connexion d'un utilisateur.
Le jeton d'accès est un jeton Web JSON (JWT) : un ensemble signé de revendications, dont
son émetteur, son audience prévue et ses autorisations. Une portée désigne une autorisation
demandée par le client.

L'**émetteur** est le serveur d'autorisation qui émet le jeton. Un
**jeton porteur** est présenté par un client pour accéder à la ressource prévue,
gardez-le donc secret. Les métadonnées de ressource protégée indiquent au client quelle
ressource est protégée et où trouver son serveur d'autorisation.

> [!WARNING]
> Il s'agit d'un exemple pédagogique local de communication entre machines, et non d'un fournisseur d'identité
> de production. Les clients et les jetons sont stockés en mémoire, et les clés de signature changent
> au démarrage. Ne déployez jamais un secret client partagé ou placé sous contrôle de version.

## Ce que vous allez apprendre

- Émettre un jeton d'accès avec le flux OAuth des identifiants du client.
- Découvrir les métadonnées de ressource protégée à l'aide de la RFC 9728.
- Demander un jeton pour la ressource MCP à l'aide du paramètre `resource` de la RFC 8707.
- Valider l'émetteur, l'audience et la portée `mcp.access` du JWT lors des requêtes MCP.
- Appeler un véritable outil MCP à l'aide du SDK officiel et de l'authentification par jeton porteur.

L'outil MCP `hello` est disponible à l'adresse `/mcp`. Il n'y a pas de session ni de
poignée de main au démarrage. Le SDK fournit les métadonnées et les en-têtes HTTP pour chaque requête.

## Configuration

Ouvrez PowerShell dans `05-AdvancedTopics\mcp-oauth2-demo`. Définissez
`OAUTH_CLIENT_SECRET` sur une valeur locale unique, sans l'inclure dans les fichiers
source ni dans l'historique du shell. Saisissez la valeur à l'invite :

```powershell
$secret = Read-Host "Local client secret" -AsSecureString
$env:OAUTH_CLIENT_SECRET = [System.Net.NetworkCredential]::new("", $secret).Password
```

`.env.example` répertorie les paramètres ;
Spring Boot ne charge pas automatiquement les fichiers `.env`.

```powershell
mvn clean verify
```

Les tests fournissent un secret local éphémère, démarrent sur un port local aléatoire, obtiennent
un jeton et utilisent le SDK officiel pour découvrir et appeler l'outil de salutation.
Aucun identifiant Azure ni fournisseur d'autorisation externe n'est utilisé.
La compilation devrait se terminer par `BUILD SUCCESS`. Si Maven ou Java est introuvable,
installez les versions indiquées ci-dessus et rouvrez le terminal ; si la compilation échoue,
lisez la première erreur Maven au lieu de passer à la commande du serveur.

## Exécution en local

Depuis ce répertoire, avec `OAUTH_CLIENT_SECRET` défini :

```powershell
mvn spring-boot:run
```

Le service se lie à `127.0.0.1:8081`. Le transport MCP n'autorise que les en-têtes Host et Origin
de bouclage. En l'absence de jeton porteur, la réponse est 401 avec un défi
`WWW-Authenticate` renvoyant aux métadonnées de ressource protégée :

```powershell
curl.exe -i http://127.0.0.1:8081/mcp
curl.exe http://127.0.0.1:8081/.well-known/oauth-protected-resource
```

Dans un autre terminal PowerShell, définissez le même `OAUTH_CLIENT_SECRET` local,
puis demandez un jeton sans l'écrire dans un fichier :

```powershell
$credentials = [Convert]::ToBase64String([Text.Encoding]::UTF8.GetBytes("mcp-client:$env:OAUTH_CLIENT_SECRET"))
$response = Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8081/oauth2/token `
    -Headers @{ Authorization = "Basic $credentials" } `
    -Body @{ grant_type = "client_credentials"; scope = "mcp.access"; resource = "http://127.0.0.1:8081/mcp" }
$token = $response.access_token
```

Le serveur d'autorisation rejette les indicateurs de ressource manquants ou différents.
Le serveur de ressources n'accepte que les JWT signés avec la clé de cette démo, qui ont
l'émetteur configuré, la ressource MCP comme audience et la portée requise.

`OAuthMcpProtocolTest.java` montre comment joindre le jeton à chaque requête
du SDK officiel :

```java
var transport = HttpClientMcpTransport.builder(base + "/mcp")
        .requestCustomizer(McpHttpRequestCustomizer.fromSync(
                (request, headers, context) -> headers.set("Authorization", "Bearer " + token)))
        .build();
```

Appelez `client.discover()`, `client.tools().list()`, puis
`client.tool("hello").arguments(Map.of()).call()`. La salutation est
`Hello from MCP OAuth2 Demo!` ; le résultat de l'outil contient `resultType: "complete"`.
Les ressources et les invites sont vides.

Avec le même `$token` en mémoire, vérifiez la salutation via Inspector :
Cette étape facultative nécessite Node.js **26.14.0** et un accès réseau pour obtenir
le package Inspector spécifié.

```powershell
npx @modelcontextprotocol/inspector@2.17.0 --cli http://127.0.0.1:8081/mcp --transport http --protocol-era modern --connect-timeout 15000 --stored-auth-only --method tools/call --tool-name hello --header "Authorization: Bearer $token"
```

Indiquez explicitement l'ère du protocole et ne placez pas le jeton dans des fichiers ni dans le
contrôle de version. `--stored-auth-only` évite une connexion interactive inattendue ; cette
commande fournit directement son jeton porteur au lieu d'utiliser OAuth dans un navigateur.
Attendez-vous à trouver `Hello from MCP OAuth2 Demo!` dans le résultat d'outil terminé. Si vous obtenez une
erreur 401, vérifiez que le serveur est en cours d'exécution, que les deux terminaux utilisent le même secret
et que le jeton a été demandé pour `http://127.0.0.1:8081/mcp`. Arrêtez le serveur
avec Ctrl+C lorsque vous avez terminé.

## Vérifiez votre compréhension

Pourquoi un jeton d'accès destiné à une autre API ne suffit-il pas ici ? Le serveur
vérifie que l'audience du jeton correspond à sa propre ressource MCP. L'exemple local
valide cette limite ; il ne met pas en place un service d'identité de production.

## Conteneur

```powershell
docker build -t mcp-oauth2-demo .
docker run --rm -p 127.0.0.1:8081:8081 -e SERVER_ADDRESS=0.0.0.0 -e OAUTH_CLIENT_SECRET mcp-oauth2-demo
```

Le conteneur utilise Java 25. Le port hôte publié reste limité à l'interface de bouclage.
L'exécution du conteneur est distincte des tests Maven. Lancez-la dans le terminal
où `OAUTH_CLIENT_SECRET` est toujours défini, puis arrêtez-la avec Ctrl+C.

Après l'exercice local ou facultatif avec le conteneur, effacez les variables et
le paramètre d'environnement dans chaque terminal PowerShell :

```powershell
Remove-Variable secret, credentials, response, token -ErrorAction SilentlyContinue
Remove-Item Env:\OAUTH_CLIENT_SECRET -ErrorAction SilentlyContinue
```

## Production et connexion interactive

Utilisez un serveur d'autorisation OAuth 2.1 externe pour les clients interactifs, avec
le flux de code d'autorisation et PKCE, la vérification de l'émetteur, des clés persistantes, des jetons de courte durée
liés à une ressource et des identifiants gérés. Le flux d'identifiants du client de cet exemple
ne met en œuvre ni la connexion par navigateur, ni PKCE, ni CIMD, ni DCR.
L'inscription dynamique des clients (DCR) enregistre un client auprès d'un serveur
d'autorisation. Cette démo ne transmet pas les jetons du fournisseur de modèles au serveur MCP.
PKCE lie un code d'autorisation au client qui l'a demandé ; sa méthode S256
calcule un défi à l'aide de la fonction de hachage SHA-256. CIMD
(documents de métadonnées d'identifiant client) décrit un client au moyen de métadonnées publiées.
La [leçon Entra](../mcp-security-entra/README.md) explique le flux
interactif plus en détail.

Si vous modifiez l'adresse locale, configurez `DEMO_OAUTH_ISSUER` et
`DEMO_OAUTH_RESOURCE` de manière cohérente avec la demande de jeton et les métadonnées, et
examinez les listes d'autorisation HTTP. N'exposez pas ce serveur d'autorisation en processus
comme service de production. Les flux de validation Entra ID en direct, de fournisseur externe, de déploiement Azure
et de conteneur restent des validations distinctes qui nécessitent des identifiants.

Consultez les [exigences d'autorisation actuelles](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Et ensuite

**Précédent :** [authentification simple](../../03-GettingStarted/11-simple-auth/README.md) ·
**Suivant :** [Microsoft Entra ID et autorisation MCP](../mcp-security-entra/README.md).
La [conception du déploiement Azure](./apimoauth.md) est une révision avancée facultative.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->