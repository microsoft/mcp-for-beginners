# Exemple Python : agent hébergé avec Foundry Toolbox

**Facultatif – cloud requis.** Cet exemple fait partie de
[la leçon 5.18](../README.md), qui ne fait pas partie du parcours gratuit pour débutants.

> [!WARNING]
> **Azure requis (ressources payantes).** Vous avez besoin d’un abonnement Azure, d’un
> projet Microsoft Foundry avec une toolbox et d’un modèle déployé. Ces
> ressources peuvent engendrer des frais tant qu’elles existent. Suivez les instructions de
> [Nettoyage](#clean-up) lorsque vous avez terminé.

<!-- Separate callouts. -->

> Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Réserve concernant le point de terminaison hébergé :** Cette cible s’applique au code local
et aux outils de ce cours, et non au point de terminaison Foundry Toolbox hébergé. Cet exemple ne
@@ atteste pas la révision MCP prise en charge par ce point de terminaison. Lisez la réserve dans
[la leçon 5.18](../README.md) avant de vous fier à un comportement `2026-07-28`, et
suivez les progrès dans [#1334](https://github.com/microsoft/mcp-for-beginners/issues/1334).

## Contenu

| Fichier | Utilité |
| --- | --- |
| [`main.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/main.py) | Agent hébergé sur `http://localhost:8088`. Récupère ses outils depuis une toolbox avec `FoundryToolbox`. |
| [`caller.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/caller.py) | Envoie une question à l’agent et vous demande votre accord avant d’exécuter tout outil nécessitant une approbation. |
| [`approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/approval.py) | Vérification de l’approbation : bibliothèque standard uniquement, donc facile à tester. |
| [`tests/test_approval.py`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/tests/test_approval.py) | Tests hors ligne de la vérification de l’approbation. Azure n’est pas nécessaire. |
| [`.env.example`](../../../../../05-AdvancedTopics/mcp-foundry-toolbox/python/.env.example) | Modèle pour vos paramètres. Copiez-le vers `.env` ; ne validez jamais `.env`. |

## Prérequis

- Python 3.13 ou version ultérieure.
- Un abonnement Azure, un projet Foundry, un modèle de chat déployé et une
  toolbox. Pour la démonstration d’approbation, marquez un outil de la toolbox
  `require_approval=always`. Consultez
  [Obtenir le point de terminaison de la toolbox](../../../03-GettingStarted/16-foundry-toolbox/README.md#get-the-toolbox-endpoint).
- L’[Azure CLI](https://learn.microsoft.com/en-us/cli/azure/install-azure-cli)
  connecté avec `az login` et ayant accès au projet.

## Configuration

Exécutez ces commandes depuis le dossier `python` :

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # Windows PowerShell: Copy-Item .env.example .env
```

Modifiez `.env` et définissez :

- `FOUNDRY_PROJECT_ENDPOINT` : le point de terminaison de votre projet,
  `https://<resource>.services.ai.azure.com/api/projects/<project>`.
- `AZURE_AI_MODEL_DEPLOYMENT_NAME` : le nom du déploiement de votre modèle.
- `TOOLBOX_NAME` : le nom de votre toolbox. L’agent utilise la version par défaut
  de la toolbox.
- Facultatif `TOOLBOX_ENDPOINT` : définissez-le sur un point de terminaison versionné
  (`.../toolboxes/<name>/versions/<version>/mcp?api-version=v1`) pour épingler une
  version. Il a priorité sur `TOOLBOX_NAME`.

## Exécuter les tests hors ligne

Ces tests vérifient les règles d’approbation sans Azure :

```bash
python -m pytest -q
```

## Exécuter l’agent et le programme appelant

1. Démarrez l’agent hébergé dans un terminal :

   ```bash
   python main.py
   ```

2. Dans un deuxième terminal (avec le même environnement virtuel activé), posez une
   question qui nécessite votre outil d’approbation :

   ```bash
   python caller.py "Use the toolbox to answer: what's on my calendar today?"
   ```

3. Lorsque l’agent veut utiliser un outil nécessitant une approbation, le programme appelant affiche le nom de l’outil
   et ses arguments, puis vous demande `Approve this MCP tool call? (y/N):`. Saisissez `n`
   (ou appuyez sur Entrée) et vérifiez que l’outil ne s’exécute pas. Relancez le programme appelant
   et saisissez `y` pour autoriser son exécution.

Si vous transmettez des entrées au programme appelant par un tube ou l’exécutez sans terminal, il refuse chaque
demande d’approbation sans poser de question. Le programme appelant n’envoie jamais `"store": false`,
car l’hôte a besoin d’un état enregistré pour associer votre réponse à sa demande. Consultez
[L’approbation relève de votre code](../README.md#approval-is-your-codes-job).

## Nettoyage

1. Arrêtez l’agent avec Ctrl+C, supprimez `.env`, et
   désactivez puis supprimez `.venv` si vous n’en avez pas besoin.
2. Supprimez la toolbox et toutes les autres ressources que vous avez créées. Suivez les instructions de
   [Nettoyage une fois terminé](../README.md#clean-up-when-you-finish).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->