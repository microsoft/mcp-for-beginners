# Entrée à plusieurs allers-retours avec .NET

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Découvrez `InputRequiredException`, un état protégé à durée limitée et un gestionnaire
de sollicitation du SDK qui demande une décision réelle à l’utilisateur. Consultez les
[limites d’identité et de rejeu](../../README.md#protect-continuation-state).

## Prérequis et configuration

Utilisez .NET SDK 10.0.404 et Python 3.13.17 pour le programme de test de la bibliothèque standard.
Dans ce répertoire :

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` et `ModelContextProtocol.AspNetCore` sont épinglés à
la version 2.4.1 et ciblent `net10.0`. La version minimale prise en charge du SDK est 2.0.0 ; cet exemple utilise
la cible plus récente du dépôt. La compilation traite les avertissements comme des erreurs.

## Exécution

```powershell
dotnet run --no-build -- --client
```

Attendez-vous à `input_required: original request has ended`. Saisissez `brief` lorsque
vous y êtes invité, puis attendez-vous à `complete: brief note about MCP`. Répétez avec `decline`
ou `cancel` ; aucun message n’est attendu. Le SDK renvoie l’état et ne réessaie qu’après que le
gestionnaire a renvoyé la décision de l’utilisateur.

Pour HTTP, laissez ce serveur en cours d’exécution :

```powershell
dotnet run --no-build -- --http
```

Dans un autre terminal :

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8018/mcp
```

L’interaction est la même. Arrêtez le serveur avec Ctrl+C.

## Vérification

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\MultiRoundTrip.dll
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\MultiRoundTrip.dll
```

Attendez-vous à cinq tests réussis et à l’outil `preview_note`. Les tests lancent et arrêtent
leurs propres serveurs. Inspector vérifie la découverte ; les tests du client SDK couvrent
l’intégralité de l’aller-retour. Consultez les [sources de l’API et les preuves](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->