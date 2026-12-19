# Overvågning og observerbarhed

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Brug CPython **3.13.17**, **mcp 2.3.0**, og den valgfrie Inspector **2.18.0**.
Start med den telemetri, der allerede udsendes af
[server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) og [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py).
Afsæt 45–90 minutter, eksklusive opsætning og klargøring. Gennemfør
[testningen](../08-Testing/README.md); den valgfrie cloudøvelse kræver også
en godkendt Azure Monitor-ressource og en separat konfigureret exporter.

## Læringsmål

- Planlæg integration med Application Insights.
- Design strukturerede logs med fokus på privatliv.
- Indsaml meningsfulde ydeevnemålinger.
- Konfigurer handlingsrettede alarmer.
- Opbyg driftsdashboards.
- Etablér runbooks til fejlfinding af hændelser.

## Observer den implementerede lokale sti

Wrapperen til værktøjshandlingen måler forløbet tid med et monotont ur og
logger et stabilt værktøjsnavn samt varighed til stderr. Forventede fejl logger en fejl
type; database/udbyderadaptere redigerer private svardetaljer fra den
værktøjsvendte fejlmeddelelse. Processen udskriver aldrig diagnostik på MCP's stdout
kanal.

`tool_finished` betyder, at handlingen blev afsluttet, **ikke** at den lykkedes. Korreler
med `tool_failed` og værktøjsresultatet; brug ikke antallet af afsluttede hændelser
som et mål for succes. En produktions-eksporter bør registrere en eksplicit, afgrænset
resultatetiket og anmodningskorrelation i ét hændelsesspor./span.

Rapportværktøjet skriver også et renset antal rækker (`sales_summary row_count=N`)
til stderr via den samme operatørlogger. Det sender ikke protokollens logmeddelelser
meddelelser, fordi MCP's logningsfunktion er udfaset i 2026-07-28.
En anmodning, der angiver `io.modelcontextprotocol/logLevel` metadatanøglen
modtager stadig ingen, og intet ændrer operatørlogningen eller opretter
vedvarende logningstilstand.

Kør wire-testen for at observere denne adfærd. Den indfanger serverens stderr
og kontrollerer, at stdout kun indeholder JSON-RPC:

```powershell
.\.venv\Scripts\python.exe -m pytest -q tests\test_stdio.py
```

Dette er driftssignaler, ikke et varigt hændelseslager på revisionsniveau eller
uafhængigt bevis på autorisation. Medtag aldrig SQL-værdier, rå prompts,
vektorer, tokens, DSN'er, kundedata eller følsomme værktøjsresultater i telemetrien.

## Tilføj Application Insights som en eksplicit øvelse

En **eksporter** sender telemetri fra en applikation til en observerbarhedstjeneste.
Application Insights er den Azure-tjeneste, der bruges til denne valgfrie øvelse.
Et **histogram** grupperer målinger i intervaller, så det bliver lettere at se deres fordeling.

Følg den aktuelle
[Azure Monitor OpenTelemetry Python-vejledning](https://learn.microsoft.com/azure/azure-monitor/app/opentelemetry-enable?tabs=python).
Vælg og fastlås en kompatibel Azure Monitor-distribution i en separat, gennemgået
afhængighedsændring, og konfigurér den derefter én gang ved processtart. Denne lokale app
installerer ikke en cloud-eksporter og lader ikke, som om den har sendt telemetri.

1. Identificér den godkendte Application Insights-ressource og politikken for/opbevaring og adgang
   . Angiv eksporterkonfiguration via beskyttede procesindstillinger.
1. Instrumentér værktøjets start/og afslutning, hentning fra poolen, SQL-kørsel og udbyder-
   kald med overordnede/og underordnede spans. Registrér ikke databasesætninger eller anmodnings
   indhold, der indeholder følsomme værdier.
1. Knyt lokale hændelser for resultat/og varighed til tællere og histogrammer med afgrænsede
   værktøjs-/og statusetiketter. Hold lagerets/kunde-/og produkt-id'er ude af metriketiketterne.
1. Kontrollér kontekstvideregivelse på samtidige anmodninger og annullering; ingen bruger-
   eller lejerkontekst må blive knyttet til en genbrugt forbindelses/opgave.
1. Generér et syntetisk succesforløb, et afvist lager, en timeout og en udbyderfejl.
   Bekræft modtagelse, redigering, sampling og adfærd ved/nedlukning og tømning.

Denne øvelse kræver, at du installerer og konfigurerer en eksporter og bekræfter,
at Application Insights modtager hændelserne. Brug den installerede
SDK-/eksporters aktuelle API'er i stedet for at kopiere spekulativ instrumentering.

## Vælg metrikker, der besvarer driftsmæssige spørgsmål

| Spørgsmål | Signal | Kontrollér før alarmering |
| --- | --- | --- |
| Modtager brugerne rapporter? | Kald pr. værktøj/resultat og fejlandel | Minimum antal anmodninger og manglende telemetri |
| Er databasen overbelastet? | Ventetid på poolen og kommandovarighed | Antal replikaer, poolens maksimum og databasens forbindelsesgrænse |
| Bliver søgningen langsommere? | Udbyderens latenstid/429-svar og forespørgselsvarighed | Kvoter, vektorkorpussets størrelse og indeksplan |
| Bliver en grænse undersøgt? | Hændelser for afvist lager-/token-/oprindelse | Korrelation og falske positiver uden at afsløre hemmeligheder |
| Har en udgivelse medført en forringelse? | Latenstid/sammenligning af fejl efter revision | Tilsvarende anmodningsmiks, tidsvindue og stikprøvestørrelse |

Et dashboard bør vise anmodningsvolumen, fejl, laten percentiler, database-
ventetid, begrænsning hos udbyderen og udrulningsrevision. Skeln mellem nul aktivitet
og manglende telemetri. Brug målte grundlinjer og servicemålsætninger,
ikke opdigtede procentvise/latenstærskler kopieret fra et eksempel.

## Udarbejd en handlingsrettet runbook

For hver alarm skal du registrere den berørte tjeneste, alvorlighedsgrad, ejer, triageforespørgsel,
sikker afhjælpning, eskaleringsvej og bekræftelse af genoprettelse.

Ved forhøjede værktøjsfejl skal du sammenligne værktøjsresultater med fejl i poolen og hos/udbyderen.
Ved langsomme svar skal du adskille hentning fra poolen, databasetid, indlejringstid
og værtens/gatewaytid. Ved en bekymring om isolation skal du begrænse adgangen via den
godkendte proces og bevare renset dokumentation; deaktiver aldrig RLS for at genoprette
tilgængeligheden.

En fejl i en eksporter må ikke lydløst ligne sund inaktivitet. Overvåg
eksportens/fejl ved tømning uafhængigt, og fastlæg en afgrænset politik for at/droppe bufferdata.
Revisions- og overvågningslegitimationsoplysninger skal følge princippet om mindst mulige privilegier og have begrænset opbevaringstid.

## Øvelse

Indfang en vellykket lokal rapport, et afvist lager og en afhængighedsfejl
uden at registrere private argumenter. Udarbejd et dashboard og en alarmregel ud fra
disse hændelsesfelter. Observer i cloudøvelsen de samme syntetiske tilfælde
i den tiltænkte ressource.

Kontrollér din forståelse: `tool_finished` omfatter både vellykkede og mislykkede
handlinger. Det kan ikke i sig selv fungere som en succesmåler.

## Det har du lært

Telemetri er nyttig, når den bevarer anmodningsgrænser, privatliv og betydningen af
resultaterne. [Forrige: udrulning](../10-Deployment/README.md) |
[Næste: bedste praksis](../12-Best-Practices/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->