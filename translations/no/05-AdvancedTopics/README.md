# Avanserte emner i MCP

Denne leksjonen er rettet mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Python-eksemplene bruker **3.13.17** og den offisielle `mcp` SDK-en **2.3.0**.
OAuth-eksempelet bruker Java **25.0.5.1+2**, Spring AI **2.1.0**, og MCP Java
SDK-en **2.2.0**. Se [kjørbare eksempler](./samples/README.md) for alle leverandørversjoner
og [OAuth-oppsett](./mcp-oauth2-demo/README.md) for Maven- og Spring Boot-versjoner.

[![Avansert MCP: sikre, skalerbare og multimodale AI-agenter](../../../translated_images/no/06.42259eaf91fccfc6.webp)](https://youtu.be/4yjmGvJzYdY)

Velg bildet for å se leksjonsvideoen.

Utforsk multimodal integrering, skalerbarhet, sikkerhet og
integrering for bedrifter i Model Context Protocol (MCP) -applikasjoner.

## Hvor denne modulen passer inn

Modulnumrene angir ikke rekkefølgen du bør lese alle leksjonene i. Gå tilbake til
denne oversikten på to tidspunkter i den veiledede læringsreisen:

1. **Trinn 3: autorisasjon.** Fullfør [Modul 02 om sikkerhet](../02-Security/README.md)
   og [enkel autentisering](../03-GettingStarted/11-simple-auth/README.md).
   Gå deretter gjennom [OAuth](./mcp-oauth2-demo/README.md) og
   [Microsoft Entra ID](./mcp-security-entra/README.md), i denne rekkefølgen. Gå deretter tilbake
   til [testing](../03-GettingStarted/08-testing/README.md) og distribusjon.
2. **Trinn 5: avanserte emner.** Etter [Modul 09](../09-CaseStudy/README.md),
   går du tilbake hit og velger de andre leksjonene ut fra målene dine. Begynn med
   [integrering](./mcp-integration/README.md), eller velg et emne fra tabellen.

Leksjonene om OAuth og Entra er på mellomnivå; de andre leksjonene er avanserte.
Beregn omtrent **60–120 minutter per leksjon**, utenom oppsett, nedlastinger
og klargjøring av skytjenester. Oversikten er til navigering, ikke en tidsbestemt leksjon.

## Oversikt

Bruk de lokale eksemplene til å lære hvordan protokollen fungerer, og vurder deretter identitet,
tilgjengelighet for tjenester og kapasitet hver for seg før distribusjon.

De kjørbare leksjonene bruker moderne oppdagelse og metadata for hver forespørsel, uten et
innledende håndtrykk eller en protokolløkt. De utdaterte eksemplene med Roots og Sampling
er erstattet med eksplisitt kontekst og direkte kall til leverandører.
Tasks er en valgfri utvidelse, ikke en eksperimentell kjernefunksjon.
En forespørsel med flere rundeturer (MRTR) lar en server be om flere inndata og
klienten prøve operasjonen på nytt med svaret.

## Læringsmål

Når du er ferdig med denne leksjonen, skal du kunne:

- Implementere multimodale funksjoner i MCP-rammeverk
- Utforme skalerbare MCP-arkitekturer for krevende scenarier
- Bruke beste praksis for sikkerhet i tråd med MCPs sikkerhetsprinsipper
- Integrere MCP med AI-systemer og rammeverk for bedrifter
- Optimalisere ytelse og pålitelighet i produksjonsmiljøer

## Leksjoner og eksempelprosjekter

| Lenke | Tittel | Beskrivelse |
| ------ | ------- | ------------- |
| [5.1 Integrering med Azure](./mcp-integration/README.md) | Integrer med Azure | Lær hvordan du integrerer MCP-serveren din på Azure |
| [5.2 Multimodalt eksempel](./mcp-multi-modality/README.md) | MCP-eksempler med flere modaliteter | Eksempler på lyd, bilder og multimodale svar |
| [5.3 MCP OAuth2-eksempel](./mcp-oauth2-demo/README.md) | OAuth2-demo | Lokal, ressursbundet autorisasjon og ekte MCP-verktøy; Azure-distribusjon krever separat konfigurasjon og validering. |
| [5.4 Eksplisitt kontekst](./mcp-root-contexts/README.md) | Eksplisitt kontekst | Send kontekst gjennom argumenter, ressurs-URI-er og autoriserte håndtak opprettet av serveren |
| [5.5 Ruting](./mcp-routing/README.md) | Ruting | Lær om ulike typer ruting |
| [Kall en modell direkte](./mcp-sampling/README.md) | Kall en modell direkte | Erstatt den utdaterte Sampling-funksjonen med avgrensede, eksplisitt konfigurerte kall til leverandører |
| [5.7 Skalering](./mcp-scaling/README.md) | Skalering | Lær om skalering |
| [5.8 Sikkerhet](./mcp-security/README.md) | Sikkerhet | Sikre MCP-serveren din |
| [5.9 Eksempel på nettsøk](./web-search-mcp/README.md) | MCP for nettsøk | Python MCP-server og -klient som integreres med SerpAPI for nettsøk, nyhetssøk, produktsøk og spørsmål og svar i sanntid. Viser orkestrering av flere verktøy, integrering med eksterne API-er og robust feilhåndtering. |
| [5.10 Strømming i sanntid](./mcp-realtimestreaming/README.md) | Strømming | Strømming av sanntidsdata har blitt avgjørende i dagens datadrevne verden, der bedrifter og applikasjoner trenger umiddelbar tilgang til informasjon for å kunne ta beslutninger i tide. |
| [5.11 Nettsøk i sanntid](./mcp-realtimesearch/README.md) | Nettsøk | Nettsøk i sanntid: Slik endrer MCP nettsøk i sanntid ved å tilby en standardisert tilnærming til kontekststyring på tvers av AI-modeller, søkemotorer og applikasjoner. |
| [5.12 Entra ID-autentisering for Model Context Protocol-servere](./mcp-security-entra/README.md) | Entra ID-autentisering | Microsoft Entra ID tilbyr en robust, skybasert løsning for identitets- og tilgangsstyring som bidrar til å sikre at bare autoriserte brukere og applikasjoner kan samhandle med MCP-serveren din. |
| [5.13 Integrering med Microsoft Foundry Agent](./mcp-foundry-agent-integration/README.md) | Integrering med Microsoft Foundry | Lær hvordan du integrerer Model Context Protocol-servere med Microsoft Foundry-agenter, slik at du får kraftig verktøyorkestrering og AI-funksjoner for bedrifter med standardiserte tilkoblinger til eksterne datakilder. |
| [5.14 Kontekstutforming](./mcp-contextengineering/README.md) | Kontekstutforming | Fremtidige muligheter med teknikker for kontekstutforming i MCP-servere, inkludert kontekstoptimalisering, dynamisk kontekststyring og strategier for effektiv promptutforming i MCP-rammeverk. |
| [5.15 Egendefinert MCP-transport](./mcp-transport/README.md) | Egendefinert transport | Lær hvordan du implementerer egendefinerte transportmekanismer for spesialiserte MCP-kommunikasjonsscenarier. |
| [5.16 Grundig gjennomgang av protokollfunksjoner](./mcp-protocol-features/README.md) | Protokollfunksjoner | Mestre avanserte protokollfunksjoner, inkludert fremdriftsvarsler, avbryting av forespørsler, ressursmaler og mønstre for feilhåndtering. |
| [5.17 Motstridende resonnering med flere agenter](./mcp-adversarial-agents/README.md) | Motstridende agenter | Bruk to agenter med motstridende standpunkter og et felles sett med MCP-verktøy for å avdekke hallusinasjoner og grensetilfeller og produsere bedre kalibrerte resultater gjennom strukturert debatt. |
| [5.18 Driftet agent med Foundry Toolbox](./mcp-foundry-toolbox/README.md) | Foundry Toolbox | **Valgfritt – krever skytjenester.** Bygg en driftet Python- eller .NET-agent som henter verktøyene sine fra en Microsoft Foundry Toolbox, spør brukeren før verktøy som krever godkjenning, låser Toolbox-versjoner og bruker verktøysøk. Krever betalte Azure (ressurser). |
| [5.19 Betautvidelser](./mcp-beta-extensions/README.md) | Utvidelser | **Valgfritt.** Sammenlign Skills, Server Cards og Events etter livssyklusfase og dato, og kjør deretter en lokal Events-fixture i avspørringsmodus. Ingen av disse er obligatoriske kjernefunksjoner. |
| [5.20 Tasks-utvidelsen: returner en oppgave, ikke et løfte](./mcp-tasks/README.md) | Utvidelser | Forhandle om Beta-utvidelsen Tasks, returner et varig oppgavehåndtak for et langt verktøykall, og hent deretter status, oppgi inndata med `tasks/update`, avbryt og fortsett etter en omstart. Tasks brukes ikke uten at dette aktiveres uttrykkelig. |
| [5.21 Gateway-policy: autoriser forespørselen som gatewayen faktisk videresender](./mcp-gateway-policy/README.md) | Gatewayer | Kontroller ruting og `Mcp-Param-*` headere mot brødteksten, autoriser ut fra tokenet, krev høyere tilgangsomfang ved behov, viderefør W3C-sporingskontekst og prøv tapte skrivinger på nytt på en sikker måte. Python og TypeScript, med en valgfri APIM-policy. |
| [5.22 Bedriftsautentisering: hvem utstedte dette tokenet, og hvem er det til?](./mcp-enterprise-auth/README.md) | Bedriftsautorisering (valgfritt) | Sammenlign delegering av brukerrettigheter, klientlegitimasjon og utveksling av Enterprise-Managed Authorization ID-JAG etter utsteder og målgruppe, kun med lokale utstedere. Python, TypeScript. |
## Kjør og valider

For de lokale Python-eksemplene åpner du PowerShell i `05-AdvancedTopics` og
oppretter og aktiverer et virtuelt miljø:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
$env:PYTHONUNBUFFERED = "1"
python -m pip install -r requirements-test.txt
python -m pytest tests -q
python samples\advanced_client.py
python samples\queue_transport.py
```

Klienten skriver ut valgt protokoll, verktøy, en ressurs og et avgrenset
observasjonsresultat. Testkommandoen rapporterer en oversikt over beståtte/og mislykkede tester. Hvis en
PowerShell-policy hindrer aktivering, bruker du `.\.venv\Scripts\python.exe`
i stedet for `python` i hver kommando. Hvis en avhengighet ikke kan installeres,
kontrollerer du Python-versjonen og pakkefeilen før du prøver på nytt.

På Windows med Python 3.13.14 fikk stdio-klienten og den frakoblede notatboken
tidsavbrudd under oppdagelse uten `PYTHONUNBUFFERED=1`; da den ble angitt som vist, kunne
begge kjøres. Den underliggende årsaken er ukjent, og løsningen kan oppføre seg
annerledes med Python 3.13.17. Hvis oppdagelsen fortsatt får tidsavbrudd, bruker du
øvelsen med kø i samme prosess og rapporterer feilen i stedet for å regne det som en
vellykket kjøring.

Den [eksempeloversikten](./samples/README.md) kobler hver leksjon til kjørbar kildekode.
Testene bruker faktiske offisielle MCP-klienter med simulerte grenser mot/skyleverandører.
Den [frakoblede notatboken](./mcp-foundry-agent-integration/mcp_support_local.ipynb)
krever ingen legitimasjon for skytjenester. For agentintegrering bruker du Python-broen
og den frakoblede protokolløvelsen.

**IKKE VERIFISERT:** Direkte Azure/Foundry, eksterne identitetsleverandører, SerpAPI
og distribusjon av meldingsmeglere er ikke testet her, fordi nødvendige ressurser
og legitimasjon ikke var tilgjengelige. Belastningsegenskaper er ikke målt;
mål dem i ditt eget distribusjonsmiljø.
Syntetiske lokale data er tydelig merket og brukes
aldri som reserveløsning i produksjon. Lokale HTTP-eksempler med aritmetikk er ikke sikre distribusjoner;
bruk OAuth-eksempelet for en beskyttet transport, og se gjennom gjeldende
[autorisasjons](./mcp-security/README.md) krav.

## Flere referanser

Se følgende ressurser for den mest oppdaterte informasjonen om avanserte MCP-emner:

- [MCP-dokumentasjon](https://modelcontextprotocol.io/)
- [MCP-spesifikasjon (2026-07-28)](https://modelcontextprotocol.io/specification/2026-07-28/)
- [GitHub-repositorium](https://github.com/modelcontextprotocol)
- [Open Worldwide Application Security Project (OWASP) risikoer][owasp] -
  Sikkerhetsrisikoer og tiltak
- [Sherpa-sikkerhetsworkshop](https://azure-samples.github.io/sherpa/) -
  Praktisk sikkerhetsopplæring

[owasp]: https://microsoft.github.io/mcp-azure-security-guide/mcp/

## Viktig å huske

- Multimodale MCP-implementeringer utvider AI-funksjoner utover tekstbehandling
- Skaler distribusjoner for bedrifter med målt horisontal og vertikal skalering
- Omfattende sikkerhetstiltak beskytter data og sikrer riktig tilgangskontroll
- Integrer Azure OpenAI og Microsoft Foundry gjennom eksplisitte grenser
- Optimaliser arkitekturen og styr ressursene bevisst

## Øvelse

Utform en MCP-implementering på bedriftsnivå for et bestemt bruksområde:

1. Identifiser krav til flere modaliteter for bruksområdet ditt
2. Beskriv sikkerhetskontrollene som trengs for å beskytte sensitive data
3. Utform en skalerbar arkitektur som kan håndtere varierende belastning
4. Planlegg integreringspunkter med AI-systemer for bedrifter
5. Dokumenter mulige ytelsesflaskehalser og strategier for å redusere dem

## Flere ressurser

- [Dokumentasjon for Azure OpenAI](https://learn.microsoft.com/en-us/azure/ai-services/openai/)
- [Dokumentasjon for Microsoft Foundry](https://learn.microsoft.com/azure/foundry/)

---

## Hva skjer videre

I trinn 3 begynner du med [OAuth](./mcp-oauth2-demo/README.md). I trinn 5
begynner du med [integrering](./mcp-integration/README.md) eller bruker leksjonstabellen
til å velge et avansert emne. Når du er ferdig med emnene du har valgt, fortsetter du til
[bidrag fra fellesskapet](../06-CommunityContributions/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->