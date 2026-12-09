# Concevoir des outils en Python

> Cette leçon vise la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Créez un bureau de gestion des commandes dont un modèle peut choisir les outils
et qu’un client peut vérifier avant de leur faire confiance. Lisez d’abord la [présentation de la leçon](../../README.md).

## Prérequis et configuration

Utilisez Python 3.13.17. Dans ce répertoire :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Sur macOS/Linux, activez plutôt avec `source .venv/bin/activate`.
`requirements.txt` fixe la version du SDK MCP à 2.3.0, ainsi que les versions de Pydantic et de `jsonschema`
qu’il résout, afin que les schémas générés et les hachages dans
`tool_pins.json` restent stables.

## Exécuter

```powershell
python -W error demo.py
python pin_tools.py --check
```

La démo se connecte à `server.py` et `untrusted_server.py` en processus et affiche
un rapport JSON. Comparez-le à la [sortie attendue](../../README.md#run-the-lab).
La vérification des versions fixées affiche `All 4 tool definitions match their pins.` et se termine avec
le code 0. Elle se termine avec le code 1 si la définition d’un outil ou l’ordre des outils a changé.

Pour exécuter le bureau de gestion des commandes via stdio, par exemple avec MCP Inspector, utilisez :

```powershell
python server.py
```

Si vous modifiez volontairement le nom, le titre, la description, les schémas ou les annotations d’un outil,
vérifiez la nouvelle définition, puis exécutez `python pin_tools.py` pour réécrire
`tool_pins.json`.

## Vérifier

```powershell
python -W error -m unittest -v test_tool_design
```

Attendez-vous à 37 tests réussis. La plupart se connectent directement à un serveur en processus. Un
test lance `server.py` deux fois comme sous-processus stdio pour vérifier que la liste des outils est
identique après un redémarrage. Le test réseau bloque les recherches DNS, les
connexions par socket hors boucle locale et les récupérations d’URL pendant qu’il vérifie les valeurs `$ref` distantes.

Si `pytest` est installé, il exécute la même suite :

```powershell
python -m pytest -q test_tool_design.py
```

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->