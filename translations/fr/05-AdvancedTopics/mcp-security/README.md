# Sécuriser une application MCP avancée

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Les exemples Python utilisent **3.13.17** et `mcp` **2.3.0**. L'exemple Java protégé
utilise Java **25.0.5.1+2**, Spring AI **2.1.0**, et MCP Java SDK **2.2.0**.
Voir les [verrous Python](../../../../05-AdvancedTopics/requirements.txt) et
[exemple OAuth](../mcp-oauth2-demo/README.md) pour la configuration complète.

**Étape 5 · Avancé · Estimé 60–120 minutes**, hors installation, téléchargements,
et approvisionnement cloud. Terminez d'abord [Module 02 sécurité](../../02-Security/README.md),
[authentification simple](../../03-GettingStarted/11-simple-auth/README.md),
et les leçons [OAuth](../mcp-oauth2-demo/README.md) et
[Entra ID](../mcp-security-entra/README.md) à l’étape 3.

Une décision d'autorisation demande si un appelant authentifié peut exécuter
une opération. Le consentement enregistre la permission d'une personne ; il ne remplace pas
la vérification d'autorisation du serveur. La falsification de requête côté serveur (SSRF) survient
lorsqu'un attaquant fait en sorte qu'un serveur récupère une destination réseau non prévue.
La falsification de requête inter-site (CSRF) trompe un navigateur pour envoyer une
requête indésirable en utilisant les identifiants existants d’un utilisateur.
Une requête à plusieurs aller-retours (MRTR) permet à un serveur de demander une entrée avant que le client
ne réessaie l’opération avec une réponse.

## Objectifs d'apprentissage

- Séparer authentification, autorisation, consentement et sécurité des modèles.
- Appliquer les découvertes OAuth actuelles et les exigences de jeton limité aux ressources.
- Prévenir le comportement confus-du-délégué, le passage de jetons, SSRF, et gérer les mauvais usages.
- Limiter l’exécution des outils et considérer les instructions récupérées comme des données non fiables.
- Planifier la surveillance opérationnelle et les contrôles de la chaîne d’approvisionnement sans surestimer la couverture.

## Identifier les frontières de confiance

Un hôte MCP contient des composants clients qui communiquent avec les serveurs. Un modèle peut
suggérer un appel d’outil, mais l’hôte et le serveur restent responsables de la politique.
Les descriptions d’outils, invites, et annotations de sortie ne sont pas une autorisation.
Authentifiez l’appelant, vérifiez les permissions de l’opération, validez ses
arguments, obtenez le consentement requis, puis seulement exécutez-là.

Pour stdio, l’hôte lance un processus local et fournit les identifiants via
son environnement ou un mécanisme secret. Les flux OAuth HTTP ne sont pas le mécanisme
d’authentification stdio. Un processus local nécessite toujours l’isolation du système de fichiers,
les moindres privilèges, et une configuration de lancement revue.

## Liste de contrôle d’autorisation HTTP

