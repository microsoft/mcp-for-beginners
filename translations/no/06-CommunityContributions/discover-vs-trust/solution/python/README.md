# Oppdagelse er ikke det samme som tillit i Python

> Denne leksjonen retter seg mot [MCP specification 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Valider en lokal registeroppføring, fest verktøydefinisjonene som en person har godkjent,
og behold verktøyutdata som siterte data. Les [laboversikten](../../README.md)
først.

## Forutsetninger og oppsett

Bruk Python 3.13.17. I denne katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/Linux, aktiver med `source .venv/bin/activate` i stedet. Den eneste
festede versjonen er MCP SDK 2.3.0. Skjemakontrollen bruker `jsonschema`, som SDK-en
allerede installerer.

## Kjør

```powershell
python -W error client.py
```

Klienten validerer de tre oppføringene i `fixtures`, starter `server.py` over
stdio tre ganger og skriver ut en JSON-rapport. Sammenlign den med
[forventet utdata](../../README.md#run-the-lab).

Valgfaget er Beta og valgfritt. Hver kjøring starter testfixturen på en ledig
`127.0.0.1` port og stopper den deretter:

```powershell
python -W error server_card_elective.py --card accurate
python -W error server_card_elective.py --card drifted
python -W error server_card_elective.py --card invalid
```

## Filer

| Fil | Formål |
| --- | --- |
| `trust_gate.py` | Validering av oppføringer, avstemming av pakker, den opprinnelsesnøkkelbaserte tillatelseslisten, hashing av definisjoner, verktøysperren og siterte utdata |
| `server.py` | Testfixturen. Kjør den med `MCPServer` eller `--variant trusted` over stdio. For valgfaget `--variant changed` serverer `loopback_http` den på `127.0.0.1` med en AI Catalog og et Server Card. |
| `client.py` | Gjennomgang av de tre kjøringene |
| `server_card.py` | Henting og validering av kortet for Beta-valgfaget, samt sammenligning med `server/discover` |
| `server_card_elective.py` | Kjører valgfaget for én kortvariant |
| `skill_gate.py` | Vertssperren for Skills-valgfaget: manifestkontroller, opprinnelsesbundne godkjenninger, bekreftede lesinger ved behov og `allowed-tools` tillatelser |
| `fixtures/skills.json` | Tre registrerte `skills/list` øyeblikksbilder: klarert, med en ekstra fil og med en endret beskrivelse |
| `test_discover_vs_trust.py` | De 37 frakoblede testene |
| `fixtures/` | En gyldig oppføring, en ugyldig oppføring, en med feil navnerom og lokale pakkemetadata med markøren sin `mcp-name` markør |
| `schema/` | De fastlåste register- og Server Card-skjemaene, lisensene deres og [`SOURCE.txt`](../../../../../../06-CommunityContributions/discover-vs-trust/solution/python/schema/SOURCE.txt) med URL-er, commits og SHA-256-hasher |

## Bekreft

```powershell
python -W error -m unittest -v test_discover_vs_trust
```

Forvent 37 beståtte tester. Du kan også kjøre dem med
`python -m pytest -q -p no:cacheprovider test_discover_vs_trust.py`.

Testene bruker ikke nettverk, bortsett fra `127.0.0.1` og ingen legitimasjon, og testfixturen
skriver aldri noe noe sted. De fleste kobler til en server i prosessen. Testene for valgfaget
starter HTTP-fixturen på en ledig loopback-port, og testene av det dokumenterte skriptet
kjører `client.py` og `server_card_elective.py` som underprosesser med
advarsler behandlet som feil.

| Testklasse | Hva den beviser |
| --- | --- |
| `ListingTests` | Den gyldige oppføringen består. Den ugyldige oppføringen stryker på det fastlåste skjemaet, og oppføringen med feil navnerom stryker på navnerom og eierskap. Navnerom som ligner, pakkemismatcher, feil npm- eller OCI-markører, versjonsintervaller og endrede skjemabyte avvises. |
| `DiscoveryIsNotPermissionTests` | Et oppdaget verktøy kan ikke kalles før det står på tillatelseslisten. `readOnlyHint` gir ikke godkjenning. Godkjenningen følger det konfigurerte opphavet, ikke `serverInfo`. |
| `ToolPoisoningTests` | En uendret definisjon består. En endret beskrivelse, et nytt verktøy eller en endring kun i merknader blokkeres til en person godkjenner den. Endrede utdata og injisert tekst forblir siterte data med opphavet sitt. |
| `ServerCardElectiveTests` | Beta-valgfag: Et korrekt kort samsvarer med `server/discover` og gir ingen tillatelser, et kort med avvik taper mot `server/discover`, et ugyldig kort stryker på skjemaet, ren HTTP utenfor loopback avvises, og en katalogoppføring må ha nøyaktig én av `url` eller `data`. |
| `DocumentedScriptsTests` | Begge skriptene kjører med `-W error`, skriver ingenting til stderr og skriver ut hovedresultatene. |

Gå tilbake til [laboversikten](../../README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->