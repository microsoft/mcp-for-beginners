# Hanterare för verktyg på låg nivå

Den här lektionen riktar sig till [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kör en lokal server med ett typat verktygsregister och lågnivåhanterare för begäranden.

## Vad du lär dig

Lista verktyg och validera deras argument innan en hanterare anropas.

## Förkunskaper

Använd Node.js 26.14.0 LTS och modulärt SDK 2.4.0. Det här exemplet behåller ett typat
verktygsregister och installerar lågnivåhanterare för strängmetoder för `tools/list`
och `tools/call` via `McpServer.server`. Zod validerar argument innan
callbackarna körs; SDK:t lägger till det moderna kuvertet för begäranden och svar.
Läs den [avancerade serverlektionen](../../README.md) först.

## Installera, bygg och kör

Från den här katalogen:

```sh
npm ci
npm run build
npm start
```

Servern skriver startdiagnostik till stderr och väntar på JSON-RPC på
stdin. Tystnad på stdout är inte ett fel. Stoppa den med **Ctrl+C**.

## Testa

```sh
npm test
```

Testet bygger exemplet, kontrollerar aritmetik-callbackar och JSON-scheman,
och anropar båda verktygen via den officiella SDK-klienten, låst till `2026-07-28`.

Med Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/list
npx @modelcontextprotocol/inspector@2.18.0 --cli node build/app.js \
  --protocol-era modern --method tools/call --tool-name add --tool-arg a=1 b=2
```

Listan innehåller `add` och `subtract`, som båda kräver numeriska `a` och `b`.
Anropet returnerar ett textresultat som innehåller callbackens svar `3`.
Verktygsresultatet innehåller även de angivna argumenten; använd icke-känsliga
värden när du provar exemplet.

Använd `--tool-name add2` för att prova ett okänt verktyg, eller `--tool-arg a=1 c=2`
för att utelämna obligatoriska `b`. Inspector kan avvisa okända namn före dispatch;
ett direkt anrop når serverns `isError: true` resultat. Ogiltiga
argument returnerar ett verktygsfel med Zod-diagnostiken, inte ett lyckat
aritmetikresultat.

Se [den delade protokolltestsviten](../../../tests/javascript/README.md) för
kontroller av råa protokollmeddelanden och Inspector-reservlösningen från officiell källa när ett register
inte innehåller den låsta versionen.

## Felsökning

Om ett kommando inte hittar en byggd fil eller ett paket kör du `npm ci` och
`npm run build` i den här katalogen innan du försöker igen.

## Kontrollera din förståelse

Vad händer när en anropare utelämnar ett obligatoriskt argument? Validatorn rapporterar
ett verktygsfel i stället för att returnera ett aritmetikresultat.

## Sammanfattning

Registret beskriver verktyg och validerar deras argument före dispatch.

## Nästa steg

Gå tillbaka till den [avancerade serverlektionen](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->