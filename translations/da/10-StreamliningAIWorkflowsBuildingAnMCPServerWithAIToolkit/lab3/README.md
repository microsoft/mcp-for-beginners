# Lab 3: Byg og fejlfind en vejrserver

Udgiv et typet vejr-værktøj, en ressource og en prompt med MCP SDK **2.3.0**,
og undersøg derefter deres adfærd via stdio og Streamable HTTP.
Denne lektion følger [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).
**Niveau:** Mellemniveau. **Varighed:** 45–90 minutter, opsætning og downloads ikke medregnet,
samt klargøring af cloudmiljø.

## Læringsmål

- Angiv inputbegrænsninger og strukturerede værktøjsoutput.
- Skeln mellem fejl under værktøjsudførelse og JSON-RPC-protokolfejl.
- Eksponér en ressource og en prompt sammen med et værktøj.
- Fejlfind en server med den aktuelle protokol uden det forældede handshake.
- Opret forbindelse til en kompatibel desktopvært uden at gå ud fra, at der findes genererede Toolkit-filer.

## Forudsætninger

Gennemfør [Lab 2](../lab2/README.md). Brug CPython **3.13.17**, valgfri
debugpy **1.8.22**, og valgfri Inspector **2.18.0** med Node.js **26.14.0 LTS**.
Alle installations-/og kørselskommandoer findes i [README-filen til vejr-eksemplet](code/weather_mcp/README.md).

## Undersøg serveren

Et MCP- **værktøj** udfører en handling, en **ressource** leverer data, der identificeres via
en URI, og en **prompt** er en genanvendelig meddelelsesskabelon. Et skema beskriver
felterne og begrænsningerne, som en klient kan undersøge, før den kalder et værktøj.

Åbn [src/server.py](../../../../10-StreamliningAIWorkflowsBuildingAnMCPServerWithAIToolkit/lab3/code/weather_mcp/src/server.py).
`MCPServer` er serverklassen på højt niveau i SDK 2.x; den erstatter 1.x-
`FastMCP` navnet. Funktionen `get_weather` accepterer en afgrænset, ikke-tom
lokation og returnerer en Pydantic- `Weather` model. SDK'et genererer både input-
og outputskemaer og producerer `structuredContent`.

Værktøjet returnerer deterministiske undervisningsdata i stedet for en tilfældig vejrudsigt.
Dets `source` felt angiver, at resultatet ikke er aktuelt vejr. Tomme eller blanktegns-
lokationer udløser fejl; en fejl returneres ikke som en vellykket streng.

Ressourcen `weather://guide` dokumenterer denne begrænsning. Prompten beder modellen om at oplyse den. Oplist og kald alle tre kapacitetstyper `weather_report`
med Inspector; forveksl ikke en promptskabelon med en instruktion om automatisk at køre
et værktøj.
automatisk.

## Kør og opret forbindelse

Følg [eksemplets opsætningsvejledning](code/weather_mcp/README.md#install-and-run).
Indgangspunktet understøtter `stdio`, `http`og `streamable-http` aliasset.
HTTP lytter på `http://127.0.0.1:3001/mcp`, med eksplicitte Host/Origin-kontroller
, JSON-svar og tilstandsløse anmodninger.

I en Toolkit Agent Builder med den aktuelle protokol skal du tilføje dette slutpunkt som en brugerdefineret
Streamable HTTP MCP-server og vælge en tilgængelig modelinstallation. Spørg:
`What does the Seattle weather fixture say, and is it a live forecast?`
Kontrollér, at svaret oplyser, at dataene er syntetiske.

Hvis du ikke har en godkendt modelinstallation, kan du springe Agent Builder over og bruge
Inspector eller de automatiserede tests nedenfor. Eksemplet indeholder ikke en
automatisk startprofil til Agent Builder.

## Fejlfind og verificér

Brug [Inspectors kildeopsætning og CLI-kommandoer](../inspector/README.md).
Find serveren, vis værktøjer/ressourcer/prompts, kald `get_weather`, læs
`weather://guide`og hent `weather_report` med et lokationsargument.
Undersøg det strukturerede værktøjsindhold og de tilgængelige cachetip. Inspectors
CLI kan udelade wire-envelope'ens `resultType: "complete"`.
For Seattle kan du forvente `temperature_c` 21, `condition` `Sunny`, og en `source`
der identificerer resultatet som et undervisningseksempel. De samme værdier er ikke en
vejrudsigt for nogen by.

De [eksemplets fejlfindingsvejledning](code/weather_mcp/README.md#debug-and-test)
starter kun debugpy på loopback. Sæt et breakpoint i `get_weather`, tilslut
VS Code, og kald det fra din klient. At en debugger-proces starter, er ikke
bevis på, at en visuel vært har oprettet forbindelse.

Kør følgende fra valideringsmiljøet i modulets rodmappe:

```powershell
& $python -m pytest -q tests\test_protocol.py tests\test_tools.py
```

Dette er faktiske SDK-ruter, ikke blot kald til Python-funktionen. Testene dækker
aktuelle metadata og routingsheadere, ressourcer/prompts, ugyldige input,
fejlen for manglende ressource `-32602`samt uafhængige HTTP-anmodninger uden
initialisering eller et sessions-id.

## Kontrollér og fejlfind

Hvorfor eksponere både et værktøj og en ressource? Værktøjet returnerer en struktureret
observation for en lokation; ressourcen forklarer, hvordan den skal fortolkes.
Prompten er en skabelon og kalder ikke selv værktøjet. En tom lokation er
en fejl, ikke en vejrudsigt.

Hvis HTTP-porten er optaget, eller Inspector ikke kan oprette forbindelse, skal du stoppe den anden lytter
og kontrollere URL'en og transporten i
[eksemplets fejlfindingsvejledning](code/weather_mcp/README.md#troubleshooting).

Du har udforsket alle tre kapacitetstyper og deres begrænsninger. Vend tilbage til
[den foregående lektion: Lab 2](../lab2/README.md), eller fortsæt til
[Lab 4: Automatisér et udviklingsworkflow](../lab4/README.md).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->