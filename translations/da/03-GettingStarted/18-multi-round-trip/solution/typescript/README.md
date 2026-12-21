# Input med flere round trips i TypeScript

Denne lektion er målrettet [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lær typede hjælpefunktioner til elicitering, signeret tilstand, eksplicit brugerinput og en gentagelse
med et nyt ID. Læs [grænserne for identitet og replay](../../README.md#protect-continuation-state).

## Forudsætninger og opsætning

Brug Node.js 26.14.0 og Python 3.13.17 til testløberen fra standardbiblioteket.
I denne mappe:

```powershell
npm ci
npm run build
```

Modulær klient/server/kernepakkerne er fastlåst til 2.4.0, Node-adapteren til
2.1.2, Zod til 4.6.7 og TypeScript til 6.0.3. Den minimale understøttede version af det modulære SDK
er 2.0.0; dette eksempel bruger det nyere mål fra repositoryet.

Tilsidesættelsen `cross-spawn` fastlåser committen for upstream-udgivelsen 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, i overensstemmelse med repositoryets konvention
for den patchede afhængighed, der starter processer i Windows. npm verificerer
arkivintegriteten i lockfilen; det er ikke nødvendigt at omgå TLS.

## Kør

```powershell
npm run client
```

Forvent `input_required: original request has ended`. Skriv `brief` når
du bliver bedt om det. Indholdet af `complete:` content-arrayet `brief note about MCP`.
Gentag med `decline` eller `cancel`; forvent et fejlsvar uden note.

Ved HTTP skal denne server holdes kørende:

```powershell
npm start -- --http
```

I en anden terminal:

```powershell
npm run client -- --url http://127.0.0.1:8018/mcp
```

Interaktionen er den samme. Stop serveren med Ctrl+C.

## Verificér

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
```

Forvent fem beståede tests og `preview_note` værktøjet. Testene starter og stopper
deres egne servere. Inspector kontrollerer discovery; SDK-klienttestene gennemprøver
hele round trip-forløbet. Se [API-kilder og dokumentation](../../README.md#source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->