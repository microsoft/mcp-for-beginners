# Selgesõnaline kontekst ja serveri loodud käepidemed

See õppetund lähtub [MCP spetsifikatsioonist 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Näites kasutatakse Pythonit **3.13.17** ja ametlikku `mcp` SDK-d **2.3.0**.

**5. etapp · edasijõudnutele · hinnanguliselt 60–120 minutit**, ilma seadistamise, allalaadimiste
ja pilvekeskkonna ettevalmistamiseta. Läbi [moodul 09](../../09-CaseStudy/README.md)
ja valmista ette [kohalik testimiskeskkond](../README.md#run-and-validate).
Käepide on läbipaistmatu identifikaator, millega viidatakse serveris hoitavale olekule. OS tähendab
operatsioonisüsteemi.

## Õpieesmärgid

- Edasta kontekst selgesõnaliselt tööriistaargumentide ja ressursi URI-de kaudu.
- Erista konteksti valimist andmetele juurdepääsu õigusest.
- Loo läbipaistmatu konteksti käepide, kasuta seda, lase sel aeguda ja tühista see.
- Kavanda päringutevahelist olekut ilma protokolliseanssideta.

## Miks see asendab Roots-funktsiooni

Rakendusel võib sageli olla vaja, et mitu päringut viitaks samale dokumendile. See
ei eelda, et klient reklaamiks failisüsteemi juurkirjeid või server peaks meeles
initsialiseeritud ühendust. Vali üks kolmest praegusest mustrist:

| Nõue | Muster |
| --- | --- |
| Väike kontekst | Edasta lubatud dokumendi nimi argumendina |
| Aadressitav sisu | Loe `lesson://documents/weather` |
| Päringutevaheline olek | Edasta serveri loodud läbipaistmatu käepide argumendina |

URI ega käepide ei ole juurdepääsuõiguse otsus. Antud failisüsteemi
tee ei anna luba selle tee lugemiseks.

## Käivita näide

Kataloogist `05-AdvancedTopics`paigalda [fikseeritud versioonidega sõltuvused](../../../../05-AdvancedTopics/requirements.txt)
virtuaalkeskkonda ja käivita seejärel:

```powershell
python samples\advanced_client.py
```

See [server](../../../../05-AdvancedTopics/samples/advanced_server.py) kasutab suvaliste failisüsteemiteede vastuvõtmise asemel väikest avalike dokumentide
lubatud loendit. See
[klient](../../../../05-AdvancedTopics/samples/advanced_client.py) avab `weather`, edastab tagastatud
käepideme `read_context`ja sulgeb selle `finally` plokis. See kasutab
`Client(..., mode="2026-07-28")`; initsialiseerimise käepigistust pole.

Server `ContextStore` seob iga käepideme kohaliku OS-i kasutajaga, laseb sellel aeguda
60 sekundi pärast ja kontrollib dokumendi lubatud loendit iga lugemise puhul uuesti. Tühistamisel
eemaldatakse käepide. Tundmatu, aegunud, vale omaniku või tühistatud käepide annab
sama vea, et helistajad ei saaks eristada teise kasutaja käepidet.

See on **ainult stdio-t kasutav kontekstinäide**. Selle sidumine OS-i kasutajaga sobib
kohalikult käivitatud alamprotsessi jaoks, mitte jagatud kaug-HTTP-serveri jaoks. Juurutatud
versioon peab hankima kasutaja tuvastuse valideeritud autentimise vahevarast,
mitte tööriistaargumendist, kliendi metaandmetest ega suvalisest päringu päisest.
Kui mitu koopiat vajavad käepidemeid, salvesta need volitatud jagatud taustsüsteemi.
Säilita aegumine ja toimingupõhised autoriseerimiskontrollid ka siis, kui käepide on
krüptograafiliselt ettearvamatu.

## Tõesta, et helistaja A käepide keelatakse helistajale B

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` asub failis
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) käivitab kaks samas protsessis töötavat
klienti ühe jagatud `ContextStore`serveri vastu, kasutades kasutajaid `alice` ja `bob`,
ning lepib kokku `2026-07-28`. Alice avab konteksti ja saab käepideme. Bob
esitab täpselt sama käepideme uuesti ja saab sama `Context unavailable` vea nagu
võltsitud käepideme puhul, nii et viga ei paljasta, et käepide on olemas. Ka Bobi
`close_context` katse nurjub ning Alice saab pärast seda endiselt lugeda. Eemalda
`entry.principal != principal` kontroll `ContextStore.read` failist ja see test
nurjub. Käepide tähistab olekut; see ei anna helistajale kunagi autoriseerimist.

## MRTR ei ole seanss

Kui tööriist vajab rohkem mittetundlikku sisendit, tagasta `InputRequiredResult`
ja lase kliendil algset toimingut uuesti proovida, lisades `inputResponses`.
selle. Selle [protokolli õppetunni](../mcp-protocol-features/README.md) harjutuses kasutatakse seda töövoogu.
Kui kasutad `requestState`, seo terviklusmeetmetega kaitstud olek kasutaja,
toimingu, parameetrite ja lühikese aegumisajaga; kui toiming seda nõuab, taga serveripoolne ühekordne kasutus.
See näide ei vaja `requestState` sest selle
sihtrühma valik mõjutab ainult kirjutuskaitstud lühikokkuvõtet.

## Harjutus

Käivita kontekstitestid ja lisa seejärel serveri lubatud loendisse kolmas dokument.
Kontrolli, et tundmatu nimi, läbimistee string, vale omanik, aegunud käepide
ja suletud käepide põhjustavad tõrke. Selgita, kust saadakse kaugjuurutuses
autentimisandmed kasutaja tuvastamiseks.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Ajalugu: kuidas Roots varem töötas

> [!NOTE]
> Enne `2026-07-28`, võis server saata soovimatu `roots/list` päringu
> et teada saada, milliseid katalooge klient avalikustas. Roots on iganenud alates versioonist
> `2026-07-28` ja seda võib eemaldama hakata 2027-07-28 või hiljem; see
> kuupäev ei tähenda, et eemaldamine kindlasti toimub. Server, mis vajab Roots-funktsiooni endiselt
> ühilduvuse tagamiseks, küsib seda MRTR-i `input_required` tulemuse sees, mitte serveri algatatud
> päringuna. Roots ei olnud kunagi juurdepääsu kontrollimise piir:
> klient ei jõusta neid, seega peab server iga tee kasutamise ikka eraldi autoriseerima.
> Õpeta selle asemel selgesõnalisi argumente, ressursi URI-sid ja serveri loodud käepidemeid,
> nagu selles õppetunnis tehakse.

## Kontroll ja kokkuvõte

Kas käepideme olemasolu tõestab, et helistaja võib dokumenti lugeda? Ei. Server
peab kontrollima helistajat ja aegumist iga lugemise korral. See kohalik näide seob
käepidemed operatsioonisüsteemi kasutajaga; jagatud teenus vajab autentitud
kasutajatunnust ja sobivat jagatud salvestusruumi.

## Viited

- [Iganenud funktsioonid ja nende asendajad](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Olekuta elutsükkel](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Mitme edasi-tagasi päringuga päringud](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Mis järgmiseks

**Eelmine:** [multimodaalne sisu](../mcp-multi-modality/README.md) ·
**Järgmine:** [marsruutimine](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Lahtiütlus**:
See dokument on tõlgitud kasutades AI tõlketeenust [Co-op Translator](https://github.com/Azure/co-op-translator). Kuigi me püüdleme täpsuse poole, palun pange tähele, et automatiseeritud tõlgetes võib esineda vigu või ebatäpsusi. Originaaldokument selle emakeeles tuleks pidada autoriteetseks allikaks. Olulise teabe puhul soovitatakse kasutada professionaalset inimtõlget. Me ei vastuta selle tõlkega seotud eksimustest või valesti mõistmistest.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->