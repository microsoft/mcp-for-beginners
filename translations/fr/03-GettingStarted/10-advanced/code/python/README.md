# Enregistrer des outils Python avec des schémas

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Exécutez un serveur Python de bas niveau qui décrit et valide les arguments d'un outil.
Un schéma décrit les noms et les types d'arguments attendus.

## Ce que vous apprendrez

Enregistrer un outil avec un schéma et l'appeler depuis un client MCP.

## Prérequis

Utilisez CPython **3.13.17** et **mcp==2.3.0**.

## Configuration et exécution

Depuis ce répertoire :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

Sur macOS ou Linux, activez l'environnement avec `source .venv/bin/activate`.
Le client lance le serveur stdio de bas niveau et appelle `add(5, 3)`.
La sortie répertorie l'outil `add` et le contenu du résultat contient `8.0`.

## Ce que vous apprenez

`tools/schema.py` définit le modèle d'entrée à l'aide de Pydantic, une bibliothèque Python de validation
des données ;
`tools/add.py` associe le schéma à son gestionnaire. Le serveur annonce le
`model_json_schema()` complet au lieu de reconstruire manuellement un schéma avec perte d'informations.
Il enregistre les gestionnaires SDK `on_*` et renvoie des erreurs d'outil pour les entrées non valides.

Exécutez les [tests Python partagés](../../../tests/python/README.md) depuis la racine du
dépôt. Ils vérifient la découverte, les appels valides et non valides, la stabilité de la liste
et l'exécution du client en dehors de ce répertoire.

Modèle source : [guide officiel du serveur de bas niveau](https://py.sdk.modelcontextprotocol.io/advanced/low-level-server/).

## Dépannage

Si Python ne parvient pas à importer `mcp` ou `pydantic`, activez l'environnement virtuel et
relancez `python -m pip install -r requirements.txt` depuis ce répertoire.

## Vérifiez votre compréhension

Pourquoi fournir un schéma d'entrée complet ? Il indique aux clients quels arguments l'outil
accepte et permet la validation.

## Résumé

Le serveur valide les arguments de l'outil par rapport à un schéma et traite chaque appel.

## Et ensuite

Revenez à la [leçon sur les serveurs avancés](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->