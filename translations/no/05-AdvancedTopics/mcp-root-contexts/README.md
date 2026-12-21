# Eksplisitt kontekst og serverutstedte håndtak

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Eksemplet bruker Python **3.13.17** og den offisielle `mcp` SDK-en **2.3.0**.

**Trinn 5 · Avansert · Beregnet 60–120 minutter**, uten oppsett, nedlastinger,
og klargjøring av skytjenester. Fullfør [Modul 09](../../09-CaseStudy/README.md)
og klargjør [det lokale testmiljøet](../README.md#run-and-validate).
Et håndtak er en ugjennomsiktig identifikator som brukes til å vise til tilstand lagret på serveren. OS betyr
operativsystem.

## Læringsmål

- Send kontekst eksplisitt gjennom verktøyargumenter og ressurs-URI-er.
- Skill mellom valg av kontekst og tillatelse til å få tilgang til data.
- Opprett, bruk, la utløpe og tilbakekall et ugjennomsiktig konteksthåndtak.
- Utform tilstand på tvers av kall uten protokolløkter.

## Hvorfor dette erstatter Roots

En applikasjon trenger ofte at flere kall viser til det samme dokumentet. Det
krever ikke at en klient annonserer filsystemrøtter eller at en server husker
en initialisert tilkobling. Velg ett av tre aktuelle mønstre:

| Krav | Mønster |
| --- | --- |
| Liten kontekst | Send et tillatt dokumentnavn som argument |
| Adresserbart innhold | Les `lesson://documents/weather` |
| Tilstand på tvers av kall | Send et ugjennomsiktig håndtak utstedt av serveren som argument |

Verken en URI eller et håndtak er en autorisasjonsbeslutning. En angitt filsystem-
bane gir ikke tillatelse til å lese den banen.

## Kjør eksemplet

Fra `05-AdvancedTopics`, installer de [låste avhengighetene](../../../../05-AdvancedTopics/requirements.txt)
i et virtuelt miljø, og kjør deretter:

```powershell
python samples\advanced_client.py
```

Serveren [serveren](../../../../05-AdvancedTopics/samples/advanced_server.py) bruker en liten offentlig tillatelsesliste over dokumenter
i stedet for å godta vilkårlige filsystembaner. Klienten
[klient](../../../../05-AdvancedTopics/samples/advanced_client.py) åpner `weather`, sender det returnerte
håndtaket til `read_context`, og lukker det i en `finally` blokk. Den bruker
`Client(..., mode="2026-07-28")`; det finnes ingen initialiseringshåndtrykk.

Funksjonen `ContextStore` knytter hvert håndtak til den lokale OS-identiteten, lar det utløpe
etter 60 sekunder og kontrollerer dokumenttillatelseslisten på nytt ved hver lesing. Tilbakekalling
fjerner håndtaket. Ukjente, utløpte, feilaktig eide og tilbakekalte håndtak gir
samme feil, slik at kallere ikke kan skille ut en annen brukers håndtak.

Dette er et **konteksteksempel som bare bruker stdio**. Tilknytningen til OS-brukeren er passende
for en lokalt startet underprosess, ikke en delt ekstern HTTP-server. En utrullet
versjon må hente identiteten fra validert autentiserings-middleware,
ikke fra et verktøyargument, klientmetadata eller en vilkårlig forespørselsheader.
Lagre håndtak i en autorisert delt backend hvis flere replikaer trenger dem.
Behold utløp og autorisasjonskontroller for hver operasjon selv når håndtaket er
kryptografisk uforutsigbart.

## Bevis at håndtaket til kalleren A avvises for kalleren B

`test_caller_a_handle_is_denied_to_caller_b_over_mcp` i
[`tests/test_advanced.py`](../../../../05-AdvancedTopics/tests/test_advanced.py) kjører to klienter i samme prosess
klienter mot én delt `ContextStore`, med identitetene `alice` og `bob`,
og forhandler `2026-07-28`. Alice åpner en kontekst og får et håndtak. Bob
spiller av nøyaktig det håndtaket på nytt og får samme `Context unavailable` feil som
et forfalsket håndtak, så feilen avslører ikke at håndtaket finnes. Bobs
`close_context` mislykkes også, og Alice kan fortsatt lese etterpå. Fjern
`entry.principal != principal` kontrollen i `ContextStore.read` så mislykkes denne testen
Et håndtak viser til tilstand; det gir aldri kalleren autorisasjon.

## MRTR er ikke en økt

Når et verktøy trenger flere ikke-sensitive inndata, returner en `InputRequiredResult`
og la klienten prøve den opprinnelige operasjonen på nytt med `inputResponses`.
Dette [protokollleksjonen](../mcp-protocol-features/README.md) viser denne flyten.
Hvis du bruker `requestState`, knytt integritetsbeskyttet tilstand til identiteten, operasjonen, parameterne og en kort utløpstid;
håndhev bruk én gang på serversiden når
operasjonen krever det. Dette eksemplet trenger ikke `requestState` fordi dets
valg av målgruppe bare påvirker en skrivebeskyttet brief.

## Øvelse

Kjør konteksttestene, og legg deretter til et tredje dokument på serverens tillatelsesliste.
Kontroller at ukjent navn, traverseringsstreng, feil eier, utløpt håndtak
og lukket håndtak gir feil. Forklar hvor autentisering vil levere identiteten i
en ekstern utrulling.

```powershell
python -m pytest tests\test_advanced.py -q
```

## Historikk: slik fungerte Roots før

> [!NOTE]
> Før `2026-07-28`, kunne en server sende en uoppfordret `roots/list` forespørsel
> for å finne ut hvilke kataloger klienten eksponerte. Roots er foreldet i
> `2026-07-28` og kan fjernes fra og med 2027-07-28; denne
> datoen er ikke et løfte om fjerning. En server som fortsatt trenger Roots av
> kompatibilitetshensyn, ber om dem i et MRTR `input_required` resultat, ikke som en
> serverinitiert forespørsel. Roots var aldri en grense for tilgangskontroll: klienten
> håndhever dem ikke, så serveren autoriserer fortsatt hver bane.
> Lær heller bort eksplisitte argumenter, ressurs-URI-er og serverutstedte håndtak,
> slik denne leksjonen gjør.

## Kontroller og oppsummer

Beviser det at kalleren har tillatelse til å lese et dokument når hen har håndtaket? Nei. Serveren
må kontrollere kalleren og utløp ved hver lesing. Dette lokale eksemplet knytter
håndtak til operativsystembrukeren; en delt tjeneste trenger en autentisert
identitet og passende delt lagring.

## Referanser

- [Foreldede funksjoner og erstatninger](https://modelcontextprotocol.io/specification/2026-07-28/deprecated)
- [Tilstandsløs livssyklus](https://modelcontextprotocol.io/specification/2026-07-28/basic/lifecycle)
- [Fleromgangsforespørsler](https://modelcontextprotocol.io/specification/2026-07-28/basic/patterns/mrtr)

## Hva er det neste

**Forrige:** [multimodalt innhold](../mcp-multi-modality/README.md) ·
**Neste:** [ruting](../mcp-routing/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->