Utilisez
[la spécification normative d’autorisation](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization)
en parallèle avec
[les meilleures pratiques de sécurité](https://modelcontextprotocol.io/docs/2026-07-28/tutorials/security/security_best_practices).

| Frontière | Comportement d'implémentation requis |
| --- | --- |
| Découverte de ressources | Métadonnées RFC 9728 et un challenge 401 public |
| Découverte d’émetteur | Valider les métadonnées d’émetteur RFC 8414/OpenID Connect |
| Flux navigateur | PKCE S256, état, et URI de redirection enregistrés exacts |
| Ciblage du jeton | RFC 8707 `resource` pour la ressource MCP canonique |
| Réponse d’autorisation | Lier l’émetteur attendu ; valider la présence de `iss` |
| Support `iss` annoncé | Refuser l’absence de `iss` lorsque le support est annoncé |
| Validation du jeton | Signature, émetteur, audience, expiration, étendues ou rôles |
| Stockage des identifiants | Isoler les identifiants par émetteur du serveur d’autorisation |
| Enregistrement du client | CIMD ou pré-enregistrement ; DCR est déprécié |

Utilisez le flux de code d’autorisation avec PKCE S256 pour les clients interactifs. Envoyez
RFC 8707 `resource` dans les demandes d’autorisation et de jeton. Enregistrez
l’émetteur attendu avec la transaction PKCE et comparez toute réponse
`iss` présente en comparant strictement la chaîne avant d’échanger le code. Si les métadonnées définissent
`authorization_response_iss_parameter_supported: true`, refusez aussi une absence de
`iss`. Validez le jeton et les permissions spécifiques à l’opération à chaque
requête de ressources, pas seulement pendant la découverte.

Privilégiez les Documents de métadonnées d’identification client (CIMD) lorsque supportés, ou
le pré-enregistrement. Ne réutilisez pas les identifiants client après un changement d’émetteur.

CIMD ne rend pas sans danger des métadonnées HTTPS arbitraires. Limitez la taille et le temps de récupération,
validez les redirections, résolvez et revérifiez les adresses de destination, et bloquez
les cibles privées, loopback, link-local, et métadonnées cloud sauf autorisation explicite
par une politique distincte de développement local. Appliquez les mêmes contrôles SSRF
aux métadonnées de ressources, aux métadonnées d’émetteur, et aux récupérations de URL pilotées par outils.

Les clients publics ne peuvent pas conserver un secret client. Les clients confidentiels doivent protéger
leurs identifiants, de préférence par une identité gérée ou un magasin d’identifiants sécurisé.
N'utilisez pas la capacité d’un modèle à répéter un secret comme authentification.

## Pas de passage direct de jeton

Le serveur MCP doit refuser les jetons non émis pour sa propre audience ressource.
N’acceptez pas un jeton destiné à Microsoft Graph ou Foundry et le transmettre
sans modification. Obtenez un identifiant distinct en aval par un échange explicitement
autorisé, un flux délégué ou une identité de charge de travail. Faites respecter à la fois
l’autorisation de l’opération MCP et celle de l’API aval.

Lorsqu’il agit en tant que proxy OAuth, obtenez **le consentement par client avant** d’initier
le flux en amont. Liez le consentement à l’utilisateur, l’ID client, les étendues et l’URI
de redirection exacte. Le cookie de consentement existant d’un fournisseur en amont n’autorise pas
un client MCP nouvellement enregistré. Utilisez la protection CSRF, l’état à usage unique, des cookies sécurisés,
et des contrôles anti-encadrement pour le consentement navigateur.

## Sans état ne signifie pas sans permission

Il n’y a pas de session de protocole ou de poignée de main d’initialisation dans le cœur actuel.
Chaque requête porte une version et des capacités dans `_meta` ; le routage HTTP utilise
`Mcp-Method` et `Mcp-Name` si nécessaire. Ces champs sont des métadonnées non fiables,
pas une identité. N’autorisez jamais par nom de client, ID de connexion, ou session
mémorisée.

L'[exemple de contexte](../../../../05-AdvancedTopics/samples/advanced_server.py) illustre les poignées explicitement
émises par le serveur avec expiration, révocation et contrôles de propriétaire. Sa liaison à l'utilisateur OS
est uniquement pour la stdio locale. Un serveur distant doit lier les poignées au
principal validé et réautoriser chaque utilisation contre un magasin partagé. La résistance au devinage
seule ne constitue pas une autorisation.

MRTR `requestState` est contrôlé par un attaquant lorsqu'il est retourné par le client.
Protégez l'état affectant la logique métier avec l'intégrité, le principal, l'opération,
le paramètre et la liaison d'expiration. Ajoutez une application serveur de l'usage unique pour
les actions ponctuelles. Ne considérez pas l'élaboration d'un formulaire comme un substitut à
l'authentification ou à l'approbation d'un effet secondaire.

## Contrôles de transport locaux

Le [serveur HTTP de test](../../../../05-AdvancedTopics/samples/http_server.py) se lie à `127.0.0.1`
et permet des listes blanches explicites pour Host et Origin. Il expose uniquement des opérations arithmétiques
et n'est **pas** un point d'accès sécurisé pour la production. Les contrôles de loopback et d'Origin
atténuent la réaffectation DNS ; ils ne remplacent pas l'authentification.

Utilisez le [salut OAuth](../mcp-oauth2-demo/README.md) pour le flux machine à machine local protégé.
Ses tests couvrent l'émission réelle de jetons, le rejet de ressources erronées,
les contrôles d'émetteur et de public cible, ainsi que les appels aux outils SDK officiels.
Ce n'est pas un serveur d'autorisation de production ni une implémentation de connexion navigateur.

## Sécurité du modèle et des outils

Traitez les extraits de recherche, documents, sorties d'outils et arguments d'agents comme
des données non fiables. Gardez les instructions séparées, préservez la provenance, listez en blanc
les outils et destinations, et exigez une approbation explicite pour les actions sensibles.
Limitez la taille d'entrée, la taille de sortie, la concurrence, le temps d'exécution et les coûts du fournisseur.
Utilisez l'isolation par processus/conteneur pour les charges de travail exécutables ; ne fournissez pas un
shell ou un outil d'écriture de fichiers non restreint comme exemple pour débutants.

Microsoft Prompt Shields et Azure AI Content Safety peuvent ajouter des signaux de détection ;
ils ne sont pas une preuve contre l'injection d'invite ni une frontière d'autorisation.
Testez les faux positifs, faux négatifs, pannes et exigences de rétention des données avant de les activer.
Aucune intégration en direct de Content Safety n'est revendiquée ici.


## Surveillance et chaîne d'approvisionnement

Écrivez les journaux stdio sur stderr et utilisez OpenTelemetry ou votre pipeline de télémétrie approuvé
pour les déploiements. Redigez les jetons, clés API en chaîne de requête, contenus personnels
et exceptions brutes de fournisseur. Enregistrez les noms d'opération, codes d'état sûrs,
durées, identifiants de corrélation et décisions de politique. Restreignez l'accès à la télémétrie
et définissez la conservation de manière délibérée.

Épinglez les dépendances, examinez les versions en amont, lancez le scan des dépendances natives,
et conservez les fichiers de verrouillage testés lorsque l'écosystème les utilise. Un test unitaire réussi
n'établit pas la couverture d'un scan de dépendance. Examinez les résultats de sécurité signalés via le processus
de sécurité privé du dépôt.

## Exercice et preuve

Depuis `05-AdvancedTopics`, lancez :

```powershell
python -m pytest tests -q
```

Inspectez les tests ciblés pour poignées de propriétaire erroné/expirées, Host et
Origin invalides, erreurs de version de protocole, défaillances du fournisseur et approbation explicite Foundry.
Lancez les tests séparés des exemples Java depuis son répertoire comme documenté.
Il s'agit de vérifications comportementales, pas d'un test d'intrusion ni d'une habilitation de sécurité.
Ces contrôles n'impliquent pas Entra en direct, OAuth externe, déploiement Azure ou
appels aux services de sécurité ; ceux-ci nécessitent des ressources et des identifiants configurés.

## Vérification et récapitulatif

Un jeton OAuth destiné à une autre API suffit-il pour appeler cette ressource MCP ? Non.
Validez le public cible du jeton et l'autorisation pour chaque opération.
Les métadonnées de découverte et une poignée fournie par le client ne prouvent pas l'identité.

## Quelle est la suite

**Précédent :** [scaling](../mcp-scaling/README.md) ·
**Suivant :** [recherche web](../web-search-mcp/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->