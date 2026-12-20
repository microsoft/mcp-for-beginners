# Exercice facultatif : recherche de code locale via stdio

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Utilisez CPython **3.13.17** et **mcp==2.3.0**, comme dans la
[configuration du client Python](../README.md). Vous aurez également besoin de Git.

Créez un dépôt Git jetable, sélectionnez-le explicitement et utilisez un client
MCP pour découvrir et appeler un outil de recherche local. Aucun compte cloud n'est nécessaire.
Après l'installation de la dépendance épinglée, l'exercice ne nécessite pas d'accès réseau.

## Préparer un dépôt jetable

Depuis ce répertoire, choisissez un **nouveau dossier vide** . Ces exemples créent un
dossier nommé `lookup-fixture` dans votre répertoire temporaire système et copient
uniquement l'exemple fourni dedans. Si ce chemin existe déjà, choisissez-en un autre.

PowerShell :

```powershell
$env:LOOKUP_REPO = Join-Path $env:TEMP "lookup-fixture"
New-Item -ItemType Directory -Path $env:LOOKUP_REPO -ErrorAction Stop
git init $env:LOOKUP_REPO
Copy-Item fixture\example.py $env:LOOKUP_REPO
python client.py
```

macOS ou Linux :

```bash
export LOOKUP_REPO="$(mktemp -d)"
git init "$LOOKUP_REPO"
cp fixture/example.py "$LOOKUP_REPO/"
python client.py
```

Le client lance `server.py` avec le répertoire sélectionné, envoie un vrai
`server/discover`, répertorie `find_symbol`et l'appelle pour `parse_config`. Le
résultat indique sa définition à la ligne 1 et un appel à la ligne 6 dans
`load_config`Essayez de modifier le dépôt jetable `example.py` et de relancer le client.
Une fois terminé, supprimez uniquement le dossier jetable que vous avez créé.

## Comprendre les limites

- Sélectionner un dossier ne constitue pas un bac à sable. Le processus serveur dispose des autorisations du système d'exploitation de l'utilisateur qui l'a lancé.
  Utilisez un dossier jetable,
  inspectez tout serveur avant de l'exécuter et appliquez une isolation au niveau du système d'exploitation si nécessaire.
- Cet exemple lit uniquement `example.py` et ne crée ni index ni cache.
  D'autres serveurs de recherche de code local peuvent écrire des index ou des caches. `git init`
  lui-même écrit un `.git` répertoire.
- Ce client ne se connecte pas à un modèle. Un client connecté à un modèle peut envoyer
  les lignes de code source renvoyées à son fournisseur. Examinez les données et les autorisations avant
  d'activer une telle intégration ; n'envoyez pas de secrets.
- L'outil analyse la syntaxe Python sans exécuter le fichier. Il signale les appels directs de noms,
  et non un graphe d'appels complet ou vérifié : les alias, les méthodes,
  les appels dynamiques, les imports et le comportement à l'exécution nécessitent une analyse distincte.
  Les appels dans les décorateurs et les valeurs par défaut des fonctions sont attribués à la fonction englobante,
  ou à la portée du module s'il n'y en a pas. Il lit au maximum 64 Kio
  et rejette tout chemin symbolique `example.py`.

Lancez les [tests Python partagés du Module 03](../../../../tests/python/README.md)
pour tester la découverte, les appels et la gestion des erreurs. À titre d'exemple communautaire,
[Sem](https://github.com/Ataraxy-Labs/sem) est un serveur de recherche de code open source
qui applique des idées similaires à de vrais dépôts. Il n'est ni nécessaire ni
recommandé dans le cadre de cet exercice.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->