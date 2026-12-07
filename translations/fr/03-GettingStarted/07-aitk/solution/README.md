
# 📘 Solution de l’exercice : étendre votre serveur MCP de calculatrice avec un outil de racine carrée

Cette leçon porte sur la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Commencez par terminer l’[exercice Foundry Toolkit](../README.md). Le
fragment Python ci-dessous étend un serveur de calculatrice ; ce n’est pas une application
complète tant que vous n’avez pas ajouté de bloc de démarrage.

## Ce que vous apprendrez

Enregistrer un outil de racine carrée et gérer les nombres négatifs.

## Prérequis

Utilisez Python 3.13.17 et l’environnement décrit dans la
[configuration de la calculatrice Python](../../samples/python/README.md).

## Présentation
Dans cet exercice, vous avez amélioré votre serveur MCP de calculatrice en ajoutant un nouvel outil qui calcule la racine carrée d’un nombre. Cet ajout permet à votre agent IA de traiter des requêtes mathématiques plus avancées, telles que « Quelle est la racine carrée de 16 ? » ou « Calcule √49 », à l’aide de requêtes en langage naturel.

## 🛠️ Implémentation de l’outil de racine carrée
Pour ajouter cette fonctionnalité, vous avez défini une nouvelle fonction d’outil dans votre fichier server.py. Voici l’implémentation :

```python
"""
Sample MCP Calculator Server implementation in Python.

This module demonstrates how to create a simple MCP server with calculator tools
that can perform basic arithmetic operations (add, subtract, multiply, divide).
"""

from mcp.server import MCPServer
from mcp.server.mcpserver.exceptions import ToolError
import math

server = MCPServer("calculator")

@server.tool()
def add(a: float, b: float) -> float:
    """Add two numbers together and return the result."""
    return a + b

@server.tool()
def subtract(a: float, b: float) -> float:
    """Subtract b from a and return the result."""
    return a - b

@server.tool()
def multiply(a: float, b: float) -> float:
    """Multiply two numbers together and return the result."""
    return a * b

@server.tool()
def divide(a: float, b: float) -> float:
    """
    Divide a by b and return the result.

    Raises:
        ToolError: If b is zero
    """
    if b == 0:
        raise ToolError("Cannot divide by zero")
    return a / b

@server.tool()
def sqrt(a: float) -> float:
    """
    Return the square root of a.

    Raises:
        ToolError: If a is negative.
    """
    if a < 0:
        raise ToolError("Cannot compute the square root of a negative number.")
    return math.sqrt(a)
```

Pour exécuter cet exemple en tant que serveur stdio, enregistrez le code sous le nom `server.py` et ajoutez :

```python
if __name__ == "__main__":
    server.run()
```

Utilisez la [configuration de la calculatrice Python](../../samples/python/README.md) pour créer un
environnement virtuel et installer le SDK dont la version est spécifiée. Lancez `python server.py` depuis
le répertoire contenant votre fichier. Il attend un client MCP sur l’entrée
standard ; il n’ouvre pas de page Web.

## 🔍 Fonctionnement

- **Importer le module `math`** : pour effectuer des opérations mathématiques allant au-delà de l’arithmétique de base, Python fournit le module intégré `math`. Ce module comprend diverses fonctions et constantes mathématiques. En l’important avec `import math`, vous accédez à des fonctions comme `math.sqrt()`, qui calcule la racine carrée d’un nombre.
- **Définition de la fonction** : le décorateur `@server.tool()` enregistre la fonction `sqrt` comme un outil accessible à votre agent IA.
- **Paramètre d’entrée** : la fonction accepte un seul argument `a` de type `float`.
- **Gestion des erreurs** : si `a` est négatif, la fonction déclenche une exception `ToolError`
  au lieu d’appeler `math.sqrt()` avec une valeur non prise en charge. Examinez le
  résultat de l’outil dans votre client pour voir comment l’erreur est présentée.
- **Valeur de retour** : pour les entrées non négatives, la fonction renvoie la racine carrée de `a` à l’aide de la méthode intégrée `math.sqrt()` de Python.

## 🔄 Redémarrer le serveur
Après avoir ajouté le nouvel outil `sqrt`, il est essentiel de redémarrer votre serveur MCP pour que l’agent reconnaisse la nouvelle fonctionnalité et puisse l’utiliser.

## 💬 Exemples de requêtes pour tester le nouvel outil
Voici quelques requêtes en langage naturel que vous pouvez utiliser pour tester la fonctionnalité de racine carrée :

- « Quelle est la racine carrée de 25 ? »
- « Calcule la racine carrée de 81. »
- « Trouve la racine carrée de 0. »
- « Quelle est la racine carrée de 2,25 ? »

L’agent peut choisir d’appeler `sqrt` ; examinez les détails de l’appel de l’outil pour le vérifier.
Par exemple, `sqrt(25)` renvoie `5.0` ; une entrée négative déclenche `ToolError`.

## Dépannage

Si le client ne voit pas `sqrt`, redémarrez le serveur après avoir enregistré vos modifications
et vérifiez que le client lance la version mise à jour de `server.py`.

## Vérifiez votre compréhension

Que se passe-t-il si `sqrt` reçoit un nombre négatif ? Il déclenche `ToolError`
au lieu de renvoyer un résultat numérique.

## ✅ Résumé
En terminant cet exercice, vous avez :

- Étendu votre serveur MCP de calculatrice avec un nouvel outil `sqrt`.
- Permis à votre agent IA d’effectuer des calculs de racines carrées à partir de requêtes en langage naturel.
- Appris à ajouter de nouveaux outils et à redémarrer le serveur pour intégrer des fonctionnalités supplémentaires.

N’hésitez pas à poursuivre vos expérimentations en ajoutant d’autres outils mathématiques, comme des fonctions d’exponentiation ou logarithmiques, pour continuer à améliorer les capacités de votre agent !

## Et ensuite

Retournez à la [leçon Foundry Toolkit](../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->