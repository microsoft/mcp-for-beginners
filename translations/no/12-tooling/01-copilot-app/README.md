# Bruke MCP-servere i GitHub Copilot-appen

Denne leksjonen tar for seg [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Forrige:** [Oversikt over modul 12](../README.md)

**Nivå:** Middels. **Tid:** 45–90 minutter, installasjon,
nedlasting av avhengigheter og klargjøring av skytjenester ikke medregnet.

Koble en dokumentasjonsserver og en lokal kalkulator til
[GitHub Copilot-appen](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Appen er **verten**: MCP-klienten kobler seg til hver server og gjør utvalgte
verktøy **verktøy** er en operasjon serveren tilbyr, for eksempel
å legge sammen to tall. En melding alene beviser ikke at et verktøy ble kjørt; undersøk
verktøykallet og resultatet.

Øvelsene bruker to kommunikasjonsmåter, kalt **transporter**. HTTP kobler til
et nettverkssluttpunkt eller en URL. Med **stdio**, starter appen en lokal server
prosess og utveksler meldinger gjennom standard inn- og utdata.

## Læringsmål

- Finn og administrer MCP-servere i appen.
- Koble til en vertsbasert dokumentasjonsserver og kontroller verktøyresultatene.
- Registrer en lokal stdio-server med en kjørbar fil og argumenter.
- Skill mellom transportinnstillinger, autentisering og protokollkompatibilitet.

## Før du begynner

Du trenger [GitHub Copilot-appen](https://docs.github.com/en/copilot/get-started/quickstart-copilot-app),
en pålogget konto som har tillatelse til å bruke den, og tillatelse til å legge til MCP-servere.
Microsoft Learn-øvelsen trenger internettilgang. Kalkulatorøvelsen
krever en lokal økt, en klone av dette repositoriet og CPython 3.13.17.
Du trenger ikke skyressurser eller API-nøkler.

For den lokale øvelsen oppretter du et virtuelt miljø og installerer
[avhengighetene til kalkulatoreksempelet](../../03-GettingStarted/samples/python/README.md).
Det er ikke sikkert at appen arver det aktiverte miljøet eller arbeidskatalogen
fra terminalen. Noter derfor de absolutte banene til Python-kjøringsfilen og
`mcp_calculator_server.py`.

Trinnene følger [tilpasningsinstruksjonene for appen](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app).
Skjermbildene viser et eldre oppsett. Appens nåværende grensesnitt og tilkobling
til disse serverne er ikke testet her, så etiketter og forespørsler kan være annerledes.
Hvis du hindres av organisasjonens retningslinjer, kan du spørre administratoren.

## Trinn 1: Finn MCP-kontrollene

1. Velg **Tilpass**, deretter **MCP**.
2. Bla gjennom de tilgjengelige serverne, eller velg alternativet for å legge til en egendefinert server.
3. Hvis du vil administrere en server som allerede er installert, åpner du **Installert**.

MCP-servere som er konfigurert via repositoriet eller CLI, er også tilgjengelige for appen,
i henhold til de offisielle instruksjonene. Kontroller konfigurasjonens omfang før
du endrer den: en personlig installasjon og en server definert i et repositorium er ikke
den samme innstillingen. Ikke kopier VS Code-innstillinger til appen, og ikke anta at alle klienter
bruker det samme konfigurasjonsskjemaet.

Kontroller serverens utgiver, kilde, forespurte tilgang og startkommando
før installasjon. En lokal server kjører kode på maskinen som starter den.
Aktiver bare verktøyene som trengs til øvelsen, og gjennomgå verktøytillatelsene før
du tillater kjøring. Ikke anta at det å legge til en server gir ubegrenset tilgang,
eller at alle appversjoner krever omstart. Kontroller statusen og eventuelle instruksjoner
om å laste inn på nytt.

## Trinn 2: Koble til Microsoft Learn

Den [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
søker i offisiell dokumentasjon og henter artikler og kodeeksempler. Det publiserte
sluttpunktet bruker Streamable HTTP og krever ingen autentisering.
Streamable HTTP kan returnere et svar som en strøm av hendelser. Server-Sent Events
(SSE) er formatet som brukes for en slik strøm; den eldre SSE-transporten er et
separat alternativ.

1. Søk etter Microsoft Learn i **Tilpass** > **MCP**, Hvis den er oppført, velger du
   den og går gjennom installasjonsforespørslene. Hvis den ikke er oppført, legger du til en egendefinert
   server med disse verdiene:

   | Innstilling | Verdi |
   | --- | --- |
   | Navn | `Microsoft Learn` |
   | Transport | HTTP (Streamable HTTP), ikke den eldre SSE-transporten |
   | URL | `https://learn.microsoft.com/api/mcp` |
   | Autentisering | Ingen; ikke legg til legitimasjon |

2. Bekreft sluttpunktet og fullfør installasjonen. I **Installert**, kontroller
   tilkoblingsstatusen og eventuelle rapporterte feil.
3. Send følgende melding i en chat der serveren er tilgjengelig:

   ```text
   Use Microsoft Learn's microsoft_docs_search tool to find the current
   guidance for Azure Blob Storage retries with the .NET SDK.
   Include the documentation links returned by the tool.
   ```

4. Undersøk verktøykallet, argumentene og de returnerte dokumentasjonslenkene.
   Et svar fra modellen uten et verktøyresultat er ikke bevis på at
   denne tilkoblingen fungerte. Hvis verktøyet ikke er tilgjengelig, undersøker du serverstatus,
   begrensninger fra retningslinjer og feil i stedet for å regne svaret som en bekreftelse på at det virker.

Sluttpunktet har returnert resultater med den eldre `2025-03-26` revisjonen.
Støtte for `2026-07-28` er ikke fastslått; et vellykket søk
fastslår ikke hvilken revisjon appen din brukte.

Det er ikke en MCP-test å åpne sluttpunktet i en nettleser. Learn-dokumentasjonen
opplyser at nettlesertilgang kan gi HTTP 405. En mislykket tilkobling er heller ikke en
grunn til å deaktivere TLS-verifisering eller legge til legitimasjon for dette offentlige sluttpunktet.

## Trinn 3: Koble til din egen stdio-server

Bruk [Python-kalkulatoren](../../03-GettingStarted/samples/python/README.md).
Den tilbyr `add`, `subtract`, `multiply`og `divide`, og trenger ingen API-nøkkel
eller database.

1. Gå til `03-GettingStarted/samples/python` i klonen din i en terminal,
   aktiver det virtuelle miljøet som er beskrevet i eksempelets README, og kjør:

   ```powershell
   python -m pip install pytest==9.2.0
   python -m pytest -q test_calculator.py
   ```

   De samme kommandoene fungerer på macOS og Linux etter at miljøet er aktivert.
   Forvent `1 passed`. Testen starter kalkulatoren med Pythons `-u` alternativ
   for ubufret utdata. Den tester kalkulatoren via stdio, ikke tilkoblingen
   til appen. Løs eventuelle problemer med avhengigheter eller tester før du fortsetter.
2. I **Tilpass** > **MCP**, legger du til en egendefinert server med følgende innstillinger.
   De nøyaktige feltnavnene avhenger av appversjonen; det eldre skjermbildet nedenfor
   kaller stdio-transporten **Lokal**.

   | Innstilling | Verdi |
   | --- | --- |
   | Navn | `Calculator` |
   | Transport | stdio (Lokal), ikke HTTP eller eldre SSE |
   | Kommando | Absolutt bane til Python-kjøringsfilen i det virtuelle miljøet |
   | Argumenter | `-u`, deretter den absolutte banen til `mcp_calculator_server.py`, som to argumenter |
   | Miljøvariabler | Ingen påkrevd for dette eksempelet |

   For eksempel kan kommandoen på Windows være
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\.venv\Scripts\python.exe`
   og skriptargumentet kan være
   `C:\work\mcp-for-beginners\03-GettingStarted\samples\python\mcp_calculator_server.py`.
   Erstatt begge med de faktiske banene dine. Hvis en bane inneholder mellomrom, holder du
   den kjørbare filen atskilt fra argumentene. Skriv inn `-u` før skriptbanen,
   og behold skriptbanen som ett argument ved å følge skjemaets regler
   for angivelse av argumenter. Dette konfigurerer appens serverprosess separat fra testen.

   ![Skjermbilde av et eldre skjema for egendefinert server, med lokal transport, kommando, argumenter og miljøvariabler.](../../../../translated_images/no/config-stdio.7f605ca4d41a23a1.webp)

   Plassholderne for filsystemserveren i skjermbildet er ikke verdier for denne
   kalkulatorøvelsen. Verten starter stdio-prosessen; ikke start en
   separat HTTP-lytter eller angi en URL. Utenfor Windows velger du Python-kjøringsfilen
   i det virtuelle miljøet for det aktuelle operativsystemet.

3. Lagre konfigurasjonen, og kontroller serverstatusen og de tilgjengelige verktøyene.
4. Send følgende melding i en chat der serveren er tilgjengelig:

   ```text
   Use the Calculator server's add tool with a=5 and b=3.
   Show the tool result, not a mental calculation.
   ```

5. Bekreft at `add` kallet faktisk ble kjørt med disse argumentene, og
   returnerte `8`. Gjenta eventuelt med `divide`, med `a=10` og `b=0`, for å
   undersøke verktøyfeilen i stedet for å tolke den som et gyldig resultat.

For stdio brukes stdout til MCP-meldinger. Serverdiagnostikk skal i stedet sendes til stderr.
En prosess som venter på MCP-inndata i en terminal, viser verken at det har oppstått en feil
eller at alt fungerer. Bruk en MCP-klient til å kontrollere oppdagelse, oppføring og kall.

Tilkoblingen mellom appen og kalkulatoren, og hvordan feil vises, er ikke
testet her. Den frittstående testen fastslår ikke hvilken revisjon den
installerte appen din vil bruke.

## Trinn 4: Konfigurer autentisering og miljøvariabler

Følg leverandørens instruksjoner for en HTTP-server som krever autentisering.
Foretrekk vertens støttede OAuth-påloggingsflyt når leverandøren krever
OAuth, en protokoll for å gi begrenset tilgang til en tjeneste. En OAuth
klient-ID identifiserer en klient; den er ikke et tilgangs
token, og det fullfører ikke autoriseringen å angi den alene.

Hvis en leverandør uttrykkelig krever en API-nøkkel i en header, angir du den bare i
den tiltenkte serverkonfigurasjonen og kontrollerer hvordan verten lagrer den. Ikke lim inn
token i meldinger, skjermbilder, kildekode eller delte konfigurasjoner. Bruk
HTTPS for eksterne sluttpunkter; bind eventuelle HTTP-lyttere for utvikling til
loopback på maskinen som kjører klienten.

![Skjermbilde av et eldre skjema for HTTP-server, med URL, headere og et valgfritt felt for OAuth-klient-ID.](../../../../translated_images/no/config-http.b30537274d2c549a.webp)

Dette eldre skjemaet illustrerer transportspesifikke felt, ikke verifisert støtte
for OAuth-flyten til alle leverandører. Lagring av legitimasjon, OAuth-registrering,
tokenoppdatering og autentiserte tilkoblinger er ikke testet her.

For stdio angir du nødvendige miljøvariabler for underprosessen
i stedet for å legge hemmeligheter i kommandoargumentene. Ikke anta at vilkårlige variabler
fra et interaktivt skall arves. Kalkulatoren krever ingen hemmeligheter.
Gå gjennom serverens tillatelser selv når autentisering ikke er nødvendig.

## Kontroller protokollkompatibilitet separat

Den [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28/)
er grunnlaget, ikke en generell påstand om alle verter og eksterne tjenester.

- [Versjonering](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning):
  Hver moderne forespørsel inneholder protokollmetadata; det finnes ingen `initialize`
  håndtrykksutveksling. Servere implementerer `server/discover`, som klienter kan bruke til å
  finne ut hvilke versjoner og funksjoner som støttes.
- [Streamable HTTP](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/streamable-http):
  forespørsler bruker POST, versjons- og metodeheadere samt samsvarende forespørselsmetadata.
  `tools/call` krever også `Mcp-Name`. Protokolløkter og den gamle GET SSE-
  strømmen er fjernet. Svaret på en forespørsel kan fortsatt være en SSE-strøm.
- [stdio](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports/stdio):
  en lokal underprosess kommuniserer via stdin og stdout. Å velge stdio
  velger ikke i seg selv den moderne protokollen.

Det eldre **SSE** transportalternativet er ikke det samme som et SSE-svar på en
Streamable HTTP-forespørsel. Bruk det bare når du bevisst kobler til en eldre
tjeneste med en kompatibel klient. Registrer enhver eldre tilkobling som eldre,
ikke som bevis på moderne kompatibilitet.

Den frittstående testen av kalkulatoren kontrollerer moderne oppdagelse og kall; den
beviser ikke hvilken revisjon appen valgte. For din egen tilkobling registrerer du vertsversjon,
serverversjon, transport, observert protokollrevisjon, verktøyargumenter
og resultat eller feil. SDK-versjoner og en grønn tilkoblingsindikator er ikke
bevis på hva som ble sendt over ledningen.

## Feilsøking

| Symptom | Dette bør du kontrollere |
| --- | --- |
| Microsoft Learn vises ikke i listen | Legg den til som en egendefinert HTTP-server med URL-en ovenfor; kontroller organisasjonens retningslinjer og nettverkstilgang. |
| Kalkulatoren starter ikke | Kontroller de absolutte banene til Python og skriptet, at stdio-transporten er valgt, og at avhengighetene er installert i det Python-miljøet. Kjør pytest-kommandoen på nytt. |
| Kalkulatortesten får tidsavbrudd på `server/discover` | Kontroller Python- og SDK-versjonene dine, og kjør testen på nytt. Testen starter serveren med `-u`; hvis den fortsatt mislykkes, registrerer du feilen i stedet for å anta at tilkoblingen fungerer. |
| Tilkoblingen mellom appen og kalkulatoren får tidsavbrudd | Kontroller at `-u` står før skriptbanen i appens serverargumenter. Hvis tilkoblingen fortsatt mislykkes, undersøker du serverstatusen og feilen. |
| Verktøyet er ikke tilgjengelig i chatten | Kontroller serverstatusen og aktiverte verktøy i **Installert**, og se deretter gjennom eventuelle forespørsler om tillatelser eller feil. Bekreft at chatten bruker miljøet der serveren er tilgjengelig. |
| Et svar inneholder ikke et verktøykall | Be uttrykkelig om det navngitte verktøyet, og undersøk kallet. Ikke regn et svar uten verktøybruk som en vellykket tilkobling. |
| Divisjon med null gir en feil | Dette er forventet: eksempelet avviser en divisor på null. Prøv en divisor som ikke er null for å få et vellykket resultat. |

Ikke deaktiver TLS-verifisering eller del legitimasjon for å omgå en feil.

## Oppsummering

Du har lært hvordan du konfigurerer en vertsbasert HTTP-server og en lokal stdio-server,
og hvordan du skiller et faktisk verktøykall fra et ubekreftet svar. Hold
autentisering, verktøytillatelser og protokollkompatibilitet som separate kontroller
når du kobler til dine egne tjenester.

Som en siste kontroll kan du forklare hvorfor et vellykket `add` resultat ikke beviser at appen
brukte `2026-07-28`: en kompatibel eldre tilkobling kan gi det samme resultatet.
Når du er ferdig, deaktiverer eller fjerner du kalkulators server i **Tilpass** >
**Installert** hvis du ikke lenger trenger den.

Gå tilbake til [moduloversikten](../README.md#finish-the-journey) for å velge et
neste prosjekt eller dele det du har lært.

## Flere ressurser

- [Tilpass GitHub Copilot-appen](https://docs.github.com/en/copilot/how-tos/github-copilot-app/customize-github-copilot-app)
- [Referanse for konfigurasjon av apprepositoriet](https://docs.github.com/en/copilot/reference/github-copilot-app-reference/repository-configuration)
  Bruker `.github/github-app.yml` for appinnstillinger i repositoriet; ikke anta at dette er et
  konfigurasjonsskjema for MCP-servere.
- [Microsoft Learn MCP Server](https://learn.microsoft.com/en-us/training/support/mcp)
- [Kommunikasjonskanaler for MCP-fellesskapet](https://modelcontextprotocol.io/community/communication)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->