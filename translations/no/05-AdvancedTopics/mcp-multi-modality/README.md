# Returner multimodalt MCP-innhold

Denne leksjonen tar utgangspunkt i [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Bruk Python **3.13.17** og `mcp` **2.3.0**, låst i
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Trinn 5 · Avansert · Anslått 60–120 minutter**, utenom oppsett, nedlastinger
og klargjøring av skytjenester. Fullfør [Modul 09](../../09-CaseStudy/README.md),
og klargjør deretter [det lokale testmiljøet](../README.md#run-and-validate).
Multimodalt innhold kombinerer formater som tekst, bilder og lyd.
En MIME-type identifiserer et innholdsformat, for eksempel `image/png`.
Forespørselsforfalskning på serversiden (SSRF) fører til at en server henter en utilsiktet
nettverksdestinasjon.
Pulskodemodulering (PCM) representerer lyd som en serie digitale samplinger.

## Læringsmål

- Skill mellom transport av bilder/og lyd og modellens analyse eller generering.
- Returner flere innholdsblokker med ulike typer fra ett verktøy.
- Bevar MIME-typene, og valider nyttelastens størrelse og opprinnelse.
- Utform et tilgjengelig tekstalternativ for ikke-tekstlig utdata.

## Kjør eksempelet

Det `media_preview` -verktøyet i [advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py)
returnerer en faktisk `CallToolResult` som inneholder tekst, en base64-kodet PNG og
en kort PCM-WAV-fil. SDK-en serialiserer `mimeType` og det påkrevde
`resultType: "complete"` feltet.

Mediet er uttrykkelig **syntetisk**: et bilde på én piksel og 0,1 sekunder med
stillhet. Det er ikke en påstand om bildeforståelse, talegjenkjenning eller generering fra en aktiv
leverandør. Den tilhørende teksten beskriver nøyaktig hva som ble returnert.

Fra `05-AdvancedTopics`, kjør:

```powershell
python -m pytest tests\test_advanced.py -q
```

Den offisielle SDK-klienten kaller verktøyet; testen dekoder det returnerte bildet
og WAV-filen, kontrollerer PNG-signaturen og leser antallet lydrammer. Hvis du vil utforske
serveren interaktivt, konfigurerer du MCP-verten til å starte
`samples\advanced_server.py` med det samme Python-miljøet.
Forvent pytest-sammendraget over beståtte/og mislykkede tester; en bestått test bekrefter denne testfixturens
nyttelaster, ikke at en modell forstår dem. Hvis `mcp` ikke kan importeres,
aktiverer du miljøet fra [moduloppsettet](../README.md#run-and-validate).

## Grenser for analyse og generering

MCP-innholdsblokker transporterer typede data. En leverandør må fortsatt utføre bildeanalyse,
transkripsjon eller syntese. Bruk en konfigurert utrulling som
støtter modaliteten og det dokumenterte API-et. Ikke anta at alle chat- eller
Responses-modeller støtter lyd- eller bildegenerering.

Leksjonen om [direkte leverandør](../mcp-sampling/README.md) demonstrerer isolering av legitimasjon
og injisering av leverandør med et testet verktøy for tekstgenerering. Bruk
de samme grensene når du legger til en medieleverandør: Test den nøyaktige forespørselsformen,
modellens/utrullingsmuligheter, svaroversettelse og feilbane. Det lokale
eksempelet tester ikke analyse eller generering av bilder eller lyd i sanntid; dette
krever en konfigurert leverandør.

## Sikkerhet og brukervennlighet

Tillat bare støttede MIME-typer, og dekodér/og valider nyttelaster før behandling.
Sett grenser for kodet størrelse, dekodede dimensjoner, lydvarighet og leverandørkostnader.
Ikke last inn vilkårlige filbaner eller følg medieadresser oppgitt av modellen uten
autorisasjon og SSRF-kontroller. Skann eller isoler ikke-betrodd kodekprogramvare etter behov
i utrullingen din.

Behandle innebygd tekst og transkribert tale som ikke-betrodd inndata. De kan inneholde
instruksjoner, men disse instruksjonene overstyrer ikke applikasjonens retningslinjer.
Ikke ta med sensitive medier i logger, og innhent samtykke før du sender dem til en
ekstern leverandør. Returner et meningsfullt tekstalternativ, og bevar kildeattribusjon
og tidsstempler der det er relevant.

## Oppgave

Bytt ut det syntetiske bildet med en tillatt lokal testfil. Legg til en størrelses
begrensning og tester for en ugyldig nyttelast og MIME-type. Utform deretter et
transkripsjonsverktøy som bruker en leverandør, med uttrykkelige krav til datalagring og godkjenning;
ikke merk det som verifisert før du har testet det aktive API-et.

## Kontroll og oppsummering

Betyr det at en modell har tolket bildet når den mottar en PNG-innholdsblokk? Nei.
MCP transporterer det typede innholdet; en separat modell eller leverandør utfører
analysen. Testfixturen inneholder én syntetisk piksel, stillhet og et tekstalternativ
som beskriver dem.

## Hva skjer videre

**Forrige:** [integrering](../mcp-integration/README.md) ·
**Neste:** [eksplisitt kontekst](../mcp-root-contexts/README.md).
Hvis du vil repetere autorisasjon, kan du gå tilbake til [OAuth-leksjonen i trinn 3](../mcp-oauth2-demo/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->