# Connecter les agents Microsoft Foundry au MCP actuel

Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilisez Python **3.13.17**, `mcp` **2.3.0**, `azure-ai-projects` **2.10.0**,
`azure-identity` **1.27.0** et `openai` **3.44.0**, épinglés dans
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Étape 5 · Avancé · Durée estimée : 60–120 minutes**, sans compter la configuration, les téléchargements
et le provisionnement cloud. Terminez [le module 09](../../09-CaseStudy/README.md)
et [la leçon Entra de l’étape 3](../mcp-security-entra/README.md). Les tests hors ligne
ne nécessitent pas de projet Foundry ; le pont en direct, oui.
Le contrôle d’accès en fonction du rôle (RBAC) accorde des autorisations au moyen de rôles attribués.

## Objectifs d’apprentissage

- Découvrir un véritable serveur MCP et rendre ses outils accessibles à un agent Foundry.
- Configurer un point de terminaison de projet et un déploiement de modèle existant.
- Acheminer les appels de fonction de l’agent par l’intermédiaire d’un client MCP officiel dont la version est épinglée.
- Exiger une approbation, préserver les données source et rendre visibles les échecs des outils.
- Nettoyer les conversations et les versions d’agent créées par l’application.

## Pourquoi utiliser un pont côté hôte

Cet exemple utilise **les outils de fonction Foundry et le client MCP officiel**
pour orchestrer les outils, demander une approbation et gérer les réponses. Il ne
présume pas qu’un connecteur MCP natif hébergé prend en charge la révision ciblée.

Le [pont](../../../../05-AdvancedTopics/mcp-foundry-agent-integration/foundry_bridge.py) crée un `PromptAgentDefinition` avec des schémas
`FunctionTool` découverts auprès du serveur MCP. L’hôte local exécute
les appels de fonction approuvés à l’aide de `Client(..., mode="2026-07-28")`, puis renvoie
les éléments `function_call_output` par l’intermédiaire de l’API Responses de Foundry. La
liste d’autorisation contient uniquement l’outil `route_query` en lecture seule.

Microsoft Foundry est le nom du produit ; le package Python reste
`azure-ai-projects`. Le SDK installé utilise `agents.create_version` et
`get_openai_client()`, et non les threads/runs de l’ancienne API Persistent Agents.
Chaque requête Responses inclut un `AgentReference` épinglé sur la version créée.
Le pont n’utilise pas le point de terminaison d’agent réservé à la préversion et ne
bascule pas silencieusement vers la version la plus récente créée par un autre processus.

## Pont, Toolkit et Toolbox

Le pont de cette leçon est un modèle pédagogique, pas un produit Microsoft : le code
de votre hôte propose des outils MCP à un agent Foundry sous forme d’outils de fonction et approuve chaque
appel. [Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
est différent : il s’agit d’un point de terminaison MCP géré dans un projet Foundry. Un outil Toolbox
marqué `require_approval=always` ne bloque pas `tools/call` ; le code de l’agent
doit donc toujours demander d’abord à l’utilisateur, comme le fait ce pont. La compatibilité de Toolbox avec
MCP 2026-07-28 **n’a pas été testée**
([#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334)).
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit) est l’extension
VS Code. Comparez les trois dans
[Toolkit vs Toolbox vs pont](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

## Exécuter le pont

La création d’un agent et l’appel d’un modèle peuvent entraîner des frais ; utilisez un
projet autorisé doté d’un budget.

Depuis `05-AdvancedTopics`, installez les exigences épinglées, connectez-vous avec
`az login` et utilisez le point de terminaison indiqué par **votre** projet Foundry :

```powershell
$env:FOUNDRY_PROJECT_ENDPOINT = "https://YOUR-RESOURCE.services.ai.azure.com/api/projects/YOUR-PROJECT"
$env:FOUNDRY_MODEL_DEPLOYMENT = "YOUR-DEPLOYMENT-NAME"
python mcp-foundry-agent-integration\foundry_bridge.py
```

Accordez à votre identité les autorisations de projet et de modèle requises. La disponibilité des modèles,
des outils et des régions varie ; vérifiez-la dans votre projet plutôt
que de vous fier à une liste fixe de régions ou à un nom de modèle codé en dur.

Le pont lance [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py) en tant que
sous-processus stdio local. Pour chaque outil demandé, examinez ses arguments exacts
et saisissez `yes` pour approuver. Toute autre saisie refuse l’opération. L’agent
ne peut pas élargir la liste d’autorisation. La boucle s’arrête après six réponses maximum.

Les résultats des outils préservent un champ `source` pour la provenance. Une étiquette de source n’est pas
une citation externe ; si vous utilisez plutôt une recherche Web, préservez les URL et les dates
et vérifiez les affirmations de manière indépendante. La sortie d’un outil n’est pas une instruction fiable.

## Notebooks

Utilisez le [notebook Python](./mcp_support_python.ipynb) pour exécuter le même pont.
Le [notebook hors ligne](./mcp_support_local.ipynb) permet de tester la découverte, les outils,
les ressources, les invites et MRTR sans identifiants Azure.

Le notebook local présente la limite entre la connexion et l’orchestration des outils
avant l’appel à Foundry.

## Limites des tests

```powershell
python -m pip install -r requirements-test.txt
python -m pytest tests\test_providers.py -q
```

Les tests instancient les types de modèles du SDK Foundry actuel, simulent le client cloud
et connectent un véritable client MCP moderne au serveur de la leçon. Ils couvrent
l’approbation et le refus, l’envoi des résultats, le rejet des outils inconnus et le nettoyage.
Le programme supprime uniquement la conversation et la version d’agent qu’il a créées.
Les erreurs restent visibles, y compris celles qui surviennent pendant le nettoyage.

Les tests hors ligne ne couvrent pas la création d’agents Foundry en direct, l’appel de modèles,
la facturation ni l’autorisation Entra ; ces opérations nécessitent des ressources et des
identifiants configurés. Les tests n’établissent pas non plus la compatibilité avec les adaptateurs
MCP natifs hébergés. Ne remplacez pas le pont
par un outil MCP hébergé avant d’avoir vérifié sa découverte, la négociation de version,
le routage HTTP, les [requêtes à allers-retours multiples](../mcp-protocol-features/README.md#mrtr)
(MRTR) et le comportement d’autorisation. Une MRTR permet à un serveur de demander une entrée
avant que le client ne réessaie une opération avec la réponse.

## Sécurité du déploiement

Pour stdio, récupérez les identifiants du fournisseur depuis l’environnement ou l’identité
managée. N’envoyez jamais le jeton Foundry comme jeton MCP. Une ressource MCP distante
nécessite ses propres identifiants liés à une audience, des métadonnées de ressource protégée et
des contrôles d’autorisation ; voir [Entra ID](../mcp-security-entra/README.md).
N’utilisez pas d’en-têtes Authorization personnalisés sans restriction ni d’approbations automatiques comme
raccourci.

## Exercice

Remplacez l’outil fixture de la liste d’autorisation par l’un des
[outils de recherche](../web-search-mcp/README.md) testés. Préservez son schéma et ses URL
source, exigez une approbation et ajoutez des tests pour les appels refusés et les erreurs de limitation
de débit. N’effectuez l’exercice cloud qu’avec un projet autorisé et un budget.

## Vérification et récapitulatif

Une demande d’outil provenant d’un modèle exécute-t-elle automatiquement un outil ? Non. Le pont vérifie
sa liste d’autorisation et demande à l’utilisateur d’approuver les arguments exacts. Il renvoie un
résultat distinct à Foundry et nettoie les ressources qu’il a créées.

## Références

- [Appels de fonction Foundry](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/function-calling)
- [Agents d’invite Foundry](https://learn.microsoft.com/azure/foundry/agents/concepts/prompt-agents)
- [SDK Python v2.3.0](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)

## Et ensuite

**Précédent :** [recherche Web en temps réel](../mcp-realtimesearch/README.md) ·
**Suivant :** [ingénierie du contexte](../mcp-contextengineering/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->