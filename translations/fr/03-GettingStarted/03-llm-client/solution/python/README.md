# Connecter un modèle aux outils MCP

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Connectez un modèle à une calculatrice MCP locale à l’aide d’un client Python.

## Ce que vous apprendrez

Laissez le modèle sélectionner un outil et renvoyer son résultat pour la réponse finale.

## Prérequis

Utilisez CPython **3.13.17**, **mcp==2.3.0** et **openai==3.44.0**.
Vous avez besoin d’un fournisseur compatible avec OpenAI et d’un modèle configuré.
Consultez l’[exemple de client Python](../../../02-client/solution/python/README.md)
pour la découverte et stdio (entrée et sortie standard).

## Configurer et exécuter

Depuis ce répertoire :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
if (-not (Test-Path .env)) { Copy-Item .env.example .env }
```

Sur macOS ou Linux, utilisez `source .venv/bin/activate` et
`[ -e .env ] || cp .env.example .env`. L’étape de copie préserve tout fichier
`.env` existant.
Renseignez `OPENAI_BASE_URL`, `OPENAI_API_KEY` et `OPENAI_MODEL` dans `.env`.
Utilisez un point de terminaison compatible avec OpenAI, comme celui de votre ressource Azure OpenAI
`https://<resource>.openai.azure.com/openai/v1/`, ainsi que le nom de votre modèle déployé.
Ne validez jamais `.env` dans un dépôt et n’envoyez pas les identifiants du fournisseur au serveur MCP.
Gardez le fichier privé ; les requêtes au fournisseur peuvent entraîner des frais.
Le fournisseur reçoit l’invite, les descriptions des outils et leurs résultats. Utilisez
des exemples non sensibles et consultez les politiques de traitement des données de votre fournisseur.

```powershell
python client.py
```

Examinez le nom et les arguments de l’outil proposés, puis saisissez `y` pour approuver l’
appel. Un refus ou une entrée non interactive entraîne un échec sécurisé sans appeler l’
outil. Le client affiche la réponse finale du modèle sur `Add 2 to 20`. Le résultat
arithmétique correct est `22`, mais la formulation et le comportement du modèle peuvent varier.

Le client lance `server.py` via stdio, découvre explicitement le serveur moderne,
transmet ses schémas d’outils au modèle, demande confirmation avant d’exécuter l’outil MCP sélectionné
et renvoie le résultat de l’outil au fournisseur pour obtenir une réponse finale.
Les noms d’outils inconnus et les arguments JSON mal formés entraînent un échec explicite.

## Dépannage

Si une variable `OPENAI_` requise est manquante, vérifiez que `.env` se trouve dans ce
répertoire et contient le point de terminaison, la clé API et le nom du modèle déployé. Si
le fournisseur rejette une requête, vérifiez ces valeurs et la disponibilité du déploiement
sans partager votre clé.

## Ce que vous apprenez et vérifiez

Le modèle sélectionne l’outil ; le client MCP l’exécute. Un schéma d’outil décrit
ses paramètres d’entrée. Conserver l’appel d’outil d’origine de l’assistant et son
`tool_call_id` (l’identifiant qui associe un résultat à l’appel) dans la conversation avec le fournisseur
permet au modèle d’utiliser le résultat au lieu de le deviner.

Exécutez les [tests Python partagés](../../../tests/python/README.md) depuis la racine
du dépôt. Le simulacre hors ligne du fournisseur demande `add(2, 20)` via un véritable client
SDK et vérifie que `22` est renvoyé au fournisseur.
L’exécution dans le cloud nécessite des identifiants de fournisseur et un modèle déployé.

Modèle de référence : [client officiel du SDK](https://py.sdk.modelcontextprotocol.io/client/).

## Vérifiez votre compréhension

Qui exécute l’outil sélectionné par le modèle ? Le client MCP appelle le serveur MCP,
puis renvoie le résultat au modèle.

## Résumé

Le client exécute l’outil sélectionné par le modèle et lui renvoie le résultat.

## Étape suivante

Continuez avec [l’utilisation d’un serveur dans VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->