# Exécuter cet exemple

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Ce client utilise un grand modèle de langage (LLM) fourni par un fournisseur : il répertorie les
outils du serveur MCP, les transmet au modèle et appelle l'outil choisi par le modèle.

## Ce que vous apprendrez

Transmettre les définitions des outils MCP à un modèle et exécuter l'outil qu'il a sélectionné.

## Prérequis

Vous avez besoin de [Node.js](https://nodejs.org/) 26.14.0 LTS et d'un déploiement de modèle dans
Microsoft Foundry (Azure OpenAI). Utilisez une version LTS prise en charge de Node.js.
Exécutez les commandes ci-dessous depuis ce répertoire. Les requêtes au fournisseur peuvent entraîner des frais.

## -1- Installer les dépendances

```bash
npm ci
```

## -2- Configurer Microsoft Foundry

Pour effectuer une vérification hors ligne, exécutez `npm test`. Cette commande crée l'exemple, simule le point de terminaison du modèle
sur localhost et teste l'approbation ainsi que le refus en mode non interactif. Cela
ne vérifie pas un déploiement Microsoft Foundry actif.

Déployez un modèle actif tel que `gpt-5.1` dans Microsoft Foundry, puis définissez :

```bash
export AZURE_OPENAI_ENDPOINT="https://<resource-name>.openai.azure.com"
export AZURE_OPENAI_API_KEY="<api-key>"
export AZURE_OPENAI_DEPLOYMENT="gpt-5.1"
```

Dans PowerShell, définissez les mêmes valeurs avec :

```powershell
$env:AZURE_OPENAI_ENDPOINT = "https://<resource-name>.openai.azure.com"
$env:AZURE_OPENAI_API_KEY = "<api-key>"
$env:AZURE_OPENAI_DEPLOYMENT = "gpt-5.1"
```

Remplacez les espaces réservés par vos propres valeurs. `AZURE_OPENAI_DEPLOYMENT` est
le nom du déploiement, qui peut différer du nom du modèle. Ne validez pas les clés dans le dépôt.
Le fournisseur reçoit l'invite et les descriptions des outils. Utilisez des
exemples non sensibles et consultez les politiques de traitement des données de votre fournisseur.

## -3- Créer l'exemple

```bash
npm run build
```

## -4- Exécuter le client

```sh
npm run client
```

Le client démarre le serveur (`build/index.js`) via l'entrée et la sortie
standard (stdio), puis se ferme une fois terminé. Vous devriez voir un résultat similaire à :
Si le modèle sélectionne un outil, vérifiez son nom et ses arguments, puis saisissez `y` pour
l'approuver. Un refus ou une saisie non interactive entraîne un échec sécurisé. Le modèle peut
répondre sans sélectionner d'outil.

```text
MCPClient started on stdin/stdout
Asking server for available tools
Querying LLM:  What is the sum of 2 and 3?
Making tool call
Approve tool call {"tool":"add","arguments":{"a":2,"b":3}}? [y/N] y
Tool result:  { content: [ { type: 'text', text: '5' } ] }
```

Cet exemple affiche le résultat de l'outil ; il ne renvoie pas ce résultat au
modèle pour obtenir une réponse finale. Les journaux contiennent les arguments et les résultats des outils ; utilisez donc
des entrées non sensibles et vérifiez les journaux avant de les partager.

## Dépannage

Si le client indique que `AZURE_OPENAI_ENDPOINT` et
`AZURE_OPENAI_API_KEY` sont requis, définissez les deux dans le terminal où vous exécutez
le client. Si le déploiement est introuvable, vérifiez le point de terminaison et
`AZURE_OPENAI_DEPLOYMENT` par rapport à votre déploiement Foundry.

## Vérifier votre compréhension

Le test hors ligne prouve-t-il que votre déploiement Foundry fonctionne ? Non. Il simule le
point de terminaison du modèle et ne vérifie pas l'autorisation dans le cloud.

## Résumé

Le modèle sélectionne un outil et le client MCP l'exécute.

## Étape suivante

Poursuivez avec [l'utilisation d'un serveur dans VS Code](../../../04-vscode/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->