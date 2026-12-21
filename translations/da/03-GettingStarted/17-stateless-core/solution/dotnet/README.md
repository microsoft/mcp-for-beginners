# Tilstandsløs kerne med .NET

Denne lektion er rettet mod [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lær om reel opdagelse, metadata pr. anmodning, eksplicitte håndtag og autorisation på tværs af
replikaer. Læs [lektionen og advarslen om identitet, der kun gælder lokalt](../../README.md)
før du kører HTTP-tilstand.

## Forudsætninger og opsætning

Brug .NET SDK 10.0.404 og Python 3.13.17 til testløberen, der bruger standardbiblioteket.
I denne mappe:

```powershell
dotnet restore
dotnet build --no-restore
```

`ModelContextProtocol` og `ModelContextProtocol.AspNetCore` er fastlåst til
2.4.1 med målretning mod `net10.0`. SDK'ets minimumsversion er 2.0.0; dette eksempel bruger
det nyere mål i repositoriet. Kompilering behandler advarsler som fejl.

## Kør

```powershell
dotnet run --no-build -- --client
```

Forvent `Discovered 2026-07-28`, begge værktøjsnavne og et resultat, der indeholder `guide`.
Klienten fastlåser revisionen og udfører reel opdagelse uden ældre fallback.

Ved HTTP skal denne server holdes kørende:

```powershell
dotnet run --no-build -- --http
```

I en anden terminal:

```powershell
dotnet run --no-build -- --client --url http://127.0.0.1:8017/mcp
```

Forvent et JSON-resultat, der indeholder `guide`. Testene kontrollerer, at oprettelse og
fortsættelse bruger forskellige replikaer. Stop serveren med Ctrl+C.

## Verificér

```powershell
python -W error ..\..\test_protocol.py -- dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list dotnet bin\Debug\net10.0\Stateless.dll
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket dotnet bin\Debug\net10.0\Stateless.dll
```

Forvent fem beståede tests og to værktøjer på listen. Testene starter og stopper deres
egne servere. API-oprindelse og begrænsninger for evidensen findes i [lektionen](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->