# Cœur sans état en TypeScript

Cette leçon cible la [spécification MCP 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Découvrez la négociation moderne, les métadonnées par appel, les descripteurs explicites et le
routage à tour de rôle. Lisez la [leçon et l’avertissement sur l’identité réservée à l’environnement local](../../README.md)
avant d’exécuter le mode HTTP.

## Prérequis et configuration

Utilisez Node.js 26.14.0 et Python 3.13.17 pour le lanceur de tests de la bibliothèque standard.
Dans ce répertoire :

```powershell
npm ci
npm run build
```

Les packages modulaires client/serveur/cœur sont épinglés à la version 2.4.0, l’adaptateur Node à
la version 2.1.2, Zod à la version 4.6.7 et TypeScript à la version 6.0.3. La version minimale prise en charge par le SDK modulaire
est 2.0.0 ; l’exemple utilise la cible plus récente du dépôt.

La surcharge `cross-spawn` épingle le commit de la version amont 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, conformément à la convention du dépôt
pour la dépendance corrigée de création de processus sous Windows. npm vérifie l’intégrité de l’archive
du fichier de verrouillage ; aucun contournement TLS n’est nécessaire.

## Exécuter

```powershell
npm run client
```

Le client sonde un véritable serveur STDIO avec la négociation automatique réservée aux versions modernes.
Attendez-vous à la découverte, aux deux noms d’outils et à un résultat contenant `guide`.

Pour HTTP, laissez ce serveur en cours d’exécution :

```powershell
npm start -- --http
```

Dans un autre terminal :

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Attendez-vous à `guide` dans le résultat. Les tests vérifient que la réplique renvoyée est différente
de la réplique de création. Arrêtez le serveur avec Ctrl+C.

## Vérifier

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.17.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Attendez-vous à cinq tests réussis provenant de `test_protocol.py`, puis à un test réussi provenant du
`test_transcript.py` partagé, et à deux outils répertoriés. Les tests lancent et arrêtent
leurs propres serveurs. La provenance de l’API et les limites des éléments de preuve sont détaillées dans la [leçon](../../README.md#inspector-and-source-provenance).

## Pourquoi le serveur enveloppe le transport stdio

La spécification indique qu’un serveur **DOIT** répondre à une requête dont la version de protocole
n’est pas prise en charge avec `UnsupportedProtocolVersionError` (`-32022`), et qu’il
accepte ou rejette chaque requête indépendamment
([Négociation de la version du protocole](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
Dans le SDK 2.4.0, `serveStdio` ne vérifie la version qu’à l’ouverture de la connexion.
Après la première requête moderne, il transmet les requêtes suivantes sans les vérifier.

`server.ts` transmet donc un petit transport `VersionCheckedStdio` à
`serveStdio`. Il renvoie `-32022` pour toute requête indiquant une version non prise en charge
et transmet toutes les autres. L’étape
`unsupported-version` de la transcription partagée échoue sans lui. Le gestionnaire HTTP vérifie déjà chaque
requête ; il n’a donc pas besoin d’enveloppe. La
[fiche de migration TypeScript](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
fournit les détails.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Avertissement** :
Ce document a été traduit à l'aide du service de traduction automatique [Co-op Translator](https://github.com/Azure/co-op-translator). Bien que nous nous efforçions d'assurer l'exactitude, veuillez noter que les traductions automatisées peuvent contenir des erreurs ou des inexactitudes. Le document original dans sa langue native doit être considéré comme la source faisant autorité. Pour les informations critiques, il est recommandé de recourir à une traduction professionnelle réalisée par un humain. Nous ne saurions être tenus responsables des malentendus ou erreurs d'interprétation découlant de l'utilisation de cette traduction.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->