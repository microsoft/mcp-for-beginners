# Intégrer MCP aux services d’IA d’entreprise

Cette leçon cible [la spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilisez Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, et
`azure-ai-ml` **1.35.2**, épinglés dans [requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Étape 5 · Avancé · Durée estimée : 60–120 minutes**, sans compter la configuration, les téléchargements
et le provisionnement du cloud. Terminez le [Module 09](../../09-CaseStudy/README.md)
avant de revenir à cette leçon. Pour l’environnement de test local, suivez la
[configuration du module](../README.md#run-and-validate).
Le contrôle d’accès en fonction des rôles (RBAC) accorde des permissions par l’intermédiaire de rôles attribués.
Microsoft Foundry fournit des services pour créer des applications d’IA. Azure
Machine Learning (Azure ML) fournit des services pour gérer les tâches et les modèles de ML.

## Objectifs pédagogiques

- Appeler un modèle Azure OpenAI/Foundry configuré depuis un outil MCP.
- Connecter un agent Microsoft Foundry à des outils par l’intermédiaire du client MCP officiel.
- Soumettre un pipeline Azure ML configuré par un opérateur et exposer les métadonnées du modèle.
- Garder les identifiants cloud et la sélection des ressources hors des entrées contrôlées par le modèle.

## Choisir un exemple

Ces fichiers source utilisent des SDK actuels. Leurs tests utilisent des fournisseurs simulés et
des clients MCP officiels :

| Intégration | Source | Limite |
| --- | --- | --- |
| Génération directe avec un modèle | [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | L’outil MCP appelle un déploiement de l’API Responses configuré |
| Orchestration d’un agent Foundry | [foundry_bridge.py](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | L’hôte associe les appels de fonctions approuvés à MCP moderne |
| Azure Machine Learning | [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Le serveur local expose une tâche examinée et la version exacte du modèle inscrit |

MCP transporte les requêtes, les schémas et les résultats. L’inférence du modèle, l’état de la conversation de l’agent
et le calcul ML restent des services hors protocole.
Ni la découverte ni une annotation d’outil n’accordent la permission de les utiliser.

## Configuration du modèle direct et de l’agent

Suivez [la génération avec un fournisseur direct](../mcp-sampling/README.md) pour le
point de terminaison compatible OpenAI et [l’intégration Foundry](../mcp-foundry-agent-integration/README.md)
pour le point de terminaison du projet. Utilisez le nom réel du déploiement de votre ressource,
et non un nom de modèle copié d’un tutoriel. Les types de points de terminaison ne sont pas interchangeables.

`DefaultAzureCredential` utilise votre identité de développement autorisée ou l’identité
gérée d’un déploiement. Accordez uniquement les rôles requis par chaque service.
Le jeton porteur du service de modèle n’est pas un jeton d’accès MCP ; ne le transmettez pas
à une autre ressource.

## Configuration d’Azure ML

L’exemple ML n’accepte aucun abonnement, modèle, chemin de système de fichiers
ou tâche exécutable arbitraire dans ses arguments d’outil. L’opérateur définit :

| Variable | Valeur |
| --- | --- |
| `AZURE_SUBSCRIPTION_ID` | Abonnement contenant l’espace de travail |
| `AZURE_RESOURCE_GROUP` | Groupe de ressources de l’espace de travail |
| `AZURE_ML_WORKSPACE` | Espace de travail existant |
| `AZURE_ML_JOB_FILE` | Chemin absolu vers le YAML de tâche/pipeline examiné |
| `AZURE_ML_MODEL_NAME` | Nom d’un modèle inscrit existant |
| `AZURE_ML_MODEL_VERSION` | Version exacte du modèle inscrit |

Depuis `05-AdvancedTopics`, avec les exigences épinglées installées et une identité
autorisée :

```powershell
python samples\ml_server.py
```

Configurez votre hôte MCP pour lancer cette commande stdio. `model_metadata` lit
l’identité et la version du modèle configuré. `submit_pipeline` appelle
`MLClient.jobs.create_or_update` avec la tâche chargée par `load_job` ; l’outil
renvoie le nom, l’ID et l’état de la soumission au lieu d’en prétendre l’achèvement.
Le YAML examiné doit faire référence à des ressources de calcul, des environnements et des entrées autorisés.

**La soumission d’un pipeline est un effet de bord qui peut entraîner des frais.** Exigez l’approbation de l’hôte
et RBAC Azure avant l’exécution. Les annotations destructives/non idempotentes
sont des indications, pas un mécanisme d’application. N’exposez pas ce processus local
comme service distant sans authentification et ne réessayez pas automatiquement une soumission
dont le résultat est incertain. Le déploiement d’un nouveau point de terminaison de modèle en ligne est délibérément
une tâche d’opérateur, et non un effet de bord dissimulé dans la découverte du modèle.

## Validation et exercice

```powershell
python -m pytest tests\test_providers.py -q
```

Les tests utilisent des types de modèles des SDK actuels et des simulations pour les opérations payantes/cloud.
Ils ne testent pas la génération Foundry en direct, la création d’agents, la soumission Azure ML,
l’accès aux modèles ou le déploiement. Testez ces éléments avec des identifiants et
des ressources provisionnées ; le comportement simulé ne prouve ni les permissions en direct ni la
disponibilité du modèle.

Choisissez une intégration et cartographiez ses limites en matière d’identité, de consentement, de conservation des données et de
coûts. Testez une défaillance du fournisseur et une opération refusée avant d’exécuter
l’exercice en direct. Conservez les ID de tâche renvoyés afin qu’un opérateur puisse inspecter ou
annuler le travail sans le soumettre à nouveau.

## Vérification et récapitulatif

Si `submit_pipeline` renvoie un ID de tâche, l’entraînement est-il terminé ? Non. L’ID
confirme la soumission, pas l’achèvement ; vérifiez séparément l’état de la tâche. L’hôte
doit approuver l’effet de bord, et les identifiants cloud restent distincts de
l’autorisation MCP.

## Références

- [Azure ML SDK 1.35.2](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme)
- [Appel de fonctions Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Prise en charge du SDK Azure OpenAI](https://learn.microsoft.com/azure/foundry/openai/supported-languages)

## Et ensuite

**Précédent :** [Étude de cas du Module 09](../../09-CaseStudy/README.md) ·
**Suivant :** [contenu multimodal](../mcp-multi-modality/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->