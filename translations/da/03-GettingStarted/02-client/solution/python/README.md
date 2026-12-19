# Python MCP-klient

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Kør en klient, der starter og kommunikerer med en lokal MCP-server.

## Det lærer du

Find serverens funktioner, læs en ressource, og kald et værktøj.

## Forudsætninger

Brug CPython **3.13.17** og **mcp==2.3.0**.

## Konfigurer og kør

Fra denne mappe:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python client.py
```

På macOS eller Linux aktiveres den med `source .venv/bin/activate`.
Klienten starter `server.py` via stdio med `sys.executable`, finder
serveren, viser værktøjer og ressourcer, læser `greeting://World`, og kalder
`add(1, 7)`. Værktøjsresultatet er `{"result": 8}`.
Stdio betyder, at processerne udveksler meddelelser via standardinput og -output;
`sys.executable` identificerer den Python-fortolker, der kører klienten.

## Det lærer du

`Client(..., mode="2026-07-28")` forhindrer automatisk tilbagefald til en ældre
håndtryk (en indledende protokolforhandling). Pinned-tilstand cachelagrer et
syntetisk opdagelsesresultat: en værdi, der genereres
lokalt i stedet for at blive modtaget fra serveren. Derfor
`session.discover()` kan returnere uden at kontakte serveren. Klienten
bruger eksplicit `send_discover("2026-07-28")`, validerer `DiscoverResult`, og
bruger det returnerede resultat til efterfølgende anmodninger.
Typede resultatobjekter giver adgang til `.tools`, `.resources`, og `.resource_templates`;
de er ikke bare lister.

Kør fra roden af repository'et
[fælles Python-tests](../../../tests/python/README.md).
De kører også klienten fra en anden arbejdsmappe.

Se
[kodeopslag over stdio](./code-lookup/README.md). Det udforsker forskellen
mellem valg af en mappe, procesrettigheder og eksponering af modeldata.

Kildemønster: [officielle SDK-klienttransporter](https://py.sdk.modelcontextprotocol.io/client/transports/).

## Fejlfinding

Hvis klienten ikke kan importere `mcp`, skal du aktivere det miljø, hvor du installerede
afhængighederne. Hvis opdagelsen mislykkes, skal du kontrollere fejloutputtet og sikre, at
klient- og serverfilerne findes i denne løsningsmappe.

## Test din forståelse

Hvorfor sender denne klient en eksplicit anmodning om opdagelse? Pinned-tilstand alene kan
returnere et cachelagret syntetisk resultat i stedet for at kontakte serveren.

## Opsummering

Klienten starter en server, finder dens funktioner og kalder et værktøj.

## Næste skridt

Fortsæt med [lektionen om LLM-klienten](../../../03-llm-client/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->