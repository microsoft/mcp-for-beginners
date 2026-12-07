# Planifier un déploiement MCP protégé par OAuth avec Azure

Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Azure Container Apps héberge le conteneur ; Azure API Management (APIM) est la
passerelle devant son point de terminaison MCP.

**Étape 5 · Avancé · Durée estimée : 60–120 minutes**, sans compter la configuration, les téléchargements
et le provisionnement cloud. Terminez d’abord [la sécurité du module 02](../../02-Security/README.md),
[la leçon OAuth locale](README.md) et [le module 09](../../09-CaseStudy/README.md).
APIM est une passerelle qui peut authentifier et acheminer les requêtes avant qu’elles n’atteignent
votre backend ; elle ne remplace pas les contrôles d’autorisation du backend.
Le partage des ressources entre origines (CORS) contrôle les origines de navigateur qui peuvent lire
les réponses ; il ne remplace pas l’autorisation.
OpenID Connect (OIDC) est une couche d’identité basée sur OAuth.

> [!IMPORTANT]
> Cette annexe est une liste de contrôle de conception du déploiement, et non une procédure de déploiement Azure
> testée. La démo locale inchangée n’est pas
> prête à recevoir du trafic entrant public. Aucun Container App, aucune stratégie APIM, aucun fournisseur d’identité externe
> ni aucun identifiant cloud n’ont été utilisés lors des tests locaux.

## Ce que vous apprendrez

- Identifier la ressource MCP publique et l’émetteur du serveur d’autorisation.
- Décrire les vérifications requises au niveau de la passerelle et du back-end.
- Planifier les tests d’acceptation avant de déclarer un déploiement prêt pour la production.

## Versions cibles et source testées

| Composant | Cible |
|---|---|
| Spécification MCP | 2026-07-28 |
| Java LTS | Temurin 25.0.5.1+2 |
| Maven | 3.9.16 |
| Spring Boot | Voir [pom.xml](../../../../05-AdvancedTopics/mcp-oauth2-demo/pom.xml) |
| Spring AI | 2.1.0 |
| MCP Java SDK | 2.2.0 |
| MCP Inspector | 2.17.0 |
| Node.js pour Inspector | 26.14.0 |

Commencez par les [instructions de configuration locale et d’Inspector](README.md). L’implémentation réelle,
plutôt qu’un deuxième exemple de configuration, constitue la référence :

- [Application.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/Application.java) enregistre
  l’outil de salutation et les listes d’autorisation Host/Origin pour loopback.
- [SecurityConfiguration.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/java/com/example/mcp/SecurityConfiguration.java)
  sépare les filtres du serveur d’autorisation et du serveur de ressources, publie
  les métadonnées de la ressource protégée et valide l’émetteur, l’audience de la ressource et la portée.
- [application.properties](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/main/resources/application.properties) définit
  l’émetteur local, la ressource et le port.
- [OAuthMcpProtocolTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/OAuthMcpProtocolTest.java)
  teste l’émission locale de jetons, les métadonnées, les appels MCP authentifiés et
  les cas de rejet du transport.
- [SecurityConfigurationTest.java](../../../../05-AdvancedTopics/mcp-oauth2-demo/src/test/java/com/example/mcp/SecurityConfigurationTest.java)
  vérifie la configuration du client et rejette les émetteurs et audiences JWT incorrects.

Ces tests ne démontrent pas qu’une passerelle préserve le même comportement.
Cet exercice ne fournit pas de stratégie APIM déployable.

## Choisissez la ressource publique et l’émetteur

L’**émetteur** identifie le serveur d’autorisation qui signe les jetons.
L’**audience de la ressource** identifie l’API à laquelle un jeton peut accéder. Un identifiant client
identifie l’application appelante ; il ne s’agit pas de l’audience de la ressource MCP.

Par exemple, les éléments suivants sont des espaces réservés de conception, et non des points de terminaison déployés :

| Paramètre | Exemple | Accord requis |
|---|---|---|
| Ressource MCP publique | `https://mcp.example.com/mcp` | Paramètre `resource` du client, audience JWT, vérification de l’audience par APIM et vérification de l’audience par le backend |
| Émetteur du serveur d’autorisation | `https://login.example.com/tenant` | Métadonnées du fournisseur, émetteur JWT, confiance d’APIM et confiance du backend |
| Autorisation requise | `mcp.access` | Autorisations du jeton et règles d’autorisation de la passerelle et du backend |
| Métadonnées de la ressource protégée | Une URL HTTPS publique annoncée par le défi MCP | `resource` des métadonnées correspond à la ressource MCP publique ; `authorization_servers` désigne l’émetteur de confiance |

