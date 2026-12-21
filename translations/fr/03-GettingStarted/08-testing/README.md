# Tests et débogage

Cette leçon porte sur la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Niveau :** Intermédiaire. **Durée estimée :** 45–90 minutes, hors configuration.
**Prérequis :** [Inspector](../13-mcp-inspector/README.md) et l’étape de sécurité
décrite dans [le parcours d’apprentissage](../README.md#your-learning-path).

**Parcours :**
[Précédent : Entra](../../05-AdvancedTopics/mcp-security-entra/README.md) |
[Suivant : Déploiement](../09-deployment/README.md).

Avant de commencer à tester votre serveur MCP, il est important de comprendre les outils disponibles et les bonnes pratiques de débogage. Des tests efficaces garantissent que votre serveur se comporte comme prévu et vous aident à identifier et à résoudre rapidement les problèmes. La section suivante présente les approches recommandées pour valider votre implémentation MCP.

## Vue d’ensemble

Cette leçon explique comment choisir la bonne approche de test et l’outil de test le plus efficace.

La [barrière de validation amont épinglée](../../.github/conformance/README.md) teste maintenant
les deux rôles : 37 scénarios serveur obligatoires et 32 scénarios client obligatoires du SDK Python,
avec des contrôles négatifs et des preuves réseau conservées. Une
tâche serveur tenant compte de la référence signale toujours ses échecs connus ; elle ne constitue pas une
validation de conformité sans échec. La barrière client n’a aucune référence d’échec, et son exception documentée
concernant les anciens mocks ne constitue pas une preuve réseau de juillet.

## Objectifs d’apprentissage

À la fin de cette leçon, vous serez en mesure de :

- Décrire différentes approches de test.
- Utiliser différents outils pour tester efficacement votre code.


## Tester les serveurs MCP

MCP fournit des outils pour vous aider à tester et à déboguer vos serveurs :

- **MCP Inspector** : un outil en ligne de commande qui peut être exécuté comme outil CLI ou comme outil visuel.
- **Tests manuels** : vous pouvez utiliser un outil comme curl pour envoyer des requêtes web, mais tout outil capable d’exécuter des requêtes HTTP convient.
- **Tests unitaires** : vous pouvez utiliser le framework de test de votre choix pour tester les fonctionnalités du serveur et du client.

### Utiliser MCP Inspector

Inspector est conçu avec Node.js. La commande `npx` peut télécharger un paquet
s’il n’est pas déjà disponible localement ; npm peut mettre en cache le paquet téléchargé.

[MCP Inspector](https://github.com/modelcontextprotocol/inspector) vous aide à :

- **Découvrir les fonctionnalités du serveur** : détecter automatiquement les ressources, outils et invites disponibles
- **Tester l’exécution des outils** : essayer différents paramètres et voir les réponses en temps réel
- **Afficher les métadonnées du serveur** : examiner les informations, schémas et configurations du serveur

Compilez le [premier serveur TypeScript](../01-first-server/solution/typescript/README.md)
et exécutez la commande suivante depuis son répertoire :

```bash
npx @modelcontextprotocol/inspector@2.18.0 node build/index.js
```

La commande démarre Inspector et le serveur local sélectionné. Suivez le
lien affiché vers l’interface web, sélectionnez l’ère de protocole moderne, puis
connectez-vous pour examiner les outils, ressources et invites du serveur.

L’image suivante montre Inspector 0.10.2 avant la connexion à un serveur local ;
l’interface actuelle peut être différente.

![Ancienne version d’Inspector montrant un serveur Node stdio déconnecté.](../../../../translated_images/fr/connect.141db0b2bd05f096.webp)

Vous pouvez également exécuter cet outil en mode CLI ; dans ce cas, ajoutez l’attribut `--cli`. Voici un exemple d’exécution de l’outil en mode « CLI », qui répertorie tous les outils du serveur :

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/index.js --protocol-era modern --method tools/list
```

Si votre registre npm ne trouve pas Inspector 2.18.0, utilisez les
[instructions de compilation à partir des sources](../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/inspector/README.md#build-the-official-cli)
pour une solution de remplacement réservée à la CLI.

### Tests manuels

En plus d’exécuter l’outil Inspector pour tester les fonctionnalités du serveur, une autre approche similaire consiste à exécuter un client capable d’utiliser HTTP, comme curl par exemple.

Les requêtes HTTP modernes sont indépendantes. Il n’y a pas d’échange d’initialisation ni
d’identifiant de session de protocole. Démarrez le [serveur TypeScript de base authentifié](../11-simple-auth/code/basic/typescript/README.md)
sur `http://127.0.0.1:8000/mcp`, en définissant `MCP_TOKEN` sur un
secret généré localement dans les deux shells. L’exemple Bash suivant utilise curl ; dans PowerShell,
utilisez `curl.exe` et la syntaxe correspondante pour les variables d’environnement.

```bash
# Discovery, including the mandatory per-request metadata.
curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: server/discover" \
  -d '{"jsonrpc":"2.0","id":1,"method":"server/discover","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/list" \
  -d '{"jsonrpc":"2.0","id":2,"method":"tools/list","params":{"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'

curl --fail-with-body http://127.0.0.1:8000/mcp \
  -H "Authorization: Bearer $MCP_TOKEN" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "MCP-Protocol-Version: 2026-07-28" \
  -H "Mcp-Method: tools/call" \
  -H "Mcp-Name: get-current-time" \
  -d '{"jsonrpc":"2.0","id":3,"method":"tools/call","params":{"name":"get-current-time","arguments":{},"_meta":{"io.modelcontextprotocol/protocolVersion":"2026-07-28","io.modelcontextprotocol/clientCapabilities":{},"io.modelcontextprotocol/clientInfo":{"name":"curl","version":"1.0.0"}}}}'
```

Les résultats réseau réussis contiennent `resultType: "complete"`. La découverte et les listes
comprennent aussi des métadonnées de cache telles que `ttlMs` et `cacheScope`. Les méthodes pratiques d’Inspector et des SDK
peuvent normaliser ces champs et les supprimer : examinez les réponses brutes
pour valider le contrat réseau. Les révisions non prises en charge renvoient l’erreur
`-32022`. Les identifiants manquants renvoient HTTP 401 ; les hôtes et origines rejetés
renvoient 403. L’exemple n’expose pas de flux GET autonome.

Utilisez la [suite de protocoles automatisée JS/TS](../tests/javascript/README.md) pour
vérifier ces contrats de manière reproductible, sans identifiants cloud.

### Tests unitaires

Créez des tests unitaires pour vos outils et ressources afin de vous assurer qu’ils fonctionnent comme prévu. Voici un exemple de code de test.
Installez les [dépendances partagées pour les tests Python](../tests/python/README.md),
enregistrez cet exemple sous le nom `test_example.py`, puis exécutez-le dans le même environnement :

```sh
python -m pytest -q test_example.py
```

Une exécution réussie signale un test.

```python
from mcp.types import DiscoverResult
import pytest
from mcp import Client
from mcp.server import MCPServer

@pytest.fixture
def anyio_backend():
    return "asyncio"

@pytest.mark.anyio
async def test_modern_tools():
    server = MCPServer("test")

    @server.tool()
    def add(a: int, b: int) -> int:
        return a + b

    async with Client(server, mode="2026-07-28") as client:
        discovery = DiscoverResult.model_validate(await client.session.send_discover("2026-07-28"))
        client.session.adopt(discovery)
        assert "2026-07-28" in discovery.supported_versions
        first = await client.list_tools()
        second = await client.list_tools()
        assert [tool.name for tool in first.tools] == ["add"]
        assert first.model_dump() == second.model_dump()
        result = await client.call_tool("add", {"a": 2, "b": 3})
        assert not result.is_error
        assert result.structured_content == {"result": 5}
        assert (await client.call_tool("add", {"a": "invalid", "b": 3})).is_error
```

Le code précédent effectue les opérations suivantes :

- Utilise le framework pytest, qui permet de créer des tests sous forme de fonctions et d’employer des assertions.
- Crée un serveur MCP avec un outil `add`.
- Utilise l’instruction `assert` pour vérifier que certaines conditions sont remplies.

Pour plus d’exemples, consultez les [tests des méthodes de liste du SDK Python](https://github.com/modelcontextprotocol/python-sdk/blob/main/tests/client/test_list_methods_cursor.py).

À partir du fichier ci-dessus, vous pouvez tester votre propre serveur pour vérifier que ses fonctionnalités sont créées comme il se doit.

Tous les principaux SDK proposent des sections de test similaires ; vous pouvez donc adapter ces exemples à l’environnement d’exécution de votre choix.

### Trois outils, trois questions

Un résultat positif obtenu avec un outil ne répond pas à la question posée par un autre outil :

| Élément de preuve | Question à laquelle cela répond | Ce que cela ne prouve pas |
| --- | --- | --- |
| Un appel réussi dans Inspector 2.18.0 | Ce client peut-il joindre ce serveur et obtenir un résultat une fois ? | Quelle révision du protocole a été exécutée, ou comment le serveur gère les entrées incorrectes |
| Une restauration de package | La version épinglée du SDK s’est-elle installée ? | Que le code utilise l’API moderne ou négocie `2026-07-28` |
| Un scénario de conformité en amont réussi | Le serveur respecte-t-il une exigence précise de la spécification ? | Que vos outils sont corrects, ou que les scénarios que vous n’avez pas exécutés réussissent |

Ce dépôt exécute une barrière de validation de conformité amont épinglée dans CI. Le
[guide de la barrière de validation de conformité](../../.github/conformance/README.md) indique la version
exacte du paquet, le commit et les scénarios, et inclut un serveur volontairement défectueux
qui doit faire échouer la tâche. Prenez-le comme modèle pour votre propre CI : épinglez la
suite, consignez les scénarios exécutés et conservez un cas négatif.

## Vérifiez votre compréhension

Pourquoi tester un argument d’outil invalide ? Cela permet de vérifier qu’une entrée invalide produit une
erreur au lieu d’être interprétée comme un résultat réussi.

## Résumé

Utilisez Inspector pour l’exploration interactive, HTTP brut pour les détails réseau et
les tests automatisés pour des vérifications reproductibles.

## Exemples 

- [Calculatrice Java](../samples/java/calculator/README.md)
- [Calculatrice .NET](../samples/csharp/README.md)
- [Calculatrice JavaScript](../samples/javascript/README.md)
- [Calculatrice TypeScript](../samples/typescript/README.md)
- [Calculatrice Python](../samples/python/README.md)

## Ressources supplémentaires

- [SDK Python](https://github.com/modelcontextprotocol/python-sdk)

## Et ensuite

- Suivant : [Déploiement](../09-deployment/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->