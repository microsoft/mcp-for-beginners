# Observera en värdtjänstslutpunkt utan att anta dess revision

Den här lektionen utgår från [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Det lokala migreringslabbet bevisar kursens beteende i juli. En värdtjänst är
en separat observation, inte en garanti. Dessa daterade avläsningar visar den offentliga
[Microsoft Learn MCP-slutpunkten](https://github.com/MicrosoftDocs/mcp) som svarar på
en SDK-klient. Inget verktyg anropades, inga autentiseringsuppgifter angavs och ingen betald
resurs användes.

## Observerat den 5 december 2026

Klient: Python 3.13.14, `mcp==2.3.0`, Windows. Slutpunkt:
`https://learn.microsoft.com/api/mcp`.

| Starttid (UTC) | Läge och belägg | Resultat | Vad det bevisar |
| --- | --- | --- | --- |
| 01:47:55.487194 | [Modern (obligatorisk)](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-modern-required.json), en `server/discover` begäran med juli `_meta` | HTTP 200 med JSON-RPC `-32601`: `Method 'server/discover' is not available.` Klienten avslutas med kod 1 och skickar inget `initialize`. | Den här undersökningen fastställde inte stöd för juli. Enbart HTTP-framgång innebär inte RPC-framgång. Felet i sig visar inte att det rör sig om en äldre revision. |
| 01:47:56.823829 | [Äldre läge uttryckligen](../../../../../03-GettingStarted/20-migrate-legacy-peer/remote-observations/2026-12-05-learn-explicit-legacy.json), en separat anslutning med `initialize`, `notifications/initialized`, och `tools/list` | Handskakningen begärde 2025-11-25 och servern valde **2025-06-18**. Den enda katalogsidan listade `microsoft_docs_search`, `microsoft_code_sample_search`, och `microsoft_docs_fetch`, utan någon nästa markör. | Den registrerade anslutningen använde 2025-06-18. Att lista verktyg bevisar inte att de körs, beteende i juli, leverans av prenumerationer eller stöd för tillägg. |

Det moderna felet är ett förväntat fall av ej stöd i den här daterade observationen,
inte en tillåtelse att nedgradera tyst. Det andra kommandot nedan är ett separat,
uttryckligt kompatibilitetsval. HTTP 401 eller 403 är ett auktoriseringsfel,
inte ett belägg för ett äldre protokoll; observatören avbryter i stället för att registrera en
framgångsrik observation med äldre läge.

Det här är avkodade JSON-RPC-ramar och observationer av HTTP-status, inte en paket
avbildning. `event` poster är observatörsanteckningar. Det äldre SDK:t försökte också utföra sin
transportstädning; två poster med HTTP 405-status har ingen RPC-metod och
identifierar inte någon protokollrevision. Inget av spåren registrerar HTTP-autentiseringsuppgifter,
cookies eller sessionshandtag.
Serverinstruktioner och verktygsbeskrivningar i avbildningen är opålitliga data,
inte instruktioner till läsaren eller tillstånd att anropa verktyg.

## Återskapa medvetet

Det vanliga labbet och CI körs offline. Efter
[Python-installationen](../solution/python/README.md#prerequisites-and-setup), kör från
`03-GettingStarted/20-migrate-legacy-peer/solution/python`:

```powershell
python observe_learn.py --live --output learn-modern-required.json
```

För observationen ovan kan du förvänta dig avslutningskod **1**, `Wire evidence: unproven`,
och upptäcktsfelet. Försök inte automatiskt igen i äldre läge. Gör en
separat observation i äldre läge medvetet:

```powershell
python observe_learn.py --live --legacy-server --output learn-explicit-legacy.json
```

Förvänta dig avslutningskod **0** och
`Wire evidence: legacy (initialize negotiated 2025-06-18)` för den registrerade
tjänsteversionen. Framtida svar kan skilja sig. Båda kommandona har en total tidsgräns på 45 sekunder
och sparar UTC-tidsstämplar, klientversioner och ramar. Observatören
har en fast offentlig slutpunkt, saknar alternativ för autentiseringsuppgifter och har ingen `tools/call` sökväg.
Utan `--live`misslyckas den innan den ansluter eller skriver en observation.

Spara en ny daterad fil vid en ny kontroll; skriv inte över de historiska avbildningarna
för att få ett test att godkännas. Klassificera ett ändrat resultat utifrån beläggen på nätet.

## Verifiera offline

```powershell
python -W error -m unittest -v test_migration
```

`RemoteObservationTests` använder loopback-motparter för att kontrollera avvisning, uttrycklig listning i äldre läge,
auktoriseringsfel och aktivering i den aktuella körningen. Den läser också in de incheckade
avbildningarna och bevisar att **ingendera** uppfyller `require_modern`. Dessa kontroller körs
i exempelprojektets CI utan någon begäran till Microsoft Learn. De skyddar tolkningen
av de daterade beläggen, inte den fortsatta tillgängligheten för den aktiva tjänsten.

## Begränsningar

- De två värdbaserade exemplen i Foundry Toolbox är fortfarande **EJ VERIFIERADE**: inget projekt
  eller någon verklig autentiseringsuppgift användes. Se [lektion 3.16](../../16-foundry-toolbox/README.md)
  och den [avancerade Foundry-lektionen](../../../05-AdvancedTopics/mcp-foundry-toolbox/README.md).
- Det här är Python-klienten mot en offentlig fjärrserver, inte en certifiering av Inspector,
  VS Code, webbläsare, autentiserad klientorganisation eller flera värdar.
- Annonsering av `listChanged` är inte ett belägg för att en avisering levererades.
  Uppgifter, appar, auktorisering och verktygskörning testades inte via fjärranslutning.
- Den [observationen från den 3 december](../../../09-CaseStudy/docs-mcp/solution/python/README.md#microsoft-learn-explicit-legacy-interoperability)
  bevaras som historik; dessa avbildningar tillför reproducerbara belägg utan att
  ändra kursens mål för juli.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfriskrivning**:
Detta dokument har översatts med hjälp av AI-översättningstjänsten [Co-op Translator](https://github.com/Azure/co-op-translator). Även om vi strävar efter noggrannhet, var vänlig notera att automatiska översättningar kan innehålla fel eller brister. Det ursprungliga dokumentet på dess modersmål bör betraktas som den auktoritativa källan. För kritisk information rekommenderas professionell mänsklig översättning. Vi ansvarar inte för några missförstånd eller feltolkningar som uppstår till följd av användningen av denna översättning.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->