Utilisez l’URI de ressource MCP publique comme audience, même lorsque APIM atteint un
nom d’hôte de backend privé différent. Gardez ces valeurs cohérentes au lieu
d’assouplir la validation pour accepter un ID client ou le jeton d’une API sans rapport.

L’exemple utilise une attribution locale des identifiants du client, un registre de clients en mémoire
et des clés de signature générées au démarrage. Modifier `DEMO_OAUTH_ISSUER` ou
`DEMO_OAUTH_RESOURCE` modifie les adresses de démonstration ; cela n’intègre pas de fournisseur d’identité externe,
ne rend pas les clés persistantes et ne configure pas la confiance en production.

Pour la production, mettez en œuvre et validez une intégration dédiée au serveur d’autorisation
avec rotation persistante des clés et gestion des identifiants avant le
déploiement. Les clients interactifs nécessitent le flux de code d’autorisation OAuth 2.1 avec
PKCE, la validation de l’émetteur de la réponse d’autorisation et le respect des exigences actuelles
relatives à l’enregistrement des clients, en privilégiant CIMD plutôt que DCR, désormais obsolète. La démo locale machine à machine
ne met pas en œuvre ces flux interactifs. Suivez les
[exigences d’autorisation MCP actuelles](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).

## Préparer la frontière de l’application conteneur

Utilisez une application conteneur autonome pour ce serveur Java personnalisé. L’hébergement d’un conteneur
n’ajoute ni ne met automatiquement à niveau l’autorisation MCP.

1. Construisez et vérifiez le projet localement en suivant le [README](README.md), puis
   construisez le [Dockerfile](../../../../05-AdvancedTopics/mcp-oauth2-demo/Dockerfile) dans un environnement avec Docker. L'exécution du conteneur
   n'est pas couverte par les tests Maven locaux.
2. Prévoyez un port cible d'ingress de **8081**, conformément à cet exemple. Sa valeur par défaut
   `SERVER_ADDRESS=127.0.0.1` n'est pas accessible via le transfert de ports du conteneur.
   Une liaison à l'intérieur du conteneur avec `SERVER_ADDRESS=0.0.0.0` est nécessaire pour
   l'ingress, mais ne rend pas l'application prête à être utilisée publiquement.
3. Conservez le validateur d'en-têtes du SDK. Remplacez ses listes d'autorisation limitées au local par
   des valeurs Host explicites et vérifiées pour le backend/la passerelle, ainsi que par les Origins de navigateur approuvées
   pour la topologie choisie. Ne supprimez pas la validation et n'utilisez pas de
   jokers sans restriction pour faire fonctionner le routage. Ne faites confiance aux en-têtes transférés que s'ils proviennent de la
   passerelle que vous contrôlez.
4. Privilégiez un backend privé accessible par APIM, ou limitez l'ingress du backend au
   réseau de la passerelle prévue. Ne rendez pas la Container App accessible publiquement
   uniquement pour simplifier la configuration de la passerelle.
5. Exigez HTTPS à la frontière publique et validez les certificats TLS du backend.
   Stockez les identifiants dans des secrets gérés ou dans Key Vault, et non dans les couches de l'image,
   les commandes ou les fichiers source.
6. Réglez la persistance des clés et l'intégration du fournisseur avant d'ajouter des réplicas.
   Les clés de signature par processus de la démo inchangée ne constituent pas un service d'identité partagé
   et changent lors de son redémarrage.

