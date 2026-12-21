# Python MCP-klient

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kjør en klient som starter og kommuniserer med en lokal MCP-server.

## Dette lærer du

Oppdag serverfunksjoner, les en ressurs og kall et verktøy.

## Forutsetninger

Bruk CPython **3.13.17** og **mcp==2.3.0**.

## Konfigurer og kjør

Fra denne katalogen:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

På macOS eller Linux aktiverer du med `source .venv/bin/activate`.
Klienten starter `server.py` over stdio med `sys.executable`, oppdager
serveren, viser verktøy og ressurser, leser `greeting://World`og kaller
`add(1, 7)`. Verktøyresultatet er `{"result": 8}`.
Stdio betyr at prosessene utveksler meldinger via standard inn og ut;
`sys.executable` identifiserer Python-tolken som kjører klienten.

## Hva du lærer

`Client(..., mode="2026-07-28")` hindrer automatisk reserveovergang til et eldre
håndtrykk (en innledende protokollforhandlingsutveksling). Pinned-modus mellomlagrer et
syntetisk oppdagelsesresultat: en verdi som genereres
lokalt i stedet for å mottas fra serveren. Som følge av dette,
`session.discover()` kan returnere uten å kontakte serveren. Klienten
bruker uttrykkelig `send_discover("2026-07-28")`, validerer `DiscoverResult`og
bruker det returnerte resultatet for påfølgende forespørsler.
Typede resultatobjekter viser `.tools`, `.resources`og `.resource_templates`;
de er ikke rene lister.

Fra repository-roten kjører du
[de delte Python-testene](../../../tests/python/README.md).
De kjører også klienten fra en annen arbeidskatalog.

For en valgfri lokal kodeoppslagsøvelse kan du se
[kodeoppslag over stdio](./code-lookup/README.md). Den utforsker forskjellen
mellom å velge en mappe, prosessrettigheter og eksponering av modelldata.

Kildemønster: [offisielle SDK-klienttransporter](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Feilsøking

Hvis klienten ikke kan importere `mcp`, aktiver miljøet der du installerte
kravene. Hvis oppdagelsen mislykkes, kontroller feilmeldingen og bekreft at
klient- og serverfilene finnes i denne løsningskatalogen.

## Kontroller forståelsen din

Hvorfor sender denne klienten en eksplisitt oppdagelsesforespørsel? Pinned-modus alene kan
returnere et hurtigbufret syntetisk resultat i stedet for å kontakte serveren.

## Oppsummering

Klienten starter en server, oppdager funksjonene dens og kaller et verktøy.

## Hva er neste

Fortsett med [LLM-klientleksjonen](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->