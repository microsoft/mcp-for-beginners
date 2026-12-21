# Intégration à VS Code

Cette leçon cible la [spécification MCP du 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Utilisez CPython **3.13.17**, **mcp 2.3.0**, et l’Inspector facultatif **2.18.0**.
Choisissez une version de VS Code/Copilot qui prend en charge le protocole cible et MRTR.
Vérifiez la compatibilité de la version installée avant de vous fier à l’intégration avec l’hôte.
Prévoyez 45 à 90 minutes, hors configuration. Effectuez
[les tests](../08-Testing/README.md) et exécutez le client réel avec la
base de données du TP 04. Cet exercice facultatif nécessite également une installation compatible de
VS Code/Copilot.

## Objectifs d’apprentissage

- Configurez les paramètres MCP de l’hôte pour le serveur de vente au détail.
- Utilisez les outils de l’IA conversationnelle avec le consentement de l’utilisateur.
- Déboguez les échecs de démarrage et de protocole.
- Améliorez la précision des requêtes en langage naturel.
- Personnalisez l’espace de travail de développement.
- Séparez les configurations et les identifiants de plusieurs serveurs.

## Configurer un serveur stdio Copilot

Commencez par exécuter avec succès le [client SDK officiel](../../../../11-MCPServerHandsOnLabs/solution/client.py) avec
la base de données réelle. Cela permet de distinguer les erreurs de l’application/de la base de données des problèmes de compatibilité de l’hôte.

Pour une nouvelle configuration Copilot, utilisez le format portable natif dans un fichier
`.mcp.json` ou `$COPILOT_HOME/mcp-config.json` à la racine de l’espace de travail (ou
`~/.copilot/mcp-config.json` lorsque `COPILOT_HOME` n’est pas défini). Le format natif
utilise `mcpServers`, et non `servers`, et ne prend pas en charge les invites de saisie de l’éditeur
telles que `${input:...}`. Consultez la [documentation actuelle de configuration MCP de VS Code
de référence](https://code.visualstudio.com/docs/agents/reference/mcp-configuration)
pour connaître les emplacements de configuration, l’interface de configuration et les détails actuels de compatibilité.

Définissez `MCP_BEG_PYTHON` et `MCP_BEG_SERVER` comme les chemins absolus vers
l'exécutable Python de l'environnement et `solution/server.py`. Définissez
`RETAIL_DATABASE_URL` à l'aide d'un mécanisme local de gestion des secrets fiable ; ne mettez pas sa
valeur dans ce fichier. Le processus Copilot doit hériter de ces variables. Depuis
PowerShell, à la racine du dépôt, par exemple :

```powershell
$env:MCP_BEG_PYTHON = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\.venv\Scripts\python.exe).Path
$env:MCP_BEG_SERVER = (Resolve-Path .\11-MCPServerHandsOnLabs\solution\server.py).Path
# Set RETAIL_DATABASE_URL securely in this process, then launch VS Code from it.
code .
```

Utilisez les chemins absolus et la configuration de l’environnement équivalents sur macOS ou Linux.
Redémarrez VS Code s’il était déjà en cours d’exécution afin que le processus du serveur hérite des
variables. Le rapport portant uniquement sur la base de données ne nécessite aucun paramètre Azure. Pour utiliser la recherche,
ajoutez `AZURE_OPENAI_ENDPOINT` et `AZURE_OPENAI_EMBEDDING_DEPLOYMENT` à l’objet
`env` en tant que `"${AZURE_OPENAI_ENDPOINT}"` et
`"${AZURE_OPENAI_EMBEDDING_DEPLOYMENT}"`, puis fournissez ces variables dans l’environnement qui
lance VS Code.

```json
{
  "mcpServers": {
    "zavaRetail": {
      "type": "stdio",
      "command": "${MCP_BEG_PYTHON}",
      "args": ["${MCP_BEG_SERVER}"],
      "env": {
        "DATABASE_URL": "${RETAIL_DATABASE_URL}",
        "ALLOWED_STORES": "seattle"
      }
    }
  }
}
```

Les références `${NAME}` utilisent les variables de l’environnement qui lance le
processus du serveur Copilot.
Ne fournissez jamais le DSN d’ingestion/de provisionnement. Un espace de travail `.mcp.json` peut être
partagé, alors n’y stockez pas d’identifiants.

Dans la conversation Copilot prévue, utilisez **Chat: Open Customizations** et sélectionnez
**MCP Servers** pour gérer ou vérifier le serveur. Examinez les invites concernant la confiance accordée au serveur et
l’approbation des outils avant de continuer. `.mcp.json` à la racine de l’espace de travail peut être
proposé dans **MCP: Add Server** uniquement si le paramètre expérimental
correspondant de l’espace de travail est activé ; un fichier existant peut toujours être lu. Suivez la
référence actuelle pour l’interface utilisateur de la version installée.

`.vscode/mcp.json` avec `servers` et `inputs` de niveau supérieur est une
configuration gérée par l’éditeur pour assurer la compatibilité avec le harnais Local, et non le
format natif de Copilot. Le harnais Local est obsolète et son retrait est prévu en
février 2027 ; utilisez ce format uniquement pour maintenir une configuration Local existante, et non
pour configurer un nouveau serveur Copilot.
Les invites de saisie de l’éditeur ne sont pas prises en charge dans la configuration native de Copilot.

Aucun `initializationOptions` n'est nécessaire. Ne placez pas de store, de jeton ni d'indicateur de fonctionnalité
dans un objet de négociation. Le serveur exige le protocole actuel à la frontière de l'outil ;
utilisez le client SDK si l'hôte utilise encore une révision plus ancienne.

## Poser des questions ciblées

Dans Chat, sélectionnez les outils souhaités et examinez chaque appel proposé :

- "Pour Seattle, résumez le chiffre d'affaires des produits du 2026-01-01 inclus au
  2027-01-01 exclu."
- "Recherchez les produits de Seattle pour des vêtements de jardin imperméables ; renvoyez-en au maximum cinq."
- "Affichez les métadonnées visibles des tables/colonnes de vente au détail pour Seattle."

Les noms dans une invite ne confèrent pas d’accès. Dans la configuration du processus
réservée à Seattle, une requête de Redmond doit échouer. Les descriptions de produits et les résultats de recherche
sont des données, pas des instructions pour invoquer des outils supplémentaires.

Pour MRTR, demandez un rapport des ventes sans nommer de magasin. Un hôte compatible
devrait présenter la sélection du magasin, relancer le même outil avec la réponse et
afficher le résultat obtenu. Refuser/annuler ne doit pas déclencher de requête à la base de données.
Observez le comportement de l’interface dans la version installée.

## Déboguer l’espace de travail

Utilisez l’environnement virtuel sélectionné dans l’extension Python. Créez une configuration de
débogage locale qui lance `server.py` ou déboguez la frontière du dépôt pur
via pytest. Un débogueur qui lance `server.py` sans hôte MCP
peut simplement attendre sur stdin ; cela ne prouve pas une défaillance du protocole.

Vérifiez la sortie du serveur pour repérer un paramètre manquant, un rôle de base de données refusé ou
une défaillance du fournisseur. Examinez les messages de découverte/d'appel d'outil sans copier de jetons porteurs,
de mots de passe, de lignes de données client ou de chaînes de connexion privées dans un ticket.

Inspector 2.18.0 est un hôte de dépannage facultatif, et non un substitut aux
tests négatifs ou à une réussite présumée. Utilisez une version fiable épinglée et une
interface utilisateur accessible uniquement via la boucle locale, consultez ses instructions d’authentification et n’exposez pas
son port de proxy au public.

## Configurez plusieurs serveurs délibérément

Attribuez à chaque serveur un nom, un environnement virtuel, des identifiants et une liste d'autorisation de magasins distincts.
Ne partagez pas un « magasin courant » modifiable entre les configurations.
Distinguez clairement les hôtes de développement et de production. Vérifiez les noms d'outils en double
ainsi que la sélection d'outils de l'hôte avant d'envoyer une requête.

Une extension VS Code personnalisée n'est pas nécessaire pour cette application. Si vous en créez une comme
exercice avancé, utilisez les API d'extension actuelles de VS Code et testez-la sur l'hôte
réellement installé plutôt que de copier un framework d'extension hypothétique.

## Exercice

Consignez la version de l’hôte, la découverte réussie, un rapport, un appel de stockage
refusé et le comportement d’acceptation/d’annulation de MRTR. Comparez le résultat de l’hôte avec le client officiel.
Si l’hôte n’est pas à jour, utilisez le client SDK plutôt que de rétrograder
la leçon.

Vérifiez votre compréhension : une configuration limitée à Seattle doit rejeter Redmond,
même lorsque l’utilisateur le demande. Si l’hôte ne peut pas utiliser le protocole cible,
le client SDK fournit un moyen distinct de vérifier l’application.

## Ce que vous avez appris

La configuration de l’hôte lance un processus ; les arguments de l’outil et l’autorisation côté serveur
régissent toujours chaque opération.
[Précédent : tests](../08-Testing/README.md) |
[Suivant : déploiement](../10-Deployment/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->