Pour connaître les options d’hébergement et d’entrée prises en charge, consultez
[MCP sur Container Apps](https://learn.microsoft.com/azure/container-apps/mcp-overview)
et [l’entrée de Container Apps](https://learn.microsoft.com/azure/container-apps/ingress-overview).

## Configurer le périmètre APIM

Utilisez APIM pour protéger et acheminer le point de terminaison HTTP MCP existant. Ne partez pas du principe
que l’activation d’une fonctionnalité MCP gérée met à niveau le protocole du backend.

**Validez aux deux frontières.** Configurez une stratégie de validation des jetons appropriée
pour vérifier la signature fiable, l’émetteur, l’expiration, l’audience MCP publique
et l’autorisation requise avant d’acheminer les requêtes d’outils. Faites correspondre le format réel
des revendications de portée ou d’autorisation d’application du fournisseur. Maintenez la validation JWT et
des autorisations du backend activée même lorsque APIM valide la même requête.

La stratégie `validate-jwt` d'APIM peut utiliser le document de découverte OpenID Connect d'un fournisseur
pour localiser les clés de signature. Utilisez les métadonnées prises en charge par le fournisseur réel
et sa configuration de rotation des clés. Cette démo n'active pas la découverte OIDC :
ne partez pas du principe que `/.well-known/openid-configuration` existe, et ne confondez pas
la découverte du serveur d'autorisation avec les métadonnées de ressource protégée MCP.

**Gardez la découverte accessible.** Acheminez les métadonnées de la ressource protégée sans
exiger le jeton d’accès que les clients tentent d’obtenir. Préservez le défi 401
`WWW-Authenticate` et son URL `resource_metadata`. Le défi
et les métadonnées doivent contenir des URL HTTPS publiques accessibles, et non des adresses de boucle locale ou
des adresses privées de conteneurs. Si APIM rejette une requête avant qu’elle n’atteigne
le serveur principal, le 401 émis par APIM doit fournir le défi de métadonnées approprié.
Gardez la découverte du serveur d’autorisation et les points de terminaison de jeton hors de l’exigence de jeton d’accès de la
route d’outil MCP ; le point de terminaison de jeton exige toujours l’authentification du client de son
fournisseur.

La démo locale combinée construit son défi de métadonnées à partir de son émetteur local
car les deux rôles partagent une même origine. Séparer le serveur d'autorisation
de la ressource MCP nécessite d'adapter cette logique et de la tester via
la passerelle ; modifier uniquement les propriétés d'adresse ne suffit pas.

**Respectez le protocole.** Transmettez POST `/mcp`, le corps JSON, y compris
`_meta` par requête, `MCP-Protocol-Version`, `Mcp-Method`, `Mcp-Name` et les
en-têtes de négociation de contenu requis. Préservez les erreurs JSON-RPC et les réponses
POST en continu sans les remplacer par du HTML de connexion, mettre en mémoire tampon la progression jusqu'à
la fin ni imposer un délai d'expiration inadapté. N'ajoutez pas de poignée de main au démarrage,
d'en-tête de session ni de transport GET reprenable. Ne partagez pas le cache des résultats
MCP authentifiés entre les appelants.

**Ne faites pas transiter de jetons sans rapport.** Le même jeton porteur lié à une ressource MCP
peut traverser APIM jusqu’à son propre backend MCP, où il est validé à nouveau.
Il s’agit d’une transmission par la passerelle pour une seule ressource logique, et non d’une autorisation à accepter
un jeton émis pour une autre API ou à le relayer vers un service en aval. Obtenez
des identifiants distincts, autorisés séparément et correctement ciblés pour les appels en aval.
Ne désactivez jamais la validation du backend ni ne remplacez les contrôles d’audience pour faire
accepter un jeton.

Voir [la sécurisation de l’accès MCP dans APIM](https://learn.microsoft.com/azure/api-management/secure-mcp-servers)
et la [référence de la stratégie validate-jwt](https://learn.microsoft.com/azure/api-management/validate-jwt-policy).

## Liste de contrôle d’acceptation du déploiement

Exécutez ces vérifications sur la passerelle publique et consignez les commandes
et les résultats réels avant de décrire le déploiement comme fonctionnel :

- Un jeton manquant renvoie 401 avec un défi de métadonnées de ressource protégée accessible ;
  les métadonnées identifient la ressource publique et l’émetteur de confiance.
- Un émetteur ou une audience incorrects, des permissions inadéquates, des jetons expirés et des signatures invalides
  sont rejetés à la fois par APIM et par le backend. Aucun itinéraire alternatif ne contourne les vérifications.
- Un client autorisé utilisant le protocole actuel découvre le serveur, répertorie et appelle
  `hello`, et reçoit le message d’accueil attendu via APIM.
- Les réponses brutes conservent `resultType` ; les versions non prises en charge sont rejetées ;
  les protections Origin/Host et le comportement POST uniquement restent effectifs.
- Le streaming, lorsqu’il est utilisé, préserve la progression et la fin de l’opération. La mise en cache de la passerelle,
  le CORS, les politiques d’erreur et les délais d’expiration ne modifient pas le contrat MCP.
- Les tests de redémarrage, de rotation des clés de signature et de réplicas préservent le comportement
  d’autorisation prévu sans exposer les jetons dans les journaux.

Les résultats locaux de Java et d’Inspector ne s’appliquent qu’à l’échantillon local ; ils ne
permettent pas d’établir le comportement du déploiement Azure. Vérifiez les ressources Azure, le routage, les stratégies,
la confiance accordée au fournisseur et les coûts de déploiement en fonction de votre propre déploiement configuré.

## Vérification et étape suivante

Si une passerelle valide un jeton, le backend peut-il ignorer ses propres vérifications d’audience et
d’autorisations ? Non. Appliquez et vérifiez les autorisations aux deux points de contrôle.
Cette annexe est un exercice de conception, et non une recette de déploiement. Revenez à l’
[index des sujets avancés](../README.md) pour choisir un autre sujet de l’étape 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->