# Qu’est-ce que Foundry Toolbox ?

**Facultatif – cloud requis.** Cette leçon ne fait pas partie du parcours débutant gratuit.

**Niveau:** Intermédiaire ; facultatif. **Durée estimée:** 15 minutes pour les
étapes pratiques si vous avez déjà une toolbox, 30 à 45 minutes avec la
lecture. **Prérequis:** [Créer un client](../02-client/README.md),
[Inspecter et déboguer un serveur](../13-mcp-inspector/README.md), et
[Toolkit vs Toolbox vs bridge](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge).

**Parcours facultatif:** Après [Inspecter et déboguer un serveur](../13-mcp-inspector/README.md);
puis revenir au [parcours d’apprentissage](../README.md#your-learning-path).

> [!WARNING]
> **Nécessite Azure (ressources payantes).** Il vous faut un abonnement Azure, un
> [projet Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> avec une toolbox et un modèle déployé. Ces ressources peuvent coûter de l’argent
> tant qu’elles existent. Ignorez cette leçon si vous suivez le parcours débutant
> gratuit ; la suite du cours n’en dépend pas.

<!-- Separate callouts. -->

> Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Mise en garde sur le point de terminaison hébergé:** Cette cible s’applique au code local et aux
outils de ce cours, pas au service hébergé de Microsoft. Cette leçon ne certifie pas quelle révision MCP
utilise le point de terminaison Foundry Toolbox hébergé, et le cours n’a pas
testé ce point de terminaison avec `2026-07-28`. Avant de vous fier à un quelconque `2026-07-28`
comportement, consultez la
[documentation Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
et la version du protocole que votre client négocie réellement ; le
[script de l’étape 3](#step-3-list-tools-with-python) l’affiche. Suivez votre progression dans
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Nettoyer à la fin

Cette leçon ne fait que lire les données d’une toolbox, elle ne crée donc pas de ressources. Si vous
avez créé une toolbox ou un projet uniquement pour cette leçon, supprimez-le ensuite afin de
ne plus payer :

1. Effacer le jeton d’accès de votre shell (voir [l’étape 1](#step-1-sign-in-and-get-a-token)):
   `Remove-Item Env:TOKEN` dans PowerShell, ou `unset TOKEN` dans bash.
2. Supprimez la toolbox avec l’
   [Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
   (`azd` version 1.25 ou ultérieure avec l’ `microsoft.foundry` extension), ou supprimez-la
   depuis l’onglet Toolboxes de Foundry Toolkit :

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Après la suppression d’une toolbox, son point de terminaison cesse de fonctionner.
3. Si vous avez créé un groupe de ressources uniquement pour cette leçon, supprimez-le
   dans le portail Azure, ou exécutez `azd down` depuis le dossier du projet qui l’a
   créé. `azd down` supprime définitivement tout ce qui se trouve dans ce groupe de ressources,
   alors ne l’exécutez pas sur un projet partagé ou existant. Voir
   [Nettoyer les ressources](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Ce que vous allez apprendre

À la fin de cette leçon, vous serez capable de :

- Expliquer ce qu’est une Foundry toolbox et quels types d’outils elle peut regrouper.
- Décrire comment les agents se connectent à une toolbox.
- Vous connecter avec Microsoft Entra ID et répertorier les outils d’une toolbox avec MCP Inspector
  et avec un client MCP Python.
- Expliquer pourquoi `require_approval=always` ne suffit pas à lui seul à empêcher un appel d’outil.

## Toolkit, Toolbox et bridge sont des choses différentes

**Foundry Toolkit** est une extension VS Code. **Foundry Toolbox** est un point de terminaison MCP géré
dans un projet Foundry ; c’est ce que couvre cette leçon. Le
**pont MCP** de la [leçon 5.13](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md)
est un modèle du cours dans lequel votre propre code transmet les outils MCP à un agent. Voir
le [tableau comparatif](../07-aitk/README.md#toolkit-vs-toolbox-vs-bridge) et le
glossaire [glossaire](../../00-Introduction/glossary.md#foundry-toolbox).

## Qu’est-ce qu’une toolbox ?

Une [toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
est un ensemble organisé d’outils que Foundry expose via **un seul point de terminaison compatible MCP
point de terminaison**. Vous la créez une fois dans un projet Foundry, et tout agent ou client MCP
autorisé peut découvrir et utiliser ses outils. Les identifiants de chaque outil sont stockés
dans les connexions du projet, et non dans le code de votre agent.

Chaque modification d’une toolbox crée une version **immuable**. La première version
devient le `default_version`; les versions ultérieures doivent être promues avant que les agents
puissent les voir.

### Types d’outils pouvant être regroupés dans une toolbox

Selon la [liste des outils pris en charge](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview#supported-tools),
une toolbox peut combiner :

- [Serveurs MCP](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol),
  y compris les [serveurs MCP gérés reposant sur des espaces de noms de connecteurs](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors)
  (**Version préliminaire**)
- [Outils OpenAPI](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi)
- [Outils d’agent à agent (A2A) outils](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/agent-to-agent)
- [Recherche sur le Web](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/web-search)
- Foundry IQ (Azure AI Search), interpréteur de code, recherche de fichiers, navigateur
  automatisation, Fabric IQ, Work IQ et l’outil de rappel
- [Recherche d’outils](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search),
  qui ajoute `tool_search` et des `call_tool` outils auxiliaires pour les grandes toolboxes
- [Compétences](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills)
  (**Version préliminaire**)

Certains outils d’agent ne peuvent pas être inclus dans une toolbox, notamment
[l’appel de fonctions](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/function-calling).
Tous les types d’outils ne sont pas disponibles dans toutes les régions ni avec tous les modèles.

## Comment une toolbox se connecte aux agents

La toolbox est un serveur MCP accessible via Streamable HTTP. Les appelants envoient un
jeton porteur Microsoft Entra pour l’étendue `https://ai.azure.com/.default`.

```mermaid
flowchart LR
    A[Hosted agent, LangChain agent, or MCP client] -- "MCP over HTTPS + Entra token" --> T[Foundry toolbox endpoint]
    T --> M[MCP servers]
    T --> O[OpenAPI tools]
    T --> X[A2A agents]
    T --> W[Web search and other built-in tools]
```

*Texte alternatif:* un agent ou un client MCP envoie des requêtes MCP avec un jeton Entra
à un point de terminaison de toolbox. La toolbox transmet chaque appel au serveur MCP,
à l’outil OpenAPI, à l’agent A2A ou à l’outil intégré correspondant, à l’aide des identifiants
stockés dans les connexions du projet.

Méthodes de connexion courantes :

- **Agents hébergés** avec les intégrations Python et .NET
  [maintenues par Microsoft](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)
  (voir [agents hébergés](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/hosted-agents)).
- **LangChain** avec [Utiliser Foundry Toolbox avec LangChain](https://learn.microsoft.com/en-us/azure/foundry/how-to/develop/langchain-toolbox).
- **Tout client MCP**, comme MCP Inspector ou le client Python de cette
  leçon, pour vérifier quels outils une toolbox expose.

Une toolbox possède deux [modèles de points de terminaison](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint):

| Rôle | Point de terminaison | Utilisation |
| --- | --- | --- |
| Consommateur | `{project_endpoint}/toolboxes/{toolbox_name}/mcp?api-version=v1` | Connecter des agents ; sert toujours la `default_version` |
| Développeur | `{project_endpoint}/toolboxes/{toolbox_name}/versions/{version}/mcp?api-version=v1` | Tester une version spécifique avant de la promouvoir |

`{project_endpoint}` a la forme suivante
`https://<account>.services.ai.azure.com/api/projects/<project>`.

### L’approbation relève de votre agent

Une toolbox peut marquer un outil comme `require_approval=always`. Le point de terminaison **ne
bloque pas les appels** `tools/call` à cet outil : un agent peut tout de même l’appeler sans demander l’autorisation. Le code de votre agent doit afficher à l’utilisateur le nom de l’outil et ses
arguments, attendre son accord, et seulement ensuite effectuer l’appel. Une invite système, à elle seule,
ne garantit pas cette règle. Voir
Appliquer l’approbation des outils
[les recommandations sur l’approbation dans](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval),
Ajouter un LLM à votre client [et l’approbation typée de la](../03-llm-client/README.md),
leçon`yes` 5.13
[Lister les outils ne les exécute pas. Les exemples de cette leçon se limitent à les répertorier.](../../05-AdvancedTopics/mcp-foundry-agent-integration/README.md).

Lister les outils ne les exécute pas. Les exemples de cette leçon se limitent à les répertorier.

## Avant de commencer

Vous avez besoin de :

- Un projet Foundry existant qui possède déjà une toolbox. Pour en créer une, suivez les instructions de
  [Créer et gérer une toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox)
  ou du [guide de démarrage rapide de toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent).
- Le rôle **Utilisateur Foundry** sur le projet
  ([prérequis](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#prerequisites)).
- L’ [Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli),
  connectée `az login` au locataire qui possède le projet.
- Node.js 26.14.0 LTS pour MCP Inspector, et Python 3.13 pour le client Python.

### Obtenir le point de terminaison de la toolbox

Utilisez le point de terminaison **consommateur** . Au choix :

- Dans VS Code, sélectionnez **Foundry Toolkit** dans la barre d’activité. Sous
  **Mes ressources**, développez votre projet, puis **Outils**. Dans l’onglet **Toolboxes**
  , copiez la valeur de la colonne **URL du point de terminaison** .
- Ou exécutez `azd ai toolbox show <toolbox-name>` et construisez l’URL à partir du modèle consommateur
  ci-dessus.

Stockez-la dans une variable d’environnement. Dans PowerShell :

```powershell
$env:TOOLBOX_ENDPOINT = "https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

Dans bash :

```bash
export TOOLBOX_ENDPOINT="https://<account>.services.ai.azure.com/api/projects/<project>/toolboxes/<toolbox-name>/mcp?api-version=v1"
```

## Étape 1 : Se connecter et obtenir un jeton

Inspector a besoin d’un jeton porteur. Obtenez un jeton Entra de courte durée pour Foundry et
conservez-le dans une variable d’environnement. Ne mettez jamais de jeton dans l’URL.

PowerShell :

```powershell
$env:TOKEN = az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv
```

bash :

```bash
export TOKEN="$(az account get-access-token --scope https://ai.azure.com/.default --query accessToken -o tsv)"
```

> [!CAUTION]
> Traitez le jeton comme un mot de passe. Ne l’affichez pas, ne le partagez pas et ne le validez pas dans le dépôt.
> Les jetons saisis sur une ligne de commande peuvent se retrouver dans l’historique du shell ou dans la liste
> des processus ; effacez donc la variable lorsque vous avez terminé (voir
> [Nettoyer](#clean-up-when-you-finish)).

## Étape 2 : Répertorier les outils avec MCP Inspector

Exécutez la version figée de l’interface de ligne de commande Inspector sur la toolbox. Elle envoie `tools/list` et
affiche le résultat.

PowerShell :

```powershell
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli `
  --transport http --server-url "$env:TOOLBOX_ENDPOINT" `
  --header "Authorization: Bearer $env:TOKEN" `
  --method tools/list --format json
```

bash :

```bash
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli \
  --transport http --server-url "$TOOLBOX_ENDPOINT" \
  --header "Authorization: Bearer $TOKEN" \
  --method tools/list --format json
```

Chaque outil du résultat comporte un `name`, un `description`, un `inputSchema`et,
pour les outils de toolbox, une valeur `_meta.tool_configuration.require_approval` . L’
Inspector masque les en-têtes sensibles lorsqu’il les affiche. Pour découvrir d’autres options d’Inspector, consultez
la documentation [Inspecter et déboguer un serveur](../13-mcp-inspector/README.md).

## Étape 3 : Répertorier les outils avec Python

Le [`python/list_tools.py`](../../../../03-GettingStarted/16-foundry-toolbox/python/list_tools.py) script se connecte avec
[`DefaultAzureCredential`](https://learn.microsoft.com/en-us/python/api/overview/azure/identity-readme),
, qui réutilise votre `az login` session. Il se connecte à la toolbox, répertorie chaque outil
et affiche le nom, le paramètre d’approbation et la description de chaque outil. Il n’appelle jamais
un outil et n’affiche jamais le jeton.

Depuis le dossier `16-foundry-toolbox/python` :

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1   # bash: source .venv/bin/activate
python -m pip install -r requirements.txt
python list_tools.py
```

Le script lit `TOOLBOX_ENDPOINT` dans l’environnement. Vous pouvez aussi copier
`.env.example` dans `.env` et y coller le point de terminaison ; `.env` est ignoré par
Git. Si la variable est absente, le script s’arrête avant la connexion.

Le cœur du script envoie le jeton dans un en-tête et demande la liste des outils :

```python
from mcp import Client
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client


async def list_tools(endpoint: str, token: str):
    headers = {"Authorization": f"Bearer {token}"}
    async with create_mcp_http_client(headers=headers) as http:
        transport = streamable_http_client(endpoint, http_client=http)
        async with Client(transport, mode="auto") as client:
            result = await client.list_tools()
            return client.protocol_version, result.tools
```

`mode="auto"` permet au client de revenir à l’ancienne négociation de connexion lorsqu’
un serveur en a besoin. Le script affiche la version du protocole réellement négociée par le client,
pour vous indiquer celle qu’a utilisée votre toolbox.

Exemple de sortie (à titre indicatif uniquement ; les noms, la version et les descriptions de vos outils
seront différents):

```text
Negotiated protocol version: <version reported by your toolbox>
Found 2 tool(s):
- docs_search [require_approval: never]: Search the product documentation.
- send_email [require_approval: always]: Send an email on the user's behalf.
```

Si `send_email` était utilisé par un agent, le code de l’agent devrait demander à l’
utilisateur avant de l’appeler.

## Autres langages

Microsoft maintient des intégrations de toolbox pour **Python et .NET** uniquement ; cette
leçon ne comprend donc pas d’exemples en TypeScript, Java ou Rust. Pour appeler une toolbox depuis
un autre langage, vous utiliseriez un client MCP Streamable HTTP standard, obtiendriez votre propre
jeton Entra pour `https://ai.azure.com/.default`, et implémenteriez vous-même le contrat d’exécution des agents hébergés
vous-même
([Utiliser une toolbox avec un agent hébergé](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Des exemples pour d’autres langages sont prévus dès qu’il sera possible de les présenter sans
code de connexion personnalisé.

## Dépannage

| Symptôme | Vérifications |
| --- | --- |
| HTTP 401 | Le jeton a expiré ou utilise la mauvaise étendue. Obtenez un nouveau jeton pour `https://ai.azure.com/.default`. |
| HTTP 403 | Deux contrôles d’accès sont effectués : votre identité qui appelle la toolbox, et la toolbox qui appelle chaque outil en aval. Vérifiez d’abord le projet, la version et votre rôle ; consultez [Authentification de la toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox). |
| Aucun outil, ou moins que prévu | Vérifiez le nom de la toolbox et que la version par défaut contient bien les outils. Pour les outils MCP, A2A ou OpenAPI, vérifiez leurs connexions et leurs autorisations. Le provisionnement des outils intégrés peut ne pas être terminé ; attendez quelques secondes et réessayez. |
| Les outils d’une nouvelle version n’apparaissent pas | Le point de terminaison destiné aux consommateurs ne sert que la version par défaut. [Promouvez la version](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default), ou testez-la avec le point de terminaison développeur. |
| Autre chose | Suivre [Résoudre les problèmes](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot) et [Diagnostiquer les échecs de découverte](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#diagnose-discovery-failures). N’incluez jamais de jetons dans les demandes d’assistance. |

## Vérifiez votre compréhension

1. Quel est le point de terminaison MCP géré : Foundry Toolkit ou Foundry Toolbox ?
   *Foundry Toolbox. Foundry Toolkit est l’extension VS Code.*
2. Un outil est marqué `require_approval=always`. La boîte à outils refusera-t-elle un
   `tools/call` que personne n’a approuvé ? *Non. Le code de votre agent doit demander à l’utilisateur
   d’abord.*
3. Pourquoi utiliser le point de terminaison destiné aux consommateurs dans les agents ? *Il sert toujours la
   version par défaut, vous pouvez donc promouvoir une nouvelle version sans modifier le code de l’agent.*

## Résumé et prochaine étape

Une boîte à outils Foundry regroupe de nombreux types d’outils derrière un seul point de terminaison MCP, après vous être connecté
avec Microsoft Entra ID. Vous avez répertorié ses outils avec Inspector et Python
sans en exécuter aucun. N’oubliez pas de [faire le nettoyage](#clean-up-when-you-finish),
puis de revenir au [parcours d’apprentissage](../README.md#your-learning-path).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->