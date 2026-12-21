# Déploiement de serveurs MCP

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** Intermédiaire. **Estimation de planification :** 60–120 minutes, hors configuration
et approvisionnement. **Prérequis :** [Tests](../08-testing/README.md) et l’étape de
sécurité décrite dans [le parcours d’apprentissage](../README.md#your-learning-path).

**Parcours :** [Précédent : Tests](../08-testing/README.md) |
[Suivant : Mise en œuvre pratique](../../04-PracticalImplementation/README.md).

Empaquetez un serveur MCP récent avant de choisir une plateforme d’hébergement. Une
simple mise à niveau du package ne suffit pas : les clients déployés doivent utiliser une découverte moderne et
envoyer les métadonnées de requête et les en-têtes de routage HTTP à chaque appel.

## Objectifs d’apprentissage

- Choisissez entre un sous-processus local et un service réseau.
- Empaquetez dans un conteneur un serveur actuel intégré au dépôt.
- Identifiez les contrôles d’autorisation et de réseau nécessaires avant le déploiement dans le cloud.

## Sous-processus locaux

Un hôte stdio démarre lui-même le serveur. Construisez le
[premier serveur TypeScript](../01-first-server/solution/typescript/README.md)
avec Node.js 26.14.0 LTS :
Exécutez ces commandes depuis `03-GettingStarted/01-first-server/solution/typescript` :

```sh
npm ci
npm run build
```

Configurez l’hôte pour lancer `node` avec le chemin absolu vers `build/index.js`.
Utilisez un hôte compatible avec `2026-07-28` ; les clients personnalisés doivent épingler cette révision.
Ne placez pas les diagnostics de démarrage sur la sortie standard.

## Conteneurs HTTP locaux

Utilisez la [calculatrice Java](../samples/java/calculator/README.md) présente dans le dépôt,
qui implémente MCP moderne plutôt qu’un ancien serveur météo sans rapport.
Son Dockerfile est basé sur Java 25 avec Maven 3.9.16.

À partir de `03-GettingStarted/samples/java/calculator`, exécutez :

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

La surcharge d’adresse permet au service de recevoir du trafic **à l’intérieur du conteneur**.
Le port de l’hôte reste limité à la boucle locale. Ne modifiez pas la liaison du port de l’hôte pour la remplacer par
`0.0.0.0` ni ne l’exposez à Internet : cette calculatrice locale n’est pas un
service distant authentifié.

Connecter Inspector 2.18.0 :

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

Le protocole HTTP Streamable moderne utilise des requêtes POST autonomes, et non `/sse`,
`initialize`, des identifiants de session ou un flux autonome de notifications GET. Le SDK
définit `MCP-Protocol-Version`, `Mcp-Method` et, pour les opérations nommées,
`Mcp-Name`, de manière cohérente avec le corps JSON-RPC.

## Déploiement dans le cloud

Les services de conteneurs, Kubernetes et les plateformes sans serveur adaptées peuvent héberger
le même protocole. Avant d’exposer cet exemple local, mettez en œuvre et vérifiez :

1. HTTPS et autorisation conformément aux
   [exigences d’autorisation actuelles](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Politiques exactes de confiance pour Host et Origin sur le point de terminaison déployé.
1. Stockage des secrets, validation de l’audience des jetons et autorisation pour chaque opération.
1. Limites des requêtes, annulation, délais d’expiration, sondes de santé et journalisation de stderr ou de télémétrie.
1. Stockage partagé durable pour les handles d’application explicites, si nécessaire, avec
   liaison à l’appelant, expiration et autorisation par opération.

N’utilisez pas les sessions de protocole comme identité ou autorisation. Configurez le
client pour le point de terminaison `/mcp` déployé et vérifiez la découverte, chaque outil exposé,
le rejet des en-têtes de routage et l’erreur de version non prise en charge `-32022`.

**Limites de validation :** les tests locaux du protocole Java s’exécutent sans ressources cloud.
La création d’images Docker, le provisionnement de la plateforme, l’accès public entrant et l’autorisation auprès du cloud en direct
doivent toujours être vérifiés dans votre environnement.
Aucun déploiement dans le cloud ni aucune création de ressources facturables ne font partie de cet exercice.

## Dépannage

Si le conteneur local ne démarre pas, vérifiez la sortie de Docker et si le port
8080 est déjà utilisé. Si Inspector ne peut pas se connecter, vérifiez que le conteneur
est en cours d’exécution et que le port de l’hôte est lié à l’interface de bouclage.

## Vérifiez votre compréhension

1. Pourquoi l’exemple de conteneur lie-t-il le port de l’hôte à `127.0.0.1` ?
2. Une session de protocole MCP est-elle un mécanisme d’authentification ?

La liaison de bouclage limite l’accès depuis les autres hôtes. Les sessions de protocole ne sont pas
un mécanisme d’authentification ; appliquez plutôt une autorisation à chaque opération.

## Résumé

Exécutez les serveurs locaux avec une exposition limitée et vérifiez les contrôles
de transport et d’autorisation avant de déployer un serveur pour un accès à distance.

## Ressources supplémentaires

- [Présentation d’Azure Container Apps](https://learn.microsoft.com/azure/container-apps/overview)
- [Exigences de transport MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Bonnes pratiques de sécurité MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Et ensuite

Poursuivez avec la [mise en œuvre pratique](../../04-PracticalImplementation/README.md).
Pour approfondir de manière facultative, explorez les [sujets avancés sur les serveurs](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->