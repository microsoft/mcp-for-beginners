# Contexte explicite et handles générés par le serveur

Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
L’exemple utilise Python **3.13.17** et le SDK officiel `mcp` **2.3.0**.

**Étape 5 · Avancé · Durée estimée : 60–120 minutes**, hors configuration, téléchargements
et provisionnement cloud. Terminez le [Module 09](../../09-CaseStudy/README.md)
et préparez l’[environnement de test local](../README.md#run-and-validate).
Un handle est un identifiant opaque utilisé pour référencer un état conservé par le serveur. OS signifie
système d’exploitation.

## Objectifs d’apprentissage

- Transmettez le contexte explicitement via les arguments de l’outil et les URI des ressources.
- Distinguez la sélection du contexte de l’autorisation d’accéder aux données.
- Créez, utilisez, faites expirer et révoquez un handle de contexte opaque.
- Concevez un état inter-appels sans sessions de protocole.

## Pourquoi cela remplace Roots

Une application a souvent besoin que plusieurs appels fassent référence au même document. Cela
ne nécessite pas qu’un client annonce des racines du système de fichiers ni qu’un serveur se souvienne
d’une connexion initialisée. Choisissez l’un des trois modèles actuels :

| Exigence | Modèle |
| --- | --- |
| Contexte restreint | Transmettre un nom de document autorisé en argument |
| Contenu adressable | Lire `lesson://documents/weather` |
| État entre les appels | Transmettre un identifiant opaque généré par le serveur en argument |

Ni un URI ni un descripteur ne constitue une décision d’autorisation. Un chemin de système de fichiers fourni
n’accorde pas la permission de lire ce chemin.

## Exécuter l’exemple

Depuis `05-AdvancedTopics`, installez les [exigences épinglées](../../../../05-AdvancedTopics/requirements.txt)
dans un environnement virtuel, puis exécutez :

```powershell
python samples\advanced_client.py
```

Le [serveur](../../../../05-AdvancedTopics/samples/advanced_server.py) utilise une petite liste d’autorisation publique de documents
au lieu d’accepter des chemins arbitraires du système de fichiers. Le
[client](../../../../05-AdvancedTopics/samples/advanced_client.py) ouvre `weather`, transmet le handle retourné
à `read_context` et le ferme dans un bloc `finally`. Il utilise
`Client(..., mode="2026-07-28")` ; il n’y a pas de poignée de main d’initialisation.

Le `ContextStore` associe chaque identifiant au principal du système d’exploitation local, l’expire
après 60 secondes et revérifie la liste d’autorisation des documents à chaque lecture. La révocation
supprime l’identifiant. Les identifiants inconnus, expirés, appartenant à un autre propriétaire ou révoqués produisent
la même erreur afin que les appelants ne puissent pas distinguer l’identifiant d’un autre utilisateur.

Ceci est un **exemple de contexte exclusivement stdio**. L’association à l’utilisateur du système d’exploitation convient
à un sous-processus lancé localement, et non à un serveur HTTP distant partagé. Une version déployée
doit obtenir le principal depuis un middleware d’authentification validé,
et non depuis un argument d’outil, des métadonnées client ou un en-tête de requête arbitraire.
Stockez les références dans un backend partagé autorisé si plusieurs réplicas en ont besoin.
Conservez les vérifications d’expiration et d’autorisation pour chaque opération, même si la référence est
cryptographiquement imprévisible.

## Prouver que le handle de l’appelant A est refusé à l’appelant B

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` dans
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) exécute deux clients en processus
contre un seul `ContextStore` partagé, avec les principaux `alice` et `bob`,
et négocie `2026-07-28`. Alice ouvre un contexte et obtient un handle. Bob
rejoue exactement ce handle et reçoit la même erreur `Context unavailable` que
pour un handle falsifié, de sorte que l’erreur ne révèle pas que le handle existe. Le
`close_context` de Bob échoue également, et Alice peut toujours lire ensuite. Supprimez le
contrôle `entry.principal != principal` dans `ContextStore.read` et ce test
échoue. Un handle désigne un état ; il n’autorise jamais l’appelant.

## MRTR n'est pas une session

Lorsqu’un outil a besoin d’informations supplémentaires non sensibles, renvoyez un `InputRequiredResult`
et laissez le client réessayer l’opération d’origine avec `inputResponses`.
La [leçon sur le protocole](../mcp-protocol-features/README.md) met ce flux à l’épreuve.
Si vous utilisez `requestState`, liez l’état protégé contre les altérations au principal,
à l’opération, aux paramètres et à une expiration proche ; imposez une utilisation unique côté serveur lorsque
l’opération l’exige. Cet exemple n’a pas besoin de `requestState`, car son
choix d’audience n’a d’incidence que sur un bref en lecture seule.

## Exercice

Exécutez les tests de contexte, puis ajoutez un troisième document à la liste d’autorisation du serveur.
Vérifiez qu’un nom inconnu, une chaîne de traversée de répertoires, un propriétaire incorrect, un handle expiré,
et un handle fermé échouent. Expliquez à quel endroit l’authentification fournirait l’identité dans
un déploiement distant.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Historique : comment Roots fonctionnait auparavant

> [!NOTE]
> Avant `2026-07-28`, un serveur pouvait envoyer une requête `roots/list` non sollicitée
> pour découvrir les répertoires exposés par le client. Roots est déprécié dans
> `2026-07-28` et pourra être supprimé à partir du 2027-07-28 ; cette date ne constitue pas une promesse de suppression.
> Un serveur qui a encore besoin de roots pour assurer la compatibilité
> les demande dans un résultat MRTR `input_required`, et non par une
> requête initiée par le serveur. Roots n'a jamais constitué une limite de contrôle d'accès : le
> client ne les fait pas respecter, le serveur doit donc toujours autoriser chaque chemin.
> Privilégiez plutôt les arguments explicites, les URI de ressources et les handles créés par le serveur,
> comme dans cette leçon.

## Vérification et récapitulatif

La possession d’un descripteur prouve-t-elle que l’appelant peut lire un document ? Non. Le
serveur doit vérifier l’identité de l’appelant et l’expiration à chaque lecture. Cet
exemple local lie les descripteurs à l’utilisateur du système d’exploitation ; un service partagé nécessite un
principal authentifié et un stockage partagé approprié.

## Références

- [Fonctionnalités obsolètes et remplacements](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Cycle de vie sans état](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Requêtes à plusieurs allers-retours](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Quelle est la suite

**Précédent :** [contenu multimodal](../mcp-multi-modality/README.md) ·
**Suivant :** [routage](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->