# Adapter un transport sans modifier MCP

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilisez Python **3.13.17** et le SDK officiel `mcp` **2.3.0**, épinglé dans
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Étape 5 · Avancé · Durée estimée : 60–120 minutes**, hors configuration, téléchargements
et provisionnement cloud. Terminez le [Module 09](../../09-CaseStudy/README.md)
et préparez l'[environnement de test local](../README.md#run-and-validate).
Un transport véhicule les messages MCP entre un client et un serveur.
Un message poison échoue à plusieurs reprises lors de son traitement et nécessite une
politique de gestion délibérée plutôt qu'une boucle de nouvelle tentative sans fin.
Une opération idempotente peut être répétée sans produire d'effet supplémentaire.
Les événements envoyés par le serveur (SSE) permettent à un serveur d'envoyer des événements sur HTTP.
JSON-RPC est le format de message utilisé pour les requêtes et les réponses.
Une requête à plusieurs allers-retours (MRTR) permet à un serveur de demander une entrée avant que le client
ne relance l'opération avec une réponse.

## Objectifs d'apprentissage

- Séparer la sémantique JSON-RPC/MCP du mécanisme de livraison d'un transport.
- Implémenter des files d'attente limitées, la corrélation des réponses et le nettoyage des annulations.
- Préserver les métadonnées par requête et le comportement actuel de découverte.
- Évaluer les conceptions Event Grid/Event Hubs sans inventer d'interfaces SDK.
- Privilégier les transports standard lorsqu'un client interopérable doit se connecter.

## Exécuter l'exemple

Le [transport par file d'attente](../../../../05-AdvancedTopics/samples/queue_transport.py) illustre
la frontière de l'adaptateur. Il utilise des rappels publics de bas niveau `Server`,
les flux mémoire du SDK officiel et `ClientSession`.

Depuis `05-AdvancedTopics` :

```powershell
python samples\queue_transport.py
python -m pytest tests\test_advanced.py -q
```

L'exemple de file d'attente répertorie un outil `echo` et affiche `Bounded queue transport`.
Les tests indiquent leur résumé de réussite/échec. Si `mcp` ne peut pas être importé, activez
l'environnement à partir de la [configuration du module](../README.md#run-and-validate).

Deux files d'attente limitées à un message transportent des objets `SessionMessage` entre le
client et le serveur. Le SDK gère les identifiants de requête, la découverte, les métadonnées de version,
les schémas et les enveloppes de réponse. L'adaptateur démarre le serveur dans un groupe de tâches
et l'annule/le rejoint à la fermeture de la connexion. La validation de la charge utile
limite l'entrée d'écho à 1 000 caractères.

Il s'agit d'un **transport pédagogique en processus**, et non d'un format de transmission pour un courtier,
d'une file d'attente durable ou d'un mécanisme d'autorisation distribué. Il ne prétend pas assurer
la connectivité avec Event Grid, Event Hubs, Kafka ou Pulsar. Un véritable adaptateur réseau
doit sérialiser et valider les trames et authentifier ses pairs de manière indépendante.

## Préserver le contrat actuel

Chaque requête est autonome ; la découverte ne crée pas de session.
Utilisez `server/discover`, la version et les capacités du client par requête, ainsi que
`resultType` pour les résultats. Les listes stables incluent les indications de cache actuelles. Distinguez l'identité
du message de transport de l'identifiant de requête JSON-RPC.

Transmettez les notifications de progression et de diagnostic associées à une requête avec
l'opération d'origine. Renvoyez les résultats MRTR `input_required` et traitez la
nouvelle tentative du client au lieu d'effectuer des appels RPC inverses non sollicités. Validez tout
état de continuation et ne déduisez pas l'autorisation d'une partition de file d'attente.

La livraison au moins une fois d'un courtier durable ne rend pas une opération ayant des effets secondaires
exactement unique. Définissez l'idempotence au niveau de l'application, la suppression des doublons, une rétention
limitée, les délais d'expiration, l'annulation et le traitement des messages poison. Une nouvelle livraison
après un résultat incertain ne doit pas exécuter silencieusement deux fois une opération payante.

## Alternative HTTP standard

L'[exemple HTTP](../../../../05-AdvancedTopics/samples/http_server.py) utilise le transport HTTP Streamable officiel
et les vérifications Host/Origin en boucle locale. Exécutez-le depuis le répertoire du module :

```powershell
python samples\http_server.py
```

Les requêtes POST actuelles transmettent `Mcp-Method` et `Mcp-Name` lorsque nécessaire.
`MCP-Protocol-Version` et les métadonnées du corps doivent correspondre. Les flux GET, les identifiants
d'événements SSE, la nouvelle livraison `Last-Event-ID` et les en-têtes de session du protocole ne font pas partie du
transport actuel. Les notifications de changement de longue durée utilisent un flux POST
`subscriptions/listen` activé explicitement.

Le serveur arithmétique local n'est volontairement pas authentifié et ne contient aucune
donnée protégée. Consultez l'[exemple OAuth](../mcp-oauth2-demo/README.md) avant
de concevoir un déploiement distant protégé.

## Exercice de conception Event Grid et Event Hubs

Conservez un point de terminaison MCP standard à la périphérie et utilisez le courtier derrière un outil,
à moins que le client et le serveur n'implémentent intentionnellement le même transport
personnalisé. Cela préserve l'interopérabilité du client et isole la sémantique de livraison
du courtier du comportement du protocole.

Pour Event Grid, déterminez comment un webhook accuse réception séparément de
l'achèvement de l'outil, comment détecter les événements en double et où une réponse peut être
récupérée. Pour Event Hubs, définissez les clés de partition, les points de contrôle des consommateurs,
l'ordre et la rétention. Dans les deux conceptions, utilisez des identifiants gérés, le moindre
privilège, le chiffrement, une télémétrie sûre et une autorisation par opération.

Testez la livraison dans le désordre, les livraisons en double, les messages trop volumineux,
l'annulation, les requêtes expirées et les réponses perdues. Mesurez la latence et la profondeur de la file
d'attente sous une charge limitée. Les tests de l'exemple de file d'attente ne valident pas la livraison réelle
d'un courtier Azure, le déploiement ni les performances ; cela nécessite des ressources provisionnées
et des tests distincts.

## Vérification et récapitulatif

L'exemple de file d'attente en processus assure-t-il une livraison durable ? Non. Ses files d'attente
limitées illustrent l'échange de messages et le nettoyage dans un seul processus. Un adaptateur distribué
nécessite une authentification, une livraison et un comportement de rejeu vérifiés indépendamment,
tout en préservant le contrat de requête et de réponse MCP.

## Références

- [Exigences relatives au transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)
- [HTTP Streamable](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [SDK Python v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Étape suivante

**Précédent :** [ingénierie du contexte](../mcp-contextengineering/README.md) ·
**Suivant :** [fonctionnalités du protocole](../mcp-protocol-features/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->