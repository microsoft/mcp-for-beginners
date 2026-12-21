# Beste praksis og optimalisering

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Bruk CPython **3.13.17**, **mcp 2.3.0**, og valgfri Inspector **2.18.0**.
Fullfør [den delte løsningen](../solution/README.md) før avslutningsprosjektet.
Sett av 45–90 minutter, ikke medregnet oppsett og klargjøring. Gå gjennom de foregående
laboratorieoppgavene først. De aktive oppgavene for datainnhenting, database, pakking og sky krever
de respektive valgfrie avhengighetene.

## Læringsmål

- Utfør ytelsesoptimaliseringer basert på målinger.
- Sikre grensene for applikasjon, identitet, nettverk og database.
- Utform skalerbare distribusjonsmønstre.
- Etabler prosedyrer for overvåking, vedlikehold og gjenoppretting.
- Kontroller kostnadene uten å skjule feil.
- Bidra med reproduserbare forbedringer til MCP-fellesskapet.

## Optimaliser ut fra dokumenterte forhold

Behold grensene for navngitte spørringer og leietakere når du justerer ytelsen. Begynn med
spørringsplaner, ventetid i tilkoblingspoolen og leverandørforsinkelse på et kjent datasett. Bevar nøyaktige
resultater og isolering av leietakere når du sammenligner en indeks, hurtigbuffer eller rangeringsendring.

Ikke deaktiver sekvensielle skanninger globalt, angi privilegerte serverinnstillinger ved
vanlige pool-tilkoblinger eller øk poolgrensene basert bare på antall CPU-er. Ta høyde for
hver replika, inntaksprosess, vedlikeholdsoppgave og nedstrømskvote.
Tidsavbrudd og kansellering må rulle tilbake og frigjøre tilkoblinger.

Hurtigbufring innfører en ny datagrense. Nøkkelsett resultater med leietaker, identitet som er relevant for autorisasjon,
identitet/policyversjon, spørringsargumenter og modellens/korpusversjon, der det er relevant.
Begrens størrelsen og levetiden til hurtigbufferen. Tilbakekalling og dataoppdateringer krever ugyldiggjøring.
Opplæringsappen unngår med hensikt en prosessglobal hurtigbuffer for resultaters/innbygginger,
slik at ingen skjult hurtigbuffer kan lekke resultater fra ett datalager til et annet.

## Bevar sikkerhetsmodellen

Gå gjennom [sikkerhetslaboratoriet](../02-Security/README.md) før du eksponerer noe nettverks
endepunkt. En sjekkliste for produksjon omfatter oppdaterte OAuth-metadata,/PKCE/ressurs
indikatorer, nøyaktig validering av utstederens svar, kontroller av målgruppe, ingen
videreformidling av token, Host/Origin/DNS-beskyttelse, minste privilegium, parameteriserte SQL-spørringer,
leietakersikre nøkler og reelle negative RLS-tester.

Ingen modell/verktøyargument gir tilgang til datalageret. Et fortsettelseshåndtak må være
eksplisitt, knyttet til anroperen, avgrenset, tidsbegrenset og tilbakekallbart, og autorisasjonen må
kontrolleres på nytt ved hver bruk. Gjør aldri requestState, oppdagelse, en databaseinnstilling
eller en vedvarende tilkobling om til en identitetslegitimasjon.

Hold identitetene for kjøretid, inntak, migrering, sikkerhetskopiering og distribusjon atskilt.
Roter legitimasjon ved å bruke den godkjente operatørarbeidsflyten, og kontroller at gamle
legitimasjoner/og håndtak ikke lenger fungerer. Ikke roter reelle legitimasjoner eller svekk
sikkerhetsinnstillinger som del av en opplærings standard testkommando.

## Planlegg for pålitelig drift

Promoter uforanderlige artefakter sammen med kildeversjonen, avhengighetsoppløsningen,
dokumentasjon på utførte tester og kjente mangler. Kontroller protokollatferden på nytt etter SDK-
oppgraderinger: oppdagelse, påkrevde resultattyper, versjonsfeil, MRTR og forespørsels
metadata er observerbar atferd, ikke bare en avkryssing av pakkeversjonen.

Vedlikehold en testet prosedyre for sikkerhetskopiering/og gjenoppretting, en failover-plan, et artefakt for tilbakerulling,
en vaktansvarlig, en oppbevaringspolicy og en begrenset policy for nye forsøk. Sett av budsjett til logger,
datalagring/indekser, innbygginger, nettverk og ubrukt kapasitet. En leverandør
feil gir ikke tillatelse til å returnere oppdiktede innbygginger eller hevde at et tomt
resultat er vellykket.

Skydistribusjon, interoperabilitet med verter og tjenestenivåmål krever
kontroller i det tilsvarende miljøet.

## Avsluttende vurdering

| Oppgave | Godkjenningsbevis |
| --- | --- |
| Start den offisielle klienten | Oppdatert oppdagelse og en strukturert rapport med forventede starttotaler |
| Demonstrer MRTR | Spørsmålsrunde uten databasearbeid; godta og avbryt utfall |
| Avvis et uautorisert datalager | Ingen kall til repository-/leverandør og en tydelig feil |
| Kontroller SQL-binding/av kontekst | Frakoblede kontrakttester og en reell RLS-test med pool på én tilkobling |
| Sammenlign datainnhenting | Autoriserte semantiske/hybride resultater og et målt relevanssett med reelle innbygginger |
| Juster en spørring | Før-/og etterplaner, samme korrekthet, realistiske latensdata |
| Pakk appen | Gjennomgått bildeinnhold, kjøretid uten root, ingen innebygde legitimasjoner |
| Utform ekstern distribusjon | Testet token-/Origin-/og leietakergrense før eksponering via ingress |
| Øv på drift | Gjenopprettingsresultat, kriterier for tilbakerulling, varslingsansvarlig og avidentifisert telemetri |

Fullfør alle relevante kontroller før du anser avslutningsprosjektet som fullført.
Bestått frakoblet testsett dokumenterer ikke alene aktiv database-/eller skyatferd
eller produksjonsberedskap.

## Bidra på en ansvarlig måte

Send inn endringer med en minimal reproduksjon, gjeldende SDK-/spesifikasjonsrevisjon, tydelige
testkommandoer og kildeangivelse for hvert eksempel. Bruk repoets
[bidragsveiledning](../../CONTRIBUTING.md) og
[sikkerhetspolicy](../../SECURITY.md) for riktig kanal for rapportering.

For videre arbeid kan du legge til én avgrenset forretningsrapport eller evaluere en annen
strategi for datainnhenting. Ikke utvid serveren til vilkårlig SQL bare for å gjøre
demonstrasjonen mer fleksibel.

## Dette har du lært

Hele arbeidsflyten kombinerer oppdatert MCP-funksjonalitet, eksplisitt myndighet, en helhetlig
databasemodell, reelle adaptere for datainnhenting og evidensbasert drift.
[Forrige: overvåking](../11-Monitoring/README.md) |
[Neste: modul 12](../../12-tooling/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->