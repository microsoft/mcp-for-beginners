# Créer un agent hébergé avec Foundry Toolbox

**Facultatif – cloud requis.** Cette leçon ne fait pas partie du parcours gratuit pour débutants.

**Étape 5 · Avancé · Facultatif.** **Durée estimée:** 60 à 90 minutes,
sans compter le provisionnement du cloud. **Prérequis:**
[Qu’est-ce que Foundry Toolbox ?](../../03-GettingStarted/16-foundry-toolbox/README.md)
(leçon 3.16) et
[Intégrer MCP aux agents Foundry](../mcp-foundry-agent-integration/README.md)
(leçon 5.13).

> [!WARNING]
> **Azure requis (ressources payantes).** Vous avez besoin d’un abonnement Azure, d’un
> [projet Microsoft Foundry](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
> avec une toolbox, et d’un modèle déployé. Ces ressources peuvent entraîner des frais
> tant qu’elles existent. Ignorez cette leçon si vous suivez le parcours gratuit
> pour débutants ; aucune leçon ultérieure du cours n’en dépend. À la fin, suivez les instructions de
> [Nettoyage à la fin](#clean-up-when-you-finish).

<!-- Separate callouts. -->

> Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Réserve concernant le point de terminaison hébergé:** Cette cible s’applique au code local et aux
outils de ce cours, et non au service hébergé de Microsoft. Cette leçon ne confirme pas quelle
révision MCP utilise le point de terminaison Foundry Toolbox hébergé, et le cours n’a pas
testé ce point de terminaison avec `2026-07-28`. Les exemples présentés ici appellent la toolbox
via les bibliothèques d’agents de Microsoft ; ils n’affichent donc pas de version du protocole.
Avant de vous fier à un `2026-07-28` comportement, consultez la
[documentation Foundry Toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/toolbox-overview)
et exécutez le
[script de listage de la leçon 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#step-3-list-tools-with-python),
qui affiche la version négociée par votre toolbox. Suivez votre progression dans
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Ce que vous allez apprendre

À la fin de cette leçon, vous serez capable de :

- Exécuter un agent hébergé en Python ou en .NET qui obtient ses outils depuis une
  toolbox Foundry.
- Montrer que `require_approval=always` n’interrompt pas à lui seul un appel d’outil, et
  ajouter une vérification d’approbation côté appelant qui demande d’abord à l’utilisateur.
- Épingler un agent à une version de toolbox et expliquer comment fonctionne la promotion.
- Expliquer quand activer la recherche d’outils pour une grande toolbox.
- Décrire comment une toolbox s’authentifie auprès d’un outil en aval au nom d’un utilisateur.

## Toolkit, Toolbox et bridge sont des choses différentes

**Foundry Toolkit** est une extension VS Code qui peut générer du code de démarrage pour une
toolbox. **Foundry Toolbox** est le point de terminaison MCP géré utilisé dans cette leçon. Le
**bridge MCP** de la [leçon 5.13](../mcp-foundry-agent-integration/README.md) est
un modèle de cours dans lequel votre propre code transmet des outils MCP à un agent. Consultez le
[tableau comparatif](../../03-GettingStarted/07-aitk/README.md#toolkit-vs-toolbox-vs-bridge)
et les entrées du glossaire pour
[Foundry Toolkit](../../00-Introduction/glossary.md#foundry-toolkit),
[Foundry Toolbox](../../00-Introduction/glossary.md#foundry-toolbox) et
[bridge MCP](../../00-Introduction/glossary.md#mcp-bridge).

## Comment l’exemple s’articule

Chaque exemple comporte deux programmes :

- Un **agent hébergé** qui sert le protocole Responses sur
  `http://localhost:8088`. Il se connecte à votre toolbox via MCP avec un jeton Microsoft Entra et laisse le modèle choisir les outils.
  Il se connecte à votre toolbox via MCP avec un jeton Microsoft Entra et laisse le modèle choisir les outils.
- Un petit **appelant** qui envoie une question à l’agent. Lorsque l’agent veut
  exécuter un outil nécessitant une approbation, l’appelant affiche le nom de l’outil et ses
  arguments, puis vous demande `y/N` avant toute exécution.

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

*Description textuelle:* vous posez une question à l’appelant, qui l’envoie à
l’agent hébergé. L’agent répertorie les outils de la toolbox. Lorsque le modèle choisit un
outil nécessitant une approbation, l’agent renvoie une demande d’approbation au lieu de
l’appeler. L’appelant vous montre le nom de l’outil et ses arguments et vous demande votre accord. `y`.
Il renvoie votre réponse dans la même conversation. L’agent appelle l’outil
uniquement si vous avez donné votre accord ; sinon, il répond sans l’outil.

| Langage | Agent hébergé | Appelant | Vérification de l’approbation |
| --- | --- | --- | --- |
| Python | [`python/main.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | [`python/caller.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | [`python/approval.py`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) |
| .NET | [`dotnet/HostedAgent/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | [`dotnet/Caller/Program.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | [`dotnet/Caller/ApprovalGate.cs`](../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) |

Les étapes de configuration et d’exécution se trouvent dans le [README Python](python/README.md) et le
[README .NET](dotnet/README.md).

## L’approbation relève de votre code

Dans une toolbox, vous pouvez marquer un outil comme `require_approval=always`
([Configurer require_approval sur un outil](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#configure-require_approval-on-a-tool)).
Ce paramètre est une **métadonnée**. Le point de terminaison MCP de la toolbox **ne bloque pas les appels**
`tools/call` à cet outil ; un agent peut donc toujours l’appeler sans que personne ne soit
consulté. Une phrase dans l’invite système telle que « toujours demander d’abord » ne
garantit rien non plus. Le code qui exécute l’agent doit faire une pause, demander l’avis de
l’utilisateur et reprendre uniquement après une réponse affirmative. Voir
[Imposer l’approbation des outils](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#enforce-tool-approval).

Les frameworks d’agents sont utiles, mais ils ne constituent pas la vérification :

- En Python, `FoundryToolbox` lit les `require_approval` métadonnées
  lorsque vous ne définissez pas `approval_mode`, et transforme un appel à cet outil en
  `mcp_approval_request`.
- En .NET, `AddFoundryToolboxes` encapsule les `always` outils pour qu’ils produisent une
  demande d’approbation au lieu de s’exécuter.

Les deux ne font que **créer** la demande. Il faut encore que quelqu’un la montre à une personne
et renvoie une réponse. Dans ces exemples, c’est l’appelant qui s’en charge, et la décision
est prise par une petite fonction que vous pouvez tester :

- Elle approuve uniquement si vous saisissez `y` ou `yes`.
- Elle **refuse** toute autre réponse, y compris une ligne vide.
- Elle **refuse** s’il n’y a personne à qui demander (par exemple, si l’entrée est redirigée ou si le
  programme s’exécute dans CI).
- Elle **refuse** une demande qu’elle n’a pas reçue, ou dont le nom de l’outil est manquant ou dont les
  arguments ne sont pas un objet JSON.
- Elle envoie la réponse sous la forme d’un `mcp_approval_response` avec le
  `approval_request_id`correspondant, dans la même conversation (`previous_response_id`).

Python (`approval.py`, version abrégée ; la version complète affiche aussi la raison du refus):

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
> **Ne désactivez pas le stockage des réponses.** L’agent hébergé conserve chaque demande d’approbation en attente afin de pouvoir l’associer à votre réponse. Si l’appelant envoie
> la demande, l’hôte Python ne conserve pas cet état, et votre
> `"store": false`ne peut pas lui être associée. Les exemples ne définissent jamais
> `mcp_approval_response` . `store`.

Learn recommande d’utiliser `require_approval: never` sauf si votre environnement d’exécution peut faire une pause,
recueillir une réponse et reprendre. Ces exemples le peuvent, c’est pourquoi ils conservent
`always`. Comparez cela aux autres ressources du cours sur les approbations :

- Les recommandations sur les approbations dans [Ajouter un LLM à votre client](../../03-GettingStarted/03-llm-client/README.md).
- L’approbation typée dans`yes` la [leçon 5.13](../mcp-foundry-agent-integration/README.md).
- [L’approbation relève de votre agent](../../03-GettingStarted/16-foundry-toolbox/README.md#approval-is-your-agents-job)
  dans la leçon 3.16.
- Le [module de sécurité](../../02-Security/README.md).

## Épingler une version de toolbox

Chaque modification d’une toolbox crée une nouvelle **version**
([gérer les versions de la toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#manage-toolbox-versions)).
La première version devient la version `default_version`de la toolbox. Les versions suivantes ne
sont pas accessibles aux agents tant que vous n’en avez pas
[promu une au rang de version par défaut](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#promote-a-version-to-default).

Une toolbox possède deux points de terminaison
([Obtenir le point de terminaison MCP de la toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#get-the-toolbox-mcp-endpoint)):

| Rôle | Point de terminaison | Comportement |
| --- | --- | --- |
| Consommateur | `{project_endpoint}/toolboxes/{name}/mcp?api-version=v1` | Sert toujours la version actuelle `default_version` |
| Développeur | `{project_endpoint}/toolboxes/{name}/versions/{version}/mcp?api-version=v1` | Sert exactement cette version |

Choisissez celui qui vous convient
([Choisir le point de terminaison de la toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#choose-the-toolbox-endpoint)):

- **Suivre la version par défaut** (Point de terminaison consommateur). La promotion d’une nouvelle version modifie
  les outils de votre agent sans redéploiement. C’est le comportement par défaut des deux exemples.
- **Épingler une version** (point de terminaison développeur). Votre agent conserve les mêmes outils
  jusqu’à ce que vous modifiiez sa configuration. Utilisez cette option pour tester une version avant de la
  promouvoir, ou pour déployer les modifications agent par agent.

Dans l’exemple Python, épinglez une version en définissant `TOOLBOX_ENDPOINT` sur le
point de terminaison développeur ; il est prioritaire sur `TOOLBOX_NAME`. L’exemple .NET
utilise `AddFoundryToolboxes` avec un nom de toolbox, ce qui le connecte au point de terminaison consommateur
et suit la version par défaut.

## Trouver des outils dans une grande toolbox

Lorsqu’une toolbox contient de nombreux outils, envoyer toutes leurs descriptions au modèle
gaspille du contexte et augmente le risque de mauvais choix.
[La recherche d’outils](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search)
résout ce problème. Ajoutez `{"type": "toolbox_search"}` à la toolbox, ou sélectionnez **Recherche
d’outils** dans Foundry Toolkit. Ensuite, `tools/list` masque les outils de la toolbox et
renvoie à la place deux outils auxiliaires
([Fonctionnement de la recherche d’outils](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#how-tool-search-works)):

- `tool_search` prend une requête en langage naturel `query` et un nombre maximal de résultats facultatif `limit`
  (5 par défaut, 10 maximum) et renvoie les définitions des outils les plus pertinents,
  classées avec BM25.
- `call_tool` exécute un outil découvert par son nom.

Learn recommande la recherche d’outils lorsqu’une toolbox contient plus de 10 à 15 outils. Pour faciliter la découverte des outils
importants, définissez `pin` ou `additional_search_text` sur un outil
([Ajuster la découverte des outils](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-search#fine-tune-tool-discovery)).

L’approbation s’applique toujours : la vérification de l’appelant voit le nom de l’outil **réel** et ses
arguments dans la demande d’approbation ; lisez-les attentivement avant d’approuver une
`call_tool` demande. Les exemples ne nécessitent aucune modification de code pour utiliser la recherche d’outils.

## S’authentifier au nom de l’utilisateur

Votre agent s’authentifie toujours auprès de la toolbox avec sa propre identité Entra (vos
informations d’identification de développeur lorsque vous exécutez le programme localement). Certains outils en aval doivent également
savoir **quel utilisateur** effectue la demande, par exemple pour ne lire que les courriels ou les
fichiers de cet utilisateur. Vous configurez cela dans la **connexion de projet**, de l’outil, et non dans le
code de l’agent ([Configurer la délégation utilisateur Microsoft Entra](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#configure-microsoft-entra-user-delegation)).

Choisissez un type d’authentification pour la connexion
([Choisir un type d’authentification](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/configure-user-delegation#choose-an-authentication-type)):

| Type d’authentification | Identité utilisée | Remarques |
| --- | --- | --- |
| `UserEntraToken` | Foundry ou l’identité de l’agent, au nom de l’utilisateur | Utilise le contexte utilisateur de la requête d’agent entrante |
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

*Description textuelle:* l’utilisateur s’authentifie dans l’application cliente, qui envoie la
requête à l’agent hébergé. L’agent appelle la toolbox avec son propre jeton et l’identifiant d’appel de la requête.
La toolbox recherche la connexion de l’outil, obtient un jeton délégué pour cet utilisateur et appelle l’outil en aval. L’outil renvoie
uniquement les données que cet utilisateur est autorisé à voir.
uniquement les données que cet utilisateur est autorisé à voir.

Gardez ces règles à l’esprit :

- Les intégrations d’agents hébergés transmettent à la toolbox l’identifiant d’appel de la requête pour
  vous (l’ `x-agent-foundry-call-id` en-tête). Ne le codez jamais en dur et ne le réutilisez jamais
  pour une autre requête.
- [Les outils OpenAPI ne prennent pas en charge le transfert de l’identité OAuth](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/openapi#understand-limitations),
  même dans une toolbox. Utilisez pour eux une authentification anonyme, par clé ou par identité managée.
  même dans une toolbox. Utilisez pour eux une authentification anonyme, par clé ou par identité managée.
- Testez avec deux utilisateurs différents et vérifiez que chacun ne voit que ses propres données.
  Ne consignez pas les jetons ni les liens de consentement.

Pour en savoir plus sur les concepts, consultez
[Options de délégation utilisateur](https://learn.microsoft.com/en-us/azure/foundry/agents/concepts/user-delegation#user-delegation-options)
et
[Connecter l’agent à la toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/tool-authentication#3-connect-the-agent-to-the-toolbox).

## Fonctionnalités en préversion

Ces fonctionnalités de toolbox sont en **préversion**. Elles peuvent changer et ne sont pas forcément
disponibles dans toutes les régions :

- **Compétences** (**Préversion**):
  [Compétences](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/skills).
- **Connecteurs gérés** (**Préversion**): serveurs MCP gérés reposant sur les
  [espaces de noms de connecteurs](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/connectors).
- **Tâches de longue durée** (**Préversion**):
  [Opérations de longue durée](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/model-context-protocol#long-running-operations-preview).
  Learn associe cette fonctionnalité à la spécification MCP `2025-11-25`. Ce cours
  ne l’a pas testée avec `2026-07-28`; voir
  [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).
- **`AgentOnBehalfOfUser`** authentification (**Préversion**): voir
  [Se connecter pour le compte de l’utilisateur](#sign-in-on-the-users-behalf).

Les exemples ne dépendent d’aucune fonctionnalité en préversion.

## Exécuter les exemples

1. Créez ou réutilisez une toolbox contenant au moins un outil. Pour voir le contrôle d’approbation
   en action, marquez un outil `require_approval=always`. Suivez
   [Obtenir le point de terminaison de la toolbox](../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint)
   dans la leçon 3.16.
2. Suivez le [README Python](python/README.md) ou le
   [README .NET](dotnet/README.md) pour configurer `.env`, démarrer l’agent et exécuter
   l’appelant.
3. Posez une question qui nécessite l’outil soumis à approbation. Répondez d’abord `n` et vérifiez que
   l’outil ne s’exécute pas. Posez à nouveau la question et répondez `y`.
4. Exécutez les tests hors ligne. Ils vérifient les règles d’approbation sans Azure.

## Autres langages

Microsoft maintient des intégrations de toolbox uniquement pour **Python et .NET** ; cette
leçon ne comprend donc pas d’exemples en TypeScript, Java ou Rust. Un autre langage
nécessiterait un client MCP Streamable HTTP simple, sa propre connexion Entra pour
`https://ai.azure.com/.default`, et sa propre implémentation du
contrat d’exécution de l’agent hébergé
([Utiliser une toolbox avec un agent hébergé](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent)).
Des exemples pour d’autres langages sont prévus. Ils attendent d’être testés par rapport à la
spécification MCP `2026-07-28`; suivez leur progression dans
[#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Nettoyer les ressources après utilisation

Supprimez ce que vous avez créé pour arrêter de payer ces ressources. Utilisez
[Azure Developer CLI](https://learn.microsoft.com/en-us/azure/developer/azure-developer-cli/install-azd)
(`azd` version 1.25 ou ultérieure avec l’extension `microsoft.foundry` installée):

1. Arrêtez l’agent local (Ctrl+C) et supprimez votre fichier `.env`
   . Si vous avez exécuté l’hôte Python, vous pouvez également supprimer son dossier d’état local
   (`~/.agentserver/state_stores`, ou le dossier indiqué dans `AGENTSERVER_STATE_ROOT`).
2. Supprimez la toolbox. Son point de terminaison ne fonctionnera plus ensuite :

   ```bash
   azd ai toolbox list
   azd ai toolbox delete <toolbox-name> --force
   ```

   Si la toolbox est déclarée dans votre `azure.yaml`, `azd deploy --all`
   la recrée ; supprimez-la aussi de `azure.yaml` .
3. Supprimez toutes les connexions que vous avez créées uniquement pour cette leçon :

   ```bash
   azd ai connection delete <connection-name> --force
   ```

4. Si `azd` a créé le projet Foundry pour cette leçon, exécutez `azd down` depuis
   ce dossier. Cette commande supprime définitivement le groupe de ressources du projet et
   tout son contenu ; ne l’exécutez donc pas sur un projet partagé. Si vous avez sélectionné
   un projet **existant** , `azd down` laisse en place le projet, son groupe de ressources
   et tout agent hébergé que vous avez déployé ; supprimez séparément ceux dont vous n’avez plus besoin
   . (par exemple, dans le portail Foundry).
5. Si vous avez créé un groupe de ressources uniquement pour cette leçon, vous pouvez le supprimer
   dans le portail Azure à la place.

Voir [Nettoyer les ressources](https://learn.microsoft.com/en-us/azure/foundry/agents/quickstarts/quickstart-toolbox-agent#clean-up-resources).

## Dépannage

| Symptôme | Éléments à vérifier |
| --- | --- |
| L’agent s’arrête avec une erreur de paramètre manquant | Copiez `.env.example` vers `.env` et renseignez toutes les valeurs. |
| Erreur HTTP 401 ou 403 de la toolbox | Reconnectez-vous avec `az login`, puis vérifiez votre rôle sur le projet. Voir [Authentifier l’agent auprès de la toolbox](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#authenticate-the-agent-to-the-toolbox). |
| L’agent démarre mais ne dispose d’aucun outil | Vérifiez `TOOLBOX_NAME` et assurez-vous que la version par défaut contient des outils. Voir [Dépanner la connexion](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/use-toolbox-hosted-agent#troubleshoot-the-connection). |
| Aucune demande d’approbation ne s’affiche | L’outil n’est pas marqué `require_approval=always` dans la version utilisée par votre agent. Vérifiez la version ou épinglez-la. |
| La réponse à la demande d’approbation est rejetée | L’appelant a envoyé la réponse dans une nouvelle conversation ou le stockage était désactivé. Envoyez-la avec `previous_response_id` et ne définissez pas `store` sur `false`. |
| L’appelant refuse sans demander | L’entrée n’est pas interactive (entrée par canal ou CI). Exécutez l’appelant dans un terminal. |
| Autre problème | Consultez [le dépannage de la leçon 3.16](../../03-GettingStarted/16-foundry-toolbox/README.md#troubleshooting) et [Dépannage](https://learn.microsoft.com/en-us/azure/foundry/agents/how-to/tools/toolbox#troubleshoot). N’incluez jamais de jetons dans les demandes d’assistance. |

## Vérifiez votre compréhension

1. Un outil est marqué `require_approval=always`. Qu’est-ce qui empêche un appel non approuvé ?
   *Votre code : l’appelant interroge l’utilisateur et seul un oui explicite approuve l’appel.
   Le point de terminaison de la toolbox ne bloque pas l’appel.*
2. Votre appelant s’exécute en CI sans terminal. Que doit faire le contrôle d’approbation ?
   *Refuser l’appel.*
3. Vous avez créé la version 3 d’une toolbox, mais les agents utilisent toujours la version 2. Pourquoi ?
   *La version 3 n’est pas définie par défaut. Définissez-la par défaut ou épinglez les agents au
   point de terminaison de développement de la version 3.*
4. Quand faut-il activer la recherche d’outils ? *Lorsqu’une toolbox contient de nombreux outils (Learn
   suggère plus de 10 à 15 outils).*

## Résumé et étape suivante

Vous avez exécuté un agent hébergé qui obtient ses outils d’une toolbox Foundry, et vous
avez ajouté un contrôle d’approbation dans votre propre code, car la toolbox ne fait pas respecter
`require_approval`. Vous avez également vu comment épingler des versions, effectuer des recherches dans de grandes toolboxes,
et vous connecter pour le compte d’un utilisateur. Pensez à [nettoyer les ressources](#clean-up-when-you-finish),
puis revenez à la [vue d’ensemble des sujets avancés](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->