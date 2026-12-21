# Créer un agent hébergé avec Foundry Toolbox

**Facultatif – cloud requis.** Cette leçon ne fait pas partie du parcours gratuit pour débutants.

**Étape 5 · Avancé · Facultatif.** **Durée estimée:** 60 à 90 minutes,
sans compter le provisionnement du cloud. **Prérequis:**
[Qu’est-ce que Foundry Toolbox ?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(leçon 3.16) et
[Intégrer MCP aux agents Foundry](../mcp-foundry-agent-integration/README.md)
(leçon 5.13).

> [!WARNING]
> **Nécessite Azure (ressources payantes).** Vous avez besoin d’un abonnement Azure, d’un projet
> [Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> avec une toolbox et d’un modèle déployé. Ces ressources peuvent engendrer des frais
> tant qu’elles existent. Ignorez cette leçon si vous suivez le parcours gratuit
> pour débutants ; aucune leçon ultérieure du cours n’en dépend. Une fois terminé, suivez
> [Nettoyer les ressources une fois terminé](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Réserve concernant le point de terminaison hébergé:** Cette cible s’applique au code local et aux
outils de ce cours, et non au service hébergé de Microsoft. Cette leçon ne certifie pas la révision MCP utilisée par le point de terminaison Foundry Toolbox hébergé, et le cours n’a pas
testé ce point de terminaison avec
la révision MCP `2026-07-28`. Les exemples appellent la toolbox
via les bibliothèques d’agents Microsoft ; ils n’affichent donc pas de version du protocole.
Avant de vous fier à un `2026-07-28` comportement, consultez la
[documentation Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
et exécutez le
[script list de la leçon 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
qui affiche la version négociée par votre toolbox. Suivez votre progression dans
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Ce que vous allez apprendre

À la fin de cette leçon, vous saurez :

- Exécuter en Python ou en .NET un agent hébergé qui obtient ses outils depuis une
  toolbox.
- Montrer que `require_approval=always` n’empêche pas à lui seul un appel d’outil, et
  ajouter une vérification d’approbation côté appelant qui demande d’abord l’autorisation de l’utilisateur.
- Épingler un agent à une version de toolbox et expliquer le fonctionnement de la promotion.
- Expliquer quand activer la recherche d’outils pour une grande toolbox.
- Décrire comment une toolbox s’authentifie auprès d’un outil en aval au nom d’un utilisateur.

## Toolkit, Toolbox et bridge sont des choses différentes

**Foundry Toolkit** est une extension VS Code qui peut générer du code de démarrage pour une
toolbox. **Foundry Toolbox** est le point de terminaison MCP géré utilisé dans cette leçon. Le
**bridge MCP** de la [leçon 5.13](../mcp-foundry-agent-integration/README.md) est
un modèle utilisé dans le cours, dans lequel votre propre code transmet les outils MCP à un agent. Consultez le
[tableau comparatif](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
et les entrées du glossaire pour
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) et
[bridge MCP](../../00-Introduction/glossary.md#mcp-bridge).

## Fonctionnement de l’exemple

Chaque exemple comprend deux programmes :

- Un **agent hébergé** qui expose le protocole Responses sur
  `http://localhost:8088`. Il se connecte à votre toolbox via MCP avec un jeton Microsoft Entra et laisse le modèle choisir les outils.
  Il se connecte à votre toolbox via MCP avec un jeton Microsoft Entra et laisse le modèle choisir les outils.
- Un petit **client** qui envoie une question à l’agent. Lorsque l’agent veut
  exécuter un outil qui nécessite une approbation, le client affiche le nom de l’outil et ses
  arguments et vous demande votre accord `y/N` avant toute exécution.

```mermaid
sequenceDiagram
    participant U as You
    participant C as Caller
    participant A as Hosted agent
    participant T as Foundry toolbox
    U->>C: Question
    C->>A: POST /responses
    A->>T: tools/list (Entra token)
    A-->>C: mcp_approval_request (tool name, arguments)
    C->>U: Approve this MCP tool call? (y/N)
    U-->>C: y or anything else
    C->>A: mcp_approval_response (approve true/false)
    A->>T: tools/call (only if approved)
    A-->>C: Final answer
```

*Description textuelle:* vous posez une question au client, qui l’envoie à
l’agent hébergé. L’agent répertorie les outils de la toolbox. Lorsque le modèle choisit un
outil nécessitant une approbation, l’agent renvoie une demande d’approbation au lieu de
l’appeler. Le client vous affiche le nom de l’outil et ses arguments et vous demande votre accord. `y`.
Il renvoie votre réponse dans la même conversation. L’agent appelle l’outil
uniquement si vous avez donné votre accord ; sinon, il répond sans l’outil.

| Langage | Agent hébergé | Client | Vérification de l’approbation |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Les étapes d’installation et d’exécution se trouvent dans le [README Python](python/README.md) et le
[README .NET](dotnet/README.md).

## La gestion des approbations relève de votre code

Dans une toolbox, vous pouvez marquer un outil comme `require_approval=always`
([Configurer require_approval sur un outil](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Ce paramètre correspond à des **métadonnées**. Le point de terminaison MCP de la toolbox **ne bloque pas**
`tools/call` cet outil ; un agent peut donc toujours l’appeler sans que personne ne soit
consulté. Une phrase dans l’invite système comme « toujours demander d’abord » ne
garantit rien non plus. Le code qui exécute l’agent doit s’interrompre, demander
à l’utilisateur et reprendre uniquement après une réponse positive. Voir
[Imposer l’approbation des outils](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Les infrastructures d’agents sont utiles, mais elles ne font pas office de vérification :

- En Python, `FoundryToolbox` lit les `require_approval` métadonnées
  si vous ne définissez pas `approval_mode`, et transforme l’appel de cet outil en demande d’approbation.
  `mcp_approval_request`.
- En .NET, `AddFoundryToolboxes` encapsule les `always` outils pour qu’ils génèrent une demande d’approbation
  au lieu de s’exécuter.

Dans les deux cas, elles ne font que **créer** la demande. Il faut encore que quelqu’un la présente à une personne
et renvoie une réponse. Dans ces exemples, c’est le client qui s’en charge, et la décision
est prise par une petite fonction que vous pouvez tester :

- Elle approuve uniquement si vous saisissez `y` ou `yes`.
- Elle **refuse** toute autre réponse, y compris une ligne vide.
- Elle **refuse** si personne ne peut être consulté (par exemple si l’entrée est redirigée ou si le
  programme s’exécute dans CI).
- Elle **refuse** une demande qu’elle n’a pas reçue, ou une demande dont le nom d’outil est manquant ou dont les
  arguments ne sont pas un objet JSON.
- Elle renvoie la réponse sous la forme d’un `mcp_approval_response` avec le
  `approval_request_id`correspondant, dans la même conversation (`previous_response_id`).

Python (`approval.py`, version abrégée ; la version complète affiche également la raison du refus):

```python
def decide(pending, request_id, *, ask, interactive, show=print):
    request = pending.get(request_id)
    if request is None:
        return False  # not a request the agent sent: deny
    if not request.name:
        return False  # no tool name: deny
    if _parse_arguments(request.arguments) is None:
        return False  # arguments aren't a JSON object: deny
    if not interactive:
        return False  # nobody to ask: deny
    show(describe(request))
    try:
        answer = ask(PROMPT)
    except (EOFError, KeyboardInterrupt):
        return False
    return answer.strip().lower() in {"y", "yes"}
```

.NET (`ApprovalGate.cs`) suit les mêmes règles dans `ApprovalGate.Decide`.

> [!IMPORTANT]
> **Ne désactivez pas le stockage des réponses.** L’agent hébergé conserve chaque demande d’approbation en attente afin de pouvoir associer votre réponse à celle-ci. Si le client envoie
> , l’hôte Python n’enregistre pas cet état, et votre
> `"store": false`ne peut pas être associée. Les exemples ne définissent jamais
> `mcp_approval_response` . `store`.

Learn recommande d’utiliser `require_approval: never` sauf si votre environnement d’exécution peut suspendre l’exécution,
recueillir une réponse et reprendre. Ces exemples le peuvent, c’est pourquoi ils conservent
`always`. Comparez cela aux autres ressources du cours sur les approbations :

- Les conseils sur les approbations dans [Ajouter un LLM à votre client](../../03-GettingStarted/03-llm-client/README.md).
- L’approbation typée dans`yes` la [leçon 5.13](../mcp-foundry-agent-integration/README.md).
- [L’approbation relève de votre agent](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  dans la leçon 3.16.
- Le [module de sécurité](../../02-Security/README.md).

## Épingler une version de toolbox

Chaque modification d’une toolbox crée une nouvelle **version**
([Gérer les versions de toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
La première version devient la version de la toolbox `default_version`. Les versions ultérieures ne sont pas
accessibles aux agents tant que vous n’en avez pas
[promu une au statut de version par défaut](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Une toolbox possède deux points de terminaison
([Obtenir le point de terminaison MCP de la toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Rôle | Point de terminaison | Comportement |
| --- | --- | --- |
| Consommateur | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Fournit toujours la version actuelle `default_version` |
| Développeur | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Fournit exactement cette version |

Choisissez celui qui convient
([Choisir le point de terminaison de la toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Suivre la version par défaut** (point de terminaison consommateur). La promotion d’une nouvelle version modifie
  les outils de votre agent sans redéploiement. C’est le comportement par défaut des deux exemples.
- **Épingler une version** (point de terminaison développeur). Votre agent conserve les mêmes outils
  jusqu’à ce que vous modifiiez sa configuration. Utilisez cette option pour tester une version avant de la
  promouvoir, ou pour déployer les modifications sur les agents un par un.

Dans l’exemple Python, épinglez une version en définissant `TOOLBOX_ENDPOINT` sur le
point de terminaison développeur ; il est prioritaire sur `TOOLBOX_NAME`. L’exemple .NET
utilise `AddFoundryToolboxes` avec un nom de toolbox, ce qui le connecte au point de terminaison consommateur
et suit la version par défaut.

## Trouver des outils dans une grande toolbox

Lorsqu’une toolbox contient de nombreux outils, transmettre toutes leurs descriptions au modèle
gaspille du contexte et augmente le risque de mauvais choix.
[La recherche d’outils](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
résout ce problème. Ajoutez `{"type": "toolbox_search"}` à la toolbox, ou sélectionnez **Recherche
d’outils** dans Foundry Toolkit. Ainsi, `tools/list` masque les outils de la toolbox et
renvoie à la place deux outils auxiliaires
([Fonctionnement de la recherche d’outils](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` prend un texte en langage naturel `query` et un nombre `limit`
  (de 5 par défaut, maximum 10) et renvoie les définitions des outils les plus pertinents,
  classées avec BM25.
- `call_tool` exécute un outil découvert par son nom.

Learn recommande la recherche d’outils lorsqu’une toolbox contient plus de 10 à 15 outils. Pour faciliter la découverte des outils
importants, définissez `pin` ou `additional_search_text` sur un outil
([Ajuster la découverte des outils](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

L’approbation s’applique toujours : la vérification du client voit le nom **réel** de l’outil et ses
arguments dans la demande d’approbation ; lisez-les donc attentivement avant d’approuver une
`call_tool` demande. Les exemples ne nécessitent aucune modification du code pour utiliser la recherche d’outils.

## S’authentifier au nom de l’utilisateur

Votre agent s’authentifie toujours auprès de la toolbox avec sa propre identité Entra (votre
identifiant de développeur lorsque vous exécutez le programme localement). Certains outils en aval doivent également
savoir **quel utilisateur** effectue la demande, par exemple pour ne lire que les courriels ou les
fichiers de cet utilisateur. Vous configurez cela dans la **connexion de projet**, de l’outil, et non dans le
code de l’agent ([Configurer la délégation utilisateur Microsoft Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Choisissez un type d’authentification pour la connexion
([Choisir un type d’authentification](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Type d’authentification | Identité utilisée | Remarques |
| --- | --- | --- |
| `UserEntraToken` | Foundry ou l’identité de l’agent, au nom de l’utilisateur | Utilise le contexte utilisateur de la requête entrante à l’agent |
| `AgentOnBehalfOfUser` (**Préversion**) | L’identité de l’agent, au nom de l’utilisateur | Nécessite le schéma de point de terminaison `AgentBlueprint` endpoint |
| `OAuth2` | L’utilisateur s’authentifie auprès de l’outil pendant la conversation | L’utilisateur donne séparément son consentement OAuth |

```mermaid
sequenceDiagram
    participant U as User
    participant C as Client app
    participant A as Hosted agent
    participant T as Foundry toolbox
    participant D as Downstream tool
    U->>C: Sign in with Microsoft Entra ID
    C->>A: Request with the user's context
    A->>T: tools/call (agent token + call ID)
    T->>T: Look up the connection's authentication type
    T->>D: Call with a delegated token for that user
    D-->>T: Result the user is allowed to see
    T-->>A: Tool result
    A-->>C: Answer
```

*Description textuelle:* l’utilisateur se connecte à l’application cliente, qui envoie la requête
à l’agent hébergé. L’agent appelle la toolbox avec son propre jeton et l’identifiant d’appel de la requête. La toolbox recherche la connexion de l’outil, obtient un
jeton délégué pour cet utilisateur et appelle l’outil en aval. L’outil renvoie
uniquement les données que cet utilisateur est autorisé à consulter.
L’outil renvoie uniquement les données que cet utilisateur est autorisé à consulter.

Gardez ces règles à l’esprit :

- Les intégrations d’agents hébergés transmettent à la toolbox l’identifiant d’appel de la requête pour
  vous (l’en-tête `x-agent-foundry-call-id` de requête). Ne le codez jamais en dur et ne le réutilisez jamais
  pour une autre requête.
- [Les outils OpenAPI ne prennent pas en charge la transmission de l’identité OAuth](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  même dans une toolbox. Utilisez pour eux une authentification anonyme, par clé ou par identité managée.
  Testez avec deux utilisateurs différents et vérifiez que chacun ne voit que ses propres données.
- Ne consignez pas les jetons ni les liens de consentement.
  Pour les concepts, consultez

Options de délégation utilisateur
[et](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
Connecter l’agent à la toolbox
[Fonctionnalités en préversion](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Ces fonctionnalités de toolbox sont en

préversion **. Elles peuvent changer et ne pas être**. disponibles dans toutes les régions :
disponibles dans toutes les régions :

- **Compétences** (**Aperçu**):
  [Compétences](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Connecteurs gérés** (**Aperçu**): serveurs MCP gérés propulsés par
  [espaces de noms des connecteurs](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Tâches de longue durée** (**Aperçu**):
  [Opérations de longue durée](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn relie cette fonctionnalité à la spécification MCP `2025-11-25`. Ce cours
  ne l’a pas testé avec `2026-07-28`; voir
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** l’authentification (**Aperçu**): voir
  [Se connecter au nom de l’utilisateur](#sign-in-on-the-users-behalf).

Les exemples ne dépendent d’aucune fonctionnalité en aperçu.

## Exécuter les exemples

1. Créez ou réutilisez une boîte à outils avec au moins un outil. Pour voir le contrôle d’approbation
   fonctionner, marquez un outil `require_approval=always`. Suivez
   [Obtenir le point de terminaison de la boîte à outils](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   dans la leçon 3.16.
2. Suivez le [README Python](python/README.md) ou le
   [README .NET](dotnet/README.md) pour configurer `.env`, démarrer l’agent et exécuter
   l’appelant.
3. Posez une question qui nécessite l’outil d’approbation. Répondez `n` d’abord et vérifiez que l’outil ne s’exécute pas. Posez ensuite une nouvelle question et répondez
   l’outil ne s’exécute pas. Posez ensuite une nouvelle question et répondez `y`.
4. Exécutez les tests hors ligne. Ils vérifient les règles d’approbation sans Azure.

## Autres langages

Microsoft maintient des intégrations de boîtes à outils pour **Python et .NET** uniquement ; cette
leçon ne comprend donc pas d’exemples en TypeScript, Java ou Rust. Un autre langage
nécessiterait un client HTTP MCP Streamable classique, sa propre connexion Entra pour
`https://ai.azure.com/.default`, ainsi que sa propre implémentation du contrat d’exécution de l’agent hébergé
contrat d’exécution
([Utiliser une boîte à outils avec un agent hébergé](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Des exemples pour d’autres langages sont prévus. Ils attendent d’être testés avec la
spécification MCP `2026-07-28`; suivez l’avancement dans
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Nettoyer une fois terminé

Supprimez ce que vous avez créé afin de ne plus être facturé. Utilisez l’
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` 1.25 ou version ultérieure avec l’ `microsoft.foundry` extension):

1. Arrêtez l’agent local (Ctrl+C) et supprimez votre `.env`
   fichier. Si vous avez exécuté l’hôte Python, vous pouvez également supprimer son dossier d’état local
   (`~/.agentserver/state_stores`, ou le dossier dans `AGENTSERVER_STATE_ROOT`).
2. Supprimez la boîte à outils. Son point de terminaison cessera alors de fonctionner :

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Si la boîte à outils est déclarée dans votre `azure.yaml`, `azd deploy --all`
   la recrée ; supprimez-la également de `azure.yaml` .
3. Supprimez les connexions que vous avez créées uniquement pour cette leçon :

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Si `azd` avez créé le projet Foundry pour cette leçon, exécutez `azd down` depuis
   ce dossier. Cette commande supprime définitivement le groupe de ressources du projet et
   tout ce qu’il contient. Ne l’exécutez donc pas sur un projet partagé. Si vous avez choisi
   un **projet** existant, `azd down` laisse le projet, son groupe de ressources
   ainsi que tout agent hébergé que vous avez déployé en place ; supprimez séparément ceux dont vous n’avez plus besoin
   séparément (par exemple, dans le portail Foundry).
5. Si vous avez créé un groupe de ressources uniquement pour cette leçon, vous pouvez le supprimer dans le
   portail Azure à la place.

Voir [Nettoyer les ressources](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Dépannage

| Symptôme | Éléments à vérifier |
| --- | --- |
| L’agent se ferme avec une erreur indiquant un paramètre manquant | Copiez `.env.example` dans `.env` et renseignez toutes les valeurs. |
| Erreur HTTP 401 ou 403 de la boîte à outils | Reconnectez-vous avec `az login`et vérifiez votre rôle sur le projet. Voir [Authentifier l’agent auprès de la boîte à outils](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| L’agent démarre, mais ne dispose d’aucun outil | Vérifiez `TOOLBOX_NAME` et que la version par défaut dispose d’outils. Voir [Résoudre les problèmes de connexion](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Aucune demande d’approbation n’apparaît | L’outil n’est pas marqué comme nécessitant une approbation `require_approval=always` dans la version utilisée par votre agent. Vérifiez la version ou épinglez-la. |
| La réponse à la demande d’approbation est rejetée | L’appelant a envoyé la réponse dans une nouvelle conversation, ou le stockage était désactivé. Envoyez-la avec `previous_response_id` et ne définissez pas `store` sur `false`. |
| L’appelant refuse sans demander | L’entrée n’est pas interactive (redirigée ou en CI). Exécutez l’appelant dans un terminal. |
| Autre problème | Voir [le dépannage de la leçon 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) et [Résoudre les problèmes](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). N’incluez jamais de jetons dans vos demandes d’assistance. |

## Vérifiez votre compréhension

1. Un outil est marqué comme nécessitant une approbation `require_approval=always`. Qu’est-ce qui empêche un appel non approuvé ?
   *Votre code : l’appelant demande l’autorisation à l’utilisateur et seul un oui explicite l’approuve.
   Le point de terminaison de la boîte à outils ne bloque pas l’appel.*
2. Votre appelant s’exécute en CI sans terminal. Que doit faire le contrôle d’approbation ?
   *Refuser l’appel.*
3. Vous avez créé la version 3 d’une boîte à outils, mais les agents utilisent toujours la version 2. Pourquoi ?
   *La version 3 n’est pas définie comme version par défaut. Faites-en la version par défaut ou épinglez les agents sur le
   point de terminaison développeur de la version 3.*
4. Quand faut-il activer la recherche d’outils ? *Lorsqu’une boîte à outils contient de nombreux outils (Learn recommande
   plus de 10 à 15 outils).*

## Résumé et prochaine étape

Vous avez exécuté un agent hébergé qui récupère ses outils depuis une boîte à outils Foundry, et vous avez
ajouté un contrôle d’approbation dans votre propre code, car la boîte à outils n’impose pas
`require_approval`. Vous avez également vu comment épingler des versions, rechercher dans de grandes boîtes à outils,
et vous connecter au nom d’un utilisateur. N’oubliez pas de [nettoyer les ressources](#clean-up-when-you-finish),
puis de revenir à la [vue d’ensemble des sujets avancés](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->