# Appeler directement un modèle

Cette leçon cible [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilisez Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.65.0**, et
`azure-identity` **1.27.1**, épinglé dans [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Étape 5 · Avancé · Durée estimée : 60 à 120 minutes**, hors configuration, téléchargements,
et provisionnement cloud. Terminez [le module 09](../../09-CaseStudy/README.md)
et préparez [l’environnement de test local](../README.md#run-and-validate).
Un fournisseur de modèles fournit le service qui génère les réponses du modèle.
L’API Responses est l’interface du fournisseur utilisée ici pour demander une génération.

## Objectifs pédagogiques

- Choisir les paramètres de génération pour l’extraction, l’explication et le brainstorming.
- Limiter la taille des entrées et des sorties, la latence et le coût.
- Intégrer directement un fournisseur au lieu d’utiliser MCP Sampling, désormais obsolète.
- Distinguer les objectifs de reproductibilité des garanties qu’un service de modèle ne peut pas offrir.
- Ne pas inclure l’approbation humaine ni les identifiants du fournisseur dans les entrées non fiables du modèle.

## Architecture

Le [serveur de génération](../../../../05-AdvancedTopics/samples/generation_server.py) expose un `generate`
outil via le SDK MCP officiel. Il appelle un déploiement Microsoft Foundry
configuré via l’API Responses compatible avec OpenAI. MCP transporte
la requête et le résultat de l’outil ; il ne choisit pas le modèle et ne l’exécute pas.

| Tâche | Effort de raisonnement | Nombre maximal de jetons de sortie |
| --- | --- | --- |
| `extract` | `none` | 256 |
| `explain` | `low` | 512 |
| `brainstorm` | `medium` | 768 |

Il s’agit de préréglages de l’application, et non de champs MCP ou de paramètres
universellement pris en charge. Cet exemple utilise l’effort de raisonnement de GPT-5 via l’API Responses ;
choisissez un déploiement qui prend en charge les deux. Un effort plus élevé peut augmenter la latence et
l’utilisation de jetons de raisonnement. La `max_output_tokens` limite inclut le raisonnement et
la sortie visible ; la réponse peut donc être incomplète si le budget est trop faible.
Les paramètres non pris en charge doivent échouer de façon visible ; ne réessayez pas silencieusement avec un autre
modèle et ne supprimez pas les contrôles.

L’effort de raisonnement détermine la quantité de raisonnement effectuée par le modèle ; ce n’est pas un
contrôle du caractère aléatoire et cela **ne garantit pas une sortie déterministe**. La version du fournisseur,
les changements d’infrastructure et les opérations non déterministes peuvent modifier les réponses.
Épinglez la version du déploiement lorsque cela est pris en charge, consignez les entrées d’évaluation et les identifiants du fournisseur,
et comparez les métriques de qualité au lieu de promettre une reproduction
à l’identique, octet par octet.

## Exécuter avec votre déploiement

L’appel du modèle configuré peut entraîner des frais ; utilisez un déploiement autorisé
et un budget.

Depuis `05-AdvancedTopics`, installez les dépendances épinglées, connectez-vous avec
`az login`et définissez le point de terminaison ainsi que **le nom réel de votre déploiement**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Le point de terminaison doit utiliser HTTPS et se terminer par `/openai/v1/`. `DefaultAzureCredential`
récupère un jeton pour le service Foundry ; aucune clé API ni aucun jeton d’accès utilisateur n’est
placé dans un argument d’outil. Accordez uniquement le rôle requis pour invoquer le modèle.
Exécutez ce processus stdio depuis un hôte MCP, ou configurez l’hôte pour le lancer.
N’envoyez pas de requêtes libres contenant des identifiants ou des données personnelles.

Le serveur valide la longueur de l’entrée et l’énumération de tâches, transmet un
déploiement explicite et un préréglage limité, et rejette les réponses incomplètes ou vides du fournisseur.
Les échecs du fournisseur deviennent des échecs d’outil MCP plutôt qu’une réponse
fabriquée. Examinez la politique d’erreur et de nouvelle tentative avant d’ajouter des tentatives automatiques à
une opération payante.

## Tester sans accès au cloud

```powershell
python -m pytest tests\test_providers.py -q
```

Les tests injectent un fournisseur simulé et vérifient les paramètres réels de la requête du SDK,
la gestion des réponses incomplètes et la propagation des erreurs. Ils ne testent pas la génération Foundry
en direct, qui nécessite un déploiement configuré et des identifiants.
Les tests simulés ne permettent pas d’établir la disponibilité régionale, la prise en charge du modèle ni
l’autorisation en conditions réelles.

## Contrôle humain

Les paramètres de génération ne valent pas consentement, et un appel de modèle n’est pas gratuit. Distinguez trois
enjeux :

| Enjeu | Où c’est abordé |
| --- | --- |
| **Coût**: limiter les jetons, la latence, la concurrence et les dépenses auprès du fournisseur | [Mise à l’échelle : limites de coûts du fournisseur](../mcp-scaling/README.md) et les préréglages ci-dessus |
| **Consentement**: obtenir une approbation avant qu’un outil envoie des messages, dépense de l’argent ou modifie des données | [Pratiques de sécurité : évaluer une requête d’outil](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Entrée manquante**: le serveur a besoin d’une valeur non sensible de la part de l’utilisateur | [requêtes à plusieurs allers-retours de la section 3.18](../../03-GettingStarted/18-multi-round-trip/README.md) |

N’utilisez la section 3.18 que pour recueillir les informations manquantes. Le serveur renvoie
`resultType: "input_required"` avec une requête d’élicitation, et le client
relance l’appel initial avec la réponse de l’utilisateur. Cette réponse est une entrée, pas une
approbation pour dépenser de l’argent, et ce n’est pas MCP Sampling : cette leçon appelle directement le fournisseur
de modèles.
Utilisez stderr ou OpenTelemetry pour les journaux opérationnels ; si vous gérez la journalisation du protocole,
respectez le paramètre
`io.modelcontextprotocol/logLevel` par requête de l’appelant et n’émettez aucun journal de protocole sans celui-ci.

## Exercice

Ajoutez un préréglage de résumé testé, avec un budget de sortie inférieur. Évaluez-le
sur les mêmes entrées que `explain`, mesurez la latence et la qualité des réponses, et
consignez la version du déploiement. Expliquez pourquoi modifier l’effort de raisonnement ne constitue pas une garantie de
correction ni de déterminisme.

## Note sur l’ancien fonctionnement

MCP Sampling est obsolète dans `2026-07-28`; les nouvelles implémentations doivent appeler
directement les API des fournisseurs. Pour assurer la compatibilité, les requêtes de sampling
utilisent MRTR plutôt que des appels `sampling/createMessage` non sollicités. N’ajoutez pas de capacité de
sampling à l’exemple.

## Vérification et récapitulatif

Le fait de définir l’effort de raisonnement sur `none` garantit-il la même réponse à chaque fois ?
Non. Le déploiement et le fournisseur peuvent toujours produire des variations. MCP transporte la
requête de l’outil ; le fournisseur configuré effectue la génération et doit appliquer
ses propres contrôles d’accès et de coûts.

## Références

- [Fonctionnalités obsolètes](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Point de terminaison Foundry compatible avec OpenAI](https://learn.microsoft.com/azure/ai-foundry/openai/how-to/switching-endpoints)

## Et ensuite

**Précédent:** [routage](../mcp-routing/README.md) ·
**Suivant:** [mise à l’échelle](../mcp-scaling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->