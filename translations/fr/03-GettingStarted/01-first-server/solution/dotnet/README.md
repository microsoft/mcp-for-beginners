# Premier serveur .NET

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28) avec le SDK officiel C# 2.4.1.

Exécutez un serveur .NET local qui expose un outil d’addition.

## Ce que vous allez apprendre

Démarrer le serveur via stdio et inspecter son outil.

## Prérequis

Utilisez le [.NET 10 SDK 10.0.404](https://dotnet.microsoft.com/download/dotnet/10.0) (runtime 10.0.15). Pour Inspector 2.17.0, installez [Node.js 26.14.0 LTS](https://nodejs.org/).
Exécutez les commandes ci-dessous depuis ce répertoire.
Consultez la [leçon sur le premier serveur](../../README.md).

Le SDK gère `server/discover`, les métadonnées de version et de capacité par requête, ainsi que les champs `resultType`. Le test automatisé fixe la version du protocole afin qu’il ne puisse pas revenir silencieusement à une ancienne négociation.

## -1- Installer les dépendances

```bash
dotnet restore
```

## -2- Exécuter l’exemple

```bash
dotnet run
```

Le serveur utilise le transport stdio : il attend un client sur stdin et écrit ses messages de journalisation sur stderr. Appuyez sur `Ctrl+C` pour l’arrêter.

## -3- Tester l’exemple

Inspector démarre sa propre copie du serveur ; vous n’avez donc pas besoin de laisser tourner celle de l’étape 2. Exécutez la commande suivante :

Commencez par compiler, puis lancez le serveur compilé afin que la restauration des packages ou la sortie de compilation n’interfère pas avec le protocole :

```powershell
dotnet build --configuration Debug
npx @modelcontextprotocol/inspector@2.17.0 dotnet .\bin\Debug\net10.0\dotnet.dll
```

Cela devrait démarrer un serveur web doté d’une interface visuelle vous permettant de tester l’exemple.

Une fois le serveur connecté, essayez de lister les outils et d’exécuter `add` avec les arguments 2 et 4 ; vous devriez voir `Sum 6` dans le résultat.

### Tester en mode CLI

Vous pouvez le lancer directement en mode CLI en exécutant la commande suivante :

```powershell
npx @modelcontextprotocol/inspector@2.17.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/list --protocol-era modern
```

La liste doit inclure `add` et ses arguments entiers `a` et `b`. Les réponses complètes
incluent des champs de protocole tels que `resultType`, `ttlMs` et
`cacheScope`. Les journaux du serveur peuvent également apparaître sur stderr.

> [!NOTE]
> La méthode C# s’appelle `Add`, mais le SDK C# MCP publie les noms des outils en snake_case ; l’outil s’appelle donc `add`.

Pour appeler un outil, saisissez :

```powershell
npx @modelcontextprotocol/inspector@2.17.0 --cli dotnet .\bin\Debug\net10.0\dotnet.dll --method tools/call --tool-name add --tool-arg a=1 b=2 --protocol-era modern
```

Le résultat de l’outil doit contenir `Sum 3`.

> [!TIP]
> En savoir plus sur [MCP Inspector](https://github.com/modelcontextprotocol/inspector).

### Test automatisé du protocole

Depuis un clone complet du dépôt, suivez [les instructions de test .NET](../../../tests/dotnet/README.md). Elles compilent ce serveur et vérifient la découverte, la liste des outils, `add` et le rejet d’une version de protocole non prise en charge.

Si votre registre npm ne contient pas la version épinglée d’Inspector, les instructions
de test liées expliquent comment le compiler à partir du code source. Conservez
`--protocol-era modern` pour éviter la valeur par défaut historique de la CLI.

## Dépannage

Si Inspector ne parvient pas à démarrer le serveur, vérifiez que `dotnet build` s’est
terminé et que le DLL compilé existe au chemin indiqué ci-dessus.

## Vérifiez votre compréhension

Pourquoi compiler avant de démarrer Inspector ? Le lancement du serveur compilé évite
d’envoyer la sortie de compilation dans le flux du protocole stdio.

## Résumé

Inspector démarre le serveur et appelle son outil d’addition via stdio.

## Étape suivante

Continuez avec [votre premier client](../../../02-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->