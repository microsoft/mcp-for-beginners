# Tilstandsløs kjerne i Python

Denne leksjonen retter seg mot [MCP-spesifikasjonen 2026-07-28](https://modelcontextprotocol.io/specification/2026-07-28).

Lær om oppdagelse, metadata per kall, eksplisitte håndtak og replikakryssende
autorisasjon. Les [leksjonen og advarselen om identitet kun lokalt](../../README.md)
før du kjører HTTP-modus.

## Forutsetninger og oppsett

Bruk Python 3.13.17. Opprett og aktiver et virtuelt miljø i denne katalogen,
og installer deretter de nøyaktige versjonene:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

På macOS/Linux aktiverer du med `source .venv/bin/activate` i stedet.
Versjonene er MCP SDK 2.3.0, Uvicorn 0.54.0 og httpx2 2.17.0.
SDK-en støtter versjoner fra og med 2.0.0; 2.3.0 er versjonen som brukes i repositoriet.

## Kjør

```powershell
python -W error client.py
```

Forvent å finne `2026-07-28`, avvisning av den bevisst ustøttede
versjonen (`-32022`), `Cache hints: ttlMs=0, cacheScope=private`, og
`Documents: guide`. Begge STDIO-kallene rapporterer replika `stdio`.

For HTTP lar du denne serveren kjøre:

```powershell
python -W error server.py --http
```

I en annen terminal med samme miljø:

```powershell
python -W error client.py --url http://127.0.0.1:8017/mcp
```

Forvent ulike replikaer for opprettelse og fortsettelse, samt `Documents: guide`.
Stopp serveren med Ctrl+C.

Gatewayen videresender svarbiter umiddelbart, inkludert
abonnementsbekreftelser. Bare `subscriptions/listen` kall har ingen lesetidsavbrudd; vanlige
kall har fortsatt et tidsavbrudd på fem sekunder mot oppstrømsserveren. Den lukker oppstrømssvaret
når nedstrømsstrømmen avsluttes. Se [leksjon 3.19](../../../19-subscriptions/README.md)
for endringshendelser og ny lytting; katalogen i denne handlekurven endres ikke.
Den eksplisitte serverversjonen oppgir de anbefalte metadataene for svaridentitet
metadata. Denne identiteten erstatter aldri legitimasjonen som brukes i opplæringen.

## Bekreft

```powershell
python -W error ..\..\test_protocol.py -- python -W error server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/list python server.py
npx --yes @modelcontextprotocol/inspector@2.18.0 --cli --protocol-era modern --transport stdio --method tools/call --tool-name create_basket python server.py
```

Forvent fem beståtte tester og to oppførte verktøy. Testene starter og stopper sine
egne servere. API-opphav og begrensningene ved dokumentasjonen er omtalt i [leksjonen](../../README.md#inspector-and-source-provenance).

---

<!-- CO-OP TRANSLATOR DISCLAIMER START -->
**Ansvarsfraskrivelse**:
Dette dokumentet er oversatt ved hjelp av AI-oversettelsestjenesten [Co-op Translator](https://github.com/Azure/co-op-translator). Selv om vi streber etter nøyaktighet, vær oppmerksom på at automatiske oversettelser kan inneholde feil eller unøyaktigheter. Det opprinnelige dokumentet på originalspråket skal betraktes som den autoritative kilden. For kritisk informasjon anbefales profesjonell menneskelig oversettelse. Vi er ikke ansvarlige for eventuelle misforståelser eller feiltolkninger som oppstår ved bruk av denne oversettelsen.
<!-- CO-OP TRANSLATOR DISCLAIMER END -->