# Découvrir n'est pas la même chose que faire confiance en Python

> Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Validez une liste d'un registre local, épinglez les définitions des outils qu'une personne a approuvées,
et conservez la sortie des outils sous forme de données citées. Consultez d'abord la [présentation du labo](../../README.md)
.

## Prérequis et configuration

Utilisez Python 3.13.17. Dans ce répertoire :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Sur macOS/Linux, activez plutôt avec `source .venv/bin/activate`. La seule
épingle est MCP SDK 2.3.0. La vérification du schéma utilise `jsonschema`, que le SDK
installe déjà.

## Exécution

```powershell
python -W error client.py
```

Le client valide les trois listes dans `fixtures`, démarre `server.py` trois fois avec
stdio, et affiche un rapport JSON. Comparez-le à la
[sortie attendue](../../README.md#run-the-lab).

L'option facultative est Beta. Chaque exécution démarre le fixture sur un
port `127.0.0.1` libre, puis l'arrête :

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Fichiers

| Fichier | Rôle |
| --- | --- |
| `trust_gate.py` | Validation de la liste, rapprochement des paquets, liste d'autorisation indexée par origine, hachage des définitions, contrôle des outils et sortie citée |
| `server.py` | Le fixture `MCPServer`. Exécutez-le avec `--variant trusted` ou `--variant changed` via stdio. Pour l'option facultative, `loopback_http` le sert sur `127.0.0.1` avec un AI Catalog et une Server Card. |
| `client.py` | Le parcours en trois exécutions |
| `server_card.py` | Récupération et validation de la carte de l'option Beta, et comparaison avec `server/discover` |
| `server_card_elective.py` | Exécute l'option facultative pour une variante de carte |
| `skill_gate.py` | Le contrôle côté hôte de l'option Skills : vérifications du manifeste, approbations liées à l'origine, lectures vérifiées à la demande et autorisations `allowed-tools` |
| `fixtures/skills.json` | Trois instantanés `skills/list` enregistrés : de confiance, avec un fichier ajouté et avec une description modifiée |
| `test_discover_vs_trust.py` | Les 37 tests hors ligne |
| `fixtures/` | Une liste valide, une invalide, une avec un espace de noms incorrect, et les métadonnées du paquet local avec son marqueur `mcp-name` |
| `schema/` | Les schémas épinglés du registre et de Server Card, leurs licences, et [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) avec les URL, les commits et les hachages SHA-256 |

## Vérifier

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Attendez-vous à 37 tests réussis. Vous pouvez aussi les exécuter avec
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

Les tests n'utilisent aucun réseau en dehors de `127.0.0.1` et aucun identifiant, et le fixture
n'écrit jamais quoi que ce soit. La plupart se connectent à un serveur en processus. Les tests de l'option facultative
démarrent le fixture HTTP sur un port loopback libre, et les tests des scripts documentés
exécutent `client.py` et `server_card_elective.py` comme sous-processus, avec
les avertissements traités comme des erreurs.

| Classe de test | Ce qu'elle démontre |
| --- | --- |
| `ListingTests` | La liste valide passe. La liste invalide échoue à la validation du schéma épinglé, et la liste avec un espace de noms incorrect échoue sur l'espace de noms et la propriété. Les espaces de noms ressemblants, les incompatibilités de paquets, les marqueurs npm ou OCI incorrects, les plages de versions et les octets de schéma modifiés sont refusés. |
| `DiscoveryIsNotPermissionTests` | Un outil découvert ne peut pas être appelé tant qu'il ne figure pas sur la liste d'autorisation. `readOnlyHint` n'accorde pas l'approbation. L'approbation dépend de l'origine configurée, et non de `serverInfo`. |
| `ToolPoisoningTests` | Une définition inchangée est acceptée. Une description modifiée, un nouvel outil ou une modification limitée aux annotations sont bloqués jusqu'à l'approbation d'une personne. Les changements de sortie et le texte injecté restent des données citées avec leur origine. |
| `ServerCardElectiveTests` | Option Beta : une carte exacte correspond à `server/discover` et n'accorde rien, une carte divergente est écartée au profit de `server/discover`, une carte invalide échoue à la validation du schéma, le HTTP simple hors loopback est refusé, et une entrée de catalogue doit comporter exactement l'un de `url` ou `data`. |
| `DocumentedScriptsTests` | Les deux scripts s'exécutent avec `-W error`, n'écrivent rien sur stderr et affichent les résultats clés. |

Retournez à la [présentation du labo](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->