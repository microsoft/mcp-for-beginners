# Serveur HTTP Streamable .NET

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) avec le SDK C# officiel 2.4.1.

Exécutez un serveur de calculatrice local via Streamable HTTP.

## Ce que vous allez apprendre

Découvrir et appeler l’outil d’addition d’un serveur HTTP.

## Prérequis

Utilisez le [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (environnement d’exécution 10.0.15) et [Node.js 26.14.0 LTS](https://nodejs.org/) (pour Inspector 2.18.0).
Exécutez les commandes ci-dessous depuis ce répertoire.
Consultez la [leçon Streamable HTTP](../../README.md).

Le SDK traite les requêtes sans état avec `server/discover`, des métadonnées de version et de capacités par requête, ainsi que des champs `resultType`. Les clients HTTP actuels envoient `Mcp-Method` et, pour les appels d’outils, `Mcp-Name` ; il n’y a ni négociation d’initialisation ni session de protocole.

## -1- Installer les dépendances

```bash
dotnet restore
```

## -2- Exécuter l’exemple

```bash
dotnet run
```

Par défaut, le serveur est lié à `127.0.0.1:3001` et sert MCP via Streamable
HTTP à `/mcp`. La liste d’autorisation Host par défaut ne permet que les noms et
adresses de bouclage. Les requêtes sans en-tête `Origin` sont acceptées ; un
`Origin` fourni doit correspondre exactement au schéma et à l’autorité de la requête. Cette démo
locale ne comporte aucune authentification. Ajoutez HTTPS et une autorisation, et configurez
`AllowedHosts` pour le nom d’hôte de votre déploiement avant de l’exposer à distance.

## -3- Tester l’exemple

Ouvrez un terminal distinct avant d’exécuter la commande ci-dessous (assurez-vous que le serveur est toujours en cours d’exécution).

Pendant que le serveur tourne dans un terminal, ouvrez un autre terminal et exécutez la commande suivante :

```bash
npx @modelcontextprotocol/inspector@2.18.0 http://127.0.0.1:3001/mcp
```

Cela devrait démarrer un serveur web doté d’une interface visuelle vous permettant de tester l’exemple.

> Sélectionnez **Streamable HTTP** comme type de transport et définissez l’URL sur `http://127.0.0.1:3001/mcp`.

Une fois le serveur connecté :

- essayez de répertorier les outils et d’exécuter `add_numbers` avec les arguments 2 et 4 ; vous devriez voir 6 dans le résultat.

> [!NOTE]
> La méthode C# s’appelle `AddNumbers` ; le SDK MCP C# la publie en snake_case sous le nom `add_numbers`.

### Tester en mode CLI

Vous pouvez le lancer directement en mode CLI en exécutant la commande suivante :

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/list --protocol-era modern
```

La liste doit inclure `add_numbers` avec les entrées entières `a` et `b`. Les réponses
complètes incluent également `resultType`, `ttlMs` et `cacheScope`.

Pour appeler un outil, saisissez :

```bash
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:3001/mcp --transport http --method tools/call --tool-name add_numbers --tool-arg a=1 b=2 --protocol-era modern
```

Le résultat de l’outil doit contenir `3`.

> [!TIP]
> Pour en savoir plus, consultez [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Test de protocole automatisé

Depuis un clone complet du dépôt, suivez [les instructions de test .NET](../../../tests/dotnet/README.md). La suite vérifie la découverte, la liste, `add_numbers`, les erreurs de version non prise en charge, les en-têtes de métadonnées HTTP, l’absence de sessions de protocole, ainsi que le rejet des origines non fiables, des hôtes non répertoriés et des flux GET autonomes.

Si votre registre npm ne contient pas la version épinglée d’Inspector, les
instructions de test liées expliquent comment le compiler à partir des sources. Conservez
`--protocol-era modern` pour éviter la valeur par défaut héritée de la CLI.

## Dépannage

Si Inspector ne parvient pas à se connecter, vérifiez que le serveur est en cours d’exécution sur le port 3001 et
que vous avez sélectionné Streamable HTTP avec le point de terminaison indiqué ci-dessus.

## Vérifiez votre compréhension

Cette démo de bouclage authentifie-t-elle les appelants ? Non. Ajoutez une autorisation
appropriée et des contrôles de déploiement avant de la rendre accessible à distance.

## Résumé

Le serveur local traite les appels à l’outil de calculatrice via Streamable HTTP.

## Étape suivante

Continuez avec [MCP Inspector](../../../13-mcp-inspector/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->