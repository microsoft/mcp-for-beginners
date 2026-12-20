# Distribuera MCP-servrar

Den här lektionen utgår från [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Medel. **Planerad tidsåtgång:** 60–120 minuter, exklusive konfigurering
och provisionering. **Förkunskaper:** [Testning](../08-testing/README.md) och det
säkerhetssteg som beskrivs i [inlärningsvägen](../README.md#your-learning-path).

**Läranderesa:** [Föregående: Testning](../08-testing/README.md) |
[Nästa: Praktisk implementering](../../04-PracticalImplementation/README.md).

Paketera en aktuell MCP-server innan du väljer värdplattform. En
uppgradering av paketet räcker inte ensam: distribuerade klienter måste använda modern upptäckt och
skicka metadata för begäranden och HTTP-routningshuvuden vid varje anrop.

## Lärandemål

- Välj mellan en lokal underprocess och en nätverkstjänst.
- Paketera en aktuell server som finns incheckad i ett containerimage.
- Identifiera auktoriserings- och nätverkskontroller som behövs före molndistribution.

## Lokala underprocesser

En stdio-värd startar servern själv. Bygg den
[första TypeScript-servern](../01-first-server/solution/typescript/README.md)
med Node.js 26.14.0 LTS:
Kör dessa kommandon från `03-GettingStarted/01-first-server/solution/typescript`:

```sh
npm ci
npm run build
```

Konfigurera värden så att den startar `node` med den absoluta sökvägen till `build/index.js`.
Använd en värd som stöder `2026-07-28`; anpassade klienter måste låsa den revisionen.
Lägg inte startdiagnostik på stdout.

## Lokala HTTP-containrar

Använd den incheckade [Java-kalkylatorn](../samples/java/calculator/README.md),
som implementerar modern MCP i stället för en orelaterad äldre väderserver.
Dess Dockerfile byggs med Java 25 och Maven 3.9.16.

Från `03-GettingStarted/samples/java/calculator`, kör:

```sh
docker build -t mcp-calculator .
docker run --rm -p 127.0.0.1:8080:8080 mcp-calculator --server.address=0.0.0.0
```

Adressöverskrivningen gör att tjänsten kan ta emot trafik **inuti containern**.
Värdporten förblir endast tillgänglig via loopback. Ändra inte värdportens bindning till
`0.0.0.0` eller exponera den på internet: den här lokala kalkylatorn är inte en
autentiserad fjärrtjänst.

Anslut Inspector 2.18.0:

```sh
npx @modelcontextprotocol/inspector@2.18.0 --cli http://127.0.0.1:8080/mcp --transport http --protocol-era modern --method tools/list
```

Modern Streamable HTTP använder självständiga POST-begäranden, inte `/sse`,
`initialize`, sessions-ID:n eller en fristående GET-ström för aviseringar. SDK:t
anger `MCP-Protocol-Version`, `Mcp-Method`och, för namngivna operationer,
`Mcp-Name`, i linje med JSON-RPC-innehållet.

## Molndistribution

Containerbaserade tjänster, Kubernetes och lämpliga serverlösa plattformar kan vara värdar för
samma protokoll. Innan det här lokala exemplet exponeras, implementera och verifiera:

1. HTTPS och auktorisering enligt de
   [aktuella auktoriseringskraven](https://modelcontextprotocol.io/specification/2026-07-28/basic/authorization).
1. Exakta policyer för betrodda Host- och Origin-värden för den distribuerade slutpunkten.
1. Lagring av hemligheter, validering av tokenmålgrupp och auktorisering för varje operation.
1. Begärandebegränsningar, avbrytning, tidsgränser, hälsokontroller samt loggning till stderr eller telemetri.
1. Delad beständig lagring för explicita programreferenser vid behov, med
   bindning till anropare, giltighetstid och auktorisering per operation.

Använd inte protokollsessioner som identitet eller auktorisering. Konfigurera
klienten för den distribuerade `/mcp` slutpunkten och verifiera upptäckt, varje exponerat
verktyg, avvisning av routningshuvuden och fel för versioner som inte stöds `-32022`.

**Valideringens omfattning:** Lokala Java-protokolltester körs utan molnresurser.
Byggande av Docker-avbildningen, plattformsprovisionering, offentlig ingress och auktorisering i moln-
miljön måste fortfarande kontrolleras i din miljö.
Ingen molndistribution eller skapande av fakturerbara resurser ingår i den här övningen.

## Felsökning

Om den lokala containern inte startar kontrollerar du Dockers utdata och om port
8080 redan används. Om Inspector inte kan ansluta kontrollerar du att containern
körs och att värdporten är bunden till loopback.

## Kontrollera dina kunskaper

1. Varför binder containereksemplet värdporten till `127.0.0.1`?
2. Är en MCP-protokollsession en autentiseringsmekanism?

Loopback-bindningen begränsar åtkomst från andra värdar. Protokollsessioner är inte
en autentiseringsmekanism; tillämpa i stället auktorisering för varje operation.

## Sammanfattning

Kör lokala servrar med begränsad exponering och verifiera transport- och auktoriserings-
kontroller innan du distribuerar en server för fjärråtkomst.

## Ytterligare resurser

- [Översikt över Azure Container Apps](https://learn.microsoft.com/azure/container-apps/overview)
- [Krav för MCP-transport](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http)
- [Bästa praxis för MCP-säkerhet](https://modelcontextprotocol.io/specification/2026-07-28/basic/security_best_practices)

## Nästa steg

Fortsätt till [praktisk implementering](../../04-PracticalImplementation/README.md).
För en valfri fördjupning, utforska [avancerade serverämnen](../10-advanced/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->