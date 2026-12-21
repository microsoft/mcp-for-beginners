# Tilstandsløs kerne i Python

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lær om opdagelse, metadata pr. kald, eksplicitte håndtag og tværgående
autorisation. Læs [lektionen og advarslen om identitet, der kun gælder lokalt](../../README.md)
før du kører HTTP-tilstand.

## Forudsætninger og opsætning

Brug Python 3.13.17. Opret og aktivér et virtuelt miljø i denne mappe,
og installér derefter de præcist fastlåste versioner:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/og Linux skal du aktivere med `source .venv/bin/activate` i stedet.
De fastlåste versioner er MCP SDK 2.3.0, Uvicorn 0.54.0 og httpx2 2.17.0.
SDK'ets minimumskrav til understøttelse er 2.0.0; 2.3.0 er målet for dette repository.

## Kør

```powershell
python -W error client.py
```

Forvent at finde `2026-07-28`, at den bevidst ikke-understøttede
version (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`afvises, og
`Documents: guide`. Begge STDIO-kald angiver replika `stdio`.

Ved HTTP skal du lade denne server køre:

```powershell
python -W error server.py --http
```

I en anden terminal med det samme miljø:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Forvent forskellige replikaer ved oprettelse og fortsættelse samt `Documents: guide`.
Stop serveren med Ctrl+C.

Gatewayen videresender svarstykker med det samme, herunder
abonnementsbekræftelser. Kun `subscriptions/listen` har ingen læsetimeout; almindelige
kald beholder en upstream-timeout på fem sekunder. Den lukker upstream-svaret,
når downstream-streamen slutter. Se [lektion 3.19](../../../19-subscriptions/README.md)
for hændelser ved ændringer og genabonnement; kataloget i denne kurv ændres ikke.
Den eksplicitte serverversion leverer de anbefalede metadata for svaridentitet
. Denne identitet erstatter aldrig undervisningslegitimationsoplysningerne.

## Kontrollér

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Forvent fem beståede tests og to værktøjer på listen. Testene starter og stopper deres
egne servere. API-oprindelse og begrænsninger i evidensen beskrives i [lektionen](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->