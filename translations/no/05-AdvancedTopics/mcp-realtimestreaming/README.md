# Behandle sanntidsdata via MCP

> Denne leksjonen er rettet mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kjørbare eksempler bruker Python **3.13.17** og `mcp` **2.3.0** fra
[requirements.txt](../../../../05-AdvancedTopics/requirements.txt).

**Trinn 5 · Avansert · Beregnet tidsbruk: 60–120 minutter**, utenom oppsett, nedlastinger
og klargjøring av skyressurser. Fullfør [Modul 09](../../09-CaseStudy/README.md)
og klargjør [det lokale testmiljøet](../README.md#run-and-validate).
En meldingsmegler er en tjeneste som mottar og distribuerer hendelser mellom applikasjoner.
Et Pulsar-abonnement definerer hvordan konsumenter deler meldinger og bekrefter mottak av dem.
Server-sendt hendelsesstrømming (SSE) er en måte for en server å sende hendelser over HTTP på.

## Læringsmål

- Skille mellom strømming av data via meldingsmegler og strømming av MCP-svar.
- Behandle en avgrenset hendelsesgruppe med fremdrift knyttet til forespørselen.
- Bruke retningslinjer for mottrykk, avbrytelse, rekkefølge og avspilling.
- Velge mellom en oppgave-ID, et abonnement og fremdrift for forespørselen, og
  gjenopprette etter feil i hver av dem.
- Utforme en Kafka-//Pulsar-integrasjon bak et interoperabelt MCP-endepunkt.

## Kjør eksemplet

Start med `stream_observations` i
[advanced_server.py](../../../../05-AdvancedTopics/samples/advanced_server.py). Det behandler 1–10
syntetiske observasjoner, rapporterer fremdrift etter hver av dem og returnerer et endelig
strukturert resultat. De syntetiske verdiene er eksplisitte testdata, ikke en
produksjonsreserve når en meldingsmegler svikter.

Fra `05-AdvancedTopics`:

```powershell
python samples\advanced_client.py
python -m pytest tests\test_advanced.py -q
```

Testen kaller via den offisielle SDK-en, bekrefter observasjonsrekkefølgen og de
tre fremdriftsoppdateringene og kontrollerer det endelige `resultType: "complete"`.
Se etter et resultat i klientutdataene som inneholder tre observasjoner med
sekvensverdiene `0`, `1`, og `2`. Hvis Python-importen mislykkes, aktiver
miljøet fra [moduloppsettet](../README.md#run-and-validate).
Køadapteren [køadapteren](../../../../05-AdvancedTopics/samples/queue_transport.py) viser avgrensede
køer med én melding og deterministisk opprydding av transporten.

## Tre ulike strømmer

| Strøm | Formål | Levetid |
| --- | --- | --- |
| Emne i meldingsmegler | Varige hendelser og kontrollpunkter | Uavhengig av MCP |
| Verktøysvar/fremdrift | Rapporter arbeid for én operasjon | Den forespørselen |
| `subscriptions/listen` | Endringsvarsler som er aktivert etter behov | Én POST-strøm |

Ikke send vilkårlige telemetridata som MCP-varsler om ressursendringer, og ikke hold
en verktøyforespørsel åpen for alltid som et generisk abonnement på en meldingsmegler. Eksponer avgrensede
spørringer, øyeblikksbilder eller markør-ID-er utstedt av serveren som passer for
applikasjonen. ID-er må utløpe, kunne tilbakekalles og autoriseres ved hver bruk.

MCP har ingen tilkoblingsomfattende initialisering eller protokolløkt. En ødelagt
svarstrøm mister forespørselen som er under behandling; dagens Streamable HTTP kan ikke
fortsette via SSE-hendelses-ID-er eller `Last-Event-ID`. En applikasjonsmarkør kan
støtte tilsiktet avspilling, men dette betyr ikke at transporten kan gjenopptas.

## Spør igjen senere, si fra når det endres, eller fortell meg hvordan det går

Når en klient ikke bare kan vente på et svar, stiller den ett av tre
spørsmål. MCP 2026-07-28 besvarer hvert spørsmål med en egen mekanisme, og hver
mekanisme svikter på sin egen måte. Velg ut fra spørsmålet du stiller, ikke ut fra ordet
«strømming»:

| Mønster | MCP-mekanisme | Strøm den bruker | Hvem starter den | Hva skjer ved feil | Hva klienten gjør videre | Øvelse |
| --- | --- | --- | --- | --- | --- | --- |
| **Spør igjen senere** | Tasks-utvidelsen, `io.modelcontextprotocol/tasks`. Det er en betautvidelse du velger å aktivere, ikke en del av kjerneprotokollen. Et kall returnerer en oppgave-ID; deretter bruker du `tasks/get`, `tasks/update`, og `tasks/cancel`. | Ingen strøm holdes åpen. Hver avspørring er en kort forespørsel med sitt eget svar. | Klienten oppgir utvidelsen. Serveren avgjør for hver forespørsel om den skal returnere en ID. | En annen brukers `tasks/get` får `-32602`. En `tasks/cancel` bekreftes mens oppgaven fortsatt er `working`. | Lagre oppgave-ID-en i varig lagring, og spør med `pollIntervalMs` til oppgaven når en terminalstatus. | [Oppgaveøvelse](../mcp-tasks/README.md#run-the-lab) |
| **Si fra når katalogen endres** | Kjerneprotokoll `subscriptions/listen`, med filtre som `toolsListChanged` eller `resourceSubscriptions`, en bekreftelse og varsler merket med abonnements-ID-en. | Forespørselens egen langvarige svarstrøm. | Klienten, ved å angi hvilke varslingstyper den ønsker. | Strømmen avsluttes uten et `subscriptions/listen` resultat. En endring som skjer mens den er nede, spilles ikke av på nytt. | Lytt igjen med en ny forespørsels-ID, vent på den nye bekreftelsen, og les deretter inn det du er avhengig av på nytt. | [Abonnementsøvelse](../../03-GettingStarted/19-subscriptions/README.md#handle-every-way-a-stream-ends) |
| **Fortell meg hvordan denne forespørselen går** | Kjerneprotokoll `notifications/progress`, knyttet til `progressToken` som forespørselen sendte i `_meta`. | Svarstrømmen for denne ene forespørselen. | Klienten, ved å sende en `progressToken`. Serveren velger om den vil rapportere. | Svaret går tapt etter at fremdriften nådde 2 av 2. Ingenting gjenopptar strømmen eller leverer svaret på nytt. | Les på nytt for å finne ut hva som skjedde, eller send en ny forespørsel med en ny forespørsels-ID. Send med en operasjonsnøkkel ved skriving. | [Abonnementsøvelse, kallestrøm](../../03-GettingStarted/19-subscriptions/README.md#retry-a-lost-write-without-duplicating-it) |

Du kan bruke dem sammen. Abonnementsøvelsen holder en lyttestrøm åpen
mens den kaller et verktøy som rapporterer fremdrift, og klienten skiller de to
fra hverandre ved hjelp av `subscriptionId` og `progressToken`.

### Registrer og kontroller sporene

Hvert feilspor nedenfor kommer fra en faktisk kjøring av øvelsenes egen serverkode,
ikke fra et håndskrevet eksempel. [capture_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/capture_traces.py) kjører
hvert scenario i en separat Python-prosess, registrerer hver melding og injiserer
én feil. Kjør `05-AdvancedTopics/mcp-realtimestreaming/traces`, slik:

```powershell
python -m pip install -r requirements.txt
python -W error capture_traces.py --check
python -W error -m unittest -v test_traces
```

`--check` kjører begge øvelsene på nytt og sammenligner et nytt opptak med de lagrede
testdataene. Den skriver ut `Checked 3 fixtures: a fresh capture of each lab matches.`
Kjør skriptet uten `--check` for å skrive testdataene på nytt etter at en øvelse er endret.
[test_traces.py](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/test_traces.py) leser bare de lagrede testdataene, så det
trenger ikke nettverk. Det avslutter med `Ran 19 tests` og `OK`, og hver test er
oppkalt etter påstanden den kontrollerer, for eksempel
`test_relisten_uses_a_new_id_and_gets_a_new_acknowledgement`.

Hvert utdrag er komprimert til én linje per melding:

- `->` er klient til server, `<-` er server til klient, og `XX` er en servermelding
  som testreléet droppet.
- `#` linjer viser hva klientappen så, eller et trinn øvelsen utførte.
- Utdragene utelater `jsonrpc`, protokollversjonen for hver forespørsel, `_meta` (klientinformasjon og funksjoner
  klientinformasjon og funksjoner), hurtigbufringstips, TTL-er, tidsstempler for oppgaver,
  `isError: false`, innhold `type`, og en ressurs sin `uri` og `mimeType` i
  leseresultater. De utelater også `server/discover` og `tools/list`
  utvekslingene. De beholder `progressToken` og abonnements-ID-en. Testdataene
  inneholder alle meldingene, og `test_readme_excerpts_come_from_the_fixtures`
  kontrollerer hver linje i utdragene mot dem.

### Feilspor: spør igjen senere

Kilde: [tasks-ask-again-later.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/tasks-ask-again-later.json),
registrert fra [Python Tasks-øvelsen](../mcp-tasks/solution/python/README.md)
via Streamable HTTP i minnet. Hvert `->` og `<-` par består av én POST og dens
HTTP-svar. Alice og Bob er separate klienter med egne bearer-token, så hver
starter med forespørsels-ID 1, og `server/discover`. `<taskId>`
erstatter den tilfeldige oppgave-ID-en; testdataene registrerer aldri `Authorization`
headeren.

```text
alice -> {"id":2,"method":"tools/call","params":{"name":"generate_report","arguments":{"topic":"quarterly incidents"}}}
alice <- {"id":2,"result":{"resultType":"task","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
bob   -> {"id":2,"method":"tasks/get","params":{"taskId":"<taskId>"}}
bob   <- {"id":2,"error":{"code":-32602,"message":"Failed to retrieve task: Task not found"}}
bob   #  HTTP 400
alice -> {"id":3,"method":"tasks/cancel","params":{"taskId":"<taskId>"}}
alice <- {"id":3,"result":{"resultType":"complete"}}
alice -> {"id":4,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":4,"result":{"resultType":"complete","taskId":"<taskId>","status":"working","statusMessage":"Gathering sources.","pollIntervalMs":250}}
lab   #  advance the fake clock 1000 ms: the worker reaches its next step and sees the cancel
alice -> {"id":5,"method":"tasks/get","params":{"taskId":"<taskId>"}}
alice <- {"id":5,"result":{"resultType":"complete","taskId":"<taskId>","status":"cancelled","statusMessage":"Cancelled at the client's request."}}
```

**Dette viser:** en oppgave-ID er ikke en legitimasjon, og en avbrytelses-
bekreftelse betyr ikke at arbeidet er ferdig. Bob blir avvist, og Alices oppgave
forblir `working` til en senere avspørring viser `cancelled`.

I et `tasks/get` svar `resultType: "complete"` beskriver reply selve svaret,
og `status` beskriver oppgaven. Disse reglene kommer fra
[Tasks-spesifikasjonen](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md):

- [Avbryting av oppgaver](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-cancellation):
  «Ved vellykket behandling **MÅ** serveren bekrefte forespørselen med et tomt
  resultat.» Den observerbare statusen for oppgaven "**KAN** fortsatt være `working` (eller en annen
  status som ikke er terminal) etter bekreftelsen.» «Avbryting er
  **kooperativ**: Forespørselen signaliserer en hensikt, og serveren avgjør om
  og når den skal etterkommes.»
- [Sikkerhetshensyn](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#security-considerations):
  «Servere **MÅ** utføre autentiserings- og autorisasjonskontroller for hver
  oppgaverelaterte forespørsel for å sikre at klienten har tillatelse til å få tilgang til en
  oppgave.»
- [Avspørring av oppgaver](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#task-polling):
  «Klienter **BØR** lagre oppgave-ID-er i varig lagring slik at avspørringen kan
  fortsette etter et krasj eller en omstart.»

For en «ugyldig eller ikke-eksisterende `taskId`» sier spesifikasjonens
[protokollfeil](https://github.com/modelcontextprotocol/ext-tasks/blob/cc9aaac1047a9440b07486e38f37060bbebeef4c/specification/2026-07-28/tasks.md#protocol-errors)
at «servere **MÅ** returnere denne feilen for `tasks/get`», altså `-32602`.
Spesifikasjonen definerer ikke en feil for en oppgave som tilhører en annen bruker. Å returnere den samme
`-32602` er øvelsens
[praksis](../mcp-tasks/README.md#practice-in-this-lab), slik at en bruker ikke kan
finne ut om en annen brukers oppgave finnes. Spesifikasjonen lar også en klient slutte
å spørre når den kaller `tasks/cancel`. Hvis utfallet er viktig for deg, fortsett å
spørre: arbeidet kan fortsatt fullføres som `completed`.

### Feilspor: si fra når katalogen endres

Kilde:
[subscriptions-catalog-changes.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/subscriptions-catalog-changes.json),
registrert fra [abonnementsøvelsen](../../03-GettingStarted/19-subscriptions/README.md)
via den offisielle SDK-ens strømmer i minnet, som frakter de samme meldingene som
stdio. `A`, `writer`, og `B` er tre klienttilkoblinger til én server og
ett tavleobjekt. Forespørsels-ID-ene er SDK-ens egne, og ingenting er maskert.

```text
A      -> {"id":"listen-1","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
A      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
A      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 0, \"tasks\": []}"}],"resultType":"complete"}}
A      #  server-to-client stream closed before any subscriptions/listen result
A      #  app sees SubscriptionLost: subscription 'listen-1' ended without the server's graceful close; re-listen and refetch
writer -> {"id":1,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Missed during disconnect"}}}
writer <- {"id":1,"result":{"content":[{"text":"Added task 1: Missed during disconnect"}],"resultType":"complete"}}
B      -> {"id":"listen-2","method":"subscriptions/listen","params":{"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      <- {"method":"notifications/subscriptions/acknowledged","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"notifications":{"resourceSubscriptions":["board://tasks"]}}}
B      -> {"id":1,"method":"resources/read","params":{"uri":"board://tasks"}}
B      <- {"id":1,"result":{"contents":[{"text":"{\"revision\": 1, \"tasks\": [\"Missed during disconnect\"]}"}],"resultType":"complete"}}
B      -> {"id":2,"method":"tools/call","params":{"name":"drain_subscriptions","arguments":{}}}
B      <- {"id":2,"result":{"content":[{"text":"Asked every open subscription stream to close gracefully"}],"resultType":"complete"}}
B      <- {"id":"listen-2","result":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-2"},"resultType":"complete"}}
B      #  app sees no events before the graceful close
```

**Dette viser:** den nye lyttestrømmen får en ny ID og en ny
bekreftelse, men ikke endringen den gikk glipp av. Klienten får vite om
`Missed during disconnect` den bare ved å lese tavlen på nytt, som gikk fra
revisjon 0 til revisjon 1.

Disse reglene kommer fra siden
[Abonnementer](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions)
:

- [Bekreftelse](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#acknowledgment):
  «Serveren **MÅ** sende `notifications/subscriptions/acknowledged` som den første meldingen som inneholder abonnementets ID i
  som den første meldingen som inneholder abonnementets ID i `_meta` under
  `io.modelcontextprotocol/subscriptionId`".
- [Grasiøs avslutning](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/subscriptions#graceful-closure):
  En transport som lukkes uten fullføringsresultatet, «indikerer en
  uventet frakobling, som klienten **KAN** behandle som en grunn til å
  koble til på nytt.» På stdio «MÅ klienten **MÅ** sende på nytt `subscriptions/listen` for å
  gjenopprette abonnementene sine – serveren beholder ingen abonnementstilstand
  på tvers av tilkoblinger.»

Ingenting i den nye strømmen leverer den tapte endringen på nytt, så klienten tar igjen det tapte ved å lese på nytt etter
den nye bekreftelsen. Øvelsen abonnerer på oppdateringer for én
ressurs. Filtrene `toolsListChanged`, `promptsListChanged`, og
`resourcesListChanged` filtrene bruker den samme lyttestrømmen, bekreftelsen og
gjenopprettingen, men dette sporet tester dem ikke.

### Feilspor: fortell meg hvordan denne forespørselen går

Kilde: [progress-request-status.json](../../../../05-AdvancedTopics/mcp-realtimestreaming/traces/progress-request-status.json),
registrert fra abonnementsøvelsens `import_tasks` og `add_task` verktøy via
de samme strømmene i minnet. Tilkobling `C` har allerede en åpen lyttestrøm
`listen-1` åpen. Reléet dropper to svar: `import_tasks` resultatet etter
begge fremdriftsvarslene, og svaret på en nøkkelbasert `add_task`. SDK-ens
tidsavbrudd etter ett sekund rapporterer deretter `-32001`.

```text
C -> {"id":1,"method":"tools/call","params":{"name":"import_tasks","arguments":{"titles":["Plan","Build"]},"_meta":{"progressToken":1}}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":1,"total":2,"message":"Imported Plan"}}
C <- {"method":"notifications/progress","params":{"progressToken":1,"progress":2,"total":2,"message":"Imported Build"}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":1,"result":{"content":[{"text":"Imported 2 tasks"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":1,"reason":"timed out after 1s"}}
C -> {"id":2,"method":"resources/read","params":{"uri":"board://tasks"}}
C <- {"id":2,"result":{"contents":[{"text":"{\"revision\": 2, \"tasks\": [\"Plan\", \"Build\"]}"}],"resultType":"complete"}}
C -> {"id":3,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"method":"notifications/resources/updated","params":{"_meta":{"io.modelcontextprotocol/subscriptionId":"listen-1"},"uri":"board://tasks"}}
C XX {"id":3,"result":{"content":[{"text":"Added task 3: Ship"}],"resultType":"complete"}}
C #  app sees MCPError -32001: Request 'tools/call' timed out
C -> {"method":"notifications/cancelled","params":{"requestId":3,"reason":"timed out after 1s"}}
C -> {"id":4,"method":"tools/call","params":{"name":"add_task","arguments":{"title":"Ship","operation_key":"op-ship-0001"}}}
C <- {"id":4,"result":{"content":[{"text":"Already applied: Added task 3: Ship"}],"resultType":"complete"}}
```

**Dette viser:** fremdriften nådde 2 av 2, men svaret kom aldri fram, så
Fremdriftsmeldingen fortalte klienten at arbeidet pågikk, ikke hvordan det endte. Klienten
får vite utfallet av importen ved å lese, og prøver å utføre skrivingen på nytt som en ny forespørsel
(ID 4, ikke 3) med samme operasjonsnøkkel, som serveren ikke utfører
to ganger.

Disse reglene kommer fra spesifikasjonen:

- [Endringslogg, større endring 4](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  «Forespørselsspesifikke varsler som `notifications/progress` og
  `notifications/message` fortsetter å strømme på svarstrømmen til
  forespørselen de gjelder, ikke `subscriptions/listen` strømmen».
- [Endringslogg, større endring 9](https://modelcontextprotocol.io/specification/2026-07-28/changelog#major-changes):
  «En brutt svarstrøm fører til at den pågående forespørselen går tapt; klienter **MÅ**
  sende den på nytt som en ny forespørsel med en ny forespørsels-ID».
- [Fremdrift](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/progress#implementation-notes):
  «Fremdriftsvarsler **MÅ** opphøre når behandlingen er fullført».
- [Avbrytelse](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/cancellation#transport-specific-cancellation):
  på stdio: «Klienten **MÅ** sende et `notifications/cancelled`
  varsel som refererer til forespørsels-ID-en.» På Streamable HTTP er «lukking av
  SSE-svarstrømmen avbrytelsessignalet».

På disse datastrømmene i minnet, som på stdio, deler lytteoppdateringen og fremdriftsmeldingen
én kanal; `subscriptionId` og `progressToken` holder dem adskilt. På
Streamable HTTP ville fremdriftsmeldingen gått over `tools/call` sin egen SSE-strøm for
POST-forespørselen. `-32001` er Python SDK-ens tidsavbruddskode, ikke en feil i spesifikasjonen:
endringsloggen overlater `-32000` til `-32019` implementasjonen å definere. Argumentet
`operation_key` er labens tekniske praksis, ikke en protokoll
funksjon; se [sidecar-komponenter for pålitelighet](../../08-BestPractices/reliability-sidecars/README.md).

## Koble Kafka eller Pulsar til bak et verktøy

Behold standard MCP-serveren som det offentlige grensesnittet, og bruk en meldingsmegler
konsument internt. For Kafka definerer du emne/partisjonstillatelser,
eierskap til konsumentgrupper, offset-registreringer og håndtering av duplikater. For Pulsar
definerer du abonnementstype, bekreftelser, negative bekreftelser og
policy for ny levering. Ikke bruk et emne eller abonnement oppgitt av modellen til å omgå
en tillatelsesliste.

Begrens interne køer, og bruk tilbakepress i stedet for ubegrenset minnebruk.
Viderefør tidsfrister og avbrytelser, og lukk konsumenter under opprydding
i livssyklusen. Skill mellom mottaksbekreftelse og vellykket behandling.
Registrer et trygt kontrollpunkt først når applikasjonens invariant er oppfylt.
Verken MCP eller en meldingsmegler sørger automatisk for at en bivirkning utføres nøyaktig én gang.

For IoT må du bruke hendelsestidspunkt og tåle forsinkede målinger. For finansielle eller operative
beslutninger må du ikke likestille lav forsinkelse med korrekthet; definer regler for foreldede data og
hendelser i feil rekkefølge. For analyse må du skille avspillings-/og tilbakefyllingsarbeidsbelastninger fra
interaktive forespørsler og beskytte delte kvoter.

## Begrensninger ved testing og dokumentasjon

Bytt ut den syntetiske observasjonsprodusenten med en meldingsmegler du kontrollerer, og behold
det avgrensede verktøygrensesnittet. Test dupliserte hendelser og hendelser i feil rekkefølge, feil i konsumenten,
en utløpt markør, avbrytelse og en full intern kø. Mål
hendelsenes alder fra ende til ende, i tillegg til forespørselsforsinkelsen.

Det lokale eksempelet tester MCP-grensen; det dokumenterer ikke aktiv
Kafka-/eller Pulsar-tilkobling, varig avspilling, skyutrulling, gjennomstrømning eller en
fullstendig plattform for hendelsesbehandling. Test dette med klargjorte meldingsmeglere.

Feilsporene bruker transport i minnet og en falsk klokke. De viser ikke
et faktisk nettverksbrudd, at en svarstrøm i Streamable HTTP brytes midtveis
i fremdriften, eller C# Tasks-laben.

## Kontroller og oppsummer

Er fremdriftsstrømmen fra ett verktøykall et varig abonnement på en meldingsmegler?
Nei. Den hører til den forespørselen; varig avspilling og kontrollpunkter er separate
forhold som gjelder applikasjonen og meldingsmegleren. Det lokale eksempelet behandler en avgrenset
syntetisk batch, ikke aktive hendelser.

En server bekreftet mottak av `tasks/cancel`. Har arbeidet stanset? Ikke
nødvendigvis. Avbrytelse er samarbeidsbasert, så fortsett å spørre hvis utfallet
er viktig. Og hvis lyttestrømmen din faller ut, må du lytte på nytt og lese på nytt: Den nye
strømmen spiller ikke av det du gikk glipp av.

## Hva skjer videre

**Forrige:** [nettsøk](../web-search-mcp/README.md) ·
**Neste:** [nettsøk i sanntid](../mcp-realtimesearch/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->