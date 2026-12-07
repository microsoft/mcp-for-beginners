# Exemple .NET : agent hébergé avec Foundry Toolbox

**Facultatif – cloud requis.** Cet exemple fait partie de
[la leçon 5.18](../README.md), qui ne fait pas partie du parcours gratuit pour débutants.

> [!WARNING]
> **Azure requis (ressources payantes).** Vous avez besoin d’un abonnement Azure, d’un
> projet Microsoft Foundry avec une boîte à outils et d’un modèle déployé. Ces
> ressources peuvent entraîner des frais tant qu’elles existent. Suivez les instructions de
> [Nettoyage](#clean-up) une fois terminé.

<!-- Separate callouts. -->

> Cette leçon cible [la spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Précision concernant le point de terminaison hébergé :** Cette cible s’applique au code local
et aux outils de ce cours, et non au point de terminaison Foundry Toolbox hébergé. Cet exemple ne
garantit pas quelle révision MCP ce point de terminaison utilise. Lisez la mise en garde dans
[la leçon 5.18](../README.md) avant de vous fier à un comportement `2026-07-28`, et
suivez la progression dans [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Contenu

| Projet | Objectif |
| --- | --- |
| [`HostedAgent`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/HostedAgent/Program.cs) | Agent hébergé sur `http://localhost:8088`. Récupère ses outils depuis une boîte à outils avec `AddFoundryToolboxes`. |
| [`Caller`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/Program.cs) | Envoie une question à l’agent et vous demande confirmation avant d’exécuter tout outil nécessitant une approbation. |
| [`Caller/ApprovalGate.cs`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/Caller/ApprovalGate.cs) | La vérification d’approbation. Aucune dépendance de package, donc facile à tester. |
| [`tests`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/tests/Program.cs) | Tests rapides hors ligne de la vérification d’approbation. Azure n’est pas nécessaire. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/dotnet/.env.example) | Modèle pour vos paramètres. Copiez-le dans `.env` ; ne validez jamais `.env`. |

`HostedAgent` utilise `Microsoft.Agents.AI.Foundry` et
`Microsoft.Agents.AI.Foundry.Hosting` `1.28.0-preview.261106.1`, qui sont des
packages préliminaires.

## Prérequis

- [Kit de développement logiciel .NET 10](https://dotnet.microsoft.com/download/dotnet/10.0).
- Un abonnement Azure, un projet Foundry, un modèle de conversation déployé et une
  boîte à outils. Pour la démonstration d’approbation, définissez un outil de la boîte à outils comme
  `require_approval=always`. Consultez
  [Obtenir le point de terminaison de la boîte à outils](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- L’[interface de ligne de commande Azure](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  connectée avec `az login`, avec accès au projet.

## Configuration

Exécutez ces commandes depuis le dossier `dotnet` :

```bash
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Modifiez `.env` et définissez :

- `FOUNDRY_PROJECT_ENDPOINT` : le point de terminaison de votre projet,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `FOUNDRY_MODEL` : le nom de déploiement de votre modèle.
- `TOOLBOX_NAME` : le nom de votre boîte à outils.

L’agent s’arrête avec une erreur si l’une de ces valeurs manque. `AddFoundryToolboxes`
se connecte au point de terminaison consommateur de la boîte à outils ; cet exemple utilise donc toujours la
version par défaut de la boîte à outils. Pour utiliser une nouvelle version, promouvez-la ; consultez
[Épingler une version de boîte à outils](../README.md#pin-a-toolbox-version).

## Exécuter les tests hors ligne

```bash
dotnet run --project tests
```

L’exécution affiche `PASS` pour chaque vérification et se termine avec un code différent de zéro si l’une
des vérifications échoue.

## Exécuter l’agent et le client

1. Démarrez l’agent hébergé dans un terminal :

   ```bash
   dotnet run --project HostedAgent
   ```

2. Dans un deuxième terminal, posez une question qui nécessite votre outil d’approbation :

   ```bash
   dotnet run --project Caller -- "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Lorsque l’agent veut utiliser un outil nécessitant une approbation, le client affiche le nom
   de l’outil et ses arguments, puis vous demande `Approve this MCP tool call? (y/N):`. Saisissez `n`
   (ou appuyez sur Entrée) et vérifiez que l’outil ne s’exécute pas. Relancez le client
   et saisissez `y` pour l’autoriser à s’exécuter.

Si vous redirigez l’entrée vers le client, celui-ci refuse chaque demande d’approbation
sans poser de question. Le client n’envoie jamais `"store": false`, car l’hôte a besoin
d’un état stocké pour associer votre réponse à sa demande. Consultez
[L’approbation relève de votre code](../README.md#approval-is-your-codes-job).

## Nettoyage

1. Arrêtez l’agent avec Ctrl+C et supprimez `.env`.
2. Supprimez la boîte à outils et toutes les autres ressources que vous avez créées. Suivez les instructions de
   [Nettoyage une fois terminé](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->