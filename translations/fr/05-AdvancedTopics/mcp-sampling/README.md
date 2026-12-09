# Appeler directement un modèle

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilisez Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**, et
`azure-identity` **1.27.0**, épinglé dans [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Étape 5 · Avancé · Durée estimée : 60 à 120 minutes**, hors configuration, téléchargements
et provisionnement du cloud. Terminez le [module 09](../../09-CaseStudy/README.md)
et préparez l’ [environnement de test local](../README.md#run-and-validate).
Un fournisseur de modèles fournit le service qui génère les réponses du modèle.
L’API Responses est l’interface du fournisseur utilisée ici pour demander une génération.

## Objectifs pédagogiques

- Choisir les paramètres de génération adaptés à l’extraction, à l’explication et au remue-méninges.
- Limiter la taille des entrées et des sorties, la latence et le coût.
- Intégrer directement un fournisseur au lieu d’utiliser le Sampling MCP obsolète.
- Distinguer les objectifs de reproductibilité des garanties qu’un service de modèle n’offre pas.
- Garder l’approbation humaine et les identifiants du fournisseur hors des entrées non fiables du modèle.

## Architecture

Le [serveur de génération](../../../../05-AdvancedTopics/samples/generation_server.py) expose un `generate`
outil par l’intermédiaire du SDK MCP officiel. Il appelle un déploiement de modèle Microsoft Foundry configuré
via l’API Responses compatible avec OpenAI. MCP transporte la requête et le résultat de l’outil ; il ne choisit pas le modèle et ne l’exécute pas.
ni ne l’exécute.

| Tâche | Température | Nombre maximal de jetons de sortie |
| --- | --- | --- |
| `extract` | 0.0 | 256 |
| `explain` | 0.3 | 512 |
| `brainstorm` | 0.8 | 768 |

Il s’agit de préréglages de l’application, et non de champs MCP ni de paramètres pris en charge par tous les modèles.
Choisissez un déploiement qui prend en charge les `temperature` paramètres et l’API Responses
API. Les paramètres non pris en charge doivent entraîner une erreur visible ; ne réessayez pas silencieusement avec un autre modèle et ne supprimez pas les contrôles.
Pour les modèles de raisonnement qui ont des contrôles différents,
implémentez une politique de fournisseur distincte et testée.

Une température de zéro réduit la variation, mais ne **garantit pas un résultat
déterministe**. Les changements de version du fournisseur, l’infrastructure et les opérations non déterministes
peuvent modifier les réponses. Épinglez la version du déploiement si cette option existe,
consignez les entrées d’évaluation et les identifiants du fournisseur, puis comparez les indicateurs
de qualité au lieu de promettre une reproduction octet pour octet.

## Exécuter avec votre déploiement

L’appel du modèle configuré peut entraîner des frais ; utilisez un déploiement autorisé
et respectez le budget.

Depuis `05-AdvancedTopics`, installez les dépendances épinglées, connectez-vous avec
`az login`, puis définissez le point de terminaison et **le nom réel de votre déploiement**:

```powershell
$env:FOUNDRY_INFERENCE_ENDPOINT = "https://YOUR-RESOURCE.openai.azure.com/openai/v1/"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python samples\generation_server.py
```

Le point de terminaison doit utiliser HTTPS et se terminer par `/openai/v1/`. `DefaultAzureCredential`
obtient un jeton pour le service Foundry ; aucune clé API ni aucun jeton d’accès utilisateur n’est
placé dans un argument d’outil. N’accordez que le rôle nécessaire à l’invocation du modèle.
Exécutez ce processus stdio depuis un hôte MCP, ou configurez l’hôte pour le lancer.
N’envoyez pas de requêtes libres contenant des identifiants ou des données personnelles.

Le serveur valide la longueur de l’entrée et l’énumération des tâches, transmet un
déploiement explicite et un préréglage limité, puis rejette les réponses incomplètes ou vides du fournisseur.
Les échecs du fournisseur deviennent des échecs d’outil MCP plutôt qu’une réponse fabriquée.
Examinez la politique de gestion des erreurs et des nouvelles tentatives avant d’ajouter des tentatives automatiques à
une opération payante.

## Tester sans accès au cloud

```powershell
python -m pytest tests\test_providers.py -q
```

Les tests injectent un fournisseur simulé et vérifient les paramètres réellement envoyés au SDK,
la gestion des réponses incomplètes et la propagation des erreurs. Ils ne testent pas la génération Foundry en direct,
qui nécessite un déploiement configuré et des identifiants.
Les tests simulés ne permettent pas d’établir la disponibilité régionale, la prise en charge du modèle ni
l’autorisation en conditions réelles.

## Contrôle humain

Les paramètres de génération ne valent pas consentement, et un appel de modèle n’est pas gratuit. Distinguez trois
aspects :

| Aspect | Où c’est abordé |
| --- | --- |
| **Coût**: limiter les jetons, la latence, la concurrence et les dépenses auprès du fournisseur | [Mise à l’échelle : limites de coût du fournisseur](../mcp-scaling/README.md) et les préréglages ci-dessus |
| **Consentement**: approuver l’envoi de messages, la dépense d’argent ou la modification de données par un outil | [Pratiques de sécurité : évaluer une requête d’outil](../../02-Security/README.md#practice-assess-a-tool-request) |
| **Informations manquantes**: le serveur a besoin d’une valeur non sensible fournie par l’utilisateur | [requêtes à plusieurs allers-retours 3.18](../../03-GettingStarted/18-multi-round-trip/README.md) |

N’utilisez 3.18 que pour recueillir les informations manquantes. Le serveur renvoie
`resultType: "input_required"` avec une requête d’élicitation, et le client
réessaie l’appel initial avec la réponse de l’utilisateur. Cette réponse est une entrée, pas une
approbation pour dépenser de l’argent, et ce n’est pas du Sampling MCP : cette leçon appelle directement le fournisseur
de modèles.
Utilisez stderr ou OpenTelemetry pour les journaux opérationnels ; si vous maintenez la journalisation du protocole,
respectez le paramètre
`io.modelcontextprotocol/logLevel` de chaque requête de l’appelant et n’émettez aucun journal de protocole sans celui-ci.

## Exercice

Ajoutez un préréglage testé pour le résumé, avec un budget de sortie plus faible. Évaluez-le
sur les mêmes entrées que `explain`, mesurez la latence et la qualité des réponses, puis
consignez la version du déploiement. Expliquez pourquoi une température plus basse ne garantit ni
l’exactitude ni le déterminisme.

## Note sur l’ancien fonctionnement

Le Sampling MCP est obsolète dans `2026-07-28`; les nouvelles implémentations doivent appeler directement les API du fournisseur.
Lors de la maintenance de la compatibilité, les requêtes de sampling
utilisent MRTR plutôt que des appels `sampling/createMessage` non sollicités. N’ajoutez pas de capacité de
sampling à l’exemple.

## Vérification et récapitulatif

Le réglage de la température à zéro garantit-il toujours la même réponse ? Non.
Le déploiement et le fournisseur peuvent encore produire des variations. MCP transporte la
requête d’outil ; le fournisseur configuré effectue la génération et doit appliquer
ses propres contrôles d’accès et de coût.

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