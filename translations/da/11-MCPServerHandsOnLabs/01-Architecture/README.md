# Kernebegreber i arkitekturen

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Brug CPython **3.13.17**, **mcp 2.3.0**, og den valgfrie Inspector **2.18.0**.
Dette er en arkitekturlektion for den [delte app](../solution/README.md),
ikke en ekstra, selvstændig server.
Afsæt 45–90 minutter, eksklusive opsætning og downloads. Læs
[introduktionen](../00-Introduction/README.md) først; den offline øvelse
kræver også [opsætning af løsningen](../solution/README.md#run-without-external-services).

## Læringsmål

- Analysér protokol-, forretnings-, data- og infrastrukturlagene.
- Forklar hvert elements ansvar.
- Design et relationelt skema med flere lejere.
- Implementér pooling og håndtering af ressourcers levetid.
- Anvend mønstre for fejlhåndtering og logning.
- Vurdér arkitektoniske afvejninger.

## Følg afhængighedsgrafen

| Fil | Ansvar | Læs den for at få indsigt i |
| --- | --- | --- |
| [server.py](../../../../11-MCPServerHandsOnLabs/solution/server.py) | `MCPServer`, værktøjer, kontrol af principal og MRTR | Grænser for forespørgsler |
| [retail.py](../../../../11-MCPServerHandsOnLabs/solution/retail.py) | Indstillinger, repository- og embedder-protokoller, rigtige adaptere | Ressourcers levetid og SQL |
| [schema.sql](../../../../11-MCPServerHandsOnLabs/solution/schema.sql) | Retail-tabeller, nøgler, RLS og indekser | Dataintegritet |
| [client.py](../../../../11-MCPServerHandsOnLabs/solution/client.py) | Officiel klient, eksplicit opdagelse og kald | Protokolflow på værtsiden |
| [ingest.py](../../../../11-MCPServerHandsOnLabs/solution/ingest.py) | Indlæsning af embeddings, kun for operatører | Adskillelse af læse- og skriverettigheder |

`create_server(repository, embedder, principal)` sammensætter det officielle SDK med
indsatte eksterne afhængigheder. I produktion opretter man rigtige adaptere i
`dependencies`; tests opretter falske adaptere i testpakken. Der findes ingen produktions-
miljøvariabel, der deaktiverer sikkerheden eller skifter databasen ud med falske data.

Produktionslivscyklussen åbner én pool og én HTTP-klient og lukker dem ved
nedlukning. Hver databasehandling får sin egen forbindelse og transaktion.
Gem aldrig en udlånt forbindelse, et valgt lager eller et bearer-token på et
procesglobalt objekt for den »aktuelle bruger«.

## Adskil transportens levetid fra autoritet

Forespørgsler i MCP 2026-07-28 er selvstændige. Genbrug af en HTTP-forbindelse eller stdio-
pipe autentificerer ikke en ny handling. Den lokale proces' principal er
fastlagt af dens betroede operatør, mens hvert værktøjskald angiver lageret og
forespørgselsparametrene.

Ved fjernadgang for flere brugere skal en principal udledes af et token, der valideres ved
**hver HTTP-forespørgsel**, og derefter bruge den forespørgselsspecifikke principal i samme service-
grænse. Gør den ikke `ALLOWED_STORES` klientstyret, og brug ikke en videresendt header
som identitet uden en beskyttet, autentificeret gatewayaftale.

Der er ikke brug for et programhåndtag, der går på tværs af kald, til disse afgrænsede forespørgsler. Hvis du
tilføjer sideinddeling eller et rapportjob, skal håndtaget være eksplicit, uigennemsigtigt, kortlivet,
tilbagekaldeligt og knyttet til den autentificerede kalder, lejer, handling og
normaliserede argumenter. Godkend hver opslagshandling på ny. Et håndtag er ikke en bearer-
legitimation eller tilladelse til at ændre lager.

## Design databaselaget

Hver tabel, der ejes af en lejer, indeholder `store_id`. Sammensatte fremmednøgler forhindrer
at en linjepost i ét lager henviser til et produkt eller et salg i et andet lager.
Forespørgsler indeholder et eksplicit lagerfilter **og** bruger RLS som et ekstra beskyttelseslag.

`PostgresRepository.connection` åbner `transaction(readonly=True)` og foretager kald
`set_config('app.store_id', $1, true)`. Det sidste `true` gør konteksten
lokal for transaktionen. Commit, rollback og annullering skal alle frigive
forbindelsen, uden at efterlade den næste kalders lager tilknyttet.

Runtime-rollen er hverken tabelejer, superbruger eller `BYPASSRLS` rolle. Den har kun
SELECT-rettigheder. Poolen begrænser samtidige forbindelser til fem og
håndhæver en timeout på ti sekunder for kommandoer/og udsagn. Det er eksempelværdier,
ikke universelle anbefalinger til dimensionering.

## Vælg nyttige fejl og telemetri

Forventede fejl i input, autorisation og afhængigheder bliver til værktøjsfejl,
ikke tomme rapporter med successtatus. Database-/og providerdetaljer vises kun i operatørdiagnostik som rensede
fejltyper. Værktøjsnavne og forløbet tid er sikre operationelle betegnelser; rå prompts, SQL-værdier, tokens og kundedata
er det ikke.
Rapportværktøjet skriver et renset antal rækker til stderr via Pythons

modul. Det sender ikke MCP-logmeddelelser: protokollogning
`logging` er udfaset i 2026-07-28, så
(`logging/setLevel`, `notifications/message`) eksemplet er ikke afhængigt af SDK'ets udfasede loghjælpefunktion. En forespørgsel, der
angiver
metadata-nøglen, modtager stadig ingen `io.modelcontextprotocol/logLevel` protokollogmeddelelse. Operatørlogfiler forbliver på stderr, så stdout fortsat indeholder MCP
JSON-RPC.
Øvelse

## Kør

den offline testpakke [Følg én vellykket rapport og én databasefejl gennem kildekoden og](../solution/README.md#run-without-external-services).
testene. Tegn derefter din egen laggrænse for en fjern principal, der autentificeres med et token,
uden at ændre repository-grænsefladen.
Sammenlign et RLS-design med delt skema med separate databaser pr. lejer. Drøft

antal forbindelser, migreringer, gendannelse fra sikkerhedskopier, operatørfejl og
skadeomfang. Forklar, hvorfor tvungne indeksscanninger eller en større pool uden målinger
kan forringe ydeevnen.
Kontrollér dit svar: En lagerindstilling, der er lokal for en transaktion, ophører med transaktionen,

mens poolen kan genbruge forbindelsen. En separat database pr. lejer giver
en anden isolationsgrænse, men kræver mere arbejde med klargøring og migrering.
Det har du lært

## Del infrastruktur, ikke implicit brugerautoritet.

Forrige: introduktion
[Næste: sikkerhed og flere lejere](../00-Introduction/README.md) |
[Næste: sikkerhed og flere lejere](../02-Security/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->