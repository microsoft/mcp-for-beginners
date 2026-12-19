# Returnér multimodalt MCP-indhold

Denne lektion sigter mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Brug Python **3.13.17** og `mcp` **2.3.0**, fastlåst i
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Fase 5 · Avanceret · Anslået 60–120 minutter**, uden opsætning, downloads,
og klargøring af cloud. Gennemfør [Modul 09](../../09-CaseStudy/README.md),
og forbered derefter [det lokale testmiljø](../README.md#run-and-validate).
Multimodalt indhold kombinerer formater såsom tekst, billeder og lyd.
En MIME-type identificerer et indholdsformat, såsom `image/png`.
Server-side request forgery (SSRF) får en server til at hente en utilsigtet
netværksdestination.
Pulse-code modulation (PCM) repræsenterer lyd som en række digitale samples.

## Læringsmål

- Skeln mellem billed-/lydtransport fra modelanalyse eller generering.
- Returnér flere typede indholdsblokke fra ét værktøj.
- Bevar MIME-typer, og valider nyttelastens størrelse og oprindelse.
- Design et tilgængeligt tekstalternativ til ikke-tekstligt output.

## Kør eksemplet

Værktøjet `media_preview` i [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
returnerer en faktisk `CallToolResult` indeholdende tekst, en base64-kodet PNG og
en kort PCM-WAV-fil. SDK'et serialiserer `mimeType` og det påkrævede
`resultType: "complete"` felt.

Mediet er udtrykkeligt **syntetisk**: et billede på én pixel og 0,1 sekunds
stilhed. Det er ikke en påstand om billedforståelse, talegenkendelse eller direkte
generering fra en udbyder. Den medfølgende tekst beskriver præcis, hvad der blev returneret.

Fra `05-AdvancedTopics`, kør:

```powershell
python -m pytest tests\test_advanced.py -q
```

Den officielle SDK-klient kalder værktøjet; testen afkoder det returnerede billede
og WAV-filen, kontrollerer PNG-signaturen og aflæser antallet af lydframes. Hvis du vil udforske
serveren interaktivt, skal du konfigurere din MCP-vært til at starte
`samples\advanced_server.py` med det samme Python-miljø.
Forvent pytest-oversigten over beståede/fejlede tests; en bestået test bekræfter denne fixtures
nyttelaster, ikke at en model forstår dem. Hvis `mcp` ikke kan importeres,
aktivér miljøet i [modulopsætningen](../README.md#run-and-validate).

## Grænser mellem analyse og generering

MCP-indholdsblokke transporterer typede data. En udbyder skal stadig udføre billed
analyse, transskription eller syntese. Brug en konfigureret deployment, der
understøtter modaliteten og dens dokumenterede API. Antag ikke, at en chat- eller
Responses-model understøtter lyd- eller billedgenerering.

Lektionen om [direkte udbyder](../mcp-sampling/README.md) demonstrerer isolering af legitimationsoplysninger
og indsprøjtning af udbyder med et testet tekstgenereringsværktøj. Anvend
disse grænser, når du tilføjer en medieudbyder: test den præcise anmodningsform,
model/deploymentens funktionalitet, svarkonvertering og fejlhåndtering. Det lokale
eksempel afprøver ikke live billed- eller lydanalyse og -generering; det kræver
en konfigureret udbyder.

## Sikkerhed og brugervenlighed

Tillad kun understøttede MIME-typer, og afkod/validér nyttelaster før behandling.
Sæt grænser for kodet størrelse, afkodede dimensioner, lydvarighed og udbyderomkostninger.
Indlæs ikke vilkårlige stier, og følg ikke medie-URL'er leveret af modellen uden
autorisation og SSRF-kontroller. Scan eller isolér upålidelige codecs efter behov
i din deployment.

Behandl indlejret tekst og transskriberet tale som upålideligt input. Det kan indeholde
instruktioner, men disse instruktioner tilsidesætter ikke applikationens politik.
Hold følsomme medier ude af logfiler, og indhent samtykke, før du sender dem til en
ekstern udbyder. Returnér et meningsfuldt tekstalternativ, og bevar kildens
attribution og tidsstempler, hvor det er relevant.

## Øvelse

Erstat det syntetiske billede med en godkendt lokal fixture. Tilføj en størrelses
grænse og tests for en ugyldig nyttelast og MIME-type. Design derefter et
transskriptionsværktøj, der bruger en udbyder, med eksplicitte krav til dataopbevaring og godkendelse
krav; kald det ikke verificeret, før du har afprøvet live-API'et.

## Kontrol og opsummering

Betyder modtagelse af en PNG-indholdsblok, at en model fortolkede billedet? Nej.
MCP transporterer det typede indhold; en separat model eller udbyder udfører
analysen. Fixture indeholder én syntetisk pixel, stilhed og et tekst
alternativ, der beskriver dem.

## Hvad er det næste

**Forrige:** [integration](../mcp-integration/README.md) ·
**Næste:** [eksplicit kontekst](../mcp-root-contexts/README.md).
Hvis du vil genopfriske autorisation, så gennemgå [OAuth-lektionen fra fase 3](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->