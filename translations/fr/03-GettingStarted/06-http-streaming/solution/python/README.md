# Diffuser la progression MCP via HTTP

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Exécutez un serveur et un client HTTP locaux qui signalent la progression pendant un appel d’outil.

## Ce que vous allez apprendre

Recevoir des notifications de progression liées à une requête via Streamable HTTP.
Ces notifications sont associées à la requête d’outil qui les a déclenchées.

## Prérequis

Utilisez CPython **3.13.17** et **mcp==2.3.0**.

## Configuration et exécution

Depuis ce répertoire :

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python server.py
```

Sur macOS ou Linux, activez l’environnement avec `source .venv/bin/activate`.
Dans un deuxième terminal utilisant le même environnement, exécutez `python client.py`.
Le point de terminaison est `http://127.0.0.1:8000/mcp`.
Attendez-vous à recevoir des rapports de progression croissants `1.0/3.0`, `2.0/3.0`, `3.0/3.0`, suivis
des noms de fichiers traités et du message `hello`.

## Ce que vous apprenez

`process_files` simule une tâche ; il ne lit pas les fichiers sur le disque.
`ctx.report_progress` envoie des notifications sous forme d’événements envoyés par le serveur (SSE) dans la
réponse HTTP POST. Une route `/stream` FastAPI ordinaire n’est pas une
implémentation MCP et n’est pas utilisée ici. L’ancien `welcome.html` n’est pas exposé par
cet exemple.

Le serveur est sans état : chaque requête transporte son propre contexte de protocole. Il
se lie uniquement à l’interface de bouclage (la machine locale) et valide les en-têtes Host et Origin
pour limiter les adresses et les origines de navigateur qu’il accepte.
Le client utilise la découverte moderne et des métadonnées par requête. Il n’envoie pas
`initialize`, n’utilise pas d’en-tête de session et n’ouvre pas de flux GET autonome.
N’activez pas `json_response=True` si vous avez besoin d’une progression diffusée en continu.
Cette leçon locale sans authentification n’est pas un déploiement sur Internet ; consultez
la leçon sur l’autorisation avant d’exposer un point de terminaison à d’autres utilisateurs.

Exécutez les [tests Python partagés](../../../tests/python/README.md) depuis la
racine du dépôt. Ils vérifient la progression HTTP réelle, les en-têtes de routage, les erreurs
de version et le rejet des valeurs Host/Origin.

Exemples de code source : [progression du SDK](https://py.sdk.modelcontextprotocol.io/handlers/progress/)
et [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http).

## Dépannage

Si le client ne parvient pas à se connecter, vérifiez que le serveur est toujours en cours d’exécution dans le
premier terminal et que le port 8000 n’est pas déjà utilisé. Si les imports échouent,
activez l’environnement dans lequel vous avez installé les dépendances.

## Vérifier votre compréhension

Est-ce que `process_files` lit les fichiers sur le disque ? Non. Il simule une tâche et signale
la progression pour les noms fournis.

## Résumé

Le client reçoit une progression liée à la requête pendant que le serveur HTTP local s’exécute.

## Et ensuite

Continuez avec [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->