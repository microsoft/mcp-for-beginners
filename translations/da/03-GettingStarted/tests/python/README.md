# Verificér Python-eksemplerne i modul 03

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
Brug CPython **3.13.17** og MCP Python SDK **2.3.0**.

## Det lærer du

Brug denne valgfrie referenceressource på mellemniveau sammen med
[Test og fejlfinding](../../08-testing/README.md).
Den indgår i lektionens anslåede varighed på 45–90 minutter, eksklusive opsætning.
Du kører Python-eksemplernes kontroller og skelner mellem reel MCP-trafik og
simulerede udbydersvar.

## Forudsætninger

Gennemfør [Den første Python-server](../../01-first-server/solution/python/README.md)
og læs [Modul 02](../../../02-Security/README.md) før
eksemplerne. Hvis du vil have genopfrisket klienter, værktøjer og transportmekanismer, kan du se
[Grundlæggende begreber](../../../01-CoreConcepts/README.md). Start i repositoryts
rodmappe med lektionens virtuelle miljø for den første server aktiveret. Kør
`python --version` for at bekræfte fortolkeren.

## Sådan fungerer kontrollerne

En *testfixture* forbereder en test og rydder op bagefter. Disse fixtures starter
servere på den lokale maskine og genererer midlertidige signeringsnøgler. Modeludbyderen
er simuleret; anmodningerne til MCP-serverne er reelle. Du behøver ikke
en cloud-konto eller et adgangstoken.

## Kør testsuiten

### Trin 1: Installer testpakkerne

Kør følgende i dit aktive miljø:

```powershell
python -m pip install -r 03-GettingStarted/tests/python/requirements.txt
```

### Trin 2: Kør begge testsæt

Angiv begge mapper til pytest, så du kontrollerer eksemplerne og lommeregneren:

```powershell
python -m pytest -q `
  -W error::DeprecationWarning -W error::mcp.MCPDeprecationWarning `
  03-GettingStarted/tests/python 03-GettingStarted/samples/python
```

En vellykket kørsel afsluttes med pytest's `passed` antal og ingen fejl. Hvis
pytest ikke kan importere en pakke, skal du bruge `python -m pip --version` til at kontrollere
miljøet, før du gentager trin 1. Hvis en test fejler, skal du køre trin 2 igen med
`-x` for at stoppe ved den første fejl og se dens navn.

## Dækning efter eksempelkatalog

Alle stier nedenfor er relative til `03-GettingStarted`. For terminologi om tokens
(JWT og de offentlige nøgler, der bruges til at verificere et token), se
[Simpel godkendelse](../../11-simple-auth/README.md).
MRTR står for [anmodning med flere rundrejser][mrtr]: serveren
kan bede sin klient om flere input.

[mrtr]: ../../../05-AdvancedTopics/mcp-protocol-features/README.md

| Eksempelrod | Dækning |
| --- | --- |
| `01-first-server/solution/python` | Opdagelse, begge værktøjer og en skabelon |
| `02-client/solution/python` | Klient startet uden for sin egen mappe; valgfrit kodeopslag via stdio |
| `03-llm-client/solution/python` | Værktøjsresultat returneret til en simuleret model |
| `05-stdio-server/solution/python` | Fire værktøjer og ugyldige argumenter |
| `06-http-streaming/solution/python` | Fremdrift, routing og HTTP-headere |
| `10-advanced/code/python` | Værktøjsdefinitioner, validering og klient |
| `11-simple-auth/code/basic/python` | Tokenverifikation og `mcp:read` |
| `11-simple-auth/code/jwt-lab/python` | Tokensignering; ingen MCP-server |
| `11-simple-auth/solution/python` | Tokenverifikation og `Admin.Write` |
| `16-foundry-toolbox/python` | Bearer-header, værktøjsliste og godkendelsesmetadata mod en lokal stand-in; ingen Azure |
| `samples/python` | Lommeregner-værktøjer, division med nul og klient |

Nogle eksempler deler hjælpefunktioner: De to godkendelseseksempler bruger de samme
tokentjek.
Kør begge stier i trin 2, så du tester den delte kode såvel som
lommeregneren. Suiten kompilerer også Python-kodestykker fra udvalgte lektioner
og kører testeksemplet og Toolkit-lommeregneren offline.

## Protokol- og sikkerhedskontroller

Opdagelse spørger en server, hvad den understøtter. Klienter fastlåser `mode="2026-07-28"`,
sender en faktisk `server/discover` med
`client.session.send_discover("2026-07-28")`validerer `DiscoverResult`og
tager den i brug. I dette SDK returnerer `session.discover()` alene det syntetiske
cachelagrede resultat, der installeres af fastlåst tilstand. Automatisk tilbagefald til ældre funktionalitet og et
syntetisk resultat er ikke bevis på moderne understøttelse.
Andre tests inspicerer meddelelserne direkte. De kontrollerer resultattypen,
om resultater kan genbruges, om gentagne værktøjslister bevarer den samme
rækkefølge, og om en ikke-understøttet version returnerer `-32022`.
Testene afprøver værktøjerne, ressourcerne og ressourceskabelonerne. Disse
servere tilbyder ikke prompts.

HTTP-kontroller kræver POST-anmodninger med matchende version/, metode/, navnemetadata og uden
ældre initialisering, sessionsheadere eller selvstændig GET-strøm.
Autorisationstestene skelner mellem manglende eller ugyldige legitimationsoplysninger (401)
og legitimationsoplysninger uden tilladelse til handlingen (403). De
kontrollerer også signaturer, udløb samt tokenets udsteder og tilsigtede modtager.
MRTR-testene bruger [`mrtr_fixture.py`](../../../../../03-GettingStarted/tests/python/mrtr_fixture.py), en
server til testformål, i stedet for de fjernede Sampling-eksempler. De afprøver
reelle stdio- og HTTP-kald, godkendelse,/afvisning,/annullering, manipulation, udløb,
ændrede argumenter, afvisning af fortsættelse på tværs af værktøjer og kaldere samt
identisk genafspilning. Testen af det godkendte subjekt bruger stadig den reelle JWT
verifier fra godkendelsesløsningen.

## Begrænsninger

Suiten kontrollerer ikke en reel modeludbyder, logon eller implementering.
Test-fixturen gemmer poster i hukommelsen; en genstart sletter disse data.
Forseglet tilstand forhindrer ikke, at identisk genafspilning opretter endnu en
post. Produktionsændringer kræver holdbar idempotens knyttet til kalderen og
autorisation for hver handling. Fixturen er ikke et eksempel på implementering.

Yderligere læsning: [officiel SDK-testning](https://py.sdk.modelcontextprotocol.io/get-started/testing/),
[MRTR](https://py.sdk.modelcontextprotocol.io/handlers/multi-round-trip/),
og [autorisation](https://py.sdk.modelcontextprotocol.io/run/authorization/).

## Test din forståelse

Hvis en test af modelklienten består, hvilken sti kontrollerede den? Den simulerede model
kan anmode om et værktøj og modtage dets resultat via en reel MCP-klient og
server. Den testede ikke din live-konto hos udbyderen.

## Opsummering og næste trin

Du kan bruge de lokale kontroller til at afprøve værktøjer, transportmekanismer og autorisation
uden at sende data til en udbyder. Gå tilbage til
[Test og fejlfinding](../../08-testing/README.md) for at designe din egen kontrol.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->