# Exemples avancés MCP exécutables

Ces exemples ciblent la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilisez Python **3.13.17**, `mcp` **2.3.0**, `openai` **3.44.0**,
`azure-identity` **1.27.0**, `azure-ai-projects` **2.10.0**, et
`azure-ai-ml` **1.35.2**, avec les versions complètes indiquées dans
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt). Les tests utilisent `pytest` **9.2.0**.
Les requêtes à plusieurs allers-retours (MRTR) permettent à un serveur de demander une entrée avant que le client
ne réessaie une opération avec la réponse.

Suivez la [configuration du module](../README.md#run-and-validate) pour créer et activer
un environnement virtuel. Depuis `05-AdvancedTopics`, exécutez :

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

| Source | Leçon | Service externe |
| --- | --- | --- |
| [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) et [client](../../../../05-AdvancedTopics/samples/advanced_client.py) | Gestionnaires de contexte, routage, médias, progression, ressources, invites, MRTR | Aucun ; données synthétiques publiques |
| [http_server.py](../../../../05-AdvancedTopics/samples/http_server.py) | HTTP Streamable sans état, vérifications de Host/Origin | Aucun ; arithmétique uniquement, local et sans authentification |
| [queue_transport.py](../../../../05-AdvancedTopics/samples/queue_transport.py) | Adaptateur de flux borné et nettoyage | Aucun ; files d'attente du SDK en processus |
| [generation_server.py](../../../../05-AdvancedTopics/samples/generation_server.py) | Remplacement direct de Sampling par un fournisseur | Déploiement de modèle Foundry configuré |
| [ml_server.py](../../../../05-AdvancedTopics/samples/ml_server.py) | Tâche Azure ML vérifiée et outil de modèle enregistré | Espace de travail, tâche et modèle configurés |
| [debate.py](../../../../05-AdvancedTopics/samples/debate.py) | Deux agents opposés et un juge s'appuyant sur des éléments MCP partagés | Client fournisseur injecté |
| [Serveur de recherche](../../../../05-AdvancedTopics/web-search-mcp/server.py) | Quatre outils SerpAPI | Clé SerpAPI pour l'exécution en direct |
| [Pont Foundry](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) | Appels de fonctions d'agents approuvés via MCP moderne | Projet Foundry configuré |

Les tests simulent les fournisseurs payants/cloud à leur limite, jamais comme solution
de repli en production. Les tests locaux ne couvrent pas Azure/Foundry en direct, SerpAPI ni
les courtiers distribués ; ceux-ci nécessitent des ressources provisionnées et des identifiants. Aucun
test local réussi ne constitue une affirmation d'autorisation ou de capacité cloud.

La liaison d'identité du serveur de contexte utilise l'utilisateur du système d'exploitation qui le lance ; elle convient
uniquement à stdio local. Ne l'exposez pas en tant que service HTTP partagé. Utilisez l'
[exemple OAuth](../mcp-oauth2-demo/README.md) et les
[conseils de sécurité](../mcp-security/README.md) pour les ressources distantes protégées.

Pour les API du SDK sous-jacentes, consultez le
[SDK Python](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0),
[appel de fonctions Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling),
et le [SDK Azure ML](https://learn.microsoft.com/python/api/overview/azure/ai-ml-readme).

Retournez à l'[index du module](../README.md) pour choisir une leçon et son exercice.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->