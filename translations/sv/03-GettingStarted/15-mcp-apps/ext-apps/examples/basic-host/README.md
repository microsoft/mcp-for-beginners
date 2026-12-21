# Exempel: Grundläggande värd

Den här lektionen riktar sig mot [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

En lokal referensvärd som ansluter till aktuella MCP-servrar och återger
verktygsgränssnitt via en iframe-sandlåda med separat ursprung. Den är inte en
säkerhetsgräns för godtyckliga program som inte är betrodda.

Den här grundläggande värden kan också användas för att testa MCP Apps under lokal utveckling.

## Det här får du lära dig

Ansluta värden till en lokal appserver och undersöka hur den återger ett verktygsgränssnitt.

## Förkunskaper

Använd Node.js 26.14.0 LTS och en webbläsare. Börja med en fullständig klon av kodarkivet och
gå igenom [lektionen om MCP Apps](../../../README.md).

## Nyckelfiler

- [`index.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/index.html) / [`src/index.tsx`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/index.tsx) – React-värd
  för verktygsval, parametrar och hantering av iframes.
- [`sandbox.html`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/sandbox.html) / [`src/sandbox.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/sandbox.ts) – Yttre
  iframe-proxy med validering och dubbelriktad vidarebefordran av meddelanden.
- [`src/implementation.ts`](../../../../../../../03-GettingStarted/15-mcp-apps/ext-apps/examples/basic-host/src/implementation.ts) Serveranslutning,
  verktygsanrop och konfiguration av AppBridge.

## Komma igång

Kör `npm test` för regressionstestet av temat med Vitest 4, och
`npm run build` för att typkontrollera och paketera båda värdsidorna.
Bygg och starta först [appservern](../../../code/typescript/README.md).
Starta sedan värden från den här katalogen:

```bash
npm ci
npm run start
# Open http://127.0.0.1:8080
```

Som standard ansluter värden till `http://127.0.0.1:3001/mcp` med låst
`2026-07-28` upptäckt, utan SSE eller äldre reservlösning. Båda värdportarna
8080 och 8081 måste vara lediga. Servrarna binder endast till `127.0.0.1` och avvisar
värdar och ursprung som inte finns med i listan. Konfigurera andra MCP-slutpunkter med en JSON-
matris i `SERVERS`:

```bash
SERVERS='["http://127.0.0.1:1234/mcp"]' npm run start
```

Välj servern i webbläsaren och `get-time` verktyget, och välj sedan **Anropa
verktyg**. Undersök den returnerade tidsstämpeln och det återgivna gränssnittet. Tidsstämpeln
varierar.

## Arkitektur

Det här exemplet använder ett mönster med dubbla iframe-sandlådor för att isolera gränssnittet:

```text
Host (port 8080)
  └── Outer iframe (port 8081) - sandbox proxy
        └── Inner iframe (srcdoc) - untrusted tool UI
```

**Varför två iframes??**

- Den yttre iframen körs på ett separat ursprung ((port 8081)), vilket förhindrar direkt
  åtkomst till värden.
- Den inre iframen tar emot HTML via `srcdoc` och begränsas av sandbox-
  attribut.
- Meddelanden går via den yttre iframen, som validerar och vidarebefordrar dem.

Separation av ursprung och sandbox-begränsningar minskar åtkomsten till värdens DOM.
Granska validering av meddelanden, CSP, tillåtna resursdomäner, auktorisering
och distributionskonfiguration innan du litar på externt appinnehåll.

## Felsökning

Om värden inte kan ansluta kontrollerar du att appservern körs på
`http://127.0.0.1:3001/mcp` och att portarna 8080 och 8081 är lediga.
Om gränssnittet inte visas granskar du verktygsresultatet och bygger om
appserverns gränssnitt.

## Kontrollera vad du har lärt dig

Ersätter iframe-begränsningar en granskning av appens säkerhetskontroller? Nej.
Granska även validering av meddelanden, behörigheter och distributionsinställningar.

## Sammanfattning

Värden ansluter till en MCP-server och återger dess länkade appresurs.

## Nästa steg

Gå tillbaka till [lektionen om MCP Apps](../../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->