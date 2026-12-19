# Tilstandsløs kerne i TypeScript

Denne lektion følger [MCP-specifikationen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lær moderne forhandling, metadata pr. kald, eksplicitte handles og round-robin
routing. Læs [lektionen og advarslen om identitet, der kun gælder lokalt](../../README.md)
før du kører HTTP-tilstand.

## Forudsætninger og opsætning

Brug Node.js 26.14.0 og Python 3.13.17 til testløberen fra standardbiblioteket.
I denne mappe:

```powershell
npm ci
npm run build
```

Modulær klient/server/kernepakkerne er fastlåst til 2.4.0, Node-adapteren til
2.1.2, Zod til 4.6.7 og TypeScript til 6.0.3. Den laveste understøttede version for det modulære SDK
er 2.0.0; eksemplet bruger det nyere mål fra repository'et.

Den `cross-spawn` fastlåser den upstream-udgivelses-commit, der er override'et til 7.1.1
`f408280b07671b1c24d22c7282259016da80403a`, i overensstemmelse med repository'ets konvention
for den patchede afhængighed, der starter processer i Windows. npm verificerer
arkivets integritet i lockfilen; der er ikke brug for at omgå TLS.

## Kør

```powershell
npm run client
```

Klienten afprøver en rigtig STDIO-server med automatisk forhandling, der kun understøtter moderne versioner.
Forvent discovery, de to værktøjsnavne og et resultat, der indeholder `guide`.

Hold denne server kørende for HTTP:

```powershell
npm start -- --http
```

I en anden terminal:

```powershell
npm run client -- --url http://127.0.0.1:8017/mcp
```

Forvent `guide` i resultatet. Testene bekræfter, at den returnerede replika er forskellig
fra den replika, der blev oprettet. Stop serveren med Ctrl+C.

## Verificér

```powershell
npm test
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list node build\server.js
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket node build\server.js
```

Forvent fem beståede tests fra `test_protocol.py`, derefter én bestået test fra
det delte `test_transcript.py`, og to oplistede værktøjer. Testene starter og stopper
deres egne servere. API-proveniens og begrænsninger for dokumentationen findes i [lektionen](../../README.md#inspector-and-source-provenance).

## Hvorfor serveren indpakker STDIO-transporten

Specifikationen siger, at en server **SKAL** besvare en anmodning, hvis protokolversion den
ikke implementerer, med `UnsupportedProtocolVersionError` (`-32022`), og at
den accepterer eller afviser hver anmodning uafhængigt
([Forhandling af protokolversion](https://modelcontextprotocol.io/specification/2026-07-28/basic/versioning)).
SDK 2.4.0's `serveStdio` kontrollerer kun versionen, når forbindelsen åbnes.
Efter den første moderne anmodning sender det senere anmodninger videre uden kontrol.

`server.ts` passerer derfor en lille `VersionCheckedStdio` transport videre til
`serveStdio`. Den returnerer `-32022` for enhver anmodning, der angiver en ikke-understøttet
version, og videresender alt andet. Trinnet i den delte transskription
`unsupported-version` fejler uden den. HTTP-handleren kontrollerer allerede hver
anmodning, så den behøver ingen indpakning. Detaljerne findes i
[migrationskortet til TypeScript](../../../20-migrate-legacy-peer/cards/typescript.md#known-issue-sdk-240-stdio-checks-the-version-only-while-opening)
.

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokument er blevet oversat ved hjælp af AI-oversættelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selvom vi bestræber os på nøjagtighed, skal du være opmærksom på, at automatiserede oversættelser kan indeholde fejl eller unøjagtigheder. Det originale dokument på dets oprindelige sprog bør betragtes som den autoritative kilde. For kritisk information anbefales professionel menneskelig oversættelse. Vi påtager os intet ansvar for misforståelser eller fejltolkninger, der opstår som følge af brugen af denne oversættelse.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->