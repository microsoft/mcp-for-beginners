# Cœur sans état avec .NET

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Découvrez la véritable découverte, les métadonnées par requête, les handles explicites et
l’autorisation entre réplicas. Lisez [la leçon et l’avertissement sur l’identité réservée à l’environnement local](../../README.md)
avant d’exécuter le mode HTTP.

## Prérequis et configuration

Utilisez le SDK .NET 10.0.404 et Python 3.13.17 pour le lanceur de tests de la bibliothèque standard.
Dans ce répertoire :

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` et `ModelContextProtocol.AspNetCore` sont épinglés à
la version 2.4.1, ciblant `net10.0`. La version minimale prise en charge du SDK est 2.0.0 ; cet exemple utilise
la cible plus récente du dépôt. La compilation traite les avertissements comme des erreurs.

## Exécution

```powershell
dotnet run --no-build -- --client
```

Attendez-vous à `Discovered 2026-07-28`, aux deux noms d’outils et à un résultat contenant `guide`.
Le client épingle la révision et effectue une véritable découverte sans repli vers l’ancien système.

Pour HTTP, laissez ce serveur en cours d’exécution :

```powershell
dotnet run --no-build -- --http
```

Dans un autre terminal :

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Attendez-vous à un résultat JSON contenant `guide`. Les tests vérifient que la création et
la continuation utilisent des réplicas différents. Arrêtez le serveur avec Ctrl+C.

## Vérification

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Attendez-vous à cinq tests réussis et à deux outils répertoriés. Les tests lancent et arrêtent leurs
propres serveurs. La provenance de l’API et les limites des éléments de preuve sont expliquées dans la [leçon](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->