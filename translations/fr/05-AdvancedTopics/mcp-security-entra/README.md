# Autorisation Microsoft Entra ID et MCP

Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Les exercices Python locaux utilisent Python **3.13.17**, `mcp` **2.3.0**, et
`azure-identity` **1.27.0**. L'exemple protégé
[Java](../mcp-oauth2-demo/README.md) utilise Java **25.0.5.1+2**,
Spring AI **2.1.0**, et MCP Java SDK **2.2.0**.

**Phase 3 · Intermédiaire · Estimé entre 60 et 120 minutes**, hors configuration,
téléchargements, et provisionnement cloud. Terminez d'abord le [Module 02 sécurité](../../02-Security/README.md),
[authentification simple](../../03-GettingStarted/11-simple-auth/README.md),
et la [leçon OAuth locale](../mcp-oauth2-demo/README.md).

Microsoft Entra ID est un fournisseur d'identité. Il délivre des jetons que
un serveur MCP configuré séparément peut valider ; l'enregistrement seul d'une application ne
protège pas un point de terminaison.

Le flux ci-dessous utilise ces termes :

| Terme | Signification |
| --- | --- |
| Émetteur | Le serveur d'autorisation qui a délivré un jeton |
| Audience | La ressource pour laquelle le jeton est destiné |
| Étendue ou rôle | Une permission demandée ou accordée pour une opération |
| JWT | Un JSON Web Token contenant des assertions signées telles que l'émetteur et l'audience |
| OIDC | OpenID Connect, une couche d'identité construite sur OAuth |
| SSRF | Usurpation de requête côté serveur, où un serveur est amené à récupérer une destination non prévue |
| PKCE | Proof Key for Code Exchange, qui lie un code d'autorisation au client qui l'a demandé |
| CIMD | Client ID Metadata Documents, un moyen de publier les informations d'enregistrement du client |
| DCR | Enregistrement dynamique du client, un mécanisme d'enregistrement obsolète dans la spécification MCP actuelle |

## Objectifs d'apprentissage

- Distinguer les clients OAuth publics et confidentiels des serveurs MCP.
- Planifier les enregistrements Entra pour une ressource MCP distante.
- Valider l'audience, l'émetteur, les scopes et les rôles d'application à chaque opération.
- Séparer l'autorisation MCP des identifiants Foundry en aval.
- Tester les limites d’autorisation locales avant un déploiement dépendant des identifiants.

## Rôles et flux

Le serveur MCP est une ressource protégée. Le client MCP obtient un jeton d'accès
pour cette ressource. Entra ID est le fournisseur externe d'identité et d'autorisation ;
le modèle n'est aucun de ces composants.

Une application de bureau ou navigateur est généralement un **client public**, que le
serveur MCP soit local ou distant. Elle ne peut pas stocker en toute sécurité un secret client.
Un démon avec des identifiants protégés est un **client confidentiel**. L'emplacement
du serveur seul ne détermine pas le type de client.

Pour un client HTTP interactif :

1. Lire la défi 401 du serveur et les métadonnées de ressource protégée RFC 9728.
2. Découvrir le serveur d’autorisation sélectionné via des métadonnées OAuth/OIDC validées.
3. Utilisez un client pré-enregistré ou CIMD lorsque le fournisseur le prend en charge.
4. Demandez un code d'autorisation plus PKCE S256, avec protection d'état et l'indicateur
   RFC 8707 `resource` pour cette ressource MCP.
5. Avant d'échanger le code, comparez toute réponse d'autorisation présente
   `iss` exactement avec l'émetteur enregistré. Si les métadonnées indiquent un support d'émetteur,
   refusez également une `iss` manquante.
6. Incluez le même indicateur de ressource dans la demande de jeton.
7. Envoyez le jeton d'accès lié à l'audience à chaque requête HTTP MCP.

Ne normalisez pas l'émetteur d'une réponse d'autorisation avant comparaison.
Conservez les informations d'identification sous le serveur d'autorisation émetteur, pas seulement sous
le nom d'affichage du serveur. DCR est obsolète ; si vous le maintenez pour la compatibilité,
utilisez le `application_type` correct et l'enregistrement lié à l'émetteur.

Les enregistrements d'applications Entra et les paramètres de jeton pris en charge dépendent de votre
locataire et du flux sélectionné. Validez l'intégration en fonction des directives actuelles
Entra et MCP ; ne prétendez pas à la conformité du protocole simplement parce qu'un
jeton porteur OAuth générique fonctionne.

## Configurez une ressource distante délibérément

Enregistrez une application ressource et exposez des autorisations déléguées à portée étroite
et/ou des rôles d'application. Enregistrez le client séparément avec
le type public/confidentiel approprié et les URI de redirection exacts. Utilisez un
émetteur de confiance spécifique au locataire à moins que vous ayez explicitement implémenté et
testé une politique de confiance multi-locataire.

Le serveur de ressources doit valider la signature JWT avec les clés de confiance de l'émetteur,
l'émetteur, l'audience attendue, les revendications temporelles, et les portées ou rôles
requis par chaque outil. Accepter n'importe quel jeton d'un locataire familier est
insuffisant. Mettez les clés en cache de manière sûre et supportez la rotation ; ne désactivez pas la validation de signature
ou de durée de vie quand la récupération des métadonnées échoue.

Publiez des métadonnées correctes de ressources protégées et un défi utile via
votre application MCP ou passerelle. Un enregistrement d'application Entra seul
ne publie pas les métadonnées RFC 9728 pour votre point de terminaison MCP.

## Contrôles de transport et d'application

Servez les points de terminaison distants via HTTPS. Pour le HTTP local, liez-vous à `127.0.0.1` et
validez Host et Origin contre des listes blanches explicites pour atténuer le
rebinding DNS. Traitez la récupération des métadonnées OAuth/CIMD comme une frontière SSRF,
incluant les vérifications de redirection et de nouvelle résolution DNS.

Ne transmettez pas un token Foundry ou Graph entrant à MCP, ni un token MCP
inchangé à une ressource aval. Obtenez des identifiants aval autorisés séparés.
Si vous agissez en tant que proxy OAuth, appliquez le consentement utilisateur par client
avant le flux en amont ; un cookie de consentement en amont existant n'est pas suffisant.

MCP est sans état : les métadonnées client ne constituent pas une identité. Lorsqu'une application
stocke un état entre les requêtes, liez l'accès à l'appelant validé et
revérifiez l'autorisation à chaque utilisation. La [checklist de sécurité de la Phase 5](../mcp-security/README.md)
explore les handles et les requêtes à multiples allers-retours en plus de détails.

## Pratiquez la frontière d'autorisation

Utilisez le [greeting MCP protégé OAuth](../mcp-oauth2-demo/README.md) pour apprendre les métadonnées,
les tokens liés aux ressources, l'application des règles issuer/audience, et les appels aux outils modernes.
Son serveur d'autorisation en processus est une fixture locale machine-à-machine,
**pas Entra ID**, et n'implémente pas PKCE navigateur ni CIMD.

Le [pont Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py)
utilise `DefaultAzureCredential` pour la connexion cloud séparée et un
client MCP moderne officiel pour un sous-processus local. Ses tests simulent Foundry
et exercent les frontières d'approbation et de nettoyage sans identifiants.

L'exercice local ne couvre pas la connexion live Entra, le consentement du locataire, la découverte
du serveur d'autorisation externe, ni le déploiement Azure. Ceux-ci nécessitent un
locataire et des ressources configurés. Complétez ces tests avant de décrire un
déploiement comme sécurisé par Entra ID.

## Exercice

Documentez votre issuer prévu, l'URI/audience de la ressource MCP, les étendues déléguées ou
rôles d'application, l'URI de redirection, et le type de client. Testez un mauvais issuer, une mauvaise
audience, un token expiré, une portée manquante, des métadonnées modifiées, et un consentement refusé.
Ne collez jamais de vrais tokens dans les sources, notebooks, fixtures de test, ou texte de problème.

Pour une vérification locale, revisitez la commande `mvn clean verify` de l'exemple OAuth.
Ses tests doivent se terminer par `BUILD SUCCESS` et démontrer une autorisation liée aux ressources
sans un locataire Entra. Si une vérification locale échoue, utilisez l'erreur Maven
et les étapes de dépannage de la leçon OAuth avant de continuer.

## Vérifiez votre compréhension

Un jeton valide de votre locataire autorise-t-il automatiquement tous les outils MCP ?
Non. Le serveur doit également valider le public visé et vérifier les étendues
ou rôles requis pour chaque opération. L'exercice local ne vérifie pas un
déploiement Entra en direct.

## Références

- [Autorisation MCP](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Meilleures pratiques de sécurité MCP](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices)
- [Plateforme d'identité Microsoft](https://learn.microsoft.com/entra/identity-platform/)
- [Authentification Foundry Entra](https://learn.microsoft.com/azure/foundry/foundry-models/how-to/configure-entra-id)

## Et ensuite

**Précédent :** [OAuth](../mcp-oauth2-demo/README.md) ·
**Suivant :** [tester les implémentations MCP](../../03-GettingStarted/08-testing/README.md),
puis le déploiement.
Revisitez [l'intégration de l'agent Foundry](../mcp-foundry-agent-integration/README.md)
dans l'Étape 5.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->