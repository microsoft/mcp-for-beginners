# Fellesskapet og bidrag

Denne leksjonen tar sikte på [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

**Nivå:** Middels. **Anslått tid:** 20–40 minutter, utenom oppsett.
Den valgfrie [praktiske CSV-øvelsen](samples/python/README.md) tar anslagsvis
45–90 minutter, utenom oppsett.

**Før du begynner:** Fullfør [avanserte emner i modul 05](../05-AdvancedTopics/README.md),
eller gå gjennom leksjonene der etter behov. Du bør vite hvordan en MCP-klient kaller et verktøy på en
server og være komfortabel med å lese Python-funksjoner og JSON. Til den
valgfrie øvelsen trenger du også en terminal og Python; README-eksempelet
inneholder instruksjoner for oppsett.

[![Slik bidrar du til MCP: verktøy, dokumentasjon, kode og mer](../../../translated_images/no/07.1179f6de46ff196e.webp)](https://youtu.be/v1pvCYAWpRE)

Velg bildet for å se leksjonen. Bruk den versjonerte kilden nedenfor når
videoen viser eldre SDK-syntaks eller bidragsrutiner.

## Oversikt

Bidra til Model Context Protocol (MCP) gjennom dokumentasjon, feilrapporter
programvareutviklingssett (SDK) rettelser og uavhengig vedlikeholdte
servere. Denne leksjonen kombinerer veiledning for fellesskapet med et kjørbart verktøy for
kommaseparerte verdier (CSV), et tekstformat for tabelldata.

Et SDK er et bibliotek som hjelper deg med å implementere protokollen. Eksempelet bruker
Python SDK `mcp==2.3.0` og CPython `3.13.17`. Pakkeversjonen og
protokollrevisjonen er forskjellige identifikatorer.

## Læringsmål

Når du er ferdig med denne leksjonen, kan du:

- Finne riktig MCP-fellesskap og bidragskanal.
- Skille mellom endringer i spesifikasjonen og bidrag til SDK-er og servere.
- Kjøre og utforske et egendefinert MCP-verktøy.
- Forberede et avgrenset bidrag med etterprøvbare bevis.
- Forklare hvordan du deler en server uten å finne på et pakke-API på protokollnivå.

## MCP-fellesskapets økosystem

Protokollansvarlige, SDK-ansvarlige, serverforfattere, integrasjonstilbydere
og brukere bidrar i forskjellige lagre. Begynn med prosjektets
bidragsveiledning i stedet for å anta at én prosess gjelder overalt.
En **sak** beskriver et problem eller et forslag; en **pull-forespørsel (PR)** foreslår
en konkret endring som andre kan vurdere. En server tilbyr operasjoner kalt
**verktøy**, og en klient ber om disse operasjonene på vegne av verten sin.

### Offisielle kanaler og ressurser

- [MCP-organisasjonen på GitHub](https://github.com/modelcontextprotocol)
- [MCP-dokumentasjon](https://modelcontextprotocol.io/)
- [MCP-spesifikasjon](https://modelcontextprotocol.io/specification/2026-07-28/)
- [MCP-kommunikasjonskanaler](https://modelcontextprotocol.io/community/communication)
- [Arbeids- og interessegrupper](https://modelcontextprotocol.io/community/working-interest-groups)
- [Referanseservere](https://github.com/modelcontextprotocol/servers)
- [Oversikt over offisielle SDK-er](https://modelcontextprotocol.io/docs/sdk)
- [MCP Registry](https://modelcontextprotocol.io/registry/about)

### Ressurser fra fellesskapet

Kataloger vedlikeholdt av fellesskapet, som
[Awesome MCP Servers](https://github.com/wong2/awesome-mcp-servers) og
[PulseMCP](https://www.pulsemcp.com/) hjelper deg med å finne prosjekter. De er ikke
bevis på at en server er trygg, vedlikeholdt eller kompatibel med verten din.
Gå gjennom kildekoden, utgivelseshistorikken, forespurte tillatelser og testbevis.
Bruk den offisielle kommunikasjonssiden for å finne aktuelle diskusjonskanaler
i stedet for å stole på en ubekreftet invitasjon eller tagg.

## Bidra til MCP

### Velg riktig type bidrag

Et **skjema** beskriver datastrukturen. En **regresjonstest** fanger opp et
tidligere observert problem hvis det oppstår på nytt.

| Bidrag | Dokumentasjon som bør inkluderes |
| --- | --- |
| Spesifikasjon eller skjema | Problem, revisjon, gruppediskusjon, prototype |
| Feilretting i SDK | Nøyaktig utgivelse, reproduksjon, feilende regresjonstest |
| Dokumentasjon | Kildebasert rettelse, lenker, kjørbare eksempler |
| Nytt verktøy eller ny server | Versjoner, skjemaer, grenser, tester, installasjon |
| Støtte fra fellesskapet | Reproduksjonsdetaljer uten private data |

Bruk bidragsveiledningen for spesifikasjonen ved protokollendringer,
sakssystemet til det berørte SDK-et ved SDK-feil og veiledningen i dokumentasjonslageret
ved rettelser i dokumentasjonen. Nye servere kan ligge i egne lagre.

Dokumentasjon, saksbehandling, testing, veiledning og forbedringer av tilgjengelighet
er også verdifulle bidrag. Følg hvert lagers retningslinjer for oppførsel,
lisens, bidragskrav og regler for å opplyse om bruk av KI-assistanse.

### Prosess for bidrag til spesifikasjonen

Den [offisielle bidragsveiledningen](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md)
krever konkrete implementasjonsbevis og leder forslag gjennom
[prosessen for forslag til spesifikasjonsforbedringer (SEP) prosessen](https://modelcontextprotocol.io/community/sep-guidelines).
Diskuter et forslag med den relevante arbeidsgruppen før du utarbeider det, og
skaff en sponsor før du markerer en SEP-pull-forespørsel som klar for gjennomgang.

På datoen da dette ble kontrollert, kunne bare medlemmer av `modelcontextprotocol` GitHub
organisasjonen opprette pull-forespørsler til spesifikasjonslageret.
Ikke-medlemmer bør bruke saksmalene eller arbeidsgruppene for å få en endring
vurdert. Denne begrensningen gjelder ikke generelt for SDK-er eller uavhengige
serverlagre; les veiledningen for hvert enkelt lager.

### Sett opp mållageret

For arbeid med spesifikasjonen følger du de gjeldende
[oppsettinstruksjonene](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/CONTRIBUTING.md#getting-started).
Bruk dets `.nvmrc` (Node-versjon) og låsefilens (avhengighetsversjoner), ikke
kjøretidskravene til et uvedkommende SDK. Skriptnavnene nedenfor ble kontrollert mot
[`package.json` ved `a9a4523`](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/a9a45238191648195b4ebff61afe88d9dfdc0a8b/package.json):

| Oppgave | Oppstrøms skript |
| --- | --- |
| Valider TypeScript-skjemakilden | `npm run check:schema:ts` |
| Generer skjemaartefakter på nytt | `npm run generate:schema` |
| Kontroller dokumentasjonen | `npm run check:docs` |
| Formater kildekode og dokumentasjon | `npm run format` |
| Forhåndsvis dokumentasjonen | `npm run serve:docs` |

Den lokale CSV-øvelsen kjører ikke disse oppstrømskommandoene. Noen krever et
POSIX-kompatibelt skall, for eksempel Bash; se den oppstrøms veiledningen for
miljøet ditt. Ikke rediger genererte skjemaartefakter manuelt.

## Bidragsøvelse: en lokal CSV-server

Et MCP-verktøy er en operasjon som tilbys av en server, ikke en underklasse fra et
protokolldefinert «standardbibliotek». Dette eksempelet, laget for undervisningen, bruker
det offisielle Python SDK-ets `MCPServer` og `@mcp.tool()` API-er.

Åpne [det kjørbare eksempelet og oppsettinstruksjonene](samples/python/README.md).
Øvelsen er valgfri: Du kan lese bidragsveiledningen og fortsette
til modul 07 uten å installere noe. Kommunikasjonen skjer via standard
inn- og utdata (stdio), en kanal mellom lokale prosesser.
Hele kildekoden består av:

- [Server](../../../06-CommunityContributions/samples/python/csv_server.py): oppsummer CSV, filtrer rader etter et
  bokstavelig delstrengtreff, eller konverter rader til JSON-kompatible poster.
- [Klient](../../../06-CommunityContributions/samples/python/client.py): start serveren via stdio, send
  oppdagelsesforespørsel, vis verktøyet og prøv hver operasjon.
- [Tester](../../../06-CommunityContributions/samples/python/test_csv_server.py): kontroller CSV-atferd, begrensede
  inndata, synlige feil og faktiske protokollforespørsler.

Øvelsen godtar bare CSV-tekst. Den henter ikke URL-er, leser ikke lokale filer,
laster ikke inn modeller og krever ikke pandas. Inndata er begrenset til 16 384 byte med UTF-8
(en tegnkoding), 100 datarader og 32 kolonner. Den avviser
dupliserte eller tomme overskrifter og rader med inkonsekvent antall felt. CSV-verdier forblir
strenger: Konvertering utleder ikke
numeriske typer, kjører ikke formler og endrer ikke filer.

### Bidra med en feilretting

Tenk deg at et CSV-filter feilaktig behandler brukerens søkeverdi som et regulært
uttrykk. En bokstavelig `.` ville da treffe nesten hver rad i stedet for et
punktum. Eksempelets
[`test_literal_filter`](../../../06-CommunityContributions/samples/python/test_csv_server.py) viser den tiltenkte
atferden med et ekte verktøykall. Dette er en undervisningsøvelse, ikke en påstand
om at et offisielt SDK har denne feilen.

Når du bidrar til et eksisterende prosjekt:

1. Gjenskap den rapporterte atferden med utgangspunkt i en bestemt utgivelse.
2. Legg til en avgrenset regresjonstest som feiler før rettelsen.
3. Gjør den minste nødvendige rettelsen og kjør prosjektets foreskrevne kontroller.
4. Beskriv årsaken, forventet atferd og observerte resultater i PR-en.

### Utvid verktøyet

Velg én forbedring, for eksempel å velge et delsett av kolonnene. Definer
kontrakten for/inndata og utdata, behold de eksisterende grensene, avvis ukjente kolonner,
og legg til en ekte klienttest før du endrer implementasjonen. Ikke returner
en suksessmelding for en operasjon som ikke er implementert.

Serveren implementerer allerede oppsummering, filtrering og konvertering. En transformasjonsoperasjon
annonseres med vilje ikke; å legge den til er en utvidelsesoppgave,
ikke en uferdig kodebane skjult bak et vellykket svar.

### Forstå gjeldende protokollatferd

MCP `2026-07-28` sender med versjon, identitet og funksjoner i hver forespørsel;
den bruker ikke et initialiseringshåndtrykk eller en MCP-økt-ID. Se
[versjonering og kompatibilitet](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning).

Eksempelklienten ber om `server/discover` for å spørre serveren hvilke protokoll
versjoner og funksjoner den støtter. Den validerer svaret og velger
målrevisjonen. Den låste Python-klienten kan ellers bruke et lokalt opprettet
oppdagelsesresultat, så den eksplisitte forespørselen kontrollerer den faktiske serveren. Deretter
viser den verktøyet og utfører ekte stdio-kall.

SDK-et genererer og validerer verktøyets inndataskjema (en beskrivelse av
godtatte argumenter) fra den annoterte funksjonssignaturen. Programmets
validering håndhever fortsatt grensene for UTF-8-byte og rader.
Ugyldig CSV gir et feilresultat fra verktøyet, ikke oppdiktede data eller et vellykket
tomt svar. Testene kontrollerer også at en protokollrevisjon som ikke støttes, avvises.

## Opprette og dele MCP-servere

### Bruk et offisielt SDK

Den [SDK-oversikten](https://modelcontextprotocol.io/docs/sdk) lenker til språk
implementasjoner og støttegradene deres. For et annet språk kan du begynne med
de gjeldende eksemplene og pakkemanifestene, i stedet for å oversette Python-
klassenavn til gjetninger om API-er.

Dette modulens kjørbare eksempel er skrevet i Python. For et annet språk følger du
bidragsveiledningen for SDK-et og kontrollerer den valgte utgivelsen før publisering.

### Del kode og installasjonsinstruksjoner

Del et serverlager med lisens, låste avhengigheter, kjørbar
kildekode, tester og en README. Dokumenter transporten, støttede protokoll
revisjoner, skjemaer for inndata/og utdata, feiltyper, tillatelser og ressursgrenser.
Skill mellom en lokal stdio-prosess og en ekstern tjeneste.

Hvis du distribuerer en Python-pakke, følger du
[brukerveiledningen for pakking av Python](https://packaging.python.org/en/latest/tutorials/packaging-projects/).
Bruk den gjeldende `pyproject.toml` arbeidsflyten og test installasjonen av den bygde
artefakten i et rent miljø. Ikke anta at import av en oppdiktet
`mcp_tools` eller `mcp_server` pakke implementerer MCP SDK-et. Den offisielle SDK-
avhengigheten som brukes her, er `mcp`.

Denne øvelsen publiserer ikke en pakke, sender ikke inn en oppføring i et register og distribuerer ikke
en ekstern tjeneste. Publisering krever egen pakkeidentitet, legitimasjon
og gjennomgang av utgivelsen. Legg aldri legitimasjon i kildekode eller logger.

### Bruk det eksisterende MCP Registry

Det [offisielle MCP Registry](https://modelcontextprotocol.io/registry/about)
tilbyr allerede oppdagelse av servermetadata. Det peker til pakker eller eksterne
servere; det er ikke en pakkevert eller et register over individuelle verktøykall.
Det er for øyeblikket dokumentert som en forhåndsvisning, så sjekk gjeldende skjema og
[publiseringsveiledning](https://modelcontextprotocol.io/registry/quickstart)
før du sender inn metadata.

For et fellesskapsprosjekt kan du vurdere å forbedre dokumentasjonen eller lage en
skrivebeskyttet katalog basert på det dokumenterte API-et. Ikke forveksle en demonstrasjon av CRUD i minnet
med et produksjonsregister. Publisering og sletting krever identitets
verifisering, autorisasjon, varig lagring, tiltak mot misbruk og en
driftsansvarlig. En registeroppføring erstatter ikke en gjennomgang av serveren.

### Laboratorieøvelse: oppdagelse er ikke det samme som tillit

[Oppdagelse er ikke det samme som tillit](discover-vs-trust/README.md) (45–60 min,
pluss en valgfri tilleggsoppgave på 15 minutter) sammenligner en registeroppføring, et server
kort, `server/discover`, og `tools/list`. Du validerer et lokalt `server.json`
mot et låst skjema og tilhørende pakkemetadata, låser verktøydefinisjoner slik at en
endret beskrivelse krever ny godkjenning, og skiller oppdagelse fra
tillatelser. Sammenligningen av [utvidelser](discover-vs-trust/extensions-comparison.md)
merker Skills, Server Cards og Events med publisert livssyklusstadium.
Ingenting publiseres til et ekte register.

## Samarbeid og beste praksis for deling

Hold pull-forespørsler avgrensede og svar konstruktivt på tilbakemeldinger. En nyttig
gjennomgang undersøker:

- **Tydelighet:** Kan en annen bidragsyter installere og forstå eksempelet?
- **Korrekthet:** Dekker testene faktisk protokollatferd og feilsituasjoner?
- **Kompatibilitet:** Er SDK-et, kjøretidsmiljøet og protokollrevisjonen tydelig angitt?
- **Tillatelser:** Er datatilgang, eksterne kall og bivirkninger tydelige?
- **Fullstendighet:** Er avhengigheter, begrensninger og kommandoer dokumentert?

Rapporter sikkerhetsproblemer privat i henhold til sikkerhets
retningslinjene til målprosjektet. Ikke legg uopplyste detaljer, tokener, private CSV-data eller sensitive
reproduksjonslogger i en offentlig sak eller PR.

## Viktig å huske

- Velg riktig lager og følg den gjeldende bidragsprosessen der.
- Bruk offisielle SDK-API-er og vær tydelig på hva som er laget for undervisningen.
- Test vellykkede operasjoner og feil via den faktiske transporten.
- Del etterprøvbare bevis, ikke påstander om at uprøvde eksempler fungerer.
- Skill mellom pakkedistribusjon, serveroppdagelse og verktøykall.

## Sjekk hva du har lært

1. En server returnerer feil rader for et bokstavelig filter. Hvor ville du rapportert
   problemet, og hvilke bevis ville hjulpet en vedlikeholder med å gjenskape det?
2. Hvorfor er ikke en oppføring i et register bevis på at en server er trygg å kjøre?
3. Hvorfor ber eksempelet uttrykkelig om `server/discover`?

<details>
<summary>Forslag til svar</summary>

1. Bruk serverens feilsporer, og ta med versjonen, et lite, ikke-sensitivt
   inndata, forventet resultat, faktisk resultat og trinn for å gjenskape problemet.
2. En oppføring beskriver en server; den validerer ikke uavhengig serverens kode,
   tillatelser, vedlikehold eller kompatibilitet.
3. Forespørselen sjekker versjonene og funksjonene som den faktiske serveren oppgir,
   i stedet for å stole på klientens lokalt opprettede oppdagelsesresultat.

</details>

For å øve kan du kjøre [den valgfrie CSV-øvelsen](samples/python/README.md), og deretter
prøve forbedringen i [Utvid verktøyet](#extend-the-tool). Hvis du deler en
endring, følger du bidragspolicyen til prosjektet det gjelder.

## Flere ressurser

- [Python SDK `v2.3.0` kildekode](https://github.com/modelcontextprotocol/python-sdk/tree/v2.3.0)
- [Bidragsveiledning for Python SDK](https://github.com/modelcontextprotocol/python-sdk/blob/main/CONTRIBUTING.md)
- [MCP-fellesskapsprosjekter](https://github.com/topics/model-context-protocol)

## Hva nå?

Forrige: [Avanserte emner](../05-AdvancedTopics/README.md) |
Valgfri øvelse: [Lokalt CSV-eksempel](samples/python/README.md) |
Neste: [Lærdom fra tidlig bruk](../07-LessonsfromEarlyAdoption/README.md)

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->