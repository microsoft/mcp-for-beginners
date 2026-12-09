# Étude de cas : publier sur les réseaux sociaux depuis un agent avec un serveur MCP distant

> **Avertissement :** Plusieurs services et projets open source peuvent publier sur les réseaux sociaux, et une équipe pourrait également intégrer directement l’API de chaque réseau. Le scénario ci-dessous est un exemple détaillé de conception et d’utilisation d’un **serveur MCP distant capable d’effectuer des écritures**. Publora est un service commercial doté d’une offre gratuite ; les modèles décrits ici s’appliquent à tout serveur MCP qui effectue des actions irréversibles au nom d’un utilisateur.

## Vue d’ensemble

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** intermédiaire. **Durée :** 20 à 40 minutes, hors création de compte.
Complétez le [cas de la documentation](./docs-mcp/README.md) et consultez
la [sécurité](../02-Security/README.md). Il s’agit d’un exercice théorique ; il
ne nécessite ni compte Publora ni accès à un réseau social.

Un outil *capable d’effectuer des écritures* modifie des données ou effectue une action externe. Un brouillon n’est
pas la même chose qu’une barrière d’approbation imposée. L’*idempotence* signifie que la répétition
d’une même requête ne produit l’effet prévu qu’une seule fois, conformément à un contrat documenté.
OAuth permet à un utilisateur d’accorder un accès limité à une application sans
partager de mot de passe. PKCE (Proof Key for Code Exchange) contribue à protéger un code
d’autorisation OAuth contre l’interception.

## Objectifs pédagogiques

- Distinguer un brouillon d’une limite d’approbation imposée par le serveur.
- Identifier le comportement sûr lorsque le résultat d’une requête de publication est incertain.

Les capacités du produit ci-dessous sont attribuées au
[README du fournisseur à la révision baa17aa7](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/README.md).
L’instantané du code source et le service hébergé diffèrent. Le protocole hébergé, la publication,
les nouvelles tentatives et le comportement des tests n’ont pas été vérifiés ici ; aucune des
deux versions n’est confirmée ici comme étant une implémentation de MCP 2026-07-28.

Un agent pourrait rédiger une publication pour plusieurs réseaux, chacun ayant sa propre API et ses
propres règles concernant les médias. Un outil de publication peut effectuer l’étape suivante, mais un appel
erroné peut rendre le contenu public. Ce cas porte sur les mesures de protection de cette écriture.

## Scénario

Une petite équipe chargée des relations avec les développeurs rédige des publications dans un agent (Claude, VS Code, Cursor — le client n’a pas d’importance). Elle souhaite que l’agent puisse :

- voir les comptes de réseaux sociaux connectés par l’équipe,
- rédiger une publication et la conserver comme brouillon pour qu’une personne l’approuve,
- joindre une image,
- la programmer sur plusieurs réseaux à une heure choisie,
- puis rendre compte de ses résultats.

Point crucial : elle veut que l’agent soit *incapable* de publier accidentellement pendant qu’elle expérimente encore.

## Outils utilisés

- [Serveur MCP Publora](https://github.com/publora/mcp-server) — le fournisseur
  documente un service Streamable HTTP hébergé avec des outils de publication, de programmation,
  de gestion des médias et de comptes. Son README actuel indique que les statistiques LinkedIn
  sont disponibles via son API REST, **et non via le MCP hébergé**. Les listes de registres et
  les noms des outils ne prouvent ni la conformité au protocole ni la sûreté de l’autorisation.

## Flux de travail conceptuel

La séquence ci-dessous décrit un flux de travail prévu, et non une exécution hébergée vérifiée.
Vérifiez les schémas et les autorisations des outils actuels avant de vous fier à
une opération. Pour cette leçon, ne connectez aucun compte et ne publiez aucune publication.

1. **Connecter le serveur.** Le fournisseur documente la connexion par navigateur pour les clients
   OAuth pris en charge et les clés API pour les autres environnements. Une exécution sans interface
   graphique ne signifie pas nécessairement qu’OAuth n’est pas pris en charge. Vérifiez les capacités réelles du client et
   du serveur ; ne stockez pas les identifiants dans une configuration versionnée.
2. **Lister les connexions.** L’agent appelle `list_connections` et reçoit les comptes connectés avec leurs identifiants.
3. **Rédiger.** L’agent appelle `create_post` *sans* heure programmée. La publication est enregistrée comme brouillon — rien n’est publié.
4. **Joindre un média.** Les URL d’images publiques sont transmises dans le même appel ; le serveur les télécharge et les valide.
5. **Programmer.** Après l’approbation d’une personne, `update_post` définit le statut comme programmé avec une heure au format ISO 8601.
6. **Mesurer.** Repérez les outils de statistiques disponibles pour votre réseau.
   Le fournisseur documente `post_stats` pour les comptes Mastodon et Bluesky pris en charge ;
   consultez sa documentation sur l’API REST pour les statistiques LinkedIn, plutôt que de supposer
   que l’ancien outil MCP `linkedin_post_stats` existe toujours sur le service hébergé.

## Exemple de prompt

```text
Which social accounts do I have connected?
Draft a post announcing our new changelog page, attach the screenshot at
https://example.com/changelog.png, and keep it as a draft — do not publish it.
Once I approve, schedule it to LinkedIn and Bluesky for tomorrow at 09:00 UTC.
```

## Organigramme Mermaid

```mermaid
flowchart TD
    A[User prompt in an MCP client] --> B[Client authenticates with the server]
    B --> C[list_connections]
    C --> D{Target networks connected?}
    D -- No --> E[Agent reports which ones are missing]
    D -- Yes --> F[create_post without scheduledTime -> draft]
    F --> G[Human reviews the draft]
    G -- Approved --> H[update_post: status=scheduled]
    G -- Rejected --> I[Stop without scheduling]
    H --> J[Server publishes at the scheduled time]
    J --> K[Use supported statistics tool or documented REST API]
```

## Mise en œuvre technique

Les leçons ci-dessous sont des exigences de conception à évaluer dans une intégration
capable d’effectuer des écritures, et non des affirmations selon lesquelles le comportement non testé du fournisseur aurait été vérifié.

### Découverte ouverte, exécution authentifiée

Une implémentation peut rendre publics les schémas des outils tout en exigeant une autorisation
pour leur exécution, ou protéger les deux. Ne supposez pas que Publora autorise
`tools/list` sans authentification : l’instantané du code source publié vérifie une clé API avant de traiter
les requêtes MCP
([source](https://github.com/publora/mcp-server/blob/baa17aa7e3ad103abb08973022b6cef752cd84a6/src/index.js#L411-L434)).

Pour une implémentation conforme au protocole actuel, utilisez les métadonnées par requête et
`server/discover`, et non une négociation `initialize`. Pour les opérations protégées par OAuth,
respectez les exigences de la spécification actuelle concernant le défi `401`, les métadonnées des ressources protégées
et la découverte du serveur d’autorisation. La découverte ouverte est un choix de déploiement,
et non une autorisation d’appeler un outil.

### Enregistrement : enregistrement dynamique du client et ce qui le remplace

Le fournisseur documente la connexion OAuth par navigateur, mais les métadonnées hébergées, PKCE,
le comportement des jetons d’actualisation et les mécanismes d’enregistrement n’ont pas été vérifiés ici.
Examinez les métadonnées réelles de la ressource protégée et le serveur d’autorisation associé
avant de choisir un flux d’enregistrement.

L’enregistrement dynamique du client (DCR) permet à un client de s’enregistrer auprès d’un serveur
d’autorisation. Dans MCP 2026-07-28, considérez-le comme un mécanisme de compatibilité obsolète.
L’alternative recommandée est un document de métadonnées d’identifiant client (CIMD) : le client
héberge ses métadonnées à une URL HTTPS utilisée comme `client_id`. L’enregistrement préalable est
également pris en charge. Les clients valident l’émetteur de la réponse d’autorisation, utilisent PKCE
et demandent des jetons pour la ressource prévue. Vérifiez le serveur réel avant
de supposer qu’il prend en charge CIMD.

### Les annotations des outils ne sont pas décoratives

Pour votre implémentation, attribuez aux outils des titres utiles et les indications applicables :
`readOnlyHint`, `destructiveHint`, `idempotentHint` et `openWorldHint`.

Les clients peuvent utiliser ces indications lorsqu’ils présentent des choix de confirmation. Ce sont
des indications non fiables, et non un mécanisme d’autorisation ou d’approbation ; le serveur doit faire respecter
ses propres règles. Vérifiez les exigences d’examen actuelles de chaque répertoire de connecteurs
au lieu de supposer qu’une politique universelle s’applique.

### Rendre les identifiants impossibles à inventer

Copiez les identifiants de plateforme depuis `list_connections` au lieu de les deviner.
Dans votre serveur, validez ces identifiants et leur propriété avant de modifier
ou de publier une publication. Le comportement de rejet côté fournisseur n’a pas été vérifié ici.

Rejetez les identifiants inconnus ou non autorisés plutôt que d’agir sur une valeur devinée.

### Échouer avant la publication, avec un message exploitable

Certains réseaux exigent un média. Validez les exigences propres à chaque plateforme avant
la programmation et renvoyez une erreur qui précise l’exigence manquante.

Par exemple, « Instagram exige un média — joignez une image ou une vidéo » est plus
exploitable qu’une erreur générique `400`.

### Rendre les nouvelles tentatives sûres

Ne supposez pas que `create_post` ou `update_post` accepte ou applique une
clé d’idempotence : leur comportement hébergé n’a pas été vérifié. Consultez les schémas actuels
et lisez le contrat de nouvelle tentative du fournisseur. Si un délai d’attente rend incertain le résultat d’une publication,
examinez la publication existante avant de réessayer, au lieu d’en créer
une autre.

Pour un serveur que vous contrôlez, acceptez une clé d’idempotence, associez-la à l’appelant et à la
requête, rejetez toute réutilisation conflictuelle et renvoyez le résultat enregistré pour les nouvelles tentatives
identiques. Testez les requêtes en double et simultanées avec un fournisseur de publication simulé
avant de vous fier à cette garantie.

### Fournir un moyen de vérifier que rien n’est publié

Utilisez un environnement de test documenté par le fournisseur ou un système de publication simulé pour tester les chemins
d’écriture. Une chaîne cible inventée n’est pas une limite de sécurité ; ne supposez pas qu’elle
empêche la publication.

Pour un serveur que vous contrôlez, séparez les identifiants et les destinations de test de ceux de
production, testez l’approbation et le traitement des requêtes en double, et vérifiez que le système de publication
n’a reçu aucune requête visant un compte réel. Ne lancez pas de tests de modification simplement
pour découvrir s’il existe une opération sans effet non documentée.

## Mise en pratique et vérification

À partir du scénario ci-dessus, rédigez une proposition en trois étapes : montrer le brouillon et
la destination à une personne, consigner son approbation, puis programmer le contenu approuvé.
Supposons maintenant que l’appel de programmation expire. N’effectuez pas aveuglément une seconde écriture :
inspectez d’abord la publication existante et le contrat de nouvelle tentative du fournisseur. Une invite
seule ne garantit pas l’approbation ; une couche de politiques ou des identifiants distincts doivent
la garantir.

Si une requête de découverte en lecture seule échoue, consultez la documentation d’authentification et de
protocole du fournisseur. Ne vérifiez pas les autorisations en publiant sur un
compte réel. En l’absence d’un environnement de test documenté, faites cet exercice sur papier.

## Résumé

- L’étape de publication a quitté le navigateur pour rejoindre la conversation où le contenu est rédigé, et l’habitude de commencer par un brouillon permet à une personne de rester dans la boucle. Soyez précis sur ce que cela signifie : un brouillon est une convention, pas une limite. Les mêmes identifiants permettent de programmer ou de publier ; toute personne qui a besoin d’une véritable étape d’approbation doit donc la mettre en place en dehors de l’interface de l’outil — avec des identifiants distincts ou une couche de politiques devant le serveur.
- Les différences entre réseaux — exigences relatives aux médias, fils de discussion, contrôles des réponses — sont gérées une seule fois dans le serveur plutôt que dans chaque agent qui communique avec lui.
- Le fournisseur documente plusieurs intégrations clientes. Il faut vérifier
  indépendamment si une intégration donnée prend en charge la découverte selon le protocole actuel ou CIMD ;
  ni l’une ni l’autre n’a été vérifiée ici.

## Références

- [Serveur MCP Publora (source)](https://github.com/publora/mcp-server)
- [Documentation de l’API et du MCP de Publora](https://docs.publora.com)
- [Entrée du registre MCP : `com.publora/mcp-server`](https://registry.modelcontextprotocol.io/v0/servers?search=com.publora/mcp-server)
- [Spécification MCP — Autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
- [Spécification MCP — Outils et annotations](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)

## Et ensuite

- Étude de cas facultative précédente : [Gestion des API](./apimsample.md)
- Retour à : [Aperçu des études de cas](./README.md)
- Après les études de cas : [Sujets avancés](../05-AdvancedTopics